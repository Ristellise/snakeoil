"""Expression resolver: ``resolve_expression``, the heart of the transpiler.

Converts a Ruby expression node into a Python ``ast.expr``. Handles literals,
identifiers/constants, binary/unary ops, calls, subscripts, conditionals,
ranges, scope resolution, symbols, strings, arrays, hashes, etc.
Mixed into ``SnakeOilTranspiler``."""

from __future__ import annotations

import ast

from tree_sitter import Node


class _ExpressionResolver:
    """Mixin: the ``resolve_expression`` method for ``SnakeOilTranspiler``."""

    def _case_to_ifexp(self, node: Node) -> ast.expr:
        """Convert a ``case`` expression to a nested Python ternary (``IfExp``).

        Used when ``case`` appears in expression context (e.g. ``x = case ... end``).
        Each branch body must be a single expression (the last named child of
        ``then``/``else``).
        """
        case_value_node: Node | None = None
        when_nodes: list[Node] = []
        else_node: Node | None = None
        for child in node.children:
            if child.type == "when":
                when_nodes.append(child)
            elif child.type == "else":
                else_node = child
            elif child.is_named and case_value_node is None:
                case_value_node = child

        case_expr: ast.expr | None = None
        if case_value_node:
            case_expr = self.resolve_expression(case_value_node)

        # else body (innermost orelse of the ternary)
        else_expr: ast.expr = ast.Constant(value=None)
        if else_node:
            named = [
                c for c in else_node.children if c.is_named and c.type != "comment"
            ]
            if named:
                else_expr = self.resolve_expression(named[-1])

        # Build nested ternary from last when to first
        result = else_expr
        for when_node in reversed(when_nodes):
            patterns: list[Node] = []
            then_node: Node | None = None
            for child in when_node.children:
                if child.type == "pattern":
                    patterns.append(child)
                elif child.type == "then":
                    then_node = child

            conditions: list[ast.expr] = []
            for pattern in patterns:
                inner = pattern.children[0] if pattern.children else pattern
                pattern_expr = self.resolve_expression(inner)
                if case_expr is not None:
                    if inner.type == "range":
                        conditions.append(
                            ast.Compare(
                                left=case_expr,
                                ops=[ast.In()],
                                comparators=[pattern_expr],
                            )
                        )
                    elif inner.type == "constant":
                        conditions.append(
                            ast.Call(
                                func=ast.Name(id="isinstance", ctx=ast.Load()),
                                args=[case_expr, pattern_expr],
                                keywords=[],
                            )
                        )
                    else:
                        conditions.append(
                            ast.Compare(
                                left=case_expr,
                                ops=[ast.Eq()],
                                comparators=[pattern_expr],
                            )
                        )
                else:
                    conditions.append(pattern_expr)

            if len(conditions) == 1:
                test = conditions[0]
            elif len(conditions) > 1:
                test = ast.BoolOp(op=ast.Or(), values=conditions)
            else:
                test = ast.Constant(value=True)

            body_expr: ast.expr = ast.Constant(value=None)
            if then_node:
                named = [
                    c for c in then_node.children if c.is_named and c.type != "comment"
                ]
                if named:
                    body_expr = self.resolve_expression(named[-1])

            result = ast.IfExp(test=test, body=body_expr, orelse=result)

        return result

    def _ruby_truthy_test(self, expr: ast.expr) -> ast.expr:
        """Wrap *expr* in a Ruby-truthiness check.

        Ruby only treats ``nil`` and ``false`` as falsy. Python treats ``0``,
        ``""``, ``[]``, ``{}`` as falsy too. For conditions that involve
        assignment (walrus ``:=``), this matters: ``unless value = h[k]``
        should be false only when ``value`` is ``None``, not when it's ``0``.

        If *expr* is a walrus (NamedExpr), we must evaluate it once and
        reuse the variable, otherwise the side effect runs twice.
        """
        # If it's a walrus, extract the variable and test that instead
        if isinstance(expr, ast.NamedExpr):
            var_name = expr.target.id
            # Use a tuple to force evaluation of the walrus, then check
            # the variable for Ruby truthiness (not None and not False).
            # Python's `and` would short-circuit on 0 (falsy in Python
            # but truthy in Ruby), so we use a tuple + index trick:
            #   (walrus, var is not None and var is not False)[1]
            return ast.Subscript(
                value=ast.Tuple(
                    elts=[
                        expr,  # evaluate the walrus once (assigns to var_name)
                        ast.BoolOp(
                            op=ast.And(),
                            values=[
                                ast.Compare(
                                    left=ast.Name(id=var_name, ctx=ast.Load()),
                                    ops=[ast.IsNot()],
                                    comparators=[ast.Constant(value=None)],
                                ),
                                ast.Compare(
                                    left=ast.Name(id=var_name, ctx=ast.Load()),
                                    ops=[ast.IsNot()],
                                    comparators=[ast.Constant(value=False)],
                                ),
                            ],
                        ),
                    ],
                    ctx=ast.Load(),
                ),
                slice=ast.Constant(value=1),
                ctx=ast.Load(),
            )
        # Non-walrus: use _ruby_truthy() function call (evaluates expr once).
        # Ruby truthiness: only nil/None and false/False are falsy.
        # 0, "", [], {} are all truthy in Ruby but falsy in Python.
        return ast.Call(
            func=ast.Name(id="_ruby_truthy", ctx=ast.Load()),
            args=[expr],
            keywords=[],
        )

    def _make_condition(self, node: Node | None) -> ast.expr:
        """Build a condition test from an ``if``/``unless`` condition node.

        Always uses Ruby truthiness: only ``nil``/``false`` are falsy.
        ``0``, "", [], {} are all truthy in Ruby but falsy in Python.
        This matters for conditions like ``if index`` (0 is truthy in Ruby)
        or ``if @name`` (empty string is truthy in Ruby).
        """
        if node is None:
            return ast.Constant(value=True)
        expr = self.resolve_expression(node)
        return self._ruby_truthy_test(expr)

    def resolve_expression(
        self,
        node: Node | None,
        is_lhs: bool = False,
        block_fn: str | None = None,
        prefer_name: bool = False,
    ) -> ast.expr:
        """Convert a Ruby expression node into a Python ``ast.expr``.

        Args:
            node: The tree-sitter node to resolve.
            is_lhs: True if this expression is an assignment target (affects ctx).
            block_fn: Name of the block function to pass as the last call arg.
            prefer_name: For symbols — return a Name instead of a Constant.
        """
        if node is None:
            return ast.Constant(value=None)

        # --- Symbol handling ---
        if node.type in ["symbol", "simple_symbol", "bare_symbol", "hash_key_symbol"]:
            val = self.get_text(node).lstrip(":").strip('"').strip("'")
            if prefer_name:
                return ast.Name(
                    id=self.sanitize_name(val),
                    ctx=ast.Store() if is_lhs else ast.Load(),
                )
            return ast.Constant(value=val)

        if node.type == "regex":
            pattern = self.get_text(node)
            if pattern.startswith("/"):
                pattern = pattern[1:]
                if "/" in pattern:
                    pattern = pattern[: pattern.rfind("/")]
            # Escape backslashes so ast.unparse produces valid Python string
            # literals (avoids SyntaxWarning for \d, \w, etc.)
            return ast.Constant(value=pattern.replace("\\", "\\\\"))

        if node.type == "assignment":
            # An assignment expression yields its right-hand value.
            # In Ruby, `x = y` both assigns and returns the value.
            # For local variables, use Python's walrus operator: `(x := y)`.
            # For other targets (attr, subscript), fall back to just the
            # value (assignment is lost — rare in expression context).
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            value = self.resolve_expression(right)
            target = self.resolve_expression(left, is_lhs=True)
            # Unwrap Call wrapper (e.g. self._x() → self._x) for target
            if isinstance(target, ast.Call) and isinstance(
                target.func, (ast.Attribute, ast.Name)
            ):
                target = target.func
            if isinstance(target, ast.Name):
                target.ctx = ast.Store()
                return ast.NamedExpr(target=target, value=value)
            return value

        if node.type == "operator_assignment":
            # Ruby `x op= y` is an expression (returns new value).
            # For local variables: use walrus → (x := x op y)
            # For instance vars (@x): use _augassign_attr(self, 'x', op, y)
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            op_text = self.get_text(node.child_by_field_name("operator"))
            value = self.resolve_expression(right)
            op_map = {
                "+=": "+",
                "-=": "-",
                "*=": "*",
                "/=": "/",
                "%=": "%",
                "**=": "**",
                "|=": "|",
                "&=": "&",
                "^=": "^",
                "<<=": "<<",
                ">>=": ">>",
            }
            py_op = op_map.get(op_text, "+")
            if left and left.type == "identifier":
                name = self.sanitize_name(self.get_text(left))
                return ast.NamedExpr(
                    target=ast.Name(id=name, ctx=ast.Store()),
                    value=ast.BinOp(
                        left=ast.Name(id=name, ctx=ast.Load()),
                        op={
                            "+": ast.Add(),
                            "-": ast.Sub(),
                            "*": ast.Mult(),
                            "/": ast.Div(),
                            "%": ast.Mod(),
                            "**": ast.Pow(),
                            "|": ast.BitOr(),
                            "&": ast.BitAnd(),
                            "^": ast.BitXor(),
                            "<<": ast.LShift(),
                            ">>": ast.RShift(),
                        }[py_op],
                        right=value,
                    ),
                )
            if left and left.type == "instance_variable":
                attr_name = self.sanitize_name(self.get_text(left).lstrip("@"))
                return ast.Call(
                    func=ast.Name(id="_augassign_attr", ctx=ast.Load()),
                    args=[
                        ast.Name(id="self", ctx=ast.Load()),
                        ast.Constant(value=attr_name),
                        ast.Constant(value=py_op),
                        value,
                    ],
                    keywords=[],
                )
            # Fallback: resolve as regular expression (may not be fully correct)
            return self.resolve_expression(left)

        if node.type == "rescue_modifier":
            return self.visit_rescue_modifier(node)

        # case expression (e.g. `x = case id when 0; ... end`) → nested ternary
        if node.type == "case":
            return self._case_to_ifexp(node)

        # if_modifier / unless_modifier in expression context → ternary (IfExp).
        # e.g. `return true if cond` inside a rescue_modifier body.
        # `return` nodes are unwrapped to their value expression.
        if node.type == "if_modifier":
            body_node: Node | None = None
            cond_node: Node | None = None
            found_if = False
            for child in node.children:
                if child.type == "if" or self.get_text(child) == "if":
                    found_if = True
                    continue
                if not found_if and child.is_named:
                    body_node = child
                elif found_if and child.is_named:
                    cond_node = child
                    break
            test = self._make_condition(cond_node)
            body = self._unwrap_return_expr(body_node)
            return ast.IfExp(test=test, body=body, orelse=ast.Constant(value=None))

        if node.type == "unless_modifier":
            body_node = None
            cond_node = None
            found_unless = False
            for child in node.children:
                if child.type == "unless" or self.get_text(child) == "unless":
                    found_unless = True
                    continue
                if not found_unless and child.is_named:
                    body_node = child
                elif found_unless and child.is_named:
                    cond_node = child
                    break
            test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(cond_node))
            body = self._unwrap_return_expr(body_node)
            return ast.IfExp(test=test, body=body, orelse=ast.Constant(value=None))

        in_method = any(c in ["method", "static-method"] for c in self._context_stack)

        # --- Instance variables (@var) ---
        # Route to ``self._var`` (underscore prefix) to avoid collision with
        # methods/properties of the same name. In Ruby, ``@var`` and ``def var``
        # are separate namespaces; in Python they share the attribute namespace.
        # The underscore prefix keeps them separate.
        if node.type == "instance_variable":
            name = "_" + self.sanitize_name(self.get_text(node).lstrip("@"))
            if in_method:
                return ast.Attribute(
                    value=ast.Name(id="self", ctx=ast.Load()),
                    attr=name,
                    ctx=ast.Store() if is_lhs else ast.Load(),
                )
            return ast.Name(id=name, ctx=ast.Store() if is_lhs else ast.Load())

        # --- Class variables (@@var) ---
        if node.type == "class_variable":
            name = self.sanitize_name(self.get_text(node))
            if in_method:
                return ast.Attribute(
                    value=ast.Name(id="self", ctx=ast.Load()),
                    attr=name,
                    ctx=ast.Store() if is_lhs else ast.Load(),
                )
            return ast.Name(id=name, ctx=ast.Store() if is_lhs else ast.Load())

        # --- Array literals ---
        if node.type in ["array", "list"]:
            elts = [
                self.resolve_expression(c)
                for c in node.children
                if c.is_named and c.type != "comment"
            ]
            return ast.Call(
                func=ast.Name(id="Array", ctx=ast.Load()),
                args=[ast.List(elts=elts, ctx=ast.Load())],
                keywords=[],
            )

        if node.type == "string_array":
            # %w(a b c) -> Array of strings
            elts = [
                ast.Constant(value=self.get_text(c))
                for c in node.children
                if c.type == "bare_string"
            ]
            return ast.Call(
                func=ast.Name(id="Array", ctx=ast.Load()),
                args=[ast.List(elts=elts, ctx=ast.Load())],
                keywords=[],
            )

        if node.type == "symbol_array":
            # %i(a b c) -> Array of symbol strings
            elts = [
                ast.Constant(value=self.get_text(c))
                for c in node.children
                if c.type == "bare_symbol"
            ]
            return ast.Call(
                func=ast.Name(id="Array", ctx=ast.Load()),
                args=[ast.List(elts=elts, ctx=ast.Load())],
                keywords=[],
            )

        if node.type == "bare_string":
            return ast.Call(
                func=ast.Name(id="RubyString", ctx=ast.Load()),
                args=[ast.Constant(value=self.get_text(node))],
                keywords=[],
            )

        if node.type == "bare_symbol":
            return ast.Constant(value=self.get_text(node))

        # --- Heredoc ---
        if node.type == "heredoc_beginning":
            # The heredoc body is a sibling of the enclosing statement
            sibling = node.next_named_sibling
            if sibling is None or sibling.type != "heredoc_body":
                parent = node.parent
                while parent is not None:
                    sib = parent.next_named_sibling
                    if sib and sib.type == "heredoc_body":
                        sibling = sib
                        break
                    parent = parent.parent
            if sibling and sibling.type == "heredoc_body":
                content_node = None
                for child in sibling.children:
                    if child.type == "heredoc_content":
                        content_node = child
                        break
                text = self.get_text(content_node) if content_node else ""
                text = text.strip("\n")
                return ast.Constant(value=text)
            return ast.Constant(value="")

        # --- Hash literals ---
        if node.type == "hash":
            keys: list[ast.expr] = []
            values: list[ast.expr] = []
            for child in node.children:
                if child.type == "comment":
                    continue
                if child.type == "pair":
                    keys.append(
                        self.resolve_expression(child.child_by_field_name("key"))
                    )
                    values.append(
                        self.resolve_expression(child.child_by_field_name("value"))
                    )
            return ast.Call(
                func=ast.Name(id="Hash", ctx=ast.Load()),
                args=[ast.Dict(keys=keys, values=values)],
                keywords=[],
            )

        # --- Global variables ($var) ---
        if node.type == "global_variable":
            name = self.get_text(node).lstrip("$")
            if name.isdigit():
                name = "group_" + name
            else:
                # Map Ruby special globals ($!, $@, $~, etc.) to valid Python identifiers
                special_globals = {
                    "!": "_bang",
                    "@": "_at",
                    "~": "_tilde",
                    "&": "_amp",
                    "'": "_post",
                    "`": "_pre",
                    ";": "_sep",
                    ",": "_ofs",
                    "/": "_rs",
                    "\\": "_ors",
                    ".": "_lineno",
                    "<": "_argf",
                    ">": "_stdout",
                    "0": "_prog",
                    "*": "_argv",
                    "?": "_status",
                    "$": "_pid",
                    ":": "_load_path",
                    '"': "_loaded",
                    "=": "_ofs",
                }
                name = special_globals.get(name, name)
            name = self.sanitize_name(name)
            return ast.Attribute(
                value=ast.Name(id="g", ctx=ast.Load()),
                attr=name,
                ctx=ast.Store() if is_lhs else ast.Load(),
            )

        # --- String with interpolation ---
        if node.type == "string":
            parts: list[ast.expr] = []
            for child in node.children:
                if child.type == "string_content":
                    parts.append(ast.Constant(value=self.get_text(child)))
                elif child.type == "interpolation":
                    expr_node = child.children[1]
                    parts.append(
                        ast.FormattedValue(
                            value=self.resolve_expression(expr_node), conversion=-1
                        )
                    )
            if not parts:
                return ast.Call(
                    func=ast.Name(id="RubyString", ctx=ast.Load()),
                    args=[ast.Constant(value="")],
                    keywords=[],
                )
            if any(isinstance(p, ast.FormattedValue) for p in parts):
                return ast.Call(
                    func=ast.Name(id="RubyString", ctx=ast.Load()),
                    args=[ast.JoinedStr(values=parts)],
                    keywords=[],
                )
            else:
                return ast.Call(
                    func=ast.Name(id="RubyString", ctx=ast.Load()),
                    args=[ast.Constant(value="".join(p.value for p in parts))],
                    keywords=[],
                )

        # --- Numeric literals ---
        if node.type == "integer":
            return ast.Constant(value=int(self.get_text(node), 0))
        if node.type == "float":
            return ast.Constant(value=float(self.get_text(node).replace("_", "")))

        # --- splat argument (*args) ---
        if node.type == "splat_argument":
            inner = None
            for child in node.children:
                if child.is_named:
                    inner = child
                    break
            if inner:
                return ast.Starred(value=self.resolve_expression(inner), ctx=ast.Load())
            return ast.Constant(value=None)

        # --- yield ---
        # Ruby yield calls the block passed to the method. We generate a call
        # to _yield_block (a parameter added by visit_method when yield is used).
        if node.type == "yield":
            self._uses_yield = True
            args: list[ast.expr] = []
            # yield args are in an argument_list child (not a field)
            for child in node.children:
                if child.type == "argument_list":
                    for arg_child in child.children:
                        if arg_child.is_named:
                            args.append(self.resolve_expression(arg_child))
                    break
            return ast.Call(
                func=ast.Name(id="_yield_block", ctx=ast.Load()),
                args=args,
                keywords=[],
            )

        # --- true / false / nil ---
        if node.type == "true":
            return ast.Constant(value=True)
        if node.type == "false":
            return ast.Constant(value=False)
        if node.type in ["nil", "null"]:
            return ast.Constant(value=None)

        # --- Identifiers and constants ---
        if node.type in ["identifier", "constant"]:
            name = self.sanitize_name(self.get_text(node))
            # RGSS built-in classes are global names (initialized in main.py's
            # namespace). Routing to the global (not _RGSS.Bitmap) means scripts
            # that reopen a class (e.g., `class Bitmap; def set_filename; ...`)
            # get the reopened version with added methods.
            if name in [
                "Sprite",
                "Bitmap",
                "Graphics",
                "Input",
                "Viewport",
                "Window",
                "Plane",
                "Color",
                "Tone",
                "Rect",
                "Table",
            ]:
                return ast.Name(
                    id=name,
                    ctx=ast.Store() if is_lhs else ast.Load(),
                )

            # Class-body constant resolution: if inside a class body (not a method)
            # and the name is a known class constant from a PREVIOUS opening (not this body),
            # resolve via _base_ClassName.CONST so a reopen sees constants defined earlier.
            current_body = (
                self._current_body_constants[-1]
                if self._current_body_constants
                else set()
            )
            if (
                not in_method
                and not is_lhs
                and self.current_class_name
                and self._is_class_constant(self.current_class_name, name)
                and name not in current_body
            ):
                base_var = f"_base_{self.current_class_name}"
                return ast.Attribute(
                    value=ast.Name(id=base_var, ctx=ast.Load()),
                    attr=name,
                    ctx=ast.Load(),
                )

            # Inside a method/block: Python class scope isn't visible to nested
            # functions, so class body constants NameError. Route known class
            # constants to self.CONST (works for classmethods where self=cls and
            # instance methods where self=instance -> class attr lookup).
            if in_method and not is_lhs and self.current_class_name:
                if self._is_class_constant(self.current_class_name, name):
                    return ast.Attribute(
                        value=ast.Name(id="self", ctx=ast.Load()),
                        attr=name,
                        ctx=ast.Load(),
                    )

            # Implicit self: bare method call inside a method (not in a block)
            # Only applies to identifiers (local vars / method calls), NOT constants.
            # Constants (uppercase initial) are always global namespace lookups.
            # In blocks, block params are tracked in _local_scope, so implicit
            # self still works for non-local method calls.
            #
            # Known global functions (Ruby Kernel/RGSS builtins) are never
            # routed to self — they're called as bare globals.
            _GLOBAL_FUNCS = {
                "load_data", "save_data", "msgbox", "msgbox_p",
                "rgss_main", "rgss_stop",
                "print", "puts", "p", "pp", "printf", "sprintf",
                "rand", "srand", "sleep", "exit", "raise", "fail",
                "require", "require_relative", "loop", "catch", "throw",
                "block_given?", "caller", "lambda", "proc",
                "abort", "at_exit", "binding", "freeze", "dup", "clone",
                "format", "gets", "select", "syscall", "system",
                "test", "trap", "warn", "Array", "Hash", "String",
                "Integer", "Float", "Struct", "Enumerable", "Comparable",
            }
            if (
                node.type == "identifier"
                and in_method
                and not is_lhs
                and name not in ["self", "True", "False", "None", "g", "unknown"]
                and name not in _GLOBAL_FUNCS
            ):
                # Local variable / parameter: plain name, not implicit self call
                if self._local_scope and any(
                    name in scope for scope in self._local_scope
                ):
                    return ast.Name(id=name, ctx=ast.Load())
                func = ast.Attribute(
                    value=ast.Name(id="self", ctx=ast.Load()), attr=name, ctx=ast.Load()
                )
                return ast.Call(func=func, args=[], keywords=[])

            return ast.Name(id=name, ctx=ast.Store() if is_lhs else ast.Load())

        # --- Binary operators ---
        if node.type == "binary":
            left_node = node.child_by_field_name("left") or node.children[0]
            right_node = node.child_by_field_name("right") or node.children[-1]
            left = self.resolve_expression(left_node)
            right = self.resolve_expression(right_node)

            # Find the operator token (unnamed child between left and right)
            op_text: str | None = None
            for child in node.children:
                if child != left_node and child != right_node and not child.is_named:
                    op_text = self.get_text(child).strip()
                    if op_text:
                        break

            if op_text in ["==", "==="]:
                return ast.Compare(left=left, ops=[ast.Eq()], comparators=[right])
            if op_text == "!=":
                return ast.Compare(left=left, ops=[ast.NotEq()], comparators=[right])
            if op_text == "<":
                return ast.Compare(left=left, ops=[ast.Lt()], comparators=[right])
            if op_text == ">":
                return ast.Compare(left=left, ops=[ast.Gt()], comparators=[right])
            if op_text == "<=":
                return ast.Compare(left=left, ops=[ast.LtE()], comparators=[right])
            if op_text == ">=":
                return ast.Compare(left=left, ops=[ast.GtE()], comparators=[right])
            if op_text in ["&&", "and"]:
                return ast.BoolOp(op=ast.And(), values=[left, right])
            if op_text in ["||", "or"]:
                return ast.BoolOp(op=ast.Or(), values=[left, right])
            if op_text == "=~":
                return ast.Call(
                    func=ast.Name(id="RE_MATCH", ctx=ast.Load()),
                    args=[left, right],
                    keywords=[],
                )
            op_map: dict[str, type[ast.AST]] = {
                "+": ast.Add,
                "-": ast.Sub,
                "*": ast.Mult,
                "/": ast.Div,
                "%": ast.Mod,
                "**": ast.Pow,
                "&": ast.BitAnd,
                "|": ast.BitOr,
                "^": ast.BitXor,
                "<<": ast.LShift,
                ">>": ast.RShift,
            }
            op_class = op_map.get(op_text, ast.Add)
            # Ruby: Float / 0 returns Infinity (not ZeroDivisionError).
            # Detect literal `float / 0` and emit float('inf').
            if op_text == "/" and right_node.type == "integer":
                try:
                    if int(self.get_text(right_node)) == 0:
                        # Check if left is a float literal
                        if left_node.type == "float":
                            return ast.Call(
                                func=ast.Name(id="float", ctx=ast.Load()),
                                args=[ast.Constant(value="inf")],
                                keywords=[],
                            )
                        # Check if left is a negative float (unary -float)
                        if left_node.type == "unary":
                            inner = left_node.children[-1] if left_node.children else None
                            if inner is not None and inner.type == "float":
                                return ast.Call(
                                    func=ast.Name(id="float", ctx=ast.Load()),
                                    args=[ast.Constant(value="-inf")],
                                    keywords=[],
                                )
                except (ValueError, TypeError):
                    pass
            return ast.BinOp(left=left, op=op_class(), right=right)

        # --- Unary operators ---
        if node.type == "unary":
            operand_node = node.children[-1]
            op_text = self.get_text(node.children[0]).strip()
            if op_text == "defined?":
                # Ruby defined? expr -> truthy string if defined, nil otherwise.
                # For crash-free execution, return a truthy constant.
                return ast.Constant(value="expression")
            operand = self.resolve_expression(operand_node)
            if op_text in ("!", "not"):
                return ast.UnaryOp(op=ast.Not(), operand=operand)
            if op_text == "-":
                return ast.UnaryOp(op=ast.USub(), operand=operand)
            if op_text == "+":
                return ast.UnaryOp(op=ast.UAdd(), operand=operand)
            if op_text == "~":
                return ast.UnaryOp(op=ast.Invert(), operand=operand)
            return operand

        # --- Subscript access (arr[i]) ---
        if node.type == "element_reference":
            target_node = node.child_by_field_name("object")
            target = self.resolve_expression(target_node)
            # Indices are the named children after the object
            named_children = [c for c in node.children if c.is_named]
            idx_nodes = (
                named_children[1:] if target_node is not None else named_children
            )
            if idx_nodes:
                idx_exprs = [self.resolve_expression(c) for c in idx_nodes]
                if len(idx_exprs) == 1:
                    slice_node: ast.expr = idx_exprs[0]
                else:
                    slice_node = ast.Tuple(elts=idx_exprs, ctx=ast.Load())
                return ast.Subscript(
                    value=target,
                    slice=slice_node,
                    ctx=ast.Store() if is_lhs else ast.Load(),
                )
            return target

        # --- Method calls ---
        if node.type == "call":
            method_node = node.child_by_field_name("method")
            method_text = self.get_text(method_node)
            method = self.sanitize_name(method_text)
            receiver = node.child_by_field_name("receiver")
            args: list[ast.expr] = []
            args_node = node.child_by_field_name("arguments")
            if args_node:
                for child in args_node.children:
                    if child.is_named:
                        args.append(self.resolve_expression(child))

            # --- super(args) → super().<current_method>(args) ---
            # Ruby's super(args) calls the parent class's same-named method.
            if method_node is not None and method_node.type == "super":
                return ast.Call(
                    func=ast.Attribute(
                        value=ast.Call(
                            func=ast.Name(id="super", ctx=ast.Load()),
                            args=[],
                            keywords=[],
                        ),
                        attr=self._current_method_name,
                        ctx=ast.Load(),
                    ),
                    args=args,
                    keywords=[],
                )

            # --- block_given? → _yield_block is not None ---
            if method == "block_given_is" and receiver is None:
                return ast.Compare(
                    left=ast.Name(id="_yield_block", ctx=ast.Load()),
                    ops=[ast.IsNot()],
                    comparators=[ast.Constant(value=None)],
                )

            # No method field: space-before-bracket ambiguity.
            # `$data_items  [data_id]` is parsed as a call with method=$data_items
            # and no receiver, but should be a subscript. The argument [data_id]
            # is an array node — extract its elements as indices.
            if (
                receiver is None
                and method_node is not None
                and method_node.type
                in (
                    "global_variable",
                    "instance_variable",
                    "class_variable",
                )
            ):
                recv_expr = self.resolve_expression(method_node)
                indices: list[ast.expr] = []
                if args_node:
                    for child in args_node.children:
                        if child.is_named:
                            if child.type == "array":
                                for elem in child.children:
                                    if elem.is_named:
                                        indices.append(self.resolve_expression(elem))
                            else:
                                indices.append(self.resolve_expression(child))
                if indices:
                    if len(indices) == 1:
                        return ast.Subscript(
                            value=recv_expr, slice=indices[0], ctx=ast.Load()
                        )
                    return ast.Subscript(
                        value=recv_expr,
                        slice=ast.Tuple(elts=indices, ctx=ast.Load()),
                        ctx=ast.Load(),
                    )
                return recv_expr
            # No method, no receiver: bare call (shouldn't happen normally)
            if method_node is None:
                recv_expr = self.resolve_expression(receiver) if receiver else None
                if recv_expr is not None and args:
                    if len(args) == 1:
                        return ast.Subscript(
                            value=recv_expr, slice=args[0], ctx=ast.Load()
                        )
                    return ast.Subscript(
                        value=recv_expr,
                        slice=ast.Tuple(elts=args, ctx=ast.Load()),
                        ctx=ast.Load(),
                    )
                return recv_expr or ast.Constant(value=None)

            if block_fn:
                args.append(ast.Name(id=block_fn, ctx=ast.Load()))
            elif (
                method == "new"
                and receiver
                and receiver.type == "constant"
                and self.sanitize_name(self.get_text(receiver)) == "Array"
            ):
                # Inline block on Array.new(n) {|i| expr} used as a sub-expression:
                # convert the block to a lambda so it isn't dropped.
                blk = node.child_by_field_name("block")
                if blk:
                    lam = self._block_to_lambda(blk)
                    if lam:
                        args.append(lam)
            elif (
                method == "new"
                and receiver
                and receiver.type == "constant"
                and self.sanitize_name(self.get_text(receiver)) == "Hash"
            ):
                # Hash.new {|h, k| h[k] = default} — default block for missing keys.
                blk = node.child_by_field_name("block")
                if blk:
                    lam = self._block_to_lambda(blk)
                    if lam is None:
                        # Multi-statement block: wrap in a lambda with exec
                        # (fallback — shouldn't happen for typical Hash.new blocks)
                        lam = ast.Lambda(
                            args=ast.arguments(
                                posonlyargs=[],
                                args=[ast.arg(arg="_h"), ast.arg(arg="_k")],
                                kwonlyargs=[],
                                kw_defaults=[],
                                defaults=[],
                            ),
                            body=ast.Constant(value=None),
                        )
                    return ast.Call(
                        func=ast.Attribute(
                            value=ast.Name(id="Hash", ctx=ast.Load()),
                            attr="new",
                            ctx=ast.Load(),
                        ),
                        args=[],
                        keywords=[ast.keyword(arg="block", value=lam)],
                    )

            if receiver:
                # At class body level, `self.method(args)` for a method defined
                # in THIS body should be a bare call `method(args)` so
                # _classmethod.__call__ (which uses caller locals as cls) works.
                # Without this, _base_X.method() fails because _base_X is the
                # previous opening and doesn't have the new method yet.
                if (
                    receiver.type == "self"
                    and not in_method
                    and self.current_class_name
                    and self._current_body_constants
                    and method in self._current_body_constants[-1]
                ):
                    return ast.Call(
                        func=ast.Name(id=method, ctx=ast.Load()),
                        args=args,
                        keywords=[],
                    )
                recv_expr: ast.expr | None = self.resolve_expression(receiver)
            else:
                # Route bare calls to self.method() in methods/blocks, but only
                # for identifier methods (not constants like Array, Hash, etc.)
                # and not for known global functions (load_data, print, etc.).
                _GLOBAL_FUNCS = {
                    "load_data", "save_data", "msgbox", "msgbox_p",
                    "rgss_main", "rgss_stop",
                    "print", "puts", "p", "pp", "printf", "sprintf",
                    "rand", "srand", "sleep", "exit", "raise", "fail",
                    "require", "require_relative", "loop", "catch", "throw",
                    "block_given?", "caller", "lambda", "proc",
                    "abort", "at_exit", "binding", "freeze", "dup", "clone",
                    "format", "gets", "syscall", "system",
                    "test", "trap", "warn", "Array", "Hash", "String",
                    "Integer", "Float", "Struct", "Enumerable", "Comparable",
                }
                if (
                    in_method
                    and method_node is not None
                    and method_node.type == "identifier"
                    and method not in _GLOBAL_FUNCS
                ):
                    recv_expr = ast.Name(id="self", ctx=ast.Load())
                else:
                    recv_expr = None

            # --- Special method routing ---
            # Metaprogramming no-ops: drop receiver, call as bare function.
            if method in (
                "instance_eval",
                "class_eval",
                "module_eval",
                "define_method",
            ):
                return ast.Call(
                    func=ast.Name(id=method, ctx=ast.Load()),
                    args=args,
                    keywords=[],
                )
            # freeze: return the receiver (no-op)
            # dup/clone: call actual method (shallow copy)
            if method == "freeze" and not args:
                return recv_expr
            if method in ("dup", "clone") and not args:
                return ast.Call(
                    func=ast.Attribute(value=recv_expr, attr=method, ctx=ast.Load()),
                    args=[],
                    keywords=[],
                )
            # include/extend: wrap each arg in a lambda so include() can evaluate
            # safely (the module may not be resolvable yet, e.g. nested class refs).
            if method in ("include", "extend") and receiver is None:
                wrapped = []
                for a in args:
                    wrapped.append(
                        ast.Lambda(
                            args=ast.arguments(
                                posonlyargs=[],
                                args=[],
                                kwonlyargs=[],
                                kw_defaults=[],
                                defaults=[],
                            ),
                            body=a,
                        )
                    )
                return ast.Call(
                    func=ast.Name(id=method, ctx=ast.Load()),
                    args=wrapped,
                    keywords=[],
                )
            if method == "puts" and receiver is None:
                return ast.Call(
                    func=ast.Name(id="print", ctx=ast.Load()), args=args, keywords=[]
                )
            if method == "p" and receiver is None:
                return ast.Call(
                    func=ast.Name(id="print", ctx=ast.Load()), args=args, keywords=[]
                )
            if method == "new":
                # Hash.new {|h, k| ...} → Hash.new(block=block_fn)
                if (
                    receiver
                    and receiver.type == "constant"
                    and self.sanitize_name(self.get_text(receiver)) == "Hash"
                    and block_fn
                ):
                    # Remove the block_fn from args (it was appended last)
                    args = [a for i, a in enumerate(args) if i < len(args) - 1] or []
                    return ast.Call(
                        func=ast.Attribute(value=recv_expr, attr="new", ctx=ast.Load()),
                        args=[],
                        keywords=[
                            ast.keyword(
                                arg="block", value=ast.Name(id=block_fn, ctx=ast.Load())
                            )
                        ],
                    )
                return ast.Call(func=recv_expr, args=args, keywords=[])
            if method == "nil_is":  # nil?
                return ast.Compare(
                    left=recv_expr,
                    ops=[ast.Is()],
                    comparators=[ast.Constant(value=None)],
                )
            if method == "equal_is":  # equal? — object identity
                return ast.Compare(
                    left=recv_expr,
                    ops=[ast.Is()],
                    comparators=args,
                )
            if method in ("is_a_is", "kind_of_is", "instance_of_is"):  # is_a? / kind_of? / instance_of?
                return ast.Call(
                    func=ast.Name(id="isinstance", ctx=ast.Load()),
                    args=[recv_expr] + args,
                    keywords=[],
                )
            # empty?/include?/has_key?/key?/member? are left as method calls
            # (recv.empty_is()) so RubyString/Array/Hash/custom classes override naturally.
            if method == "instance_methods" and recv_expr is not None:
                return ast.Call(
                    func=ast.Name(id="_instance_methods", ctx=ast.Load()),
                    args=[recv_expr] + args,
                    keywords=[],
                )
            if method == "defined_is":  # defined?
                return ast.Constant(value="expression")
            if method == "method_defined_is" and receiver is None:  # method_defined?
                # At class body level: check _base_ClassName for the method.
                if self.current_class_name and not any(
                    c in ["method", "static-method"] for c in self._context_stack
                ):
                    base_var = f"_base_{self.current_class_name}"
                    return ast.Call(
                        func=ast.Name(id="hasattr", ctx=ast.Load()),
                        args=[ast.Name(id=base_var, ctx=ast.Load())] + args,
                        keywords=[],
                    )
                return ast.Constant(value=True)
            if method == "each":
                # If receiver is explicit (e.g. arr.each), route to _RGSS.each.
                # If receiver is implicit (self.each), call self.each() so
                # custom each methods (e.g. Game_Followers#each) work.
                if receiver is not None:
                    return ast.Call(
                        func=ast.Attribute(
                            value=ast.Name(id="_RGSS", ctx=ast.Load()),
                            attr="each",
                            ctx=ast.Load(),
                        ),
                        args=[recv_expr] + args,
                        keywords=[],
                    )
                # Implicit self.each → self.each(block)
                func = ast.Attribute(value=ast.Name(id="self", ctx=ast.Load()), attr="each", ctx=ast.Load())
                return ast.Call(func=func, args=args, keywords=[])
            # Integer#times / upto / downto — route to _RGSS builtin
            if method in ("times", "upto", "downto"):
                return ast.Call(
                    func=ast.Attribute(
                        value=ast.Name(id="_RGSS", ctx=ast.Load()),
                        attr=method,
                        ctx=ast.Load(),
                    ),
                    args=[recv_expr] + args,
                    keywords=[],
                )
            # --- Assignment target form ---
            # Must be checked BEFORE size/to_s routing so that
            # ``b.font.size = 24`` stays an attribute assignment, not ``len = 24``.
            if is_lhs:
                attr_name = (
                    method[4:] if method.startswith("set_") else method.rstrip("=")
                )
                if recv_expr:
                    return ast.Attribute(
                        value=recv_expr, attr=attr_name, ctx=ast.Store()
                    )
                else:
                    return ast.Name(id=attr_name, ctx=ast.Store())

            if method == "size" and recv_expr is not None and not args:
                # Array#size, String#size, Hash#size all return element count -> len()
                return ast.Call(
                    func=ast.Name(id="len", ctx=ast.Load()),
                    args=[recv_expr],
                    keywords=[],
                )
            if method == "to_s" and recv_expr is not None and not args:
                # Object#to_s -> str(). Works on int, str, symbol, etc.
                return ast.Call(
                    func=ast.Name(id="str", ctx=ast.Load()),
                    args=[recv_expr],
                    keywords=[],
                )
            if method == "zero_is" and recv_expr is not None and not args:
                # Numeric#zero? -> recv == 0. No custom zero? defs in scripts.
                return ast.Compare(
                    left=recv_expr,
                    ops=[ast.Eq()],
                    comparators=[ast.Constant(value=0)],
                )
            if method == "to_i" and recv_expr is not None and not args:
                # Object#to_i -> int(). No custom defs in scripts.
                return ast.Call(
                    func=ast.Name(id="int", ctx=ast.Load()),
                    args=[recv_expr],
                    keywords=[],
                )
            if method == "to_f" and recv_expr is not None and not args:
                # Object#to_f -> float(). No custom defs in scripts.
                return ast.Call(
                    func=ast.Name(id="float", ctx=ast.Load()),
                    args=[recv_expr],
                    keywords=[],
                )
            if method == "next" and recv_expr is not None and not args:
                # Integer#next -> recv + 1. No custom next defs in scripts.
                return ast.BinOp(
                    left=recv_expr,
                    op=ast.Add(),
                    right=ast.Constant(value=1),
                )
            if method == "abs" and recv_expr is not None and not args:
                # Numeric#abs -> abs(recv). No custom abs defs in scripts.
                return ast.Call(
                    func=ast.Name(id="abs", ctx=ast.Load()),
                    args=[recv_expr],
                    keywords=[],
                )
            if method == "const_get" and recv_expr is not None and len(args) == 1:
                # Module#const_get(name) -> _const_get(recv, name).
                # Searches recv's attributes, then falls back to globals.
                return ast.Call(
                    func=ast.Name(id="_const_get", ctx=ast.Load()),
                    args=[recv_expr, args[0]],
                    keywords=[],
                )

            # --- General method call ---
            if not args:
                if recv_expr:
                    func = ast.Attribute(value=recv_expr, attr=method, ctx=ast.Load())
                    return ast.Call(func=func, args=[], keywords=[])
                else:
                    return ast.Name(id=method, ctx=ast.Load())

            if recv_expr:
                func = ast.Attribute(value=recv_expr, attr=method, ctx=ast.Load())
            else:
                func = ast.Name(id=method, ctx=ast.Load())
            return ast.Call(func=func, args=args, keywords=[])

        # --- self ---
        if node.type == "self":
            # At class/module body level (not inside a method), Ruby's `self` is the class.
            # Use _base_ClassName (defined just before the class reopen) since the class
            # itself isn't bound yet inside its own body.
            in_method = any(
                c in ["method", "static-method"] for c in self._context_stack
            )
            if not in_method and self.current_class_name:
                # For nested classes (parent on the stack), _base_ClassName may
                # not be in scope. Use _self_ref helper which falls back gracefully.
                if len(self._class_name_stack) > 1:
                    return ast.Call(
                        func=ast.Name(id="_self_ref", ctx=ast.Load()),
                        args=[ast.Constant(value=self.current_class_name)],
                        keywords=[],
                    )
                return ast.Name(id=f"_base_{self.current_class_name}", ctx=ast.Load())
            return ast.Name(id="self", ctx=ast.Load())

        # --- super ---
        # Bare `super` (no parens) → super().<current_method>()
        if node.type == "super":
            return ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="super", ctx=ast.Load()),
                        args=[],
                        keywords=[],
                    ),
                    attr=self._current_method_name,
                    ctx=ast.Load(),
                ),
                args=[],
                keywords=[],
            )

        if node.type == "argument":
            return self.resolve_expression(node.children[0])

        # --- Ternary operator: condition ? true_val : false_val ---
        if node.type == "conditional":
            test = self.resolve_expression(node.child_by_field_name("condition"))
            # Ruby ternary uses Ruby truthiness (0 is truthy, only nil/false falsy)
            test = ast.Call(
                func=ast.Name(id="_ruby_truthy", ctx=ast.Load()),
                args=[test],
                keywords=[],
            )
            body = self.resolve_expression(node.child_by_field_name("consequence"))
            else_expr = self.resolve_expression(node.child_by_field_name("alternative"))
            return ast.IfExp(test=test, body=body, orelse=else_expr)

        # if/unless as expression (e.g. `x = if cond then a else b end`)
        if node.type in ("if", "unless"):
            test = self.resolve_expression(node.child_by_field_name("condition"))
            if node.type == "unless":
                test = ast.UnaryOp(op=ast.Not(), operand=test)
            consequence = node.child_by_field_name("consequence")
            alternative = node.child_by_field_name("alternative")
            body = ast.Constant(value=None)
            if consequence:
                named = [
                    c
                    for c in consequence.children
                    if c.is_named and c.type != "comment"
                ]
                if named:
                    body = self.resolve_expression(named[-1])
            else_expr = ast.Constant(value=None)
            if alternative:
                named = [
                    c
                    for c in alternative.children
                    if c.is_named and c.type != "comment"
                ]
                if named:
                    else_expr = self.resolve_expression(named[-1])
            return ast.IfExp(test=test, body=body, orelse=else_expr)

        # --- Parenthesized expressions ---
        if node.type in ["parenthesized_expression", "parenthesized_statements"]:
            for child in node.children:
                if child.is_named:
                    return self.resolve_expression(child)
            return ast.Constant(value=None)

        # --- Scope resolution (A::B) ---
        if node.type == "scope_resolution":
            name = node.child_by_field_name("name")
            scope = node.child_by_field_name("scope")
            name_text = self.sanitize_name(self.get_text(name))
            # ::FS (no scope) means top-level constant — plain Name.
            if scope is None:
                return ast.Name(id=name_text, ctx=ast.Store() if is_lhs else ast.Load())
            scope_expr = self.resolve_expression(scope)
            return ast.Attribute(
                value=scope_expr,
                attr=name_text,
                ctx=ast.Store() if is_lhs else ast.Load(),
            )

        # --- Range expressions (0..n or 0...n) ---
        if node.type == "range":
            left = self.resolve_expression(node.children[0])
            right = (
                self.resolve_expression(node.children[2])
                if len(node.children) > 2
                else ast.Constant(value=0)
            )
            op = self.get_text(node.children[1]) if len(node.children) > 1 else ".."
            if op == "..":
                # Inclusive - add 1 to end
                right = ast.BinOp(left=right, op=ast.Add(), right=ast.Constant(value=1))
            return ast.Call(
                func=ast.Name(id="range", ctx=ast.Load()),
                args=[left, right],
                keywords=[],
            )

        # --- ERROR nodes - try to parse children ---
        if node.type == "ERROR":
            for child in node.children:
                if child.is_named:
                    result = self.resolve_expression(child)
                    if result is not None:
                        return result
            return ast.Constant(value=None)

        # --- Fallback ---
        text = self.get_text(node)
        if text.startswith(":"):
            return ast.Constant(value=text.lstrip(":"))
        return ast.Name(
            id=self.sanitize_name(text) if text else "unknown", ctx=ast.Load()
        )

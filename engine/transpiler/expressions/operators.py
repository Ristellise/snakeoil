"""Operator and control-flow-as-expression handlers.

Binary/unary ops, assignments (as expressions), ternary, ``if``/``unless`` as
expressions, modifier forms as ternaries, parenthesized expressions, ranges,
``argument``/``ERROR`` passthroughs, and ``case``/``rescue_modifier`` which
delegate to ``_case_to_ifexp`` / ``visit_rescue_modifier``. Mixed into
``_ExpressionResolver``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node


def _is_non_bool_safe_const(expr: ast.expr) -> bool:
    """Return True if *expr* is a constant that cannot collide with Python ``bool`` in ``==``."""
    if isinstance(expr, ast.Constant):
        v = expr.value
        if isinstance(v, bool):
            return False
        if v is None or isinstance(v, str):
            return True
        if isinstance(v, (int, float)) and v not in (0, 1, 0.0, 1.0):
            return True
    if (
        isinstance(expr, ast.Call)
        and isinstance(expr.func, ast.Name)
        and expr.func.id == "RubyString"
    ):
        return True
    return False


class _OperatorExpressions:
    """Mixin: operator/control-flow ``_resolve_*`` handlers for ``SnakeOilTranspiler``."""

    def _resolve_assignment(self, node: Node) -> ast.expr:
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
        if isinstance(target, ast.Subscript):
            return ast.Call(
                func=ast.Name(id="_aset", ctx=ast.Load()),
                args=[target.value, target.slice, value],
                keywords=[],
            )
        return value

    def _resolve_operator_assignment(self, node: Node) -> ast.expr:
        # Ruby `x op= y` is an expression (returns new value).
        # For local variables: use walrus → (x := x op y)
        # For instance vars (@x): use _augassign_attr(self, '_x', op, y)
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
            "||=": "||",
            "&&=": "&&",
        }
        py_op = op_map.get(op_text, "+")
        if left and left.type == "identifier":
            name = self.sanitize_name(self.get_text(left))
            if py_op == "||":
                return ast.IfExp(
                    test=ast.Call(
                        func=ast.Name(id="_ruby_truthy", ctx=ast.Load()),
                        args=[ast.Name(id=name, ctx=ast.Load())],
                        keywords=[],
                    ),
                    body=ast.Name(id=name, ctx=ast.Load()),
                    orelse=ast.NamedExpr(
                        target=ast.Name(id=name, ctx=ast.Store()), value=value
                    ),
                )
            if py_op == "&&":
                return ast.IfExp(
                    test=ast.Call(
                        func=ast.Name(id="_ruby_truthy", ctx=ast.Load()),
                        args=[ast.Name(id=name, ctx=ast.Load())],
                        keywords=[],
                    ),
                    body=ast.NamedExpr(
                        target=ast.Name(id=name, ctx=ast.Store()), value=value
                    ),
                    orelse=ast.Name(id=name, ctx=ast.Load()),
                )
            if py_op == "/":
                # Ruby Integer/Integer → floor division; route to _ruby_div
                return ast.NamedExpr(
                    target=ast.Name(id=name, ctx=ast.Store()),
                    value=ast.Call(
                        func=ast.Name(id="_ruby_div", ctx=ast.Load()),
                        args=[ast.Name(id=name, ctx=ast.Load()), value],
                        keywords=[],
                    ),
                )
            return ast.NamedExpr(
                target=ast.Name(id=name, ctx=ast.Store()),
                value=ast.BinOp(
                    left=ast.Name(id=name, ctx=ast.Load()),
                    op={
                        "+": ast.Add(),
                        "-": ast.Sub(),
                        "*": ast.Mult(),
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
            attr_name = "_" + self.sanitize_name(self.get_text(left).lstrip("@"))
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
        if left and left.type == "global_variable":
            g_node = self._resolve_global_variable(left)
            if isinstance(g_node, ast.Attribute):
                return ast.Call(
                    func=ast.Name(id="_augassign_attr", ctx=ast.Load()),
                    args=[
                        ast.Name(id="g", ctx=ast.Load()),
                        ast.Constant(value=g_node.attr),
                        ast.Constant(value=py_op),
                        value,
                    ],
                    keywords=[],
                )
        # Fallback: resolve as regular expression (may not be fully correct)
        return self.resolve_expression(left)

    def _resolve_case(self, node: Node) -> ast.expr:
        # case expression (e.g. `x = case id when 0; ... end`) → nested ternary
        return self._case_to_ifexp(node)

    def _resolve_rescue_modifier(self, node: Node) -> ast.expr:
        # ``expr rescue default`` in expression context — delegate to the
        # shared builder (``visit_rescue_modifier`` wraps in ast.Expr for
        # statement level; here we need the bare expression).
        return self._build_rescue_modifier_expr(node)

    def _resolve_if_modifier(self, node: Node) -> ast.expr:
        # if_modifier in expression context → ternary (IfExp).
        # e.g. `return true if cond` inside a rescue_modifier body.
        # `return` nodes are unwrapped to their value expression.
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

    def _resolve_unless_modifier(self, node: Node) -> ast.expr:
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

    def _resolve_binary(self, node: Node) -> ast.expr:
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
            if _is_non_bool_safe_const(left) or _is_non_bool_safe_const(right):
                return ast.Compare(left=left, ops=[ast.Eq()], comparators=[right])
            return ast.Call(
                func=ast.Name(id="_ruby_eq", ctx=ast.Load()),
                args=[left, right],
                keywords=[],
            )
        if op_text == "!=":
            if _is_non_bool_safe_const(left) or _is_non_bool_safe_const(right):
                return ast.Compare(left=left, ops=[ast.NotEq()], comparators=[right])
            return ast.UnaryOp(
                op=ast.Not(),
                operand=ast.Call(
                    func=ast.Name(id="_ruby_eq", ctx=ast.Load()),
                    args=[left, right],
                    keywords=[],
                ),
            )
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
        if op_text == "<=>":
            # Ruby spaceship: -1/0/1 or nil. Routed to a helper because
            # Python raises TypeError for incomparable operands and treats
            # NaN as neither <, >, nor ==, whereas Ruby returns nil.
            return ast.Call(
                func=ast.Name(id="_cmp", ctx=ast.Load()),
                args=[left, right],
                keywords=[],
            )
        if op_text == "/":
            # Ruby Integer/Integer → floor division (int); Python int/int →
            # float.  Route to _ruby_div so 1 << d / 2 (d int) stays int.
            # Also handles Float / 0 → inf/nan (Ruby) instead of ZeroDivisionError.
            return ast.Call(
                func=ast.Name(id="_ruby_div", ctx=ast.Load()),
                args=[left, right],
                keywords=[],
            )
        op_map: dict[str, type[ast.AST]] = {
            "+": ast.Add,
            "-": ast.Sub,
            "*": ast.Mult,
            "%": ast.Mod,
            "**": ast.Pow,
            "&": ast.BitAnd,
            "|": ast.BitOr,
            "^": ast.BitXor,
            "<<": ast.LShift,
            ">>": ast.RShift,
        }
        op_class = op_map.get(op_text, ast.Add)
        return ast.BinOp(left=left, op=op_class(), right=right)

    def _resolve_unary(self, node: Node) -> ast.expr:
        operand_node = node.children[-1]
        op_text = self.get_text(node.children[0]).strip()
        if op_text == "defined?":
            # Ruby defined? expr -> truthy string if defined, nil otherwise.
            # Never invoke a method call inside `defined? recv.method`: check
            # attribute existence via getattr(recv, "method") instead.
            inner = operand_node
            while inner.type == "parenthesized_statements" and inner.named_children:
                inner = inner.named_children[0]
            if inner.type == "call":
                recv_n = inner.child_by_field_name("receiver")
                meth_n = inner.child_by_field_name("method")
                if recv_n is not None and meth_n is not None:
                    operand: ast.expr = ast.Call(
                        func=ast.Name(id="getattr", ctx=ast.Load()),
                        args=[
                            self.resolve_expression(recv_n),
                            ast.Constant(
                                value=self.sanitize_name(self.get_text(meth_n))
                            ),
                        ],
                        keywords=[],
                    )
                else:
                    operand = self.resolve_expression(operand_node)
            else:
                operand = self.resolve_expression(operand_node)
            return ast.Call(
                func=ast.Name(id="_defined", ctx=ast.Load()),
                args=[
                    ast.Lambda(
                        args=ast.arguments(
                            posonlyargs=[],
                            args=[],
                            kwonlyargs=[],
                            kw_defaults=[],
                            defaults=[],
                            vararg=None,
                            kwarg=None,
                        ),
                        body=operand,
                    )
                ],
                keywords=[],
            )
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

    def _resolve_conditional(self, node: Node) -> ast.expr:
        # --- Ternary operator: condition ? true_val : false_val ---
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

    def _resolve_if_unless(self, node: Node) -> ast.expr:
        # if/unless as expression (e.g. `x = if cond then a else b end`)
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

    def _resolve_parenthesized(self, node: Node) -> ast.expr:
        # --- Parenthesized expressions ---
        for child in node.children:
            if child.is_named:
                return self.resolve_expression(child)
        return ast.Constant(value=None)

    def _resolve_range(self, node: Node) -> ast.expr:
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

    def _resolve_argument(self, node: Node) -> ast.expr:
        return self.resolve_expression(node.children[0])

    def _resolve_error(self, node: Node) -> ast.expr:
        # --- ERROR nodes - try to parse children ---
        for child in node.children:
            if child.is_named:
                result = self.resolve_expression(child)
                if result is not None:
                    return result
        return ast.Constant(value=None)

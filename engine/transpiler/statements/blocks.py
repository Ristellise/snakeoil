"""Block-related statement visitors: call-with-block, return, break, next, rescue_modifier.

``visit_call`` extracts a Ruby block into a nested ``_block_N`` function and
passes it as the last call arg. ``visit_return`` handles method-vs-block return
semantics (``ReturnFromBlock``). ``visit_rescue_modifier`` builds
``_rescue(lambda, default)``. Mixed into ``_StatementVisitors``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node

from ..base import WalkResult


class _BlockStatements:
    """Mixin: block/control ``visit_*`` methods for ``SnakeOilTranspiler``."""

    def visit_call(self, node: Node) -> WalkResult:
        """Handle a method call with a block (``foo do |x| ... end``).

        The block is extracted into a nested function ``_block_N`` and passed
        as the last argument to the call. Block bodies use 'block' context
        (no implicit self).

        Special case: ``instance_eval``/``class_eval``/``module_eval`` with a
        block inlines the block body directly into the current scope (class
        body or top level), since these eval the block in the receiver's
        context — for crash-free execution, that means the current scope.
        """
        block = node.child_by_field_name("block")
        if not block:
            return ast.Expr(value=self.resolve_expression(node))

        # Check for instance_eval/class_eval/module_eval with a block —
        # inline the block body instead of wrapping in a function.
        method_node = node.child_by_field_name("method")
        method_name = (
            self.sanitize_name(self.get_text(method_node))
            if method_node
            else ""
        )
        if method_name in ("instance_eval", "class_eval", "module_eval"):
            body_node = block.child_by_field_name("body")
            stmts: list[ast.stmt] = []
            if body_node:
                res = self.walk(body_node)
                if isinstance(res, list):
                    stmts.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    stmts.append(res)
            if not stmts:
                stmts = [ast.Pass()]
            return stmts

        # Save context - block bodies should NOT use implicit self
        self._context_stack.append("block")
        self._block_counter += 1
        fn_name = f"_block_{self._block_counter}"

        args: list[ast.arg] = []
        params_node = block.child_by_field_name("parameters")
        block_params: set[str] = set()
        if params_node:
            for child in params_node.children:
                if child.type == "identifier":
                    pname = self.sanitize_name(self.get_text(child))
                    args.append(ast.arg(arg=pname))
                    block_params.add(pname)
        # Ruby blocks silently ignore extra yielded values (lenient arity). A
        # block with no declared params (e.g. ``n.times { do_stuff }``) still
        # gets the index passed by ``times``/``each``; absorb it into a catch-all
        # so the Python function doesn't TypeError. ``loop { ... }`` (yields
        # nothing) still works — the catch-all is just empty.
        block_vararg: ast.arg | None = (
            ast.arg(arg="_block_extra") if not block_params else None
        )
        # Track block params + body locals in _local_scope so implicit-self
        # routing knows they're locals, not method calls.
        # Save original params before _collect_locals adds body locals.
        original_block_params: set[str] = set(block_params)
        self._collect_locals(block.child_by_field_name("body"), block_params)
        self._local_scope.append(block_params)

        # Capture class body constants as default args so the block (a nested
        # function) can access them. Python class scope isn't visible to nested
        # functions, so we close over them explicitly.
        # Use locals().get() so names not yet defined (methods defined later)
        # don't crash — they'll be None and resolved via _base_ClassName at call.
        defaults: list[ast.expr] = []
        in_method_ctx = any(
            c in ["method", "static-method"] for c in self._context_stack
        )
        if (
            not in_method_ctx
            and self.current_class_name
            and self._current_body_constants
        ):
            for cname in self._current_body_constants[-1]:
                args.append(ast.arg(arg=cname))
                defaults.append(
                    ast.Call(
                        func=ast.Attribute(
                            value=ast.Call(
                                func=ast.Name(id="locals", ctx=ast.Load()),
                                args=[],
                                keywords=[],
                            ),
                            attr="get",
                            ctx=ast.Load(),
                        ),
                        args=[ast.Constant(value=cname)],
                        keywords=[],
                    )
                )

        body_node = block.child_by_field_name("body")
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)

        if not body:
            body = [ast.Pass()]
        elif not any(
            isinstance(stmt, (ast.Return, ast.Pass, ast.Raise)) for stmt in body
        ):
            # Ruby implicit return: last expression in block becomes return.
            self._implicit_return(body)

        # Find variables that need `nonlocal` — assigned in the block body
        # but defined in an enclosing scope (not the block's own params).
        # Ruby blocks capture outer variables by reference; Python nested
        # functions need `nonlocal` to modify them.
        enclosing_scope: set[str] = set()
        for scope in self._local_scope[:-1]:
            enclosing_scope |= scope
        # Block params shadow outer vars — exclude them from nonlocal
        enclosing_scope -= original_block_params
        nonlocal_vars = self._find_nonlocal_vars(body, enclosing_scope)
        if nonlocal_vars:
            nonlocal_stmt = ast.Nonlocal(names=nonlocal_vars)
            body = [nonlocal_stmt] + body

        self._context_stack.pop()  # Pop 'block'
        self._local_scope.pop()  # Pop block params

        fn_def = ast.FunctionDef(
            name=fn_name,
            args=ast.arguments(
                posonlyargs=[],
                args=args,
                vararg=block_vararg,
                kwonlyargs=[],
                kw_defaults=[],
                defaults=defaults,
            ),
            body=body,
            decorator_list=[],
        )

        expr = self.resolve_expression(node, block_fn=fn_name)
        return [fn_def, ast.Expr(value=expr)]

    def visit_return(self, node: Node) -> ast.stmt:
        """``return expr`` → ``ast.Return`` (or ``raise ReturnFromBlock`` in a block).

        Special case: ``return x op= y`` → ``x op= y; return x`` (the assignment
        must execute before the return reads x).

        Inside a Ruby block, ``return`` returns from the enclosing *method*, not
        the block. Since blocks compile to nested functions, a plain ``return``
        would only exit the block function (behaving like ``next``). Instead we
        raise ``ReturnFromBlock(value)``; it propagates past iterators (which
        only catch ``Break``/``Next``) up to the method boundary, which catches
        it and performs the real return. Only emitted when a method boundary
        exists to catch it (block inside a method); a block return at top level
        or class body keeps plain ``return`` (matching prior behavior).
        """
        value: ast.expr | None = None
        pre_stmts: list[ast.stmt] = []
        arg = node.child_by_field_name("argument")
        if arg is None:
            for child in node.children:
                if child.type == "argument_list":
                    arg = child
                    break
        if arg:
            if arg.type == "argument_list":
                exprs = [c for c in arg.children if c.is_named]
                if len(exprs) == 1 and exprs[0].type == "operator_assignment":
                    # return x op= y  ->  x op= y; return x
                    opassign = exprs[0]
                    res = self.visit_operator_assignment(opassign)
                    if isinstance(res, list):
                        pre_stmts.extend(res)
                    elif res is not None:
                        pre_stmts.append(res)
                    left = opassign.child_by_field_name("left")
                    value = self.resolve_expression(left, is_lhs=False)
                elif len(exprs) == 1 and exprs[0].type == "assignment":
                    # return x = y  ->  x = y; return x
                    assign = exprs[0]
                    res = self.visit_assignment(assign)
                    if isinstance(res, list):
                        pre_stmts.extend(res)
                    elif res is not None:
                        pre_stmts.append(res)
                    left = assign.child_by_field_name("left")
                    value = self.resolve_expression(left, is_lhs=False)
                else:
                    resolved = [self.resolve_expression(c) for c in exprs]
                    if len(resolved) == 1:
                        value = resolved[0]
                    elif len(resolved) > 1:
                        value = ast.Tuple(elts=resolved, ctx=ast.Load())
            else:
                value = self.resolve_expression(arg)
        # If the return value is a call with a block, the block must be
        # extracted into a nested function (visit_call does this). Generate
        # the block def(s) and use the call expression as the return value.
        if arg and arg.type == "argument_list":
            exprs = [c for c in arg.children if c.is_named]
            if len(exprs) == 1 and exprs[0].type == "call":
                call_node = exprs[0]
                if call_node.child_by_field_name("block"):
                    result = self.visit_call(call_node)
                    if isinstance(result, list):
                        # [fn_def, ast.Expr(call)] -> extract the call expr
                        call_expr = result[-1].value
                        pre_stmts.extend(result[:-1])
                        value = call_expr

        in_block = "block" in self._context_stack
        in_method = any(
            c in ("method", "static-method") for c in self._context_stack
        )
        if in_block and in_method:
            # `return` inside a block returns from the enclosing method. Raise
            # ReturnFromBlock; the method boundary catches it (see visit_method)
            # and performs the real return. Propagates past iterators (each/loop
            # only catch Break/Next). Mark the current method so its body gets
            # wrapped in the catching try/except.
            if self._method_block_return:
                self._method_block_return[-1] = True
            raise_args = [value] if value is not None else []
            raise_stmt = ast.Raise(
                exc=ast.Call(
                    func=ast.Name(id="ReturnFromBlock", ctx=ast.Load()),
                    args=raise_args,
                    keywords=[],
                )
            )
            return [*pre_stmts, raise_stmt] if pre_stmts else raise_stmt
        return (
            [*pre_stmts, ast.Return(value=value)]
            if pre_stmts
            else ast.Return(value=value)
        )

    def _unwrap_return_expr(self, node: Node | None) -> ast.expr:
        """Resolve a node, unwrapping ``return`` into just its value expression.

        Ruby ``return expr`` is an expression (returns expr's value). Python
        ``return`` is a statement and can't appear in a lambda body. When a
        ``rescue_modifier`` body/default is a ``return`` node, strip the
        ``return`` and use just the value — the enclosing method's implicit
        return handles the actual return.
        """
        if node is not None and node.type == "return":
            arg = node.child_by_field_name("argument")
            if arg is None:
                for child in node.children:
                    if child.type == "argument_list":
                        arg = child
                        break
            if arg:
                if arg.type == "argument_list":
                    exprs = [c for c in arg.children if c.is_named]
                    if len(exprs) == 1:
                        return self.resolve_expression(exprs[0])
                    return ast.Tuple(
                        elts=[self.resolve_expression(c) for c in exprs],
                        ctx=ast.Load(),
                    )
                return self.resolve_expression(arg)
            return ast.Constant(value=None)
        return self.resolve_expression(node)

    def visit_rescue_modifier(self, node: Node) -> ast.Expr:
        """``expr rescue default`` → ``_rescue(lambda: expr, lambda: default)``.

        Both body and default are wrapped in lambdas so the default is lazy
        (only evaluated if the body raises). This matters when the default
        has side effects like ``next``/``break`` (which raise block-control
        exceptions via ``_next_block``/``_break_block``).

        If body/default are ``return`` statements (e.g. ``return x rescue
        return false``), the ``return`` is unwrapped to just the value
        expression — Python lambdas can't contain ``return``.

        Returns ``ast.Expr`` (statement) for statement-level use.
        ``_resolve_rescue_modifier`` unwraps it for expression-level use.
        """
        return ast.Expr(value=self._build_rescue_modifier_expr(node))

    def _build_rescue_modifier_expr(self, node: Node) -> ast.expr:
        """Build the ``_rescue(...)`` call expression for a ``rescue_modifier``."""
        body_node: Node | None = None
        default_node: Node | None = None
        for child in node.children:
            if child.type == "rescue":
                continue
            if not child.is_named:
                continue
            if body_node is None:
                body_node = child
            else:
                default_node = child
        body_expr = self._unwrap_return_expr(body_node)
        default_expr = (
            self._unwrap_return_expr(default_node)
            if default_node
            else ast.Constant(value=None)
        )
        empty_args = ast.arguments(
            posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]
        )
        body_lambda = ast.Lambda(args=empty_args, body=body_expr)
        default_lambda = ast.Lambda(args=empty_args, body=default_expr)
        return ast.Call(
            func=ast.Name(id="_rescue", ctx=ast.Load()),
            args=[body_lambda, default_lambda],
            keywords=[],
        )

    def _block_control_args(self, node: Node) -> list[ast.expr]:
        """Extract the argument expression(s) from a ``next``/``break`` node.

        ``next value`` and ``break value`` carry ``value`` as the block result.
        Multiple values (``next a, b``) are wrapped in a tuple (Ruby returns an
        array, but this is rare and the tuple suffices for truthiness/folding).
        """
        arg = node.child_by_field_name("argument")
        if arg is None:
            for child in node.children:
                if child.type == "argument_list":
                    arg = child
                    break
        if arg is None:
            return []
        if arg.type == "argument_list":
            exprs = [c for c in arg.children if c.is_named]
            resolved = [self.resolve_expression(c) for c in exprs]
            if len(resolved) == 1:
                return [resolved[0]]
            if len(resolved) > 1:
                return [ast.Tuple(elts=resolved, ctx=ast.Load())]
            return []
        return [self.resolve_expression(arg)]

    def visit_break(self, node: Node) -> ast.stmt:
        """``break`` — in a block, raises ``BreakFromBlock``; otherwise ``ast.Break``."""
        if "block" in self._context_stack:
            return ast.Raise(
                exc=ast.Call(
                    func=ast.Name(id="BreakFromBlock", ctx=ast.Load()),
                    args=self._block_control_args(node),
                    keywords=[],
                )
            )
        return ast.Break()

    def visit_next(self, node: Node) -> ast.stmt:
        """``next`` — in a block, raises ``NextFromBlock``; otherwise ``ast.Continue``."""
        if "block" in self._context_stack:
            return ast.Raise(
                exc=ast.Call(
                    func=ast.Name(id="NextFromBlock", ctx=ast.Load()),
                    args=self._block_control_args(node),
                    keywords=[],
                )
            )
        return ast.Continue()

"""Control-flow statement visitors: if/unless/while/until/for/case/begin + modifiers.

``case`` → if/elif/else chain, ``begin`` → try/except/finally, modifier forms
(``expr if cond``, ``expr while cond``, etc.) → their statement equivalents.
Includes the ``_visit_elsif`` and ``_loop_body`` helpers. Mixed into
``_StatementVisitors``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node

from ..base import WalkResult


class _ControlFlowStatements:
    """Mixin: control-flow ``visit_*`` methods for ``SnakeOilTranspiler``."""

    def visit_case(self, node: Node) -> ast.stmt:
        """``case expr when pat ... else ... end`` → ``if/elif/else`` chain.

        Ruby ``case`` uses ``===`` for matching:
        - Range pattern (``0..5``) → ``value in range(...)``
        - Class constant (``String``) → ``isinstance(value, String)``
        - Other → ``value == pattern``
        Multiple patterns in one ``when`` (``when 1, 2``) are OR'd.
        ``case`` without a value treats each ``when`` pattern as a standalone condition.
        """
        case_value_node: Node | None = None
        when_nodes: list[Node] = []
        else_node: Node | None = None
        for child in node.children:
            if child.type == "when":
                when_nodes.append(child)
            elif child.type == "else":
                else_node = child
            elif (
                child.is_named
                and case_value_node is None
                and child.type not in ("comment",)
            ):
                case_value_node = child

        case_expr: ast.expr | None = None
        pre_stmts: list[ast.stmt] = []
        if case_value_node:
            case_expr = self.resolve_expression(case_value_node)
            # Evaluate the case value ONCE into a temp (Ruby semantics: the
            # case expression is computed once, not per when-clause). Without
            # this, a mutating expression like ``slice!(0, 1)`` would run once
            # per ``elif`` comparison, consuming multiple chars per iteration.
            tmp_name = f"_case_{self._block_counter}"
            self._block_counter += 1
            pre_stmts.append(
                ast.Assign(
                    targets=[ast.Name(id=tmp_name, ctx=ast.Store())],
                    value=case_expr,
                )
            )
            case_expr = ast.Name(id=tmp_name, ctx=ast.Load())

        # Build else body (innermost orelse)
        orelse: list[ast.stmt] = []
        if else_node:
            for child in else_node.children:
                if child.is_named:
                    res = self.walk(child)
                    if isinstance(res, list):
                        orelse.extend(r for r in res if isinstance(r, ast.stmt))
                    elif isinstance(res, ast.stmt):
                        orelse.append(res)
            if not orelse:
                orelse = [ast.Pass()]

        # Build if/elif chain from last when to first
        for when_node in reversed(when_nodes):
            patterns: list[Node] = []
            then_node: Node | None = None
            for child in when_node.children:
                if child.type == "pattern":
                    patterns.append(child)
                elif child.type == "then":
                    then_node = child

            # Build condition: case_value === pat1 or case_value === pat2 ...
            conditions: list[ast.expr] = []
            for pattern in patterns:
                inner = pattern.children[0] if pattern.children else pattern
                pattern_expr = self.resolve_expression(inner)
                if case_expr is not None:
                    if inner.type == "range":
                        # Range: value in range(...)
                        conditions.append(
                            ast.Compare(
                                left=case_expr,
                                ops=[ast.In()],
                                comparators=[pattern_expr],
                            )
                        )
                    elif inner.type in ("constant", "scope_resolution"):
                        # Constant: may be a Class (isinstance) or a value constant (==)
                        conditions.append(
                            ast.IfExp(
                                test=ast.Call(
                                    func=ast.Name(id="isinstance", ctx=ast.Load()),
                                    args=[
                                        pattern_expr,
                                        ast.Name(id="type", ctx=ast.Load()),
                                    ],
                                    keywords=[],
                                ),
                                body=ast.Call(
                                    func=ast.Name(id="isinstance", ctx=ast.Load()),
                                    args=[case_expr, pattern_expr],
                                    keywords=[],
                                ),
                                orelse=ast.Compare(
                                    left=case_expr,
                                    ops=[ast.Eq()],
                                    comparators=[pattern_expr],
                                ),
                            )
                        )
                    elif inner.type == "regex":
                        conditions.append(
                            ast.Compare(
                                left=ast.Call(
                                    func=ast.Name(id="RE_MATCH", ctx=ast.Load()),
                                    args=[case_expr, pattern_expr],
                                    keywords=[],
                                ),
                                ops=[ast.IsNot()],
                                comparators=[ast.Constant(value=None)],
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
                    # case without value: pattern is a standalone condition
                    conditions.append(pattern_expr)

            if len(conditions) == 1:
                test = conditions[0]
            elif len(conditions) > 1:
                test = ast.BoolOp(op=ast.Or(), values=conditions)
            else:
                test = ast.Constant(value=True)

            # Build body from then node
            body: list[ast.stmt] = []
            if then_node:
                for child in then_node.children:
                    if child.is_named:
                        res = self.walk(child)
                        if isinstance(res, list):
                            body.extend(r for r in res if isinstance(r, ast.stmt))
                        elif isinstance(res, ast.stmt):
                            body.append(res)
            if not body:
                body = [ast.Pass()]

            orelse = [ast.If(test=test, body=body, orelse=orelse)]

        if orelse:
            if pre_stmts:
                return [*pre_stmts, orelse[0]]
            return orelse[0]
        if pre_stmts:
            return [*pre_stmts, ast.Pass()]
        return ast.Pass()

    def visit_if(self, node: Node) -> ast.If:
        """``if cond ... elsif ... else ... end`` → ``ast.If`` (elif via nested orelse)."""
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        alternative = node.child_by_field_name("alternative")
        test = self._make_condition(condition)
        body: list[ast.stmt] = []
        if consequence:
            res = self.walk(consequence)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        orelse: list[ast.stmt] = []
        if alternative:
            if alternative.type == "elsif":
                # Elsif becomes a nested if in the orelse
                orelse.append(self._visit_elsif(alternative))
            else:
                res = self.walk(alternative)
                if isinstance(res, list):
                    orelse.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    orelse.append(res)
        return ast.If(test=test, body=body, orelse=orelse)

    def _visit_elsif(self, node: Node) -> ast.If:
        """Handle an ``elsif`` node → nested ``ast.If``.

        An elsif has a condition, a ``then`` body, and optionally another
        ``elsif`` or an ``else`` as further alternatives.
        """
        condition: Node | None = None
        consequence: Node | None = None
        alternative: Node | None = None
        for i, child in enumerate(node.children):
            fn = node.field_name_for_child(i)
            if fn == "condition":
                condition = child
            elif child.type == "then":
                consequence = child
            elif child.type == "elsif":
                alternative = child
            elif child.type == "else":
                alternative = child
        test = self._make_condition(condition)
        body: list[ast.stmt] = []
        if consequence:
            res = self.walk(consequence)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        orelse: list[ast.stmt] = []
        if alternative:
            if alternative.type == "elsif":
                orelse.append(self._visit_elsif(alternative))
            else:
                res = self.walk(alternative)
                if isinstance(res, list):
                    orelse.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    orelse.append(res)
        return ast.If(test=test, body=body, orelse=orelse)

    def visit_unless(self, node: Node) -> ast.If:
        """``unless cond ... else ... end`` → ``if not cond ... else ...``."""
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        alternative = node.child_by_field_name("alternative")
        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(condition))
        body: list[ast.stmt] = []
        if consequence:
            res = self.walk(consequence)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        orelse: list[ast.stmt] = []
        if alternative:
            res = self.walk(alternative)
            if isinstance(res, list):
                orelse.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                orelse.append(res)
        return ast.If(test=test, body=body, orelse=orelse)

    def visit_begin(self, node: Node) -> ast.Try:
        """``begin ... rescue ... ensure ... end`` → ``try/except/finally``.

        Ruby ``begin`` blocks with ``rescue`` become Python ``try``. Multiple
        ``rescue`` clauses become multiple ``except``. A bare ``rescue`` (no
        exception class) catches ``Exception``. ``ensure`` becomes ``finally``.
        A ``begin`` with no ``rescue``/``ensure`` is just a block scope —
        return its body statements directly.
        """
        body: list[ast.stmt] = []
        handlers: list[ast.ExceptHandler] = []
        finalbody: list[ast.stmt] = []

        for child in node.children:
            if not child.is_named:
                continue
            if child.type == "rescue":
                # Parse rescue clause: optional exception class(es), optional
                # ``=> var``, then the body (in "then" child).
                exc_types: list[ast.expr] = []
                exc_var: str | None = None
                rescue_body: list[ast.stmt] = []
                for rchild in child.children:
                    if not rchild.is_named:
                        continue
                    if rchild.type == "exceptions":
                        # One or more exception class names
                        for exc in rchild.children:
                            if exc.is_named:
                                exc_types.append(self.resolve_expression(exc))
                    elif rchild.type == "exception_variable":
                        # ``=> e`` — the variable name
                        for ev in rchild.children:
                            if ev.is_named and ev.type == "identifier":
                                exc_var = self.get_text(ev)
                    elif rchild.type == "then":
                        res = self.walk(rchild)
                        if isinstance(res, list):
                            rescue_body.extend(
                                r for r in res if isinstance(r, ast.stmt)
                            )
                        elif isinstance(res, ast.stmt):
                            rescue_body.append(res)
                # Build the except handler type
                if exc_types:
                    if len(exc_types) == 1:
                        exc_type: ast.expr | None = exc_types[0]
                    else:
                        exc_type = ast.Tuple(elts=exc_types, ctx=ast.Load())
                else:
                    exc_type = ast.Name(id="Exception", ctx=ast.Load())
                if not rescue_body:
                    rescue_body = [ast.Pass()]
                handlers.append(
                    ast.ExceptHandler(
                        type=exc_type,
                        name=exc_var,
                        body=rescue_body,
                    )
                )
            elif child.type == "ensure":
                for echild in child.children:
                    if echild.is_named and echild.type == "then":
                        res = self.walk(echild)
                        if isinstance(res, list):
                            finalbody.extend(
                                r for r in res if isinstance(r, ast.stmt)
                            )
                        elif isinstance(res, ast.stmt):
                            finalbody.append(res)
            elif child.type in ("begin", "then"):
                # The body of the begin block (before rescue/ensure)
                res = self.walk(child)
                if isinstance(res, list):
                    body.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    body.append(res)
            elif child.type == "else":
                # ``else`` clause in begin (runs if no exception)
                # Append as part of try body — rare in RGSS scripts
                res = self.walk(child)
                if isinstance(res, list):
                    body.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    body.append(res)
            else:
                # Body statements that are direct children of begin
                # (not inside a "then" node)
                res = self.walk(child)
                if isinstance(res, list):
                    body.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    body.append(res)

        if not handlers and not finalbody:
            # Plain begin block — just return the body statements
            return body if body else [ast.Pass()]

        if not body:
            body = [ast.Pass()]
        return ast.Try(
            body=body,
            handlers=handlers,
            orelse=[],
            finalbody=finalbody,
        )

    def visit_if_modifier(self, node: Node) -> ast.If:
        """``expr if cond`` → ``if cond: expr``."""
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
        body_stmt: WalkResult = self.walk(body_node)
        body: list[ast.stmt] = []
        if isinstance(body_stmt, ast.stmt):
            body = [body_stmt]
        elif isinstance(body_stmt, ast.expr):
            body = [ast.Expr(value=body_stmt)]
        elif isinstance(body_stmt, list):
            for item in body_stmt:
                if isinstance(item, ast.stmt):
                    body.append(item)
                elif isinstance(item, ast.expr):
                    body.append(ast.Expr(value=item))
        if not body:
            body = [ast.Pass()]
        return ast.If(test=test, body=body, orelse=[])

    def visit_unless_modifier(self, node: Node) -> ast.If:
        """``expr unless cond`` → ``if not cond: expr``."""
        body_node: Node | None = None
        cond_node: Node | None = None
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
        body_stmt: WalkResult = self.walk(body_node)
        body: list[ast.stmt] = []
        if isinstance(body_stmt, ast.stmt):
            body = [body_stmt]
        elif isinstance(body_stmt, ast.expr):
            body = [ast.Expr(value=body_stmt)]
        elif isinstance(body_stmt, list):
            for item in body_stmt:
                if isinstance(item, ast.stmt):
                    body.append(item)
                elif isinstance(item, ast.expr):
                    body.append(ast.Expr(value=item))
        if not body:
            body = [ast.Pass()]
        return ast.If(test=test, body=body, orelse=[])

    def _loop_body(self, body_node: Node | None) -> list[ast.stmt]:
        """Normalize a loop body node to a list of statements.

        ``walk`` may return a single ``ast.stmt``, a bare ``ast.expr`` (wrapped
        in ``ast.Expr``), or a list mixing both — e.g. a ``begin`` block
        wrapping a ``case`` yields ``[_case_0 = recv, if/elif]`` (two stmts).
        The old modifier-form code only kept a list when it had exactly one
        element and otherwise dropped the whole body to ``Pass``, which turned
        ``begin ... case ... end until cond`` into an empty infinite loop.
        """
        if body_node is None:
            return [ast.Pass()]
        res = self.walk(body_node)
        body: list[ast.stmt] = []
        if isinstance(res, list):
            for r in res:
                if isinstance(r, ast.stmt):
                    body.append(r)
                elif isinstance(r, ast.expr):
                    body.append(ast.Expr(value=r))
        elif isinstance(res, ast.stmt):
            body.append(res)
        elif isinstance(res, ast.expr):
            body.append(ast.Expr(value=res))
        return body or [ast.Pass()]

    def _post_test_loop(self, test: ast.expr, body: list[ast.stmt]) -> list[ast.stmt]:
        """Emit a post-test (do-while) loop for ``begin ... end while/until cond``.

        Per Ruby 1.9 / RGSS3 semantics (``syntax05.html``), when the LHS of a
        ``while``/``until`` modifier is ``begin ... end``, the body always runs
        once before testing the condition.  A one-shot flag preserves ``next``
        (``continue``) re-testing the condition as well as ``break``/``return``.
        """
        self._block_counter += 1
        flag = f"_do_{self._block_counter}"
        init = ast.Assign(
            targets=[ast.Name(id=flag, ctx=ast.Store())],
            value=ast.Constant(value=True),
        )
        clear = ast.Assign(
            targets=[ast.Name(id=flag, ctx=ast.Store())],
            value=ast.Constant(value=False),
        )
        loop_test = ast.BoolOp(
            op=ast.Or(),
            values=[ast.Name(id=flag, ctx=ast.Load()), test],
        )
        return [init, ast.While(test=loop_test, body=[clear, *body], orelse=[])]

    def visit_while_modifier(self, node: Node) -> ast.While | list[ast.stmt]:
        """``expr while cond`` → ``while cond: expr`` (post-test if LHS is ``begin``)."""
        body_node: Node | None = None
        cond_node: Node | None = None
        found_while = False
        for child in node.children:
            if child.type == "while" or self.get_text(child) == "while":
                found_while = True
                continue
            if not found_while and child.is_named:
                body_node = child
            elif found_while and child.is_named:
                cond_node = child
                break

        test = self._make_condition(cond_node)
        body = self._loop_body(body_node)
        if body_node is not None and body_node.type == "begin":
            return self._post_test_loop(test, body)
        return ast.While(test=test, body=body, orelse=[])

    def visit_until_modifier(self, node: Node) -> ast.While | list[ast.stmt]:
        """``expr until cond`` → ``while not cond: expr`` (post-test if LHS is ``begin``)."""
        body_node: Node | None = None
        cond_node: Node | None = None
        found_until = False
        for child in node.children:
            if child.type == "until" or self.get_text(child) == "until":
                found_until = True
                continue
            if not found_until and child.is_named:
                body_node = child
            elif found_until and child.is_named:
                cond_node = child
                break

        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(cond_node))
        body = self._loop_body(body_node)
        if body_node is not None and body_node.type == "begin":
            return self._post_test_loop(test, body)
        return ast.While(test=test, body=body, orelse=[])

    def visit_while(self, node: Node) -> ast.While:
        """``while cond ... end`` → ``ast.While``."""
        condition = node.child_by_field_name("condition")
        body_node = node.child_by_field_name("body")
        test = self._make_condition(condition)
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.While(test=test, body=body, orelse=[])

    def visit_until(self, node: Node) -> ast.While:
        """``until cond ... end`` → ``while not cond ...``."""
        condition = node.child_by_field_name("condition")
        body_node = node.child_by_field_name("body")
        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(condition))
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.While(test=test, body=body, orelse=[])

    def visit_for(self, node: Node) -> ast.For:
        """``for var in iterable do ... end`` → ``ast.For``."""
        var_node: Node | None = None
        iter_node: Node | None = None
        body_node: Node | None = None
        for child in node.children:
            if child.type == "identifier" and var_node is None:
                var_node = child
            elif child.type == "in":
                for c in child.children:
                    if c.is_named:
                        iter_node = c
                        break
            elif child.type == "do":
                body_node = child
        target = ast.Name(
            id=self.sanitize_name(self.get_text(var_node)), ctx=ast.Store()
        )
        iter_expr = self.resolve_expression(iter_node)
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.For(target=target, iter=iter_expr, body=body, orelse=[])

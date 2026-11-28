"""Expression-context helpers shared across the expression mixins.

``_case_to_ifexp`` (``case`` as a ternary), ``_ruby_truthy_test`` (Ruby
truthiness for conditions), and ``_make_condition`` (build an ``if``/``unless``
test). Mixed into ``_ExpressionResolver``; also called by statement visitors
via ``self``."""

from __future__ import annotations

import ast

from tree_sitter import Node


class _ExpressionHelpers:
    """Mixin: expression-context helper methods for ``SnakeOilTranspiler``."""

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
                    elif inner.type in ("constant", "scope_resolution"):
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

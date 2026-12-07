"""Simple statement visitors: nodes that just resolve as an expression and wrap in ``ast.Expr``.

These exist so ``visit_default`` doesn't decompose them into children (which
would drop semantics — e.g. a ternary's branches, or a subscript's receiver).
Mixed into ``_StatementVisitors``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node

from ..base import WalkResult


class _SimpleStatements:
    """Mixin: trivial wrapper ``visit_*`` methods for ``SnakeOilTranspiler``."""

    def visit_identifier(self, node: Node) -> WalkResult:
        """Bare identifier used as a statement (e.g. a no-arg method call)."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_binary(self, node: Node) -> WalkResult:
        """A binary expression used as a statement (e.g. ``Foo::TABLE << {...}``)."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_unary(self, node: Node) -> WalkResult:
        """A unary expression used as a statement (e.g. ``!Dir.glob(...).empty?``)."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_true(self, node: Node) -> WalkResult:
        """``true`` used as a statement (e.g. implicit return)."""
        return ast.Expr(value=ast.Constant(value=True))

    def visit_false(self, node: Node) -> WalkResult:
        """``false`` used as a statement (e.g. ``def disposed?; false; end``)."""
        return ast.Expr(value=ast.Constant(value=False))

    def visit_nil(self, node: Node) -> WalkResult:
        """``nil`` used as a statement (e.g. implicit return)."""
        return ast.Expr(value=ast.Constant(value=None))

    def visit_integer(self, node: Node) -> WalkResult:
        """An integer literal used as a statement (e.g. implicit return)."""
        return ast.Expr(value=self._resolve_integer(node))

    def visit_float(self, node: Node) -> WalkResult:
        """A float literal used as a statement (e.g. implicit return)."""
        return ast.Expr(value=self._resolve_float(node))

    def visit_string(self, node: Node) -> WalkResult:
        """A string literal used as a statement (e.g. ``gsub!(/.../) { "\\e" }``)."""
        return ast.Expr(value=self._resolve_string(node))

    def visit_chained_string(self, node: Node) -> WalkResult:
        """Chained string literal used as a statement."""
        return ast.Expr(value=self._resolve_chained_string(node))

    def visit_simple_symbol(self, node: Node) -> WalkResult:
        """A symbol literal used as a statement (e.g. implicit return)."""
        return ast.Expr(value=self._resolve_symbol(node))

    def visit_array(self, node: Node) -> WalkResult:
        """An array literal used as a statement (e.g. implicit return)."""
        return ast.Expr(value=self._resolve_array(node))

    def visit_hash(self, node: Node) -> WalkResult:
        """A hash literal used as a statement (e.g. ``Array.new(2) { {} }``)."""
        return ast.Expr(value=self._resolve_hash(node))

    def visit_class_variable(self, node: Node) -> WalkResult:
        """``@@var`` used as a statement (e.g. implicit return)."""
        return ast.Expr(value=self.resolve_expression(node))

    def visit_global_variable(self, node: Node) -> WalkResult:
        """``$var`` used as a statement (e.g. implicit return)."""
        return ast.Expr(value=self.resolve_expression(node))

    def visit_parenthesized_statements(self, node: Node) -> WalkResult:
        """``(expr)`` used as a statement."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_constant(self, node: Node) -> WalkResult:
        """A bare constant used as a statement."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_element_reference(self, node: Node) -> WalkResult:
        """A subscript used as a statement (e.g. ``@cache[path]``).

        Without this, ``visit_default`` decomposes the node into its children,
        dropping the receiver and turning the index into a bare method call.
        """
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_self(self, node: Node) -> WalkResult:
        """``self`` used as a statement (e.g. implicit return value)."""
        return ast.Expr(value=ast.Name(id="self", ctx=ast.Load()))

    def visit_conditional(self, node: Node) -> WalkResult:
        """A ternary (``cond ? a : b``) used as a statement.

        Without this, ``visit_default`` decomposes the conditional into its
        children (condition, consequence, alternative) as separate statements,
        dropping the ternary semantics — e.g. ``@data ? @data.size : 1`` became
        ``self._data; return len(self._data)`` (the ``: 1`` fallback lost).
        Resolve as an expression and wrap in ``ast.Expr``.
        """
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_super(self, node: Node) -> WalkResult:
        """Ruby ``super`` (no parens) — forwards current method args to parent's same method."""
        args: list[ast.expr] = [
            ast.Name(id=p, ctx=ast.Load()) for p in self._current_method_params
        ]
        if self._current_method_vararg:
            args.append(
                ast.Starred(
                    value=ast.Name(id=self._current_method_vararg, ctx=ast.Load()),
                    ctx=ast.Load(),
                )
            )
        return ast.Expr(
            value=ast.Call(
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
        )

    def visit_instance_variable(self, node: Node) -> WalkResult:
        """``@var`` used as a statement (e.g. implicit return value)."""
        return ast.Expr(value=self.resolve_expression(node))

    def visit_heredoc_body(self, node: Node) -> None:
        """Consumed by the corresponding ``heredoc_beginning``; skip as a statement."""
        return None

    def visit_undef(self, node: Node) -> ast.stmt:
        """Ruby ``undef method_name`` — no-op statement."""
        return ast.Pass()

    def visit_scope_resolution(self, node: Node) -> ast.Expr:
        """``A::B`` as a statement — wrap the resolved expression in ast.Expr."""
        return ast.Expr(value=self.resolve_expression(node))

    def visit_range(self, node: Node) -> ast.Call:
        """``0..10`` (inclusive) or ``0...10`` (exclusive) → ``range(0, 11)`` / ``range(0, 10)``."""
        left = self.resolve_expression(node.children[0])
        right = self.resolve_expression(node.children[2])
        op = self.get_text(node.children[1])
        if op == "...":
            pass  # Exclusive: range(left, right) as-is
        else:
            right = ast.BinOp(left=right, op=ast.Add(), right=ast.Constant(value=1))
        return ast.Call(
            func=ast.Name(id="range", ctx=ast.Load()), args=[left, right], keywords=[]
        )

    def visit_yield(self, node: Node) -> ast.stmt:
        """``yield args`` — call the block (``_yield_block``) as a statement."""
        return ast.Expr(value=self.resolve_expression(node))

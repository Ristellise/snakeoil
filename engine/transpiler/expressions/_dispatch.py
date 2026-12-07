"""Expression dispatch: the ``resolve_expression`` entry point + dispatch table.

``resolve_expression`` converts a Ruby expression node into a Python
``ast.expr``. Rather than one giant if/elif chain on ``node.type``, it looks
up the type in ``_RESOLVE_DISPATCH`` and calls the matching ``_resolve_<type>``
handler (defined in the other expression mixins). Unknown types fall through
to ``_resolve_fallback``.

The ``is_lhs`` / ``block_fn`` / ``prefer_name`` parameters are stashed on
``self`` (``_rx_lhs`` / ``_rx_block_fn`` / ``_rx_prefer_name``) with
save/restore around each call, so handlers can read them without threading
them through every signature — and so recursive ``resolve_expression`` calls
restore the parent's values on return.
"""

from __future__ import annotations

import ast
import logging

from tree_sitter import Node

_logger = logging.getLogger("snakeoil.transpiler")

# node.type -> handler method name (defined across the expression mixins).
# All handlers share the signature ``(self, node)`` and read context from
# ``self._rx_lhs`` / ``self._rx_block_fn`` / ``self._rx_prefer_name``.
_RESOLVE_DISPATCH: dict[str, str] = {
    # --- literals ---
    "integer": "_resolve_integer",
    "float": "_resolve_float",
    "string": "_resolve_string",
    "chained_string": "_resolve_chained_string",
    "bare_string": "_resolve_bare_string",
    "array": "_resolve_array",
    "list": "_resolve_array",
    "string_array": "_resolve_string_array",
    "symbol_array": "_resolve_symbol_array",
    "hash": "_resolve_hash",
    "regex": "_resolve_regex",
    "heredoc_beginning": "_resolve_heredoc_beginning",
    "true": "_resolve_true",
    "false": "_resolve_false",
    "nil": "_resolve_nil",
    "null": "_resolve_nil",
    # --- symbols (bare_symbol is in this group; the standalone bare_symbol
    #     branch in the old code was unreachable since the symbol check came
    #     first — kept identical runtime behavior) ---
    "symbol": "_resolve_symbol",
    "simple_symbol": "_resolve_symbol",
    "bare_symbol": "_resolve_symbol",
    "hash_key_symbol": "_resolve_symbol",
    # --- identifiers / variables / self ---
    "identifier": "_resolve_identifier_constant",
    "constant": "_resolve_identifier_constant",
    "instance_variable": "_resolve_instance_variable",
    "class_variable": "_resolve_class_variable",
    "global_variable": "_resolve_global_variable",
    "self": "_resolve_self",
    "super": "_resolve_super",
    "scope_resolution": "_resolve_scope_resolution",
    # --- operators ---
    "binary": "_resolve_binary",
    "unary": "_resolve_unary",
    "assignment": "_resolve_assignment",
    "operator_assignment": "_resolve_operator_assignment",
    "conditional": "_resolve_conditional",
    "if": "_resolve_if_unless",
    "unless": "_resolve_if_unless",
    "if_modifier": "_resolve_if_modifier",
    "unless_modifier": "_resolve_unless_modifier",
    "parenthesized_expression": "_resolve_parenthesized",
    "parenthesized_statements": "_resolve_parenthesized",
    "range": "_resolve_range",
    "argument": "_resolve_argument",
    "ERROR": "_resolve_error",
    # --- control-flow-as-expression (delegate to helpers / statement visitors) ---
    "case": "_resolve_case",
    "rescue_modifier": "_resolve_rescue_modifier",
    # --- calls / subscripts / yield ---
    "call": "_resolve_call",
    "lambda": "_resolve_lambda",
    "element_reference": "_resolve_element_reference",
    "splat_argument": "_resolve_splat_argument",
    "block_argument": "_resolve_block_argument",
    "yield": "_resolve_yield",
    # --- block control-flow as expressions (next/break in ternary branches,
    #     rescue modifier bodies, etc.) ---
    "next": "_resolve_next_expr",
    "break": "_resolve_break_expr",
}


class _ExpressionDispatch:
    """Mixin: the ``resolve_expression`` entry point + dispatch for ``SnakeOilTranspiler``."""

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

        # Stash resolve context on self with save/restore so handlers read it
        # without threading it through every signature, and so recursive calls
        # restore the parent's values on return.
        saved = (
            getattr(self, "_rx_lhs", False),
            getattr(self, "_rx_block_fn", None),
            getattr(self, "_rx_prefer_name", False),
        )
        self._rx_lhs = is_lhs
        self._rx_block_fn = block_fn
        self._rx_prefer_name = prefer_name
        try:
            mname = _RESOLVE_DISPATCH.get(node.type)
            if mname is not None:
                return getattr(self, mname)(node)
            return self._resolve_fallback(node)
        finally:
            self._rx_lhs, self._rx_block_fn, self._rx_prefer_name = saved

    def _resolve_fallback(self, node: Node) -> ast.expr:
        """Last-resort handler for unrecognized node types."""
        text = self.get_text(node)
        if text.startswith(":"):
            # ``:symbol`` → string constant (correct behavior, no warning).
            return ast.Constant(value=text.lstrip(":"))
        # Genuine unknown — emit a Name and warn so it shows up in the log.
        _logger.warning(
            "unhandled expression node type=%r text=%r file=%s",
            node.type,
            text,
            getattr(self, "current_file", None),
        )
        return ast.Name(
            id=self.sanitize_name(text) if text else "unknown", ctx=ast.Load()
        )

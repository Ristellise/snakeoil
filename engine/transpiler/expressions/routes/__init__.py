"""Route handlers for ``_resolve_call``, grouped by Ruby semantics.

Each submodule holds standalone ``route_*(ctx: _CallCtx) -> ast.expr | None``
functions. :class:`_CallCtx` is defined here and imported by both the
submodules and :mod:`..calls` (which wires the routes into its dispatch
tables). Keeping ``_CallCtx`` here breaks what would otherwise be a circular
import (``calls`` imports routes, routes imported ``_CallCtx`` from calls).
"""

from __future__ import annotations

import ast
from dataclasses import dataclass

from tree_sitter import Node


@dataclass
class _CallCtx:
    """Parsed call context passed to each ``route_*`` handler.

    Built once ``recv_expr`` is known; handlers read whatever they need from
    here instead of each taking a different argument list.
    """

    method: str
    receiver: Node | None
    args: list[ast.expr]
    recv_expr: ast.expr | None
    block_fn: str | None

"""Access route handlers: size, to_s, const_get.

Standalone functions taking a :class:`_CallCtx`; return ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from . import _CallCtx


def route_size(ctx: _CallCtx) -> ast.expr | None:
    # Array#size, String#size, Hash#size all return element count -> len()
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="len", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_to_s(ctx: _CallCtx) -> ast.expr | None:
    # Object#to_s -> _to_s(recv). Dispatches to recv.to_s() when it
    # exists (so RubyString#to_s returns self and keeps the type
    # through chains), else str() for plain numerics/symbols.
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_to_s", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_const_get(ctx: _CallCtx) -> ast.expr | None:
    # Module#const_get(name) -> _const_get(recv, name).
    # Searches recv's attributes, then falls back to globals.
    if ctx.recv_expr is None or len(ctx.args) != 1:
        return None
    return ast.Call(
        func=ast.Name(id="_const_get", ctx=ast.Load()),
        args=[ctx.recv_expr, ctx.args[0]],
        keywords=[],
    )

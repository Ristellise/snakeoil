"""Iteration route handlers: each, times, upto, downto.

Standalone functions taking a :class:`_CallCtx`; return ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from . import _CallCtx


def route_each(ctx: _CallCtx) -> ast.expr | None:
    # If receiver is explicit (e.g. arr.each), route to _RGSS.each.
    # If receiver is implicit (self.each), call self.each() so
    # custom each methods (e.g. Game_Followers#each) work.
    if ctx.receiver is not None:
        return ast.Call(
            func=ast.Attribute(
                value=ast.Name(id="_RGSS", ctx=ast.Load()),
                attr="each",
                ctx=ast.Load(),
            ),
            args=[ctx.recv_expr] + ctx.args,
            keywords=[],
        )
    # Implicit self.each → self.each(block)
    func = ast.Attribute(
        value=ast.Name(id="self", ctx=ast.Load()), attr="each", ctx=ast.Load()
    )
    return ast.Call(func=func, args=ctx.args, keywords=[])


def route_int_iter(ctx: _CallCtx) -> ast.expr | None:
    # Integer#times / upto / downto — route to _RGSS builtin
    return ast.Call(
        func=ast.Attribute(
            value=ast.Name(id="_RGSS", ctx=ast.Load()),
            attr=ctx.method,
            ctx=ast.Load(),
        ),
        args=[ctx.recv_expr] + ctx.args,
        keywords=[],
    )

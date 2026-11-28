"""Kernel route handlers: puts, p, include, extend.

Standalone functions taking a :class:`_CallCtx`; return ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from . import _CallCtx


def route_puts(ctx: _CallCtx) -> ast.expr | None:
    if ctx.receiver is not None:
        return None
    return ast.Call(
        func=ast.Name(id="print", ctx=ast.Load()), args=ctx.args, keywords=[]
    )


def route_p(ctx: _CallCtx) -> ast.expr | None:
    if ctx.receiver is not None:
        return None
    return ast.Call(
        func=ast.Name(id="print", ctx=ast.Load()), args=ctx.args, keywords=[]
    )


def route_include_extend(ctx: _CallCtx) -> ast.expr | None:
    # include/extend: wrap each arg in a lambda so include() can evaluate
    # safely (the module may not be resolvable yet, e.g. nested class refs).
    if ctx.receiver is not None:
        return None
    wrapped = []
    for a in ctx.args:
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
        func=ast.Name(id=ctx.method, ctx=ast.Load()),
        args=wrapped,
        keywords=[],
    )

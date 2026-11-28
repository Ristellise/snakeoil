"""Construction route handlers: new.

Standalone function taking a :class:`_CallCtx`; returns ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from ...util import get_text, sanitize_name
from . import _CallCtx


def route_new(ctx: _CallCtx) -> ast.expr | None:
    # Hash.new {|h, k| ...} → Hash.new(block=block_fn)
    if (
        ctx.receiver
        and ctx.receiver.type == "constant"
        and sanitize_name(get_text(ctx.receiver)) == "Hash"
        and ctx.block_fn
    ):
        # Remove the block_fn from args (it was appended last)
        args = [a for i, a in enumerate(ctx.args) if i < len(ctx.args) - 1] or []
        return ast.Call(
            func=ast.Attribute(
                value=ctx.recv_expr, attr="new", ctx=ast.Load()
            ),
            args=[],
            keywords=[
                ast.keyword(
                    arg="block", value=ast.Name(id=ctx.block_fn, ctx=ast.Load())
                )
            ],
        )
    return ast.Call(func=ctx.recv_expr, args=ctx.args, keywords=[])

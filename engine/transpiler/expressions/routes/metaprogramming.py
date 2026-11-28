"""Metaprogramming route handlers: instance_eval/class_eval/module_eval/
define_method, defined?, instance_methods.

Standalone functions taking a :class:`_CallCtx`; return ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from . import _CallCtx


def route_eval(ctx: _CallCtx) -> ast.expr | None:
    # instance_eval/class_eval/module_eval/define_method: drop receiver,
    # call as bare function.
    return ast.Call(
        func=ast.Name(id=ctx.method, ctx=ast.Load()),
        args=ctx.args,
        keywords=[],
    )


def route_defined(ctx: _CallCtx) -> ast.expr | None:
    # defined?
    return ast.Constant(value="expression")


def route_instance_methods(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None:
        return None
    return ast.Call(
        func=ast.Name(id="_instance_methods", ctx=ast.Load()),
        args=[ctx.recv_expr] + ctx.args,
        keywords=[],
    )

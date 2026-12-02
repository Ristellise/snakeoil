"""Object route handlers: class, nil?, equal?, is_a?/kind_of?/instance_of?,
freeze, dup, clone.

Standalone functions taking a :class:`_CallCtx`; return ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from . import _CallCtx


def route_class(ctx: _CallCtx) -> ast.expr | None:
    # class — nil-safe: nil.class → NilClass
    # Ruby nil.class returns NilClass; Python None has no class_().
    # Emit ``NilClass if recv is None else recv.class_()`` so method
    # calls like item_container(item.class) work when item is nil.
    return ast.IfExp(
        test=ast.Compare(
            left=ctx.recv_expr,
            ops=[ast.Is()],
            comparators=[ast.Constant(value=None)],
        ),
        body=ast.Name(id="NilClass", ctx=ast.Load()),
        orelse=ast.Call(
            func=ast.Attribute(
                value=ctx.recv_expr, attr="class_", ctx=ast.Load()
            ),
            args=[],
            keywords=[],
        ),
    )


def route_nil(ctx: _CallCtx) -> ast.expr | None:
    # nil?
    return ast.Compare(
        left=ctx.recv_expr,
        ops=[ast.Is()],
        comparators=[ast.Constant(value=None)],
    )


def route_equal(ctx: _CallCtx) -> ast.expr | None:
    # equal? — object identity
    return ast.Compare(
        left=ctx.recv_expr,
        ops=[ast.Is()],
        comparators=ctx.args,
    )


def route_is_a(ctx: _CallCtx) -> ast.expr | None:
    # is_a? / kind_of? / instance_of?
    return ast.Call(
        func=ast.Name(id="isinstance", ctx=ast.Load()),
        args=[ctx.recv_expr] + ctx.args,
        keywords=[],
    )


def route_freeze(ctx: _CallCtx) -> ast.expr | None:
    # RGSS `Graphics.freeze` captures the screen for `Graphics.transition` —
    # never strip it as a Ruby `Object#freeze` no-op.
    if isinstance(ctx.recv_expr, ast.Name) and ctx.recv_expr.id == "Graphics":
        return None
    # Object#freeze: return the receiver (no-op)
    if ctx.args:
        return None
    return ctx.recv_expr


def route_frozen(ctx: _CallCtx) -> ast.expr | None:
    # frozen?: safe on Python builtins (int, re.Pattern, etc.) and Ruby objects
    if ctx.args:
        return None
    return ast.Call(
        func=ast.Call(
            func=ast.Name(id="getattr", ctx=ast.Load()),
            args=[
                ctx.recv_expr,
                ast.Constant(value="frozen"),
                ast.Lambda(
                    args=ast.arguments(
                        posonlyargs=[],
                        args=[],
                        kwonlyargs=[],
                        kw_defaults=[],
                        defaults=[],
                    ),
                    body=ast.Constant(value=False),
                ),
            ],
            keywords=[],
        ),
        args=[],
        keywords=[],
    )


def route_dup_clone(ctx: _CallCtx) -> ast.expr | None:
    # dup/clone: call actual method (shallow copy)
    if ctx.args:
        return None
    return ast.Call(
        func=ast.Attribute(
            value=ctx.recv_expr, attr=ctx.method, ctx=ast.Load()
        ),
        args=[],
        keywords=[],
    )

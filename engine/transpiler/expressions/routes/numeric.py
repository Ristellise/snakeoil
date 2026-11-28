"""Numeric route handlers: to_i, to_f, ceil, floor, round, truncate, abs,
zero?, between?, next.

Standalone functions taking a :class:`_CallCtx`; return ``ast.expr | None``
(``None`` = condition not met, fall through to the general method call).
"""

from __future__ import annotations

import ast

from . import _CallCtx


def route_to_i(ctx: _CallCtx) -> ast.expr | None:
    # to_i -> _to_i(recv). RubyString#to_i parses the leading
    # integer and ignores trailing junk ("42abc".to_i == 42);
    # int() would raise. Plain numerics fall back to int().
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_to_i", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_to_f(ctx: _CallCtx) -> ast.expr | None:
    # to_f -> _to_f(recv). RubyString#to_f parses the leading float
    # and ignores trailing junk ("3.14abc".to_f == 3.14); float()
    # would raise. Plain numerics fall back to float().
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_to_f", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_ceil(ctx: _CallCtx) -> ast.expr | None:
    # Numeric#ceil -> _ceil(recv). Integer#ceil returns self;
    # Float#ceil returns an int. Plain int/float have no .ceil().
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_ceil", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_floor(ctx: _CallCtx) -> ast.expr | None:
    # Numeric#floor -> _floor(recv). Integer#floor returns self;
    # Float#floor returns an int.
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_floor", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_round(ctx: _CallCtx) -> ast.expr | None:
    # Numeric#round(ndigits) -> _round(recv, *args). Integer#round
    # returns self; Float#round returns an int (or float with ndigits).
    if ctx.recv_expr is None or len(ctx.args) > 1:
        return None
    return ast.Call(
        func=ast.Name(id="_round", ctx=ast.Load()),
        args=[ctx.recv_expr, *ctx.args],
        keywords=[],
    )


def route_truncate(ctx: _CallCtx) -> ast.expr | None:
    # Numeric#truncate -> _truncate(recv). Integer#truncate returns
    # self; Float#truncate returns an int toward zero.
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_truncate", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_abs(ctx: _CallCtx) -> ast.expr | None:
    # Numeric#abs -> abs(recv). No custom abs defs in scripts.
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="abs", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_zero(ctx: _CallCtx) -> ast.expr | None:
    # Numeric#zero? -> recv == 0. No custom zero? defs in scripts.
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Compare(
        left=ctx.recv_expr,
        ops=[ast.Eq()],
        comparators=[ast.Constant(value=0)],
    )


def route_between(ctx: _CallCtx) -> ast.expr | None:
    # Comparable#between?(min, max) -> min <= recv <= max.
    if ctx.recv_expr is None or len(ctx.args) != 2:
        return None
    return ast.Compare(
        left=ctx.args[0],
        ops=[ast.LtE(), ast.LtE()],
        comparators=[ctx.recv_expr, ctx.args[1]],
    )


def route_next(ctx: _CallCtx) -> ast.expr | None:
    # next / succ -> _next(recv). Integer#next is +1, but String#next/succ
    # returns the successor string ("a".next == "b"); recv + 1
    # would raise TypeError on a string. Dispatch by receiver.
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_next", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_pred(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_pred", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_even(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_even", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_odd(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_odd", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_chr(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_chr", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_gcd(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or len(ctx.args) != 1:
        return None
    return ast.Call(
        func=ast.Name(id="_gcd", ctx=ast.Load()),
        args=[ctx.recv_expr, ctx.args[0]],
        keywords=[],
    )


def route_digits(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or len(ctx.args) > 1:
        return None
    return ast.Call(
        func=ast.Name(id="_digits", ctx=ast.Load()),
        args=[ctx.recv_expr, *ctx.args],
        keywords=[],
    )


def route_divmod(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or len(ctx.args) != 1:
        return None
    return ast.Call(
        func=ast.Name(id="_divmod", ctx=ast.Load()),
        args=[ctx.recv_expr, ctx.args[0]],
        keywords=[],
    )


def route_pow(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or not (1 <= len(ctx.args) <= 2):
        return None
    return ast.Call(
        func=ast.Name(id="_pow", ctx=ast.Load()),
        args=[ctx.recv_expr, *ctx.args],
        keywords=[],
    )


def route_finite(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_finite", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_nan(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_nan", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )


def route_step(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None:
        return None
    return ast.Call(
        func=ast.Name(id="_step", ctx=ast.Load()),
        args=[ctx.recv_expr, *ctx.args],
        keywords=[],
    )


def route_to_a(ctx: _CallCtx) -> ast.expr | None:
    if ctx.recv_expr is None or ctx.args:
        return None
    return ast.Call(
        func=ast.Name(id="_to_a", ctx=ast.Load()),
        args=[ctx.recv_expr],
        keywords=[],
    )

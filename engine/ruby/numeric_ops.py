"""Ruby truthiness, spaceship ``<=>``, division, numeric/coercion helpers."""

from __future__ import annotations

from fractions import Fraction as _Fraction
from typing import Any


class Rational(_Fraction):
    """Ruby ``Rational`` — exact rational number subclassing ``fractions.Fraction``."""

    def __new__(cls, numerator: Any = 0, denominator: Any = None) -> Rational:
        if denominator is None:
            return super().__new__(cls, numerator)
        if isinstance(numerator, float) or isinstance(denominator, float):
            return super().__new__(
                cls, _Fraction(numerator) / _Fraction(denominator)
            )
        return super().__new__(cls, numerator, denominator)

    def to_f(self) -> float:
        return float(self)

    def to_i(self) -> int:
        return int(self)

    def to_r(self) -> Rational:
        return self

    def to_s(self) -> Any:
        from .string import RubyString

        return RubyString(f"{self.numerator}/{self.denominator}")

    def rationalize(self, *_args: Any) -> Rational:
        return self


def _ruby_eq(a: Any, b: Any) -> bool:
    """Ruby ``==`` where booleans never equal integers (``false != 0``, ``true != 1``)."""
    a_bool = isinstance(a, bool) or type(a).__name__ == "_CallableBool"
    b_bool = isinstance(b, bool) or type(b).__name__ == "_CallableBool"
    if a_bool != b_bool:
        return False
    return bool(a == b)


def _ruby_truthy(value: Any) -> bool:
    """Ruby truthiness: only ``nil``/``None`` and ``false``/``False`` are falsy.

    In Ruby, ``0``, ``""``, ``[]`` are all truthy. Python treats them as
    falsy. This helper is used for ternary conditions (``cond ? a : b``)
    where the condition may be a numeric value (e.g. ``count ? count + 1 : 0``).

    ``_make_callable`` wraps ``None``/``bool`` attr values in callable proxies
    (``_CallableNone``/``_CallableBool``) so ``self.attr()`` works. These aren't
    ``None``/``False`` by identity, so unwrap them here. Checked by type name to
    avoid a circular import (``rgss.functions`` → ``ruby``).
    """
    if value is None or value is False:
        return False
    tname = type(value).__name__
    if tname == "_CallableNoneType":
        return False
    if tname in ("_CallableBool", "_KernelMethod"):
        return bool(value)
    return True


def _cmp(a: Any, b: Any) -> Any:
    """Ruby ``a <=> b`` (spaceship): -1 / 0 / 1, or ``None`` if incomparable.

    The transpiler routes every ``a <=> b`` here. Ruby ``<=>`` returns -1,
    0, or 1 (a negative/zero/positive integer), or ``nil`` when the operands
    are incomparable (e.g. ``1 <=> "a"``, or any comparison involving NaN).
    Python raises ``TypeError`` for incomparable operands and treats NaN as
    neither less, greater, nor equal, so we catch and return ``None`` to match
    Ruby semantics. Works for numerics, ``RubyString`` (str subclass),
    ``RubyArray`` (list subclass, lexicographic), ``Time`` (Python dunders),
    and custom Ruby classes defining ``def <=>(other)`` (``_spaceship``).
    """
    if hasattr(a, "_spaceship") and not isinstance(a, type):
        try:
            return a._spaceship(b)
        except Exception:
            return None
    try:
        if a < b:
            return -1
        if a > b:
            return 1
        if a == b:
            return 0
        return None  # e.g. NaN: not <, >, or ==
    except TypeError:
        return None


def _ruby_div(a: Any, b: Any) -> Any:
    """Ruby ``a / b`` with correct integer/float division semantics.

    The transpiler routes every ``a / b`` here.  Ruby ``Integer / Integer``
    performs floor division (toward negative infinity) and returns an
    ``Integer``; Python ``int / int`` returns a ``float`` — so ``1 << d / 2``
    (``d`` integer) crashes in Python but works in Ruby.  Ruby ``Float``-
    involved division returns a ``Float`` and yields ``Infinity`` / ``NaN``
    on divide-by-zero instead of raising ``ZeroDivisionError``.
    """
    # Both integers → floor division (Ruby Integer#/Integer#)
    if isinstance(a, int) and isinstance(b, int):
        return a // b
    # Float-involved → true division; Ruby returns inf/-inf/nan on /0
    try:
        return a / b
    except ZeroDivisionError:
        if a == 0:
            return float("nan")
        return float("inf") if a > 0 else float("-inf")


def _to_i(recv: Any) -> int:
    """Ruby ``to_i`` with correct per-type semantics.

    Handles ``nil.to_i == 0`` (``NilClass#to_i``), ``RubyString#to_i`` / plain
    ``str`` leading-int parsing (``"42abc".to_i == 42``, ``"".to_i == 0``), and
    numeric truncation toward zero.
    """
    if recv is None:
        return 0
    m = getattr(recv, "to_i", None)
    if callable(m):
        return m()
    if isinstance(recv, str):
        from .string import RubyString

        return RubyString(recv).to_i()
    return int(recv)


def _to_f(recv: Any) -> float:
    """Ruby ``to_f`` with correct per-type semantics.

    Handles ``nil.to_f == 0.0`` (``NilClass#to_f``), ``RubyString#to_f`` / plain
    ``str`` leading-float parsing (``"3.14abc".to_f == 3.14``, ``"".to_f == 0.0``),
    and plain numeric conversion.
    """
    if recv is None:
        return 0.0
    m = getattr(recv, "to_f", None)
    if callable(m):
        return m()
    if isinstance(recv, str):
        from .string import RubyString

        return RubyString(recv).to_f()
    return float(recv)


def _to_s(recv: Any) -> Any:
    """Ruby ``to_s`` preserving receiver type through chains.

    Handles ``nil.to_s == ""`` (``NilClass#to_s``), ``RubyString#to_s``,
    ``RubyObject#to_s``, and wraps plain numerics/symbols in ``RubyString``.
    """
    if recv is None:
        from .string import RubyString

        return RubyString("")
    if isinstance(recv, type):
        from .string import RubyString

        return RubyString(recv.__name__.replace("__", "::"))
    m = getattr(recv, "to_s", None)
    if callable(m):
        return m()
    from .string import RubyString

    return RubyString(str(recv))


def _next(recv: Any) -> Any:
    """Ruby ``next`` — ``Integer#next`` (``+1``) or ``String#next`` (successor).

    Routing ``next`` to ``recv + 1`` shadows ``String#next``/``succ``
    (``"a".next == "b"``) and raises ``TypeError``. Dispatch to the receiver's
    ``next`` when it has one; plain numerics (no ``next`` attr) fall back to
    ``recv + 1``.
    """
    m = getattr(recv, "next", None)
    if callable(m):
        return m()
    return recv + 1


def _ceil(recv: Any) -> Any:
    """Ruby ``Numeric#ceil`` — smallest integer >= self.

    ``Integer#ceil`` returns self; ``Float#ceil`` returns an int. Plain Python
    ``int``/``float`` have no ``.ceil()`` method, so dispatch when present
    (custom types) and fall back to ``math.ceil`` for floats / self for ints.
    """
    m = getattr(recv, "ceil", None)
    if callable(m):
        return m()
    if isinstance(recv, int):
        return recv
    import math
    return math.ceil(recv)


def _floor(recv: Any) -> Any:
    """Ruby ``Numeric#floor`` — largest integer <= self.

    ``Integer#floor`` returns self; ``Float#floor`` returns an int.
    """
    m = getattr(recv, "floor", None)
    if callable(m):
        return m()
    if isinstance(recv, int):
        return recv
    import math
    return math.floor(recv)


def _round(recv: Any, *args: Any) -> Any:
    """Ruby ``Numeric#round(ndigits)`` — nearest integer (or self for ints).

    ``Integer#round`` returns self (ignoring ndigits in Ruby 1.9); ``Float#round``
    returns an int with no ndigits, or a float rounded to *ndigits* places.
    """
    m = getattr(recv, "round", None)
    if callable(m):
        return m(*args)
    if isinstance(recv, int):
        return recv
    if args:
        return round(recv, args[0])
    return round(recv)


def _truncate(recv: Any) -> Any:
    """Ruby ``Numeric#truncate`` — integer toward zero.

    ``Integer#truncate`` returns self; ``Float#truncate`` returns an int
    (truncated toward zero, matching ``int(float)``).
    """
    m = getattr(recv, "truncate", None)
    if callable(m):
        return m()
    if isinstance(recv, int):
        return recv
    return int(recv)


def _even(recv: Any) -> bool:
    """Ruby ``Integer#even?``."""
    m = getattr(recv, "even", None)
    if callable(m):
        return m()
    return int(recv) % 2 == 0


def _odd(recv: Any) -> bool:
    """Ruby ``Integer#odd?``."""
    m = getattr(recv, "odd", None)
    if callable(m):
        return m()
    return int(recv) % 2 != 0


def _pred(recv: Any) -> Any:
    """Ruby ``Integer#pred`` — ``self - 1``."""
    m = getattr(recv, "pred", None)
    if callable(m):
        return m()
    return recv - 1


def _chr(recv: Any) -> Any:
    """Ruby ``Integer#chr`` / ``String#chr``."""
    m = getattr(recv, "chr", None)
    if callable(m):
        return m()
    from .string import RubyString

    return RubyString(chr(int(recv)))


def _gcd(recv: Any, other: Any) -> int:
    """Ruby ``Integer#gcd(other)``."""
    import math

    return math.gcd(int(recv), int(other))


def _digits(recv: Any, base: int = 10) -> Any:
    """Ruby ``Integer#digits(base=10)`` — array of digits least-significant first."""
    from .array import Array

    n = abs(int(recv))
    b = int(base)
    if n == 0:
        return Array([0])
    out = Array()
    while n > 0:
        out.append(n % b)
        n //= b
    return out


def _divmod(recv: Any, other: Any) -> Any:
    """Ruby ``Numeric#divmod(other)`` — ``Array([q, r])``."""
    from .array import Array

    q, r = divmod(recv, other)
    return Array([int(q), r])


def _pow(recv: Any, *args: Any) -> Any:
    """Ruby ``Integer#pow(exp[, mod])``."""
    return pow(recv, *args)


def _finite(recv: Any) -> bool:
    """Ruby ``Float#finite?``."""
    import math

    return math.isfinite(float(recv))


def _nan(recv: Any) -> bool:
    """Ruby ``Float#nan?``."""
    import math

    return math.isnan(float(recv))


def _step(recv: Any, *args: Any) -> Any:
    """Ruby ``Numeric#step(limit, step=1)`` and ``Range#step(step=1)``."""
    from ..core.block_iter import BreakFromBlock, NextFromBlock
    from .array import Array

    pos = list(args)
    block = pos.pop() if pos and callable(pos[-1]) else None
    if isinstance(recv, range):
        s = int(pos[0]) if pos else 1
        items = list(range(recv.start, recv.stop, s))
    else:
        limit = pos[0] if pos else recv
        s = pos[1] if len(pos) > 1 else 1
        items = []
        cur = recv
        if s > 0:
            while cur <= limit:
                items.append(cur)
                cur += s
        elif s < 0:
            while cur >= limit:
                items.append(cur)
                cur += s
    if block is not None:
        try:
            for x in items:
                try:
                    block(x)
                except NextFromBlock:
                    continue
        except BreakFromBlock as e:
            return e.value
        return recv
    return Array(items)


def _to_a(recv: Any) -> Any:
    """Ruby ``to_a`` — dispatch to ``recv.to_a()`` or convert range/iterable to Array."""
    if isinstance(recv, range):
        from .array import Array

        return Array(list(recv))
    m = getattr(recv, "to_a", None)
    if callable(m):
        return m()
    from .array import Array

    if recv is None:
        return Array()
    return Array(list(recv))



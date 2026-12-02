"""Pure Ruby Kernel/Enumerable helper functions exposed to the shared namespace.

These are injected into the script namespace by ``main.py`` and called by
transpiled code. ``RE_MATCH`` implements Ruby's ``=~``, ``_rescue`` implements
``rescue`` modifier expressions, ``_aset`` implements Ruby subscript assignment
with auto-extending lists."""

from __future__ import annotations

import re
from collections import UserString
from collections.abc import Callable, Iterable
from typing import Any

import ast as _ast

from ..core.block_iter import BreakFromBlock, NextFromBlock
from ._globals import g


class RubyRegexp:
    """Ruby ``Regexp`` wrapper around Python ``re.Pattern``.

    Provides Ruby ``Regexp#match``, ``match?``, ``source``, and ``===`` while
    delegating Python ``re.Pattern`` methods (``search``, ``sub``, ``split``,
    ``findall``, ``finditer``, ``pattern``, ``flags``) to the underlying
    compiled pattern.
    """

    def __init__(self, pattern: re.Pattern) -> None:
        self._pattern = pattern

    def __call__(self, *a: Any, **k: Any) -> "RubyRegexp":
        return self

    @property
    def pattern(self) -> str:
        return self._pattern.pattern

    @property
    def flags(self) -> int:
        return self._pattern.flags

    def search(self, string: Any, *args: Any) -> Any:
        if string is None:
            return None
        return self._pattern.search(str(string), *args)

    def sub(self, repl: Any, string: Any, count: int = 0) -> str:
        return self._pattern.sub(repl, str(string), count=count)

    def split(self, string: Any, maxsplit: int = 0) -> list[str]:
        return self._pattern.split(str(string), maxsplit=maxsplit)

    def finditer(self, string: Any, *args: Any) -> Any:
        return self._pattern.finditer(str(string), *args)

    def findall(self, string: Any, *args: Any) -> list[Any]:
        return self._pattern.findall(str(string), *args)

    def match(self, string: Any, pos: int = 0) -> Any:
        """Ruby ``Regexp#match(str[, pos])`` — search anywhere in *str*, set ``$1..$N``."""
        if string is None:
            return None
        s = str(string)
        m = self._pattern.search(s, int(pos))
        if m:
            for i, grp in enumerate(m.groups()):
                setattr(g, f"group_{i + 1}", grp)
            return m
        return None

    def match_is(self, string: Any, pos: int = 0) -> bool:
        """Ruby ``Regexp#match?(str[, pos])`` — boolean match test."""
        if string is None:
            return False
        return self._pattern.search(str(string), int(pos)) is not None

    def source(self) -> Any:
        """Ruby ``Regexp#source`` — pattern source string."""
        from .string import RubyString

        return RubyString(self._pattern.pattern)

    def __getattr__(self, name: str) -> Any:
        from .metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __repr__(self) -> str:
        return f"/{self._pattern.pattern}/"


_REGEX_TYPES = (re.Pattern, RubyRegexp)


def RE_MATCH(a: Any, b: Any) -> int | None:
    """Ruby ``=~`` operator — regex search, sets ``$~`` capture groups on ``g``.

    Handles both ``string =~ /regex/`` and ``/regex/ =~ string``.
    Returns the match start index, or ``None`` if no match. Capture groups are
    stored as ``g.group_1``, ``g.group_2``, etc. (matching Ruby's ``$1``, ``$2``).
    """
    if a is None or b is None:
        return None
    if isinstance(b, _REGEX_TYPES):
        rx, target = b, str(a)
    elif isinstance(a, _REGEX_TYPES):
        rx, target = a, str(b)
    else:
        rx, target = re.compile(str(a)), str(b)
    match = rx.search(target)
    for k in range(1, 10):
        setattr(g, f"group_{k}", None)
    if match:
        from .string import RubyString

        for i, group in enumerate(match.groups()):
            setattr(g, f"group_{i + 1}", RubyString(group) if group is not None else None)
        return match.start()
    return None


_POS_SPRINTF_RE = re.compile(r"%(\d+)\$([-+ #0]*\d*(?:\.\d+)?[diouxXeEfFgGaAcsp])")


def sprintf(fmt: Any, *args: Any) -> Any:
    """Ruby ``sprintf`` — C-style string formatting returning a ``RubyString``.

    Supports POSIX positional specifiers (``%4$3d``, ``%3$02d``) and ignores
    extra trailing arguments when *fmt* has fewer placeholders than *args*.
    """
    from .string import RubyString

    fmt_s = str(fmt)
    if "$" in fmt_s and _POS_SPRINTF_RE.search(fmt_s):
        picked: list[Any] = []

        def _repl_pos(m: re.Match) -> str:
            idx = int(m.group(1)) - 1
            picked.append(args[idx] if 0 <= idx < len(args) else 0)
            return "%" + m.group(2)

        rewritten = _POS_SPRINTF_RE.sub(_repl_pos, fmt_s)
        try:
            return RubyString(rewritten % tuple(picked))
        except Exception:
            return RubyString(fmt_s)

    for end in range(len(args), -1, -1):
        try:
            return RubyString(fmt_s % args[:end])
        except TypeError as e:
            if "not all arguments converted" in str(e) and end > 0:
                continue
            break
        except Exception:
            break
    return RubyString(fmt_s)


def loop(func: Callable[[], Any]) -> None:
    """Ruby ``loop`` — call *func* repeatedly until ``break`` raises BreakFromBlock.

    ``break`` (BreakFromBlock) exits the loop; ``next`` (NextFromBlock) skips to
    the next iteration. Any other exception is logged with a full traceback to
    ``crash.log`` and re-raised so the engine crash handler can report it
    instead of silently swallowing the error (which produced a blackscreen)."""
    while True:
        try:
            func()
        except BreakFromBlock:
            break
        except NextFromBlock:
            continue


def each(obj: Iterable[Any] | None, func: Callable[..., Any]) -> None:
    """Ruby ``each`` — iterate *obj* calling *func*(item), with break/next support.

    For Hash/dict, calls *func*(key, value) (Ruby ``Hash#each`` yields a 2-array).
    ``NextFromBlock`` skips to the next item; ``BreakFromBlock`` stops the loop.
    ``None`` obj is a no-op.
    """
    if obj is None:
        return
    try:
        if isinstance(obj, dict):
            for key, value in obj.items():
                try:
                    func(key, value)
                except NextFromBlock:
                    continue
        else:
            for item in obj:
                try:
                    func(item)
                except NextFromBlock:
                    continue
    except BreakFromBlock:
        pass


def _rescue(fn: Callable[[], Any], default_fn: Callable[[], Any] | None = None) -> Any:
    """Ruby ``expr rescue default`` — call *fn*(), call *default_fn*() on exception.

    Both *fn* and *default_fn* are lazy (callables) so side effects in the
    default (e.g. ``next``/``break`` which raise block-control exceptions)
    only fire when the body actually raises.

    ``NextFromBlock`` / ``BreakFromBlock`` are re-raised, not caught — they
    are block control-flow, not Ruby exceptions, and must propagate through
    ``rescue`` modifiers.
    """
    try:
        return fn()
    except (NextFromBlock, BreakFromBlock):
        raise
    except Exception:
        return default_fn() if default_fn is not None else None


def _next_block(value: Any = None) -> Any:
    """Raise :class:`NextFromBlock` for ``next`` used in expression position.

    ``next`` inside a block compiles to ``raise NextFromBlock(value)`` as a
    statement. But when ``next`` appears in an expression context (ternary
    branch, ``rescue`` modifier body/default, etc.) it can't be a ``raise``
    statement — so it calls this helper instead.
    """
    raise NextFromBlock(value)


def _break_block(value: Any = None) -> Any:
    """Raise :class:`BreakFromBlock` for ``break`` used in expression position.

    See :func:`_next_block` for rationale.
    """
    raise BreakFromBlock(value)


def _ruby_slice(start: Any, end: Any, inclusive: bool = True) -> slice:
    """Build a Python ``slice`` from a Ruby range subscript ``obj[a..b]`` / ``obj[a...b]``."""
    if not inclusive:
        return slice(start, end)
    if end == -1:
        return slice(start, None)
    return slice(start, end + 1)


def _aget(obj: Any, idx: Any) -> Any:
    """Ruby subscript read ``obj[idx]`` — supports ``Integer#[nth]`` bit access."""
    if type(obj) is int:
        n = int(idx)
        return 0 if n < 0 else (obj >> n) & 1
    return obj[idx]


def _aset(obj: list | dict, idx: Any, value: Any) -> Any:
    """Ruby-style subscript assignment: auto-extends lists, passes through dicts.

    Ruby arrays auto-extend when you assign past the end (filling with nil).
    Python lists raise IndexError. This helper bridges that gap.
    """
    if isinstance(obj, list) and isinstance(idx, int):
        while len(obj) <= idx:
            obj.append(None)
        obj[idx] = value
    else:
        obj[idx] = value
    return value


# Maps Ruby operator symbols to Python binary operator functions.
import operator as _operator

_AUG_OPS: dict[str, Callable[[Any, Any], Any]] = {
    "+": _operator.add,
    "-": _operator.sub,
    "*": _operator.mul,
    "%": _operator.mod,
    "**": _operator.pow,
    "|": _operator.or_,
    "&": _operator.and_,
    "^": _operator.xor,
    "<<": _operator.lshift,
    ">>": _operator.rshift,
}


def _augassign_attr(obj: Any, attr: str, op: str, value: Any) -> Any:
    """Augmented assignment on an attribute, as an expression (returns new value)."""
    current = getattr(obj, attr, None)
    if op == "||":
        if _ruby_truthy(current):
            return current
        new = value() if callable(value) and getattr(value, "_is_lazy_rhs", False) else value
        setattr(obj, attr, new)
        return new
    if op == "&&":
        if not _ruby_truthy(current):
            return current
        new = value() if callable(value) and getattr(value, "_is_lazy_rhs", False) else value
        setattr(obj, attr, new)
        return new
    if op == "/":
        new = _ruby_div(current, value)
    else:
        new = _AUG_OPS.get(op, _operator.add)(current, value)
    setattr(obj, attr, new)
    return new


def _register_scoped(
    chain: list[str], cls: type, *, caller_globals: dict[str, Any] | None = None
) -> None:
    """Register a scoped class/module (``A::B::C``) into its nested namespace."""
    if len(chain) < 2:
        return
    import sys
    from .metaprogramming import (
        RubyObject,
        _OBJECT_INCLUDED_MODULES,
        _reopen_class,
    )

    if caller_globals is None:
        caller_globals = sys._getframe(1).f_globals
    obj: Any = caller_globals.get(chain[0])
    if obj is None:
        obj = type(chain[0], (RubyObject,), {})
        caller_globals[chain[0]] = obj
    for name in chain[1:-1]:
        inner = getattr(obj, name, None)
        if inner is None:
            inner = type(name, (RubyObject,), {})
            setattr(obj, name, inner)
        obj = inner
    leaf_name = chain[-1]
    existing = obj.__dict__.get(leaf_name) if isinstance(obj, type) else getattr(obj, leaf_name, None)
    if isinstance(existing, type) and existing is not cls:
        # Merge newly defined attributes/methods onto the pre-existing nested class/module
        cls.__name__ = existing.__name__
        merged = _reopen_class(cls, existing)
        setattr(obj, leaf_name, merged)
        caller_globals["__".join(chain)] = merged
        final_cls = merged
    else:
        setattr(obj, leaf_name, cls)
        final_cls = cls
    # If the parent module was included into Object (e.g. `Object.__send__(:include, BaseExModules)`),
    # publish the newly defined constant into RubyObject and top-level globals.
    if obj in _OBJECT_INCLUDED_MODULES:
        if not hasattr(RubyObject, leaf_name):
            type.__setattr__(RubyObject, leaf_name, final_cls)
        caller_globals[leaf_name] = final_cls


def _self_ref(class_name: str) -> Any:
    """Resolve ``self`` at class/module body level to the live class being defined.

    Ruby's ``self`` in a class/module body is the class itself, even on the first
    opening before the ``class`` block finishes. When reopening an existing class,
    return it (synced with any newly defined class-body entries). On a first
    opening, create a live stub class synced with ``f_locals``, store it as
    ``_self_ref_stub`` so ``_reopen_class`` merges into it in-place, and bind it
    in globals / scoped namespaces so ``eval("Mod::Const")`` and
    ``Object.__send__(:include, self)`` see the real module immediately.
    """
    import sys
    from .metaprogramming import RubyObject

    frame = sys._getframe(1)
    g = frame.f_globals
    loc = frame.f_locals

    def _sync_locals(target: type) -> None:
        for k, v in list(loc.items()):
            if (
                not k.startswith("__")
                and not k.startswith("_base_")
                and k != "_self_ref_stub"
            ):
                if k not in target.__dict__:
                    try:
                        type.__setattr__(target, k, v)
                    except TypeError:
                        pass

    stub = loc.get("_self_ref_stub")
    if isinstance(stub, type):
        _sync_locals(stub)
        return stub

    existing = g.get(class_name)
    if isinstance(existing, type):
        _sync_locals(existing)
        return existing

    base = loc.get(f"_base_{class_name}", g.get(f"_base_{class_name}", RubyObject))
    if not isinstance(base, type):
        base = RubyObject
    stub = type(class_name, (base,), {})
    loc["_self_ref_stub"] = stub
    g[class_name] = stub
    if "__" in class_name:
        _register_scoped(class_name.split("__"), stub, caller_globals=g)
    _sync_locals(stub)
    return stub


import os as _os
import random as _random

_initial_seed: int = int.from_bytes(_os.urandom(4), "big")
_seed: int = _initial_seed
_random.seed(_initial_seed)


def get_initial_seed() -> int:
    """Return the initial RNG seed used for this session."""
    return _initial_seed


def set_initial_seed(seed: int) -> None:
    """Set and apply the initial RNG seed for deterministic replay."""
    global _initial_seed, _seed
    _initial_seed = int(seed)
    _seed = _initial_seed
    _random.seed(_initial_seed)


def rand(max: Any = None) -> Any:
    """Ruby ``Kernel#rand``.

    - ``rand()`` → float in [0.0, 1.0)
    - ``rand(n)`` → integer in [0, n) if n is an integer
    - ``rand(f)`` → float in [0.0, f) if f is a float
    """
    if max is None:
        return _random.random()
    if isinstance(max, float):
        return _random.uniform(0, max)
    n = int(max)
    if n <= 0:
        return _random.random()
    return _random.randint(0, n - 1)


def srand(seed: int = 0) -> int:
    """Ruby ``Kernel#srand`` — seed the RNG, return the previous seed."""
    global _seed
    old = _seed
    _seed = int(seed)
    _random.seed(_seed)
    return old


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


def _defined(value: Any) -> str | None:
    """Ruby ``defined?`` — return a truthy string if the expression is defined.

    The transpiler passes a zero-argument lambda that evaluates the expression.
    We call it; if it raises (NameError, AttributeError, etc.), the expression
    is not defined and we return ``None``. If it succeeds, we return a truthy
    string (Ruby returns ``"expression"``, ``"method"``, etc. — only truthiness
    matters).
    """
    try:
        result = value()
    except Exception:
        return None
    return "expression" if result is not None else None


def _re_compile(pattern: str, flags_str: str = "") -> Any:
    """Compile a regex pattern, falling back to the string on error.

    Ruby regex syntax differs from Python in edge cases (``\\e`` for ESC,
    ``^``/``$`` matching line boundaries by default, ``/m`` meaning DOTALL).
    If ``re.compile`` fails, return the pattern string so string methods can
    still use it as a literal search.
    """
    import re

    # Translate Ruby \e (ESC 0x1b) when not preceded by an escaped backslash
    pat = re.sub(r"(?<!\\)((?:\\\\)*)\\e", lambda m: m.group(1) + "\x1b", str(pattern))
    flags = re.MULTILINE
    if "i" in flags_str:
        flags |= re.IGNORECASE
    if "m" in flags_str:
        flags |= re.DOTALL
    if "x" in flags_str:
        flags |= re.VERBOSE
    try:
        return RubyRegexp(re.compile(pat, flags))
    except (re.error, Exception):
        return pat


def _const_get(mod: Any, name: str) -> Any:
    """Ruby ``Module#const_get`` — look up a constant by name.

    Searches the module/class itself, then its MRO, then the caller's globals
    (top-level constants). Ruby's ``const_get`` searches ancestors and
    ``Object`` (top-level).
    """
    import sys

    name = str(name)
    # Search the module/class and its base classes
    for cls in getattr(mod, "__mro__", [mod]):
        if name in getattr(cls, "__dict__", {}):
            return cls.__dict__[name]
    # Fall back to caller's globals (top-level namespace)
    frame = sys._getframe(1)
    if name in frame.f_globals:
        return frame.f_globals[name]
    raise AttributeError(f"constant {name!r} not found")


# Cache: Ruby source string -> compiled Python code object.
# Damage formulas, window criteria, and note-tag expressions are eval'd every
# frame / per-hit; transpiling the same string each call would be far too slow.
# The cache transpiles + compiles once, then reuses the code object.
_eval_cache: dict[str, tuple[str, Any]] = {}


TOPLEVEL_BINDING = object()


def ruby_eval(code: Any, *_args: Any) -> Any:
    """Ruby ``Kernel#eval`` — evaluate a Ruby string as code."""
    if code is None:
        return None
    import sys

    src = str(code)
    frame = sys._getframe(1)
    merged_locals: dict[str, Any] = dict(frame.f_locals)
    # If eval is called inside a Ruby block (_block_*), walk up to the enclosing
    # method frame on the same receiver so outer method locals (e.g. x, y) that
    # weren't captured as Python closure variables are visible to eval!
    if frame.f_code.co_name.startswith("_block_"):
        cur = frame.f_back
        self_obj = merged_locals.get("self")
        for _ in range(6):
            if cur is None:
                break
            if self_obj is not None and cur.f_locals.get("self") is self_obj:
                merged_locals = {**cur.f_locals, **merged_locals}
                if not cur.f_code.co_name.startswith("_block_"):
                    break
            cur = cur.f_back

    explicit_toplevel = bool(_args and _args[0] is TOPLEVEL_BINDING)
    has_self = ("self" in merged_locals) and not explicit_toplevel
    local_keys = frozenset(merged_locals.keys()) if has_self else frozenset()
    cache_key = (src, has_self, local_keys)

    entry = _eval_cache.get(cache_key)
    if entry is None:
        from engine.transpiler import SnakeOilTranspiler

        transpiler = SnakeOilTranspiler()
        if has_self:
            transpiler._context_stack.append("method")
            transpiler._local_scope.append(set(local_keys))
        body = transpiler.compile_to_body(src.encode())
        if len(body) == 1 and isinstance(body[0], _ast.Expr):
            compiled = compile(
                _ast.Expression(body=body[0].value), "<ruby_eval>", "eval"
            )
            entry = ("eval", compiled)
        else:
            mod = _ast.Module(body=body, type_ignores=[])
            _ast.fix_missing_locations(mod)
            compiled = compile(mod, "<ruby_eval>", "exec")
            entry = ("exec", compiled)
        _eval_cache[cache_key] = entry

    namespace = {**frame.f_globals, **merged_locals}

    kind, compiled = entry
    if kind == "eval":
        return eval(compiled, namespace)
    exec(compiled, namespace)
    return None


def p(*args: Any) -> Any:
    """Ruby ``Kernel#p`` — print inspect representation of each argument."""
    for a in args:
        print(repr(a))
    if not args:
        return None
    return args[0] if len(args) == 1 else list(args)


def puts(*args: Any) -> None:
    """Ruby ``Kernel#puts`` — print each argument followed by a newline."""
    if not args:
        print()
        return None
    for a in args:
        if isinstance(a, list):
            for x in a:
                puts(x)
        else:
            s = str(a)
            print(s if not s.endswith("\n") else s[:-1])
    return None


def proc(block: Any = None) -> Any:
    """Ruby ``Kernel#proc`` — convert a block into a callable Proc."""
    from .metaprogramming import _RubyMethod

    return _RubyMethod(block) if block is not None and not isinstance(block, _RubyMethod) else block


def caller(start: int = 1) -> Any:
    """Ruby ``Kernel#caller`` — return call stack as an Array of RubyStrings."""
    import traceback
    from .array import Array
    from .string import RubyString

    stack = traceback.extract_stack()[:-1]
    idx = max(0, int(start))
    frames = list(reversed(stack))[idx:]
    return Array([
        RubyString(f"{f.filename}:{f.lineno}:in `{f.name}'")
        for f in frames
    ])


def raise_(*args: Any) -> Any:
    """Ruby ``Kernel#raise`` — raise an exception.

    Forms (per ``.tmp/rgss/syntax05.html#L000313``):
    - ``raise`` — re-raise the current exception (``$!``), or raise
      ``RuntimeError`` if there is no active exception.
    - ``raise "message"`` — raise ``RuntimeError.new(message)``.
    - ``raise exception_object`` — re-raise the given exception object.
    - ``raise ExceptionClass`` — raise ``ExceptionClass.new()``.
    - ``raise ExceptionClass, "message"`` — raise ``ExceptionClass.new(message)``.
    - ``raise ExceptionClass, "message", backtrace`` — same (backtrace ignored).
    """
    import sys

    if not args:
        exc = sys.exc_info()[1]
        if exc is not None:
            raise exc
        raise RuntimeError("re-raise of exception with no active exception")

    first = args[0]

    if len(args) == 1:
        if isinstance(first, (str, UserString)):
            raise RuntimeError(str(first))
        if isinstance(first, BaseException):
            raise first
        if isinstance(first, type) and issubclass(first, BaseException):
            raise first()
        raise TypeError("exception class/object expected")

    # 2+ args: raise(ExceptionClass, message [, backtrace])
    exc_class = first
    message = args[1]
    if isinstance(exc_class, type) and issubclass(exc_class, BaseException):
        raise exc_class(message)
    if isinstance(exc_class, BaseException):
        # Already-instantiated exception with extra args — just re-raise.
        raise exc_class
    raise TypeError("exception class/object expected")

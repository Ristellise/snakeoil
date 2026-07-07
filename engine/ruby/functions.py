"""Pure Ruby Kernel/Enumerable helper functions exposed to the shared namespace.

These are injected into the script namespace by ``main.py`` and called by
transpiled code. ``RE_MATCH`` implements Ruby's ``=~``, ``_rescue`` implements
``rescue`` modifier expressions, ``_aset`` implements Ruby subscript assignment
with auto-extending lists."""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable
from typing import Any

from ..core.block_iter import BreakFromBlock, NextFromBlock
from ._globals import g


def RE_MATCH(pattern: str, string: str | None) -> int | None:
    """Ruby ``=~`` operator — regex search, sets ``$~`` capture groups on ``g``.

    Returns the match start index, or ``None`` if no match. Capture groups are
    stored as ``g.group_1``, ``g.group_2``, etc. (matching Ruby's ``$1``, ``$2``).
    """
    if string is None:
        return None
    match = re.search(str(pattern), str(string))
    if match:
        for i, group in enumerate(match.groups()):
            setattr(g, f"group_{i + 1}", group)
        return match.start()
    return None


def sprintf(fmt: str, *args: Any) -> str:
    """Ruby ``sprintf`` — C-style string formatting. Falls back to str(fmt) on error."""
    try:
        return fmt % args
    except Exception:
        return str(fmt)


def loop(func: Callable[[], Any]) -> None:
    """Ruby ``loop`` — call *func* repeatedly until it returns ``"break"`` or raises."""
    while True:
        try:
            if func() == "break":
                break
        except Exception as e:
            print(f"Loop error: {e}")
            break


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


def _rescue(fn: Callable[[], Any], default: Any = None) -> Any:
    """Ruby ``expr rescue default`` — call *fn*(), return *default* on exception."""
    try:
        return fn()
    except Exception:
        return default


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
    "/": _operator.truediv,
    "%": _operator.mod,
    "**": _operator.pow,
    "|": _operator.or_,
    "&": _operator.and_,
    "^": _operator.xor,
    "<<": _operator.lshift,
    ">>": _operator.rshift,
}


def _augassign_attr(obj: Any, attr: str, op: str, value: Any) -> Any:
    """Augmented assignment on an attribute, as an expression (returns new value).

    Ruby ``@x += 1`` is an expression. Python ``self.x += 1`` is a statement.
    This helper does ``obj.attr op= value`` and returns the new value, so it can
    be used inside ``if`` conditions, method arguments, etc.
    """
    current = getattr(obj, attr)
    new = _AUG_OPS.get(op, _operator.add)(current, value)
    setattr(obj, attr, new)
    return new


def _register_scoped(chain: list[str], cls: type) -> None:
    """Register a scoped class (``A::B::C``) into its nested namespace.

    After defining the flat-name class ``A__B__C``, this walks the scope chain
    and sets ``A.B.C = cls`` so that ``A.B.C`` references resolve at runtime.
    Creates intermediate modules/classes as empty placeholders if missing.
    """
    if len(chain) < 2:
        return
    # Use the caller's globals (the shared namespace), not this module's.
    import sys

    caller_globals = sys._getframe(1).f_globals
    # Walk the chain, creating/getting each level, setting the class at the end.
    obj: Any = caller_globals.get(chain[0])
    if obj is None:
        # Create a placeholder class for the top-level scope if missing
        obj = type(chain[0], (), {})
        caller_globals[chain[0]] = obj
    for name in chain[1:-1]:
        inner = getattr(obj, name, None)
        if inner is None:
            inner = type(name, (), {})
            setattr(obj, name, inner)
        obj = inner
    setattr(obj, chain[-1], cls)


def _self_ref(class_name: str) -> Any:
    """Resolve ``self`` at class body level to the class being defined.

    Ruby's ``self`` in a class body is the class itself. Python doesn't bind
    the class until after the body executes, and ``_base_ClassName`` (the
    previous opening) may not be in scope for nested classes. This helper
    looks up the class or its base in the caller's globals, falling back to
    ``object``. The value may be wrong for the first opening (returns the base
    or ``object`` instead of the new class), but prevents NameError crashes.
    """
    import sys

    g = sys._getframe(1).f_globals
    return g.get(class_name, g.get(f"_base_{class_name}", object))


import random as _random

_seed: int = 0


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
    """
    return value is not None and value is not False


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

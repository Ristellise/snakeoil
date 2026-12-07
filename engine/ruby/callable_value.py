"""Canonical ``_make_callable`` wrapper for Ruby attribute/property reads.

In Ruby, method calls and attribute reads share identical syntax (``obj.x``),
so the SnakeOil transpiler emits ``obj.x()`` for reads while unquoted attribute
access (e.g. inside ``attr_reader`` or Python internals) may omit ``()``.

``_make_callable(value)`` wraps a non-callable value so ``value()`` evaluates
to the underlying value while preserving native operations (``+``, ``==``,
``[]``, ``len()``, etc.), Ruby convenience methods (``zero?``, ``nil?``,
``to_i``, ``to_s``), and clean ``pickle`` / ``Marshal`` serialization via
``__reduce__``.
"""

from __future__ import annotations

import types
from typing import Any


class _RubyMethodMixin:
    """Mixin adding common Ruby methods to ``_make_callable`` dynamic subclasses."""

    def zero(self) -> bool:
        return self == 0

    def nil(self) -> bool:
        return False

    def to_i(self) -> int:
        return int(self)  # type: ignore[arg-type]

    def to_f(self) -> float:
        return float(self)  # type: ignore[arg-type]

    def to_s(self) -> Any:
        from .string import RubyString

        return RubyString(str(self))

    def to_a(self) -> list[Any]:
        return [self]

    def next(self) -> Any:
        return self + 1  # type: ignore[operator]

    def pred(self) -> Any:
        return self - 1  # type: ignore[operator]

    def abs(self) -> Any:
        return abs(self)  # type: ignore[arg-type]

    def inspect(self) -> Any:
        from .string import RubyString

        return RubyString(repr(self))

    def is_a(self, cls: type) -> bool:
        return isinstance(self, cls)

    def kind_of(self, cls: type) -> bool:
        return isinstance(self, cls)

    def instance_of(self, cls: type) -> bool:
        return type(self) in (cls,) or any(b is cls for b in type(self).__bases__)

    def respond_to(self, name: str) -> bool:
        return hasattr(self, name)


def _return_none() -> None:
    return None


class _CallableNoneType:
    """Callable ``None`` proxy: ``_CallableNone()`` returns ``None``."""

    def __bool__(self) -> bool:
        return False

    def __eq__(self, other: object) -> bool:
        return other is None or isinstance(other, _CallableNoneType)

    def __ne__(self, other: object) -> bool:
        return not (other is None or isinstance(other, _CallableNoneType))

    def __hash__(self) -> int:
        return hash(None)

    def __repr__(self) -> str:
        return "None"

    def __str__(self) -> str:
        return ""

    def __call__(self, *a: Any, **k: Any) -> None:
        return None

    def __reduce__(self) -> tuple[Any, tuple[()]]:
        return (_return_none, ())

    def __getattr__(self, name: str) -> Any:
        from .metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def zero(self) -> bool:
        return False

    def nil(self) -> bool:
        return True

    def to_i(self) -> int:
        return 0

    def to_s(self) -> Any:
        from .string import RubyString

        return RubyString("")

    def to_a(self) -> list[Any]:
        return []

    def to_f(self) -> float:
        return 0.0

    def inspect(self) -> Any:
        from .string import RubyString

        return RubyString("nil")

    def class_(self) -> type:
        return type(None)

    def is_a(self, cls: type) -> bool:
        return cls is type(None)

    def kind_of(self, cls: type) -> bool:
        return cls is type(None)

    def instance_of(self, cls: type) -> bool:
        return cls is type(None)

    def respond_to(self, name: str) -> bool:
        return False


_CallableNone = _CallableNoneType()


class _CallableBool:
    """Callable ``bool`` proxy (``bool`` cannot be subclassed in Python)."""

    __slots__ = ("_value",)

    def __init__(self, value: Any) -> None:
        self._value = bool(value)

    def __call__(self, *a: Any, **k: Any) -> bool:
        return self._value

    def __reduce__(self) -> tuple[Any, tuple[bool]]:
        return (bool, (self._value,))

    def __getattr__(self, name: str) -> Any:
        from .metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __bool__(self) -> bool:
        return self._value

    def __eq__(self, other: Any) -> bool:
        if isinstance(other, _CallableBool):
            return self._value == other._value
        return self._value == other

    def __ne__(self, other: Any) -> bool:
        if isinstance(other, _CallableBool):
            return self._value != other._value
        return self._value != other

    def __xor__(self, other: Any) -> bool:
        return self._value ^ bool(other)

    def __rxor__(self, other: Any) -> bool:
        return bool(other) ^ self._value

    def __and__(self, other: Any) -> Any:
        return self._value and other

    def __rand__(self, other: Any) -> Any:
        return other and self._value

    def __or__(self, other: Any) -> Any:
        return self._value or other

    def __ror__(self, other: Any) -> Any:
        return other or self._value

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return repr(self._value)

    def __int__(self) -> int:
        return int(self._value)

    def zero(self) -> bool:
        return not self._value

    def nil(self) -> bool:
        return False

    def to_i(self) -> int:
        return int(self._value)

    def to_s(self) -> Any:
        from .string import RubyString

        return RubyString("true" if self._value else "false")

    def inspect(self) -> Any:
        return self.to_s()

    def is_a(self, cls: type) -> bool:
        return cls is bool

    def kind_of(self, cls: type) -> bool:
        return cls is bool

    def instance_of(self, cls: type) -> bool:
        return cls is bool

    def respond_to(self, name: str) -> bool:
        return hasattr(self, name)


_callable_class_cache: dict[type, type] = {}


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable value so ``value()`` returns *value*."""
    if callable(value):
        from .metaprogramming import _RubyMethod

        if isinstance(value, (_RubyMethod, types.FunctionType, types.MethodType)):
            return lambda *a, _v=value, **k: _v
        return value
    base = type(value)
    if base is type(None):
        return _CallableNone
    if base is bool:
        return _CallableBool(value)
    cls = _callable_class_cache.get(base)
    if cls is None:
        try:
            cls = type(
                "_C",
                (base, _RubyMethodMixin),
                {
                    "__call__": lambda self, *a, _b=base, **k: _b(self),
                    "__reduce__": lambda self, _b=base: (_b, (_b(self),)),
                },
            )
            _callable_class_cache[base] = cls
        except (TypeError, ValueError):
            return _CallableNone if value is None else value
    try:
        return cls(value)
    except (TypeError, ValueError):
        return _CallableNone if value is None else value

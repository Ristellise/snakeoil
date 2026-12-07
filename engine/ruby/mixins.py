"""Ruby standard mixins and value-struct builder: ``Enumerable``, ``Comparable``, ``Kernel``, ``Singleton``, ``Struct``."""

from __future__ import annotations

from typing import Any

from .eval_ops import _is_block


class Enumerable:
    """Ruby ``Enumerable`` mixin — delegates collection methods to ``Array`` via ``self.each``."""

    def _to_array(self) -> Any:
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        from .array import Array

        acc: list[Any] = []

        def _collect(*items: Any) -> None:
            acc.append(items[0] if len(items) == 1 else Array(items))

        try:
            self.each(_collect)  # type: ignore[attr-defined]
        except BreakFromBlock:
            pass
        except NextFromBlock:
            pass
        return Array(acc)

    def to_a(self) -> Any:
        return self._to_array()

    entries = to_a

    def map(self, block: Any = None) -> Any:
        return self._to_array().map(block)

    collect = map

    def select(self, block: Any = None) -> Any:
        return self._to_array().select(block)

    find_all = select

    def reject(self, block: Any = None) -> Any:
        return self._to_array().reject(block)

    def find(self, *args: Any) -> Any:
        block = args[-1] if args and _is_block(args[-1]) else None
        res = self._to_array().find(block)
        if res is None and len(args) >= 2 and _is_block(args[0]):
            return args[0]()
        return res

    detect = find

    def any_is(self, block: Any = None) -> bool:
        return self._to_array().any_is(block)

    any = any_is

    def all_is(self, block: Any = None) -> bool:
        return self._to_array().all_is(block)

    all = all_is

    def none_is(self, block: Any = None) -> bool:
        return self._to_array().none_is(block)

    none = none_is

    def one_is(self, block: Any = None) -> bool:
        return self._to_array().one_is(block)

    one = one_is

    def include_is(self, val: Any) -> bool:
        return self._to_array().include_is(val)

    include = include_is
    member_is = include_is
    member = include_is

    def count(self, *args: Any) -> int:
        return self._to_array().count(*args)

    def inject(self, *args: Any) -> Any:
        return self._to_array().inject(*args)

    reduce = inject

    def min(self, block: Any = None) -> Any:
        return self._to_array().min(block)

    def max(self, block: Any = None) -> Any:
        return self._to_array().max(block)

    def min_by(self, block: Any = None) -> Any:
        return self._to_array().min_by(block)

    def max_by(self, block: Any = None) -> Any:
        return self._to_array().max_by(block)

    def sort(self, block: Any = None) -> Any:
        return self._to_array().sort(block)

    def sort_by(self, block: Any = None) -> Any:
        return self._to_array().sort_by(block)

    def first(self, *args: Any) -> Any:
        return self._to_array().first(*args)

    def take(self, n: int) -> Any:
        return self._to_array().take(n)

    def drop(self, n: int) -> Any:
        return self._to_array().drop(n)

    def each_with_index(self, block: Any = None) -> Any:
        self._to_array().each_with_index(block)
        return self

    def flat_map(self, block: Any = None) -> Any:
        return self._to_array().flat_map(block)

    collect_concat = flat_map

    def group_by(self, block: Any = None) -> Any:
        return self._to_array().group_by(block)

    def partition(self, block: Any = None) -> Any:
        return self._to_array().partition(block)

    def zip(self, *others: Any) -> Any:
        return self._to_array().zip(*others)


class Comparable:
    """Ruby ``Comparable`` mixin — provides ``<``, ``<=``, ``==``, ``>=``, ``>``, ``between?`` via ``<=>``."""

    def __lt__(self, other: Any) -> bool:
        from .functions import _cmp

        c = _cmp(self, other)
        return c is not None and c < 0

    def __le__(self, other: Any) -> bool:
        from .functions import _cmp

        c = _cmp(self, other)
        return c is not None and c <= 0

    def __gt__(self, other: Any) -> bool:
        from .functions import _cmp

        c = _cmp(self, other)
        return c is not None and c > 0

    def __ge__(self, other: Any) -> bool:
        from .functions import _cmp

        c = _cmp(self, other)
        return c is not None and c >= 0

    def __eq__(self, other: object) -> bool:
        from .functions import _cmp

        c = _cmp(self, other)
        return c == 0

    def between_is(self, low: Any, high: Any) -> bool:
        return self >= low and self <= high

    between = between_is


class Kernel:
    """Placeholder for Ruby ``Kernel`` module."""



class Singleton:
    """Placeholder for Ruby ``Singleton`` module (no-op)."""



def Struct(*fields: str) -> type:
    """Ruby ``Struct.new(:a, :b)`` → a class with ``a``, ``b`` read/write accessors.

    Instances accept positional args in order; missing args default to ``None``.

    Members are stored in ``_data`` and exposed so that BOTH ``info.params``
    (Ruby method call, transpiled to ``info.params()``) and ``info.params = x``
    work: ``__getattr__`` returns a zero-arg callable yielding the value (so
    ``info.params()`` returns the value), and ``__setattr__`` stores the value.
    """

    class _StructInstance:
        __slots__ = ("_data",)

        def __init__(self, *args: Any) -> None:
            object.__setattr__(self, "_data", {})
            for i, f in enumerate(fields):
                self._data[f] = args[i] if i < len(args) else None

        def __getattr__(self, name: str) -> Any:
            if name in self._data:
                v = self._data[name]
                return lambda: v
            raise AttributeError(name)

        def __setattr__(self, name: str, value: Any) -> None:
            if name in fields:
                self._data[name] = value
            else:
                object.__setattr__(self, name, value)

        def __repr__(self) -> str:
            return "(" + ", ".join(f"{f}={self._data[f]!r}" for f in fields) + ")"

    return _StructInstance

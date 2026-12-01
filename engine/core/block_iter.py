"""Ruby block control-flow exceptions and iterators.

Ruby blocks compile to nested Python functions, so ``break``/``next`` inside a
block can't use Python's ``break``/``continue`` (they can't cross the function
call boundary). Instead, the transpiler emits ``raise BreakFromBlock()`` /
``raise NextFromBlock()``, and every ``each`` implementation catches both.

* ``NextFromBlock`` — caught by the inner loop, continues to the next item.
* ``BreakFromBlock`` — caught by the outer loop, stops iteration entirely."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any


class BreakFromBlock(Exception):
    """Raised by ``break`` inside a Ruby block to exit the block's iterator."""

    def __init__(self, value: Any = None) -> None:
        self.value = value


class NextFromBlock(Exception):
    """Raised by ``next`` inside a Ruby block to skip to the next iteration.

    ``next value`` carries ``value`` as the block's result for iterators that
    use it (``select``, ``map``, ``find``, ``any?`` …). ``next`` with no value
    yields ``None`` (Ruby ``nil``)."""

    def __init__(self, value: Any = None) -> None:
        self.value = value


class ReturnFromBlock(Exception):
    """Raised by ``return`` inside a Ruby block to return from the enclosing method.

    Ruby ``return`` in a block exits the entire enclosing *method* (past the
    iterator), not just the block. Since blocks compile to nested functions, a
    plain Python ``return`` would only exit the block function (like ``next``).
    The transpiler emits ``raise ReturnFromBlock(value)`` instead; it
    propagates past iterators (``each``/``loop``/``map``/… only catch
    ``BreakFromBlock``/``NextFromBlock``) up to the method boundary, which
    catches it and performs the real ``return``.

    Extends ``Exception`` (not ``StandardError``), matching ``Break``/``Next`` —
    so a bare Ruby ``rescue`` (→ ``except Exception``) won't swallow it."""

    def __init__(self, value: Any = None) -> None:
        self.value = value


def each(obj: Iterable[Any] | None, func: Callable[..., Any]) -> None:
    """Ruby-style ``each`` iterator with break/next support.

    For Hash/dict, calls ``func(key, value)`` (Ruby ``Hash#each`` yields a pair).
    Otherwise calls ``func(item)`` for each item. ``NextFromBlock`` skips to
    the next item; ``BreakFromBlock`` stops the loop. ``None`` obj is a no-op.

    Objects without ``__iter__`` on their type (e.g. ``Game_Followers``, which
    is a ``RubyObject`` with a custom ``each`` method) can't be iterated by
    ``for x in obj:`` — Python falls back to the ``__getitem__`` protocol, and
    Ruby ``__getitem__`` returns ``nil`` out-of-bounds instead of raising
    ``IndexError``, so the loop never terminates. Delegate to the object's own
    Ruby ``each`` method in that case (Ruby ``each`` is always method dispatch).
    """
    if obj is None:
        return
    if not hasattr(type(obj), "__iter__"):
        each_method = getattr(obj, "each", None)
        if callable(each_method):
            return each_method(func)
    try:
        if isinstance(obj, dict):
            for key, value in obj.items():
                try:
                    func(key, value)
                except NextFromBlock:
                    continue  # `next` was called — skip to next iteration
        else:
            for x in obj:
                try:
                    func(x)
                except NextFromBlock:
                    continue  # `next` was called — skip to next iteration
    except BreakFromBlock:
        pass  # `break` was called — exit the loop


def times(n: int, func: Callable[[int], Any] | None = None) -> Any:
    """Ruby ``Integer#times`` — calls ``func(i)`` for i in 0..n-1, or returns an Array enumerator if no block."""
    if func is None:
        from ..ruby.array import Array

        return Array(range(int(n)))
    return each(range(int(n)), func)


def upto(start: int, end: int, func: Callable[[int], Any] | None = None) -> Any:
    """Ruby ``Integer#upto`` — calls ``func(i)`` for i in start..end (inclusive), or returns an Array enumerator."""
    if func is None:
        from ..ruby.array import Array

        return Array(range(int(start), int(end) + 1))
    return each(range(int(start), int(end) + 1), func)


def downto(start: int, end: int, func: Callable[[int], Any] | None = None) -> Any:
    """Ruby ``Integer#downto`` — calls ``func(i)`` for i in start..end (descending), or returns an Array enumerator."""
    if func is None:
        from ..ruby.array import Array

        return Array(range(int(start), int(end) - 1, -1))
    return each(range(int(start), int(end) - 1, -1), func)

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
    """Raised by ``next`` inside a Ruby block to skip to the next iteration."""


def each(obj: Iterable[Any] | None, func: Callable[..., Any]) -> None:
    """Ruby-style ``each`` iterator with break/next support.

    For Hash/dict, calls ``func(key, value)`` (Ruby ``Hash#each`` yields a pair).
    Otherwise calls ``func(item)`` for each item. ``NextFromBlock`` skips to
    the next item; ``BreakFromBlock`` stops the loop. ``None`` obj is a no-op.
    """
    if obj is None:
        return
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


def times(n: int, func: Callable[[int], Any]) -> None:
    """Ruby ``Integer#times`` — calls ``func(i)`` for i in 0..n-1."""
    each(range(n), func)


def upto(start: int, end: int, func: Callable[[int], Any]) -> None:
    """Ruby ``Integer#upto`` — calls ``func(i)`` for i in start..end (inclusive)."""
    each(range(start, end + 1), func)


def downto(start: int, end: int, func: Callable[[int], Any]) -> None:
    """Ruby ``Integer#downto`` — calls ``func(i)`` for i in start..end (descending)."""
    each(range(start, end - 1, -1), func)

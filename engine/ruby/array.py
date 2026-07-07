"""Ruby Array reimplemented as a list subclass.

Also acts as a constructor matching Ruby ``Array.new`` semantics:
  - ``Array()`` → ``[]``
  - ``Array(n)`` → ``[None] * n``
  - ``Array(n, default)`` → ``[default] * n``
  - ``Array(n) {|i| ...}`` → ``[block(0), block(1), ...]``
  - ``Array([1,2,3])`` → a copy

All operations return ``Array`` instances (not plain lists) so Ruby methods
like ``unshift``/``<<`` work. Operators (``&``, ``|``, ``-``, ``<<``) are
overloaded to match Ruby semantics."""

from __future__ import annotations

import inspect
from collections.abc import Callable
from typing import Any


def _invoke_block(func: Callable[..., Any], i: int) -> Any:
    """Call a Ruby block *func* with index *i*, or with no args if it takes none.

    Handles both 1-arg blocks ``{|i| ...}`` and 0-arg blocks ``{ ... }`` by
    inspecting the function's signature.
    """
    try:
        params = inspect.signature(func).parameters
        n = sum(
            1
            for p in params.values()
            if p.kind
            in (
                inspect.Parameter.POSITIONAL_ONLY,
                inspect.Parameter.POSITIONAL_OR_KEYWORD,
            )
        )
    except ValueError, TypeError:
        n = 1
    if n == 0:
        return func()
    return func(i)


class Array(list):
    """A list subclass with Ruby Array semantics and constructor behavior."""

    def __new__(
        cls,
        size_or_arr: list | int | None = None,
        second: Any = None,
    ) -> "Array":
        """Construct an Array. See module docstring for the call forms."""
        if size_or_arr is None:
            data: list = []
        elif isinstance(size_or_arr, list):
            data = list(size_or_arr)
        elif isinstance(size_or_arr, int):
            if second is not None:
                if callable(second):
                    data = [_invoke_block(second, i) for i in range(size_or_arr)]
                else:
                    data = [second] * size_or_arr
            else:
                data = [None] * size_or_arr
        else:
            data = list(size_or_arr)
        inst = list.__new__(cls)
        inst.extend(data)
        return inst

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        # Contents already populated in __new__; suppress list.__init__.
        pass

    def __hash__(self) -> int:
        """Ruby Arrays are hashable by value — hash as a tuple of contents."""
        return hash(tuple(self))

    def __getitem__(self, index: Any) -> Any:
        """Ruby ``Array#[]`` — returns ``nil`` for out-of-range indices.

        Ruby arrays return ``nil`` (None) when indexing beyond bounds, unlike
        Python which raises ``IndexError``. Negative indices count from the end.
        Supports Ruby's two-arg form ``arr[start, length]`` via a tuple key.
        """
        if isinstance(index, tuple):
            # Ruby arr[start, length] → subarray of *length* elements from *start*
            start, length = index
            if start < 0:
                start += len(self)
            if start < 0 or start > len(self) or length < 0:
                return None
            return Array(list.__getitem__(self, slice(start, start + length)))
        if isinstance(index, int):
            if index < 0:
                index += len(self)
            if 0 <= index < len(self):
                return list.__getitem__(self, index)
            return None
        result = list.__getitem__(self, index)
        if isinstance(result, list) and not isinstance(result, Array):
            return Array(result)
        return result

    def unshift(self, *items: Any) -> "Array":
        """Ruby ``Array#unshift`` — prepend items to the front, return self."""
        self[0:0] = items
        return self

    def push(self, *items: Any) -> "Array":
        """Ruby ``Array#push`` — append items to the end, return self."""
        self.extend(items)
        return self

    def dup(self) -> "Array":
        """Ruby ``Array#dup`` — shallow copy."""
        return Array(self)

    def clone(self) -> "Array":
        """Ruby ``Array#clone`` — shallow copy (same as dup)."""
        return self.dup()

    def pop(self, n: int | None = None) -> Any:
        """Ruby ``Array#pop`` — remove and return the last element(s).

        With no argument, returns the last element or ``None`` if empty.
        With an integer, returns an ``Array`` of the last *n* elements.
        """
        if not self:
            return None if n is None else Array()
        if n is None:
            return list.pop(self)
        result = Array(self[-n:])
        del self[-n:]
        return result

    def shift(self, n: int | None = None) -> Any:
        """Ruby ``Array#shift`` — remove and return the first element(s)."""
        if not self:
            return None if n is None else Array()
        if n is None:
            return list.pop(self, 0)
        result = Array(self[:n])
        del self[:n]
        return result

    def delete(self, val: Any, block: Any = None) -> Any:
        """Ruby ``Array#delete`` — delete all elements == *val*.

        Returns the last deleted element, or ``None`` if nothing was deleted
        (or the block result if given and nothing found).
        """
        deleted = None
        i = 0
        while i < len(self):
            if self[i] == val:
                deleted = self[i]
                del self[i]
            else:
                i += 1
        if deleted is None and block is not None:
            return block(val)
        return deleted

    def delete_at(self, pos: int) -> Any:
        """Ruby ``Array#delete_at`` — remove and return element at *pos*.

        Returns ``None`` if *pos* is out of range.
        """
        if pos < 0:
            pos += len(self)
        if 0 <= pos < len(self):
            return list.pop(self, pos)
        return None

    # --- set operators (Ruby semantics: ordered, deduplicated) ---

    def __and__(self, other: list | set) -> "Array":
        """Ruby ``Array#&`` — intersection, order of self, no duplicates."""
        seen: set = set()
        other_set = set(other) if isinstance(other, (list, tuple, set)) else {other}
        result = Array()
        for x in self:
            try:
                if x in other_set and x not in seen:
                    seen.add(x)
                    result.append(x)
            except TypeError:
                # unhashable element; fall back to linear membership
                if x in other and x not in result:
                    result.append(x)
        return result

    def __or__(self, other: list) -> "Array":
        """Ruby ``Array#|`` — union, order of self then other, no duplicates."""
        seen: set = set()
        result = Array()
        for x in list(self) + list(other):
            try:
                if x not in seen:
                    seen.add(x)
                    result.append(x)
            except TypeError:
                if x not in result:
                    result.append(x)
        return result

    def __sub__(self, other: list | set) -> "Array":
        """Ruby ``Array#-`` — elements in self not in other, no duplicates."""
        other_list = list(other) if isinstance(other, (list, tuple, set)) else [other]
        seen: set = set()
        result = Array()
        for x in self:
            try:
                if x not in other_list and x not in seen:
                    seen.add(x)
                    result.append(x)
            except TypeError:
                if x not in other_list and x not in result:
                    result.append(x)
        return result

    def __lshift__(self, item: Any) -> "Array":
        """Ruby ``Array#<<`` — append item, return self."""
        self.append(item)
        return self

    # --- predicates ---

    def include_is(self, item: Any) -> bool:
        """Ruby ``include?`` — membership test."""
        return item in self

    def empty_is(self) -> bool:
        """Ruby ``empty?`` — True if the array has no elements."""
        return len(self) == 0

    # --- size ---

    def size(self) -> int:
        """Ruby ``size`` — number of elements."""
        return len(self)

    def length(self) -> int:
        """Ruby ``length`` — alias for size."""
        return len(self)

    # --- comparison ---

    def max(self, *args: Any) -> Any:
        """Ruby ``Array#max`` — returns the maximum element.

        With a block, the block is called with pairs of elements to compare.
        Returns ``None`` for an empty array (Ruby returns ``nil``).
        """
        if not self:
            return None
        if args and callable(args[-1]):
            # max with comparison block
            block = args[-1]
            import functools

            return max(self, key=functools.cmp_to_key(lambda a, b: block(a, b)))
        return max(self)

    def min(self, *args: Any) -> Any:
        """Ruby ``Array#min`` — returns the minimum element."""
        if not self:
            return None
        if args and callable(args[-1]):
            block = args[-1]
            import functools

            return min(self, key=functools.cmp_to_key(lambda a, b: block(a, b)))
        return min(self)

    def compact(self) -> "Array":
        """Ruby ``Array#compact`` — returns a copy with ``None`` elements removed."""
        return Array(x for x in self if x is not None)

    def flatten(self, depth: int | None = None) -> "Array":
        """Ruby ``Array#flatten`` — returns a flattened copy."""
        result: list = []
        if depth is None:
            for x in self:
                if isinstance(x, list):
                    result.extend(Array(x).flatten())
                else:
                    result.append(x)
        else:
            for x in self:
                if isinstance(x, list) and depth > 0:
                    result.extend(Array(x).flatten(depth - 1))
                else:
                    result.append(x)
        return Array(result)

    def first(self, n: int | None = None) -> Any:
        """Ruby ``Array#first`` — first element, or first *n* as an Array."""
        if n is None:
            return self[0] if self else None
        return Array(self[:n])

    def last(self, n: int | None = None) -> Any:
        """Ruby ``Array#last`` — last element, or last *n* as an Array."""
        if n is None:
            return self[-1] if self else None
        return Array(self[-n:]) if n > 0 else Array()

    def each_index(self, block: Any = None) -> "Array":
        """Ruby ``Array#each_index`` — pass each index to the block."""
        from engine.core.block_iter import NextFromBlock, BreakFromBlock

        if block is None:
            return self
        for i in range(len(self)):
            try:
                block(i)
            except NextFromBlock:
                continue
            except BreakFromBlock:
                break
        return self

    def reject_bang(self, block: Any = None) -> "Array | None":
        """Ruby ``Array#reject!`` — delete elements for which block returns true.

        Returns self if any elements were deleted, nil if none were deleted.
        """
        if block is None:
            return None
        changed = False
        i = 0
        while i < len(self):
            if block(self[i]):
                del self[i]
                changed = True
            else:
                i += 1
        return self if changed else None

    def delete_if(self, block: Any = None) -> "Array":
        """Ruby ``Array#delete_if`` — like reject! but always returns self."""
        if block is None:
            return self
        i = 0
        while i < len(self):
            if block(self[i]):
                del self[i]
            else:
                i += 1
        return self

    def keep_if(self, block: Any = None) -> "Array":
        """Ruby ``Array#keep_if`` — keep elements for which block returns true."""
        if block is None:
            return self
        i = 0
        while i < len(self):
            if not block(self[i]):
                del self[i]
            else:
                i += 1
        return self

    def select_bang(self, block: Any = None) -> "Array | None":
        """Ruby ``Array#select!`` — keep elements for which block returns true.

        Returns self if any elements were deleted, nil if none were deleted.
        """
        if block is None:
            return None
        changed = False
        i = 0
        while i < len(self):
            if not block(self[i]):
                del self[i]
                changed = True
            else:
                i += 1
        return self if changed else None

    # --- Enumerable methods (Array includes Enumerable in Ruby) ---

    def each(self, block: Any = None) -> "Array":
        """Ruby ``Array#each`` — pass each element to the block."""
        from engine.core.block_iter import NextFromBlock, BreakFromBlock

        if block is None:
            return self
        for item in list(self):
            try:
                block(item)
            except NextFromBlock:
                continue
            except BreakFromBlock:
                break
        return self

    def map(self, block: Any = None) -> "Array":
        """Ruby ``Array#map`` / ``collect`` — return new array of block results."""
        if block is None:
            return self
        return Array([block(item) for item in list(self)])

    def collect(self, block: Any = None) -> "Array":
        """Alias for ``map``."""
        return self.map(block)

    def select(self, block: Any = None) -> "Array":
        """Ruby ``Array#select`` / ``find_all`` — elements where block is truthy."""
        if block is None:
            return self
        return Array([item for item in list(self) if block(item)])

    def find_all(self, block: Any = None) -> "Array":
        """Alias for ``select``."""
        return self.select(block)

    def reject(self, block: Any = None) -> "Array":
        """Ruby ``Array#reject`` — elements where block is falsy."""
        if block is None:
            return self
        return Array([item for item in list(self) if not block(item)])

    def find(self, block: Any = None) -> Any:
        """Ruby ``Array#find`` / ``detect`` — first element where block is truthy."""
        if block is None:
            return None
        for item in list(self):
            if block(item):
                return item
        return None

    def detect(self, block: Any = None) -> Any:
        """Alias for ``find``."""
        return self.find(block)

    def any_is(self, block: Any = None) -> bool:
        """Ruby ``Array#any?`` — true if any element is truthy or block returns true."""
        if block is None:
            return any(item for item in list(self))
        for item in list(self):
            if block(item):
                return True
        return False

    def all_is(self, block: Any = None) -> bool:
        """Ruby ``Array#all?`` — true if all elements are truthy or block returns true."""
        if block is None:
            return all(item for item in list(self))
        for item in list(self):
            if not block(item):
                return False
        return True

    def none_is(self, block: Any = None) -> bool:
        """Ruby ``Array#none?`` — true if no element is truthy or block returns true."""
        if block is None:
            return not any(item for item in list(self))
        for item in list(self):
            if block(item):
                return False
        return True

    def count(self, *args: Any) -> int:
        """Ruby ``Array#count`` — count elements, or count matching, or count block-true."""
        if args:
            return sum(1 for item in list(self) if item == args[0])
        return len(self)

    def each_with_index(self, block: Any = None) -> "Array":
        """Ruby ``Array#each_with_index`` — pass (item, index) to block."""
        from engine.core.block_iter import NextFromBlock, BreakFromBlock

        if block is None:
            return self
        for i, item in enumerate(list(self)):
            try:
                block(item, i)
            except NextFromBlock:
                continue
            except BreakFromBlock:
                break
        return self

    def inject(self, *args: Any) -> Any:
        """Ruby ``Array#inject`` / ``reduce`` — fold left."""
        if not args:
            it = iter(list(self))
            try:
                acc = next(it)
            except StopIteration:
                return None
            block = None
        elif len(args) == 1:
            # Could be initial value or block (but transpiler passes block as 2nd)
            acc = args[0]
            it = iter(list(self))
            block = None
        else:
            acc = args[0]
            it = iter(list(self))
            block = args[1] if callable(args[1]) else None
        # When called with block as keyword/positional after initial
        if block is not None:
            for item in it:
                acc = block(acc, item)
            return acc
        return acc

    def reduce(self, *args: Any) -> Any:
        """Alias for ``inject``."""
        return self.inject(*args)

    def partition(self, block: Any = None) -> "Array":
        """Ruby ``Array#partition`` — return [[true_items], [false_items]]."""
        if block is None:
            return Array([Array(), Array()])
        true_items: list[Any] = []
        false_items: list[Any] = []
        for item in list(self):
            if block(item):
                true_items.append(item)
            else:
                false_items.append(item)
        return Array([Array(true_items), Array(false_items)])

    def sort_by(self, block: Any = None) -> "Array":
        """Ruby ``Array#sort_by`` — sort by block result."""
        if block is None:
            return Array(sorted(list(self)))
        return Array(sorted(list(self), key=block))

    def group_by(self, block: Any = None) -> "Hash":
        """Ruby ``Array#group_by`` — group items by block result."""
        from engine.ruby.hash import Hash

        if block is None:
            return Hash()
        result: dict[Any, list[Any]] = {}
        for item in list(self):
            key = block(item)
            if key not in result:
                result[key] = []
            result[key].append(item)
        h = Hash()
        for k, v in result.items():
            h[k] = Array(v)
        return h

    def take(self, n: int) -> "Array":
        """Ruby ``Array#take`` — first n elements."""
        return Array(list(self)[:n])

    def drop(self, n: int) -> "Array":
        """Ruby ``Array#drop`` — elements after first n."""
        return Array(list(self)[n:])

    def zip(self, *others: Any) -> "Array":
        """Ruby ``Array#zip`` — zip with other arrays."""
        return Array([Array(t) for t in zip(list(self), *others)])

    def reverse(self) -> "Array":
        """Ruby ``Array#reverse`` — return a new reversed array."""
        return Array(reversed(list(self)))

    def reverse_is(self) -> "Array":
        """Ruby ``Array#reverse!`` — reverse in place, return self."""
        list.reverse(self)
        return self

    def reverse_each(self, block: Any = None) -> "Array":
        """Ruby ``Array#reverse_each`` — iterate in reverse."""
        from engine.core.block_iter import NextFromBlock, BreakFromBlock

        if block is None:
            return self
        for item in reversed(list(self)):
            try:
                block(item)
            except NextFromBlock:
                continue
            except BreakFromBlock:
                break
        return self

    def flat_map(self, block: Any = None) -> "Array":
        """Ruby ``Array#flat_map`` / ``collect_concat`` — map then flatten."""
        if block is None:
            return self
        result: list[Any] = []
        for item in list(self):
            mapped = block(item)
            if isinstance(mapped, list):
                result.extend(mapped)
            else:
                result.append(mapped)
        return Array(result)

    def collect_concat(self, block: Any = None) -> "Array":
        """Alias for ``flat_map``."""
        return self.flat_map(block)

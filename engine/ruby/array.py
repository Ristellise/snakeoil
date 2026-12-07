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

import functools
import inspect
from collections.abc import Callable
from typing import TYPE_CHECKING, Any

from engine.ruby.functions import _ruby_truthy

if TYPE_CHECKING:
    from .hash import Hash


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
    ) -> Array:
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

    def __setitem__(self, index: Any, value: Any) -> None:
        """Ruby ``Array#[]=`` — auto-extend with ``None`` when ``index >= len``."""
        if isinstance(index, int) and index >= len(self):
            self.extend([None] * (index - len(self) + 1))
        super().__setitem__(index, value)

    def __getattr__(self, name: str) -> Any:
        """Remap ``foo_is``/``foo_bang`` → ``foo`` (Ruby ``?``/``!`` suffixes)."""
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __call__(self, *a: Any, **k: Any) -> Array:
        """Return self so transpiled ``obj.arr_attr()`` returns the live Array."""
        return self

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
        if isinstance(index, range):
            stop = None if (index.stop == 0 and index.start > 0) else index.stop
            return Array(list.__getitem__(self, slice(index.start, stop)))
        result = list.__getitem__(self, index)
        if isinstance(result, list) and not isinstance(result, Array):
            return Array(result)
        return result

    def unshift(self, *items: Any) -> Array:
        """Ruby ``Array#unshift`` — prepend items to the front, return self."""
        self[0:0] = items
        return self

    def push(self, *items: Any) -> Array:
        """Ruby ``Array#push`` — append items to the end, return self."""
        self.extend(items)
        return self

    def dup(self) -> Array:
        """Ruby ``Array#dup`` — shallow copy."""
        return Array(self)

    def to_a(self) -> Array:
        """Ruby ``Array#to_a`` — returns self."""
        return self

    def clone(self) -> Array:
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

    def __add__(self, other: list) -> Array:
        """Ruby ``Array#+`` — concatenate self and other into a new Array.

        Preserves duplicates (unlike ``|``). Does not modify self. ``other``
        must be array-like (Ruby requires it to respond to ``to_ary``).
        """
        return Array(list(self) + list(other))

    def __and__(self, other: list | set) -> Array:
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

    def __or__(self, other: list) -> Array:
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

    def __sub__(self, other: list | set) -> Array:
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

    def __lshift__(self, item: Any) -> Array:
        """Ruby ``Array#<<`` — append item, return self."""
        self.append(item)
        return self

    def __mul__(self, other: Any) -> Any:
        """Ruby ``Array#*`` — repeat array (int) or join with separator (str)."""
        from collections import UserString

        if isinstance(other, (str, UserString)):
            return self.join(other)
        return Array(list.__mul__(self, int(other)))

    def __rmul__(self, other: Any) -> Array:
        return Array(list.__mul__(self, int(other)))

    # --- predicates ---

    def include(self, item: Any) -> bool:
        """Ruby ``include?`` — membership test."""
        return item in self

    def index(self, val: Any = None, block: Any = None) -> int | None:
        """Ruby ``index`` / ``find_index`` — position of first matching element, or nil.

        With a value: returns the position of the first element ``==`` val.
        If *val* is a compiled regex, tests each element with ``regex === elem``
        (Ruby's ``===`` on Regexp does a match search).
        With a block (passed as *block* or sole callable arg): returns the
        position of the first element where the block returns truthy.
        Returns ``None`` if no match is found.
        """
        import re as _re

        from .functions import RubyRegexp
        from .metaprogramming import _is_block

        if block is None and _is_block(val):
            block, val = val, None
        if block is not None and val is None:
            for i, elem in enumerate(self):
                if _ruby_truthy(block(elem)):
                    return i
            return None
        if isinstance(val, (_re.Pattern, RubyRegexp)):
            for i, elem in enumerate(self):
                if val.search(str(elem)):
                    return i
            return None
        try:
            return list.index(self, val)
        except ValueError:
            return None

    find_index = index

    def empty(self) -> bool:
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

    def compact(self) -> Array:
        """Ruby ``Array#compact`` — returns a copy with ``None`` elements removed."""
        return Array(x for x in self if x is not None)

    def flatten(self, depth: int | None = None) -> Array:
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

    def each_index(self, block: Any = None) -> Array:
        """Ruby ``Array#each_index`` — pass each index to the block."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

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

    def delete_if(self, block: Any = None) -> Array:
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

    def keep_if(self, block: Any = None) -> Array:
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

    # --- Enumerable methods (Array includes Enumerable in Ruby) ---

    def each(self, block: Any = None) -> Array:
        """Ruby ``Array#each`` — pass each element to the block."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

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

    def map(self, block: Any = None) -> Array:
        """Ruby ``Array#map`` / ``collect`` — return new array of block results."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return self
        result: list[Any] = []
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return e.value
            result.append(val)
        return Array(result)

    def collect(self, block: Any = None) -> Array:
        """Alias for ``map``."""
        return self.map(block)

    def select(self, block: Any = None) -> Array:
        """Ruby ``Array#select`` / ``find_all`` — elements where block is truthy."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return self
        result: list[Any] = []
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return e.value
            if _ruby_truthy(val):
                result.append(item)
        return Array(result)

    def find_all(self, block: Any = None) -> Array:
        """Alias for ``select``."""
        return self.select(block)

    def reject(self, block: Any = None) -> Array:
        """Ruby ``Array#reject`` — elements where block is falsy."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return self
        result: list[Any] = []
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return e.value
            if not _ruby_truthy(val):
                result.append(item)
        return Array(result)

    def reject_bang(self, block: Any = None) -> Array | None:
        """Ruby ``Array#reject!`` — remove elements in place where block is truthy."""
        if block is None:
            return None
        kept = self.reject(block)
        if len(kept) == len(self):
            return None
        self[:] = kept
        return self

    def find(self, block: Any = None) -> Any:
        """Ruby ``Array#find`` / ``detect`` — first element where block is truthy."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return None
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return e.value
            if _ruby_truthy(val):
                return item
        return None

    def detect(self, block: Any = None) -> Any:
        """Alias for ``find``."""
        return self.find(block)

    def any(self, block: Any = None) -> bool:
        """Ruby ``Array#any?`` — true if any element is truthy or block returns true."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return any(_ruby_truthy(item) for item in list(self))
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return bool(_ruby_truthy(e.value))
            if _ruby_truthy(val):
                return True
        return False

    def all(self, block: Any = None) -> bool:
        """Ruby ``Array#all?`` — true if all elements are truthy or block returns true."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return all(_ruby_truthy(item) for item in list(self))
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return bool(_ruby_truthy(e.value))
            if not _ruby_truthy(val):
                return False
        return True

    def none(self, block: Any = None) -> bool:
        """Ruby ``Array#none?`` — true if no element is truthy or block returns true."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        if block is None:
            return not any(_ruby_truthy(item) for item in list(self))
        for item in list(self):
            try:
                val = block(item)
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return bool(_ruby_truthy(e.value))
            if _ruby_truthy(val):
                return False
        return True

    def count(self, *args: Any) -> int:
        """Ruby ``Array#count`` — count elements, or count matching, or count block-true."""
        if args:
            from engine.core.block_iter import BreakFromBlock, NextFromBlock

            from .functions import _ruby_truthy
            from .metaprogramming import _is_block

            if _is_block(args[-1]) and len(args) == 1:
                block = args[0]
                n = 0
                for item in list(self):
                    try:
                        res = block(item)
                    except NextFromBlock as e:
                        res = e.value
                    except BreakFromBlock:
                        break
                    if _ruby_truthy(res):
                        n += 1
                return n
            return sum(1 for item in list(self) if item == args[0])
        return len(self)

    def each_with_index(self, block: Any = None) -> Array:
        """Ruby ``Array#each_with_index`` — pass (item, index) to block."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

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

    def partition(self, block: Any = None) -> Array:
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

    def sort(self, block: Any = None) -> Array:
        """Ruby ``Array#sort`` — return a new array sorted with ``<=>`` or block.

        Without a block, sorts using each element's ``<=>`` (Python's natural
        ordering). With a block ``{|a, b| ...}``, the block returns -1/0/1.
        Returns a new Array; self is unchanged (use ``sort!`` for in-place).
        """
        if block is None:
            return Array(sorted(list(self)))
        return Array(sorted(list(self), key=functools.cmp_to_key(block)))

    def sort_bang(self, block: Any = None) -> Array:
        """Ruby ``Array#sort!`` — sort self in place with ``<=>`` or block, return self."""
        if block is None:
            list.sort(self)
        else:
            list.sort(self, key=functools.cmp_to_key(block))
        return self

    def sort_by(self, block: Any = None) -> Array:
        """Ruby ``Array#sort_by`` — sort by block result."""
        if block is None:
            return Array(sorted(list(self)))
        return Array(sorted(list(self), key=block))

    def group_by(self, block: Any = None) -> Hash:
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

    def take(self, n: int) -> Array:
        """Ruby ``Array#take`` — first n elements."""
        return Array(list(self)[:n])

    def drop(self, n: int) -> Array:
        """Ruby ``Array#drop`` — elements after first n."""
        return Array(list(self)[n:])

    def zip(self, *others: Any) -> Array:
        """Ruby ``Array#zip`` — zip with other arrays."""
        return Array([Array(t) for t in zip(list(self), *others, strict=False)])

    def reverse(self) -> Array:
        """Ruby ``Array#reverse`` — return a new reversed array."""
        return Array(reversed(list(self)))

    def reverse_each(self, block: Any = None) -> Array:
        """Ruby ``Array#reverse_each`` — iterate in reverse."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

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

    def flat_map(self, block: Any = None) -> Array:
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

    def collect_concat(self, block: Any = None) -> Array:
        """Alias for ``flat_map``."""
        return self.flat_map(block)

    def sum(self, init: Any = 0, block: Any = None) -> Any:
        """Ruby ``Array#sum`` — sum of elements (or block results) plus *init*."""
        if callable(init) and block is None:
            block = init
            init = 0
        acc = init
        for x in self:
            val = block(x) if block is not None else x
            acc = acc + val
        return acc

    def uniq(self, block: Any = None) -> Array:
        """Ruby ``Array#uniq`` — return a new array removing duplicate elements."""
        result = Array()
        seen: set[Any] = set()
        seen_unhashable: list[Any] = []
        for item in self:
            key = block(item) if block is not None else item
            try:
                if key not in seen:
                    seen.add(key)
                    result.append(item)
            except TypeError:
                if key not in seen_unhashable:
                    seen_unhashable.append(key)
                    result.append(item)
        return result

    def uniq_bang(self, block: Any = None) -> Array | None:
        """Ruby ``Array#uniq!`` — remove duplicates in place; return self or nil."""
        deduped = self.uniq(block)
        if len(deduped) == len(self):
            return None
        self[:] = deduped
        return self

    def map_bang(self, block: Any = None) -> Array:
        """Ruby ``Array#map!`` / ``collect!`` — replace elements in place."""
        if block is None:
            return self
        self[:] = self.map(block)
        return self

    def collect_bang(self, block: Any = None) -> Array:
        """Alias for ``map_bang``."""
        return self.map_bang(block)

    def select_bang(self, block: Any = None) -> Array | None:
        """Ruby ``Array#select!`` — keep truthy elements in place; return self or nil."""
        if block is None:
            return None
        kept = self.select(block)
        if len(kept) == len(self):
            return None
        self[:] = kept
        return self

    def compact_bang(self) -> Array | None:
        """Ruby ``Array#compact!`` — remove nil elements in place; return self or nil."""
        kept = self.compact()
        if len(kept) == len(self):
            return None
        self[:] = kept
        return self

    def sort_by_bang(self, block: Any = None) -> Array:
        """Ruby ``Array#sort_by!`` — sort in place by block result."""
        self[:] = self.sort_by(block)
        return self

    def flatten_bang(self, depth: int | None = None) -> Array | None:
        """Ruby ``Array#flatten!`` — flatten in place; return self or nil."""
        flat = self.flatten(depth)
        if flat == self and all(not isinstance(x, list) for x in self):
            return None
        self[:] = flat
        return self

    def join(self, sep: Any = "") -> Any:
        """Ruby ``Array#join(sep="")`` — join elements into a RubyString."""
        from .string import RubyString

        s = str(sep) if sep is not None else ""
        parts: list[str] = []
        for x in self:
            if x is None:
                parts.append("")
            elif isinstance(x, Array):
                parts.append(str(x.join(sep)))
            elif isinstance(x, list):
                parts.append(str(Array(x).join(sep)))
            else:
                parts.append(str(x))
        return RubyString(s.join(parts))

    def concat(self, other: Any) -> Array:
        """Ruby ``Array#concat`` — append elements of *other* to self."""
        if other is not None:
            self.extend(other)
        return self

    def max_by(self, block: Any = None) -> Any:
        """Ruby ``Enumerable#max_by`` — element with maximum block value."""
        if not self:
            return None
        if block is None:
            return max(self)
        return max(self, key=block)

    def min_by(self, block: Any = None) -> Any:
        """Ruby ``Enumerable#min_by`` — element with minimum block value."""
        if not self:
            return None
        if block is None:
            return min(self)
        return min(self, key=block)

    def rindex(self, val: Any = None, block: Any = None) -> int | None:
        """Ruby ``Array#rindex`` — index of last matching element, or nil."""
        if block is not None and val is None:
            for i in range(len(self) - 1, -1, -1):
                if _ruby_truthy(block(self[i])):
                    return i
            return None
        for i in range(len(self) - 1, -1, -1):
            if self[i] == val:
                return i
        return None

    def rotate(self, count: int = 1) -> Array:
        """Ruby ``Array#rotate(count=1)`` — new array rotated so index *count* is first."""
        if not self:
            return Array()
        n = int(count) % len(self)
        return Array(self[n:] + self[:n])

    def rotate_bang(self, count: int = 1) -> Array:
        """Ruby ``Array#rotate!`` — rotate in place."""
        if self:
            self[:] = self.rotate(count)
        return self

    def sample(self, n: int | None = None) -> Any:
        """Ruby ``Array#sample`` / ``choice`` — random element(s)."""
        import random

        if not self:
            return None if n is None else Array()
        if n is None:
            return random.choice(self)
        k = min(max(0, int(n)), len(self))
        return Array(random.sample(list(self), k))

    def choice(self) -> Any:
        """Ruby 1.8 ``Array#choice`` — alias for ``sample``."""
        return self.sample()

    def shuffle(self) -> Array:
        """Ruby ``Array#shuffle`` — return a new randomly-ordered Array."""
        import random

        copy = list(self)
        random.shuffle(copy)
        return Array(copy)

    def shuffle_bang(self) -> Array:
        """Ruby ``Array#shuffle!`` — shuffle in place."""
        import random

        random.shuffle(self)
        return self

    def untaint(self) -> Array:
        return self

    def taint(self) -> Array:
        return self

    def tainted(self) -> bool:
        return False

    def combination(self, n: int, block: Any = None) -> Array:
        """Ruby ``Array#combination(n)`` — combinations of length *n*."""
        import itertools

        combos = Array([Array(c) for c in itertools.combinations(list(self), int(n))])
        if block is not None:
            for c in combos:
                block(c)
            return self
        return combos

    def fill(self, *args: Any) -> Array:
        """Ruby ``Array#fill`` — fill array elements with a value or block."""
        if not args:
            return self
        if callable(args[-1]):
            block = args[-1]
            pos_args = args[:-1]
            start = int(pos_args[0]) if len(pos_args) >= 1 and pos_args[0] is not None else 0
            if start < 0:
                start = max(0, len(self) + start)
            length = int(pos_args[1]) if len(pos_args) >= 2 and pos_args[1] is not None else len(self) - start
            for i in range(start, start + length):
                while len(self) <= i:
                    self.append(None)
                self[i] = block(i)
            return self
        val = args[0]
        if len(args) == 1:
            for i in range(len(self)):
                self[i] = val
        elif len(args) == 2:
            if isinstance(args[1], range):
                for i in args[1]:
                    while len(self) <= i:
                        self.append(None)
                    self[i] = val
            else:
                start = int(args[1]) if args[1] is not None else 0
                if start < 0:
                    start = max(0, len(self) + start)
                for i in range(start, len(self)):
                    self[i] = val
        elif len(args) >= 3:
            start = int(args[1]) if args[1] is not None else 0
            if start < 0:
                start = max(0, len(self) + start)
            length = int(args[2]) if args[2] is not None else 0
            for i in range(start, start + length):
                while len(self) <= i:
                    self.append(None)
                self[i] = val
        return self

    def each_slice(self, n: int, block: Any = None) -> Array:
        """Ruby ``Enumerable#each_slice(n)`` — iterate in slices of size *n*."""
        from engine.core.block_iter import BreakFromBlock, NextFromBlock

        step = max(1, int(n))
        slices = Array([Array(self[i : i + step]) for i in range(0, len(self), step)])
        if block is not None:
            for s in slices:
                try:
                    block(s)
                except NextFromBlock:
                    continue
                except BreakFromBlock:
                    break
            return None  # type: ignore[return-value]
        return slices

    def transpose(self) -> Array:
        """Ruby ``Array#transpose`` — transpose a 2D array."""
        if not self:
            return Array()
        return Array([Array(col) for col in zip(*self, strict=False)])

    def product(self, *others: Any, block: Any = None) -> Array:
        """Ruby ``Array#product(*others)`` — cartesian product."""
        import itertools

        if others and callable(others[-1]) and block is None:
            block = others[-1]
            others = others[:-1]
        prod = Array([Array(p) for p in itertools.product(list(self), *others)])
        if block is not None:
            for p in prod:
                block(p)
            return self
        return prod

    def pack(self, template: Any) -> Any:
        """Ruby ``Array#pack(template)`` — pack elements into a binary RubyString."""
        from .string import RubyString, _ruby_template_to_struct

        fmt = _ruby_template_to_struct(str(template), len(self))
        import struct

        raw = struct.pack(fmt, *[int(x) if isinstance(x, (int, float)) else x for x in self])
        return RubyString(raw.decode("latin1"))

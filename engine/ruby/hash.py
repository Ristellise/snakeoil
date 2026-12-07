"""Ruby Hash reimplemented as a dict subclass.

Ruby Hash returns ``nil`` (``None``) for missing keys by default, not
``KeyError``. Many scripts depend on this (``h[:maybe_missing] != nil``).

Ruby predicate methods (``key?``, ``empty?``, etc.) are suffixed ``_is`` by
the transpiler (``?`` → ``_is``); ``__getattr__`` remaps ``foo_is`` → ``foo``
so the base method (e.g. ``key``) is found without a separate ``_is`` def."""

from __future__ import annotations

from collections import UserString
from collections.abc import Callable
from typing import Any

from ..core.block_iter import BreakFromBlock, NextFromBlock
from .array import Array


class Hash(dict):
    """A dict subclass with Ruby Hash semantics.

    Key difference from plain dict: ``__missing__`` returns ``None`` instead
    of raising ``KeyError``, matching Ruby's nil-for-missing-keys default.
    If a default block is set (via ``Hash.new {|h, k| ...}``), it is called
    for missing keys and the result is stored and returned.
    """

    _default_block: Any = None
    _default_value: Any = None
    _has_default: bool = False

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        if len(args) == 1 and not kwargs and not isinstance(args[0], dict):
            # Ruby ``Hash.new(default_value)`` (transpiled as ``Hash(default_value)``)
            super().__init__()
            self._default_value = args[0]
            self._has_default = True
            return
        super().__init__(*args, **kwargs)

    @classmethod
    def new(cls, default: Any = None, block: Any = None) -> Hash:
        """Ruby ``Hash.new`` — create a Hash with an optional default.

        - ``Hash.new`` → empty Hash, missing keys return None.
        - ``Hash.new(default)`` → missing keys return *default*.
        - ``Hash.new {|h, k| ...}`` → missing keys call *block*(h, k),
          store the result, and return it.
        """
        h = cls()
        if block is not None:
            h._default_block = block
        elif default is not None:
            h._default_value = default
            h._has_default = True
        return h

    def __missing__(self, key: Any) -> Any:
        # Ruby Hash returns nil (None) for missing keys by default.
        # With a default block, call it and return/store the result.
        if self._default_block is not None:
            value = self._default_block(self, key)
            self[key] = value
            return value
        if self._has_default:
            return self._default_value
        return None

    def __getattr__(self, name: str) -> Any:
        """Remap ``foo_is``/``foo_bang`` → ``foo`` (Ruby ``?``/``!`` suffixes)."""
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __call__(self, *a: Any, **k: Any) -> Hash:
        """Return self so transpiled ``obj.hash_attr()`` returns the live Hash."""
        return self

    def clear(self) -> Hash:
        """Remove all entries. Returns self (Ruby idiom)."""
        super().clear()
        return self

    def dup(self) -> Hash:
        """Ruby ``Hash#dup`` — shallow copy preserving default value/block."""
        h = Hash()
        h.update(self)
        h._default_block = self._default_block
        h._default_value = self._default_value
        h._has_default = self._has_default
        return h

    def clone(self) -> Hash:
        """Ruby ``Hash#clone`` — shallow copy (same as dup)."""
        return self.dup()

    # --- conversions ---

    def keys(self) -> Array:
        """Ruby ``Hash#keys`` — returns an Array of keys."""
        return Array(super().keys())

    def values(self) -> Array:
        """Ruby ``Hash#values`` — returns an Array of values."""
        return Array(super().values())

    def to_a(self) -> Array:
        """Ruby ``Hash#to_a`` — returns an Array of ``[key, value]`` pairs."""
        return Array([Array([k, v]) for k, v in self.items()])

    def invert(self) -> Hash:
        """Ruby ``Hash#invert`` — return a new Hash with values mapped to keys."""
        h = Hash()
        for k, v in self.items():
            h[v] = k
        return h

    def merge(self, other: Any) -> Hash:
        """Ruby ``Hash#merge`` — return a new Hash combining self and *other*."""
        h = self.dup()
        if isinstance(other, dict):
            h.update(other)
        return h

    def merge_bang(self, other: Any) -> Hash:
        """Ruby ``Hash#merge!`` / ``update`` — merge *other* into self in place."""
        if isinstance(other, dict):
            self.update(other)
        return self

    def map(self, func: Callable[..., Any] | None = None) -> Array:
        """Ruby ``Hash#map`` / ``collect`` — return Array of block results."""

        if func is None:
            return self.to_a()
        result: list[Any] = []
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        val = func(k, v)
                    except TypeError:
                        val = func(Array([k, v]))
                except NextFromBlock as e:
                    val = e.value
                result.append(val)
        except BreakFromBlock as e:
            return e.value
        return Array(result)

    def collect(self, func: Callable[..., Any] | None = None) -> Array:
        """Alias for ``map``."""
        return self.map(func)

    def select(self, func: Callable[..., Any] | None = None) -> Hash:
        """Ruby ``Hash#select`` — return a new Hash of entries where block is truthy."""
        from .functions import _ruby_truthy

        h = Hash()
        if func is None:
            return h
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        keep = func(k, v)
                    except TypeError:
                        keep = func(Array([k, v]))
                except NextFromBlock as e:
                    keep = e.value
                if _ruby_truthy(keep):
                    h[k] = v
        except BreakFromBlock as e:
            return e.value
        return h

    def find_all(self, func: Callable[..., Any] | None = None) -> Hash:
        """Alias for ``select``."""
        return self.select(func)

    def reject(self, func: Callable[..., Any] | None = None) -> Hash:
        """Ruby ``Hash#reject`` — return a new Hash of entries where block is falsy."""
        from .functions import _ruby_truthy

        h = Hash()
        if func is None:
            return self.dup()
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        drop = func(k, v)
                    except TypeError:
                        drop = func(Array([k, v]))
                except NextFromBlock as e:
                    drop = e.value
                if not _ruby_truthy(drop):
                    h[k] = v
        except BreakFromBlock as e:
            return e.value
        return h

    def delete_if(self, func: Callable[..., Any] | None = None) -> Hash:
        """Ruby ``Hash#delete_if`` — delete entries in place where block is truthy; return self."""
        from .functions import _ruby_truthy

        if func is None:
            return self
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        drop = func(k, v)
                    except TypeError:
                        drop = func(Array([k, v]))
                except NextFromBlock as e:
                    drop = e.value
                if _ruby_truthy(drop):
                    self.pop(k, None)
        except BreakFromBlock as e:
            return e.value
        return self

    def reject_bang(self, func: Callable[..., Any] | None = None) -> Hash | None:
        """Ruby ``Hash#reject!`` — delete entries in place; return self or ``None`` if unchanged."""
        before = len(self)
        self.delete_if(func)
        return self if len(self) != before else None

    def keep_if(self, func: Callable[..., Any] | None = None) -> Hash:
        """Ruby ``Hash#keep_if`` — keep entries in place where block is truthy; return self."""
        from .functions import _ruby_truthy

        if func is None:
            return self
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        keep = func(k, v)
                    except TypeError:
                        keep = func(Array([k, v]))
                except NextFromBlock as e:
                    keep = e.value
                if not _ruby_truthy(keep):
                    self.pop(k, None)
        except BreakFromBlock as e:
            return e.value
        return self

    def select_bang(self, func: Callable[..., Any] | None = None) -> Hash | None:
        """Ruby ``Hash#select!`` — keep entries in place; return self or ``None`` if unchanged."""
        before = len(self)
        self.keep_if(func)
        return self if len(self) != before else None

    def find(self, func: Callable[..., Any] | None = None) -> Array | None:
        """Ruby ``Enumerable#find`` / ``detect`` on Hash — return ``[k, v]`` or ``None``."""
        from .functions import _ruby_truthy

        if func is None:
            return None
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        matched = func(k, v)
                    except TypeError:
                        matched = func(Array([k, v]))
                except NextFromBlock as e:
                    matched = e.value
                if _ruby_truthy(matched):
                    return Array([k, v])
        except BreakFromBlock as e:
            return e.value
        return None

    detect = find

    def all(self, func: Callable[..., Any] | None = None) -> bool:
        """Ruby ``Enumerable#all?`` on Hash."""
        from .functions import _ruby_truthy

        if func is None:
            return True
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        matched = func(k, v)
                    except TypeError:
                        matched = func(Array([k, v]))
                except NextFromBlock as e:
                    matched = e.value
                if not _ruby_truthy(matched):
                    return False
        except BreakFromBlock as e:
            return bool(_ruby_truthy(e.value))
        return True

    def none(self, func: Callable[..., Any] | None = None) -> bool:
        """Ruby ``Enumerable#none?`` on Hash."""
        return not self.any(func)

    def one(self, func: Callable[..., Any] | None = None) -> bool:
        """Ruby ``Enumerable#one?`` on Hash."""
        from .functions import _ruby_truthy

        if func is None:
            return len(self) == 1
        count = 0
        try:
            for k, v in list(self.items()):
                try:
                    try:
                        matched = func(k, v)
                    except TypeError:
                        matched = func(Array([k, v]))
                except NextFromBlock as e:
                    matched = e.value
                if _ruby_truthy(matched):
                    count += 1
                    if count > 1:
                        return False
        except BreakFromBlock as e:
            return bool(_ruby_truthy(e.value))
        return count == 1

    def any(self, func: Callable[..., Any] | None = None) -> bool:
        """Ruby ``Hash#any?`` — True if any entry exists or matches block."""
        from .functions import _ruby_truthy

        if func is None:
            return len(self) > 0
        for k, v in list(self.items()):
            try:
                try:
                    val = func(k, v)
                except TypeError:
                    val = func(Array([k, v]))
            except NextFromBlock as e:
                val = e.value
            except BreakFromBlock as e:
                return bool(_ruby_truthy(e.value))
            if _ruby_truthy(val):
                return True
        return False

    def count(self, *args: Any) -> int:
        """Ruby ``Hash#count`` — number of entries (or entries matching block/arg)."""
        from .functions import _ruby_truthy

        if not args:
            return len(self)
        if callable(args[0]):
            func = args[0]
            n = 0
            for k, v in list(self.items()):
                try:
                    res = func(k, v)
                except TypeError:
                    res = func(Array([k, v]))
                if _ruby_truthy(res):
                    n += 1
            return n
        target = args[0]
        return sum(1 for k, v in self.items() if [k, v] == list(target))

    # --- predicates (Ruby ``?`` methods → remapped to base via __getattr__) ---

    def key(self, key: Any) -> bool:
        """Ruby ``key?`` — True if *key* exists."""
        return key in self

    def has_key(self, key: Any) -> bool:
        """Ruby ``has_key?`` — True if *key* exists."""
        return key in self

    def include(self, key: Any) -> bool:
        """Ruby ``include?`` — True if *key* exists."""
        return key in self

    def member(self, key: Any) -> bool:
        """Ruby ``member?`` — True if *key* exists."""
        return key in self

    def empty(self) -> bool:
        """Ruby ``empty?`` — True if the hash has no entries."""
        return len(self) == 0

    def has_value(self, value: Any) -> bool:
        """Ruby ``has_value?`` — True if *value* is among the values."""
        return value in self.values()

    # --- size ---

    def size(self) -> int:
        """Ruby ``size`` — number of entries."""
        return len(self)

    def length(self) -> int:
        """Ruby ``length`` — alias for size."""
        return len(self)

    # --- mutation ---

    def delete(self, key: Any) -> Any:
        """Ruby ``delete`` — remove *key*, return its value (or nil)."""
        return self.pop(key, None)

    def concat(self, other: Any) -> Hash:
        """Ruby ``concat`` — merge another hash into self. Returns self."""
        if isinstance(other, dict):
            self.update(other)
        elif isinstance(other, (str, UserString)):
            return str(self) + str(other)  # type: ignore[return-value]
        return self

    # --- iteration (with break/next support) ---

    def each_key(self, func: Callable[[Any], Any] | None = None) -> Hash:
        """Ruby ``each_key`` — call *func* with each key. Returns self."""
        if func:
            try:
                for key in self:
                    try:
                        func(key)
                    except NextFromBlock:
                        continue
            except BreakFromBlock:
                pass
        return self

    def each_value(self, func: Callable[[Any], Any] | None = None) -> Hash:
        """Ruby ``each_value`` — call *func* with each value. Returns self."""
        if func:
            try:
                for value in self.values():
                    try:
                        func(value)
                    except NextFromBlock:
                        continue
            except BreakFromBlock:
                pass
        return self

    def each(self, func: Callable[[Any, Any], Any] | None = None) -> Hash:
        """Ruby ``each`` — call *func*(key, value) for each pair. Returns self."""
        if func:
            try:
                for key, value in self.items():
                    try:
                        func(key, value)
                    except NextFromBlock:
                        continue
            except BreakFromBlock:
                pass
        return self

    each_pair = each

    def untaint(self) -> Hash:
        return self

    def taint(self) -> Hash:
        return self

    def tainted(self) -> bool:
        return False

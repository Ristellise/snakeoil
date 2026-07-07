"""Ruby Hash reimplemented as a dict subclass.

Ruby Hash returns ``nil`` (``None``) for missing keys by default, not
``KeyError``. Many scripts depend on this (``h[:maybe_missing] != nil``).

Ruby predicate methods (``key?``, ``empty?``, etc.) are suffixed ``_is`` by
the transpiler (``?`` → ``_is``) and implemented here."""

from __future__ import annotations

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

    @classmethod
    def new(cls, default: Any = None, block: Any = None) -> "Hash":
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
            h._default_block = lambda _h, _k: default
        return h

    def __missing__(self, key: Any) -> Any:
        # Ruby Hash returns nil (None) for missing keys by default.
        # With a default block, call it and store the result.
        if self._default_block is not None:
            value = self._default_block(self, key)
            self[key] = value
            return value
        return None

    def clear(self) -> "Hash":
        """Remove all entries. Returns self (Ruby idiom)."""
        super().clear()
        return self

    def dup(self) -> "Hash":
        """Ruby ``Hash#dup`` — shallow copy preserving default block."""
        h = Hash()
        h.update(self)
        h._default_block = self._default_block
        return h

    def clone(self) -> "Hash":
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

    # --- predicates (Ruby ``?`` methods → ``_is`` suffix) ---

    def key_is(self, key: Any) -> bool:
        """Ruby ``key?`` — True if *key* exists."""
        return key in self

    def has_key_is(self, key: Any) -> bool:
        """Ruby ``has_key?`` — True if *key* exists."""
        return key in self

    def include_is(self, key: Any) -> bool:
        """Ruby ``include?`` — True if *key* exists."""
        return key in self

    def member_is(self, key: Any) -> bool:
        """Ruby ``member?`` — True if *key* exists."""
        return key in self

    def empty_is(self) -> bool:
        """Ruby ``empty?`` — True if the hash has no entries."""
        return len(self) == 0

    def has_value_is(self, value: Any) -> bool:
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

    def concat(self, other: Any) -> "Hash":
        """Ruby ``concat`` — merge another hash into self. Returns self."""
        if isinstance(other, dict):
            self.update(other)
        elif isinstance(other, str):
            return str(self) + other  # type: ignore[return-value]
        return self

    # --- iteration (with break/next support) ---

    def each_key(self, func: Callable[[Any], Any] | None = None) -> "Hash":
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

    def each_value(self, func: Callable[[Any], Any] | None = None) -> "Hash":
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

    def each(self, func: Callable[[Any, Any], Any] | None = None) -> "Hash":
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

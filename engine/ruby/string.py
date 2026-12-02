"""Ruby String reimplemented as a mutable string-like object.

Ruby strings are **mutable** — ``gsub!``, ``slice!``, ``<<``, ``replace``
all modify the receiver in place. Python ``str`` is immutable, so
``RubyString`` subclasses ``collections.UserString`` and stores the real
``str`` in ``self.data``. The ``!`` methods (and ``<<``/``concat``/
``replace``/``insert``/``clear``) mutate ``self.data`` in place; all other
transformation methods return new ``RubyString`` instances.

String literals produce ``RubyString`` instances (via the transpiler), so
Ruby string methods (``to_i``, ``gsub``, ``index``, ``slice``, etc.) live
here as real methods. Custom ``def empty?`` / ``def include?`` in scripts
override these naturally. Operations return ``RubyString`` to preserve the
type through chains.

Ruby predicate methods (``empty?``, ``include?``, etc.) are suffixed ``_is``
by the transpiler (``?`` → ``_is``); ``__getattr__`` remaps ``foo_is`` →
``foo`` so the base method is found without a separate ``_is`` def. The
``!`` methods are a **genuine collision** (``slice`` returns a copy,
``slice!`` mutates and returns the removed part), so they have explicit
``_bang`` definitions per the AGENTS.md collision exception — they do NOT
remap to the base name."""

from __future__ import annotations

import re
from collections import UserString
from typing import Any

from .array import Array
from .functions import RubyRegexp

_REGEX_TYPES = (re.Pattern, RubyRegexp)


class RubyString(UserString):
    """A mutable string-like object with Ruby String methods.

    The real ``str`` lives in ``self.data`` (inherited from ``UserString``).
    ``!`` methods and in-place operators (``<<``, ``concat``, ``replace``,
    ``insert``, ``clear``) mutate ``self.data``; other transformations return
    new ``RubyString`` instances. Indexing returns ``RubyString`` for single
    chars or ``None`` for out-of-bounds (Ruby returns nil, not IndexError).
    """

    def __init__(self, value: Any = "") -> None:
        if isinstance(value, RubyString):
            super().__init__(value.data)
        elif isinstance(value, str):
            super().__init__(value)
        else:
            super().__init__(str(value))

    def __getattr__(self, name: str) -> Any:
        """Remap ``foo_is`` → ``foo`` (Ruby ``?`` suffix).

        ``!`` methods have explicit ``_bang`` defs (collision exception), so
        they are found directly and never reach here.
        """
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    # --- conversions ---

    def to_i(self, base: int = 10) -> int:
        """Ruby ``to_i`` — parse leading integer, ignore trailing junk, 0 if none.

        With ``base=0``, auto-detects 0x/0b/0o prefixes.
        """
        s = self.data.lstrip()
        if not s:
            return 0
        if base == 0:
            m = re.match(r"[+-]?(0[xX][0-9a-fA-F]+|0[bB][01]+|0[oO][0-7]+|0\d+|\d+)", s)
            if not m:
                return 0
            tok = m.group(0)
            if tok.lower().startswith(("0x", "-0x", "+0x")):
                return int(tok, 16)
            if tok.lower().startswith(("0b", "-0b", "+0b")):
                return int(tok, 2)
            if tok.lower().startswith(("0o", "-0o", "+0o")):
                return int(tok, 8)
            return (
                int(tok, 8)
                if (tok.lstrip("+-").startswith("0") and len(tok.lstrip("+-")) > 1)
                else int(tok, 10)
            )
        m = re.match(r"[+-]?[0-9a-zA-Z]+", s)
        if not m:
            return 0
        try:
            return int(m.group(0), base)
        except ValueError:
            # Truncate to longest valid prefix
            for i in range(len(m.group(0)), 0, -1):
                try:
                    return int(m.group(0)[:i], base)
                except ValueError:
                    continue
            return 0

    def to_f(self) -> float:
        """Ruby ``to_f`` — parse leading float, ignore trailing junk, 0.0 if none."""
        s = self.data.lstrip()
        m = re.match(r"[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?", s)
        return float(m.group(0)) if m else 0.0

    def to_s(self) -> "RubyString":
        """Ruby ``to_s`` — returns self."""
        return self

    def to_str(self) -> "RubyString":
        """Ruby ``to_str`` — returns self."""
        return self

    def to_sym(self) -> str:
        """Ruby ``to_sym`` — returns the string as a symbol (plain str here)."""
        return self.data

    def chr(self) -> "RubyString":
        """Ruby ``chr`` — the first character as a string."""
        return RubyString(self.data[0]) if self.data else RubyString("")

    def ord(self) -> int:
        """Ruby ``ord`` — the codepoint of the first character."""
        return ord(self.data[0]) if self.data else 0

    def hex(self) -> int:
        """Ruby ``hex`` — parse as hexadecimal (delegates to to_i(16))."""
        return self.to_i(16)

    def oct(self) -> int:
        """Ruby ``oct`` — parse as octal (delegates to to_i(8))."""
        return self.to_i(8)

    # --- queries ---

    def empty(self) -> bool:
        """Ruby ``empty?`` — True if the string has length 0."""
        return len(self.data) == 0

    def clear(self) -> "RubyString":
        """Ruby ``String#clear`` — empty self in place, return self."""
        self.data = ""
        return self

    def include(self, other: Any) -> bool:
        """Ruby ``include?`` — True if *other* is a substring."""
        return (other.data if isinstance(other, UserString) else str(other)) in self.data

    def size(self) -> int:
        """Ruby ``size`` — character count."""
        return len(self.data)

    def length(self) -> int:
        """Ruby ``length`` — alias for size."""
        return len(self.data)

    def bytesize(self) -> int:
        """Ruby ``bytesize`` — byte count (UTF-8 encoded)."""
        return len(self.data.encode("utf-8"))

    def _to_regex(self, pattern: Any) -> Any:
        """Convert *pattern* to a compiled regex, or return None on failure."""
        if isinstance(pattern, RubyRegexp):
            return pattern._pattern
        if isinstance(pattern, re.Pattern):
            return pattern
        pat = pattern.data if isinstance(pattern, UserString) else str(pattern)
        try:
            return re.compile(pat)
        except (re.error, Exception):
            return None

    def index(self, sub: Any, offset: int = 0) -> int | None:
        """Ruby ``index`` — find *sub* from *offset*, return position or nil.

        *sub* can be a string (literal search) or a compiled regex.
        """
        if isinstance(sub, _REGEX_TYPES):
            m = sub.search(self.data, offset)
            return m.start() if m else None
        needle = sub.data if isinstance(sub, UserString) else str(sub)
        i = self.data.find(needle, offset)
        return None if i < 0 else i

    def rindex(self, sub: Any, offset: int | None = None) -> int | None:
        """Ruby ``rindex`` — rightmost index of *sub*, or nil if not found."""
        needle = sub.data if isinstance(sub, UserString) else str(sub)
        i = (
            self.data.rfind(needle, 0, offset)
            if offset is not None
            else self.data.rfind(needle)
        )
        return None if i < 0 else i

    def start_with(self, *prefixes: Any) -> bool:
        """Ruby ``start_with?`` — True if self starts with any of *prefixes*."""
        prefs = [p.data if isinstance(p, UserString) else str(p) for p in prefixes]
        return self.data.startswith(tuple(prefs)) if len(prefs) == 1 else any(
            self.data.startswith(p) for p in prefs
        )

    def end_with(self, *suffixes: Any) -> bool:
        """Ruby ``end_with?`` — True if self ends with any of *suffixes*."""
        suffs = [s.data if isinstance(s, UserString) else str(s) for s in suffixes]
        return self.data.endswith(tuple(suffs)) if len(suffs) == 1 else any(
            self.data.endswith(s) for s in suffs
        )

    # --- case ---

    def upcase(self) -> "RubyString":
        """Ruby ``upcase`` — uppercase copy."""
        return RubyString(self.data.upper())

    def downcase(self) -> "RubyString":
        """Ruby ``downcase`` — lowercase copy."""
        return RubyString(self.data.lower())

    def capitalize(self) -> "RubyString":
        """Ruby ``capitalize`` — first char upper, rest lower."""
        return RubyString(self.data.capitalize())

    def swapcase(self) -> "RubyString":
        """Ruby ``swapcase`` — swap case of all chars."""
        return RubyString(self.data.swapcase())

    # --- strip ---

    def strip(self) -> "RubyString":
        """Ruby ``strip`` — remove leading/trailing whitespace."""
        return RubyString(self.data.strip())

    def lstrip(self) -> "RubyString":
        """Ruby ``lstrip`` — remove leading whitespace."""
        return RubyString(self.data.lstrip())

    def rstrip(self) -> "RubyString":
        """Ruby ``rstrip`` — remove trailing whitespace."""
        return RubyString(self.data.rstrip())

    def chomp(self, sep: str | None = None) -> "RubyString":
        """Ruby ``chomp`` — remove trailing record separator (\\n, \\r, or \\r\\n)."""
        if sep is None:
            if self.data.endswith("\r\n"):
                return RubyString(self.data[:-2])
            if self.data.endswith("\n") or self.data.endswith("\r"):
                return RubyString(self.data[:-1])
            return self
        return RubyString(self.data[: -len(sep)]) if self.data.endswith(sep) else self

    def chop(self) -> "RubyString":
        """Ruby ``chop`` — remove the last character."""
        return RubyString(self.data[:-1]) if self.data else self

    # --- transformation ---

    def reverse(self) -> "RubyString":
        """Ruby ``reverse`` — reversed copy."""
        return RubyString(self.data[::-1])

    def replace(self, other: Any) -> "RubyString":
        """Ruby ``replace`` — replace self's content with *other* in place.

        Returns self (unlike Python ``str.replace``).
        """
        self.data = other.data if isinstance(other, UserString) else str(other)
        return self

    def insert(self, index: int, other: Any) -> "RubyString":
        """Ruby ``insert`` — insert *other* at *index* (negative = from end). Mutates."""
        s = self.data
        if index < 0:
            index = max(0, len(s) + index)
        ins = other.data if isinstance(other, UserString) else str(other)
        self.data = s[:index] + ins + s[index:]
        return self

    def delete(self, *sets: Any) -> "RubyString":
        """Ruby ``delete`` — remove chars in the intersection of given char-sets."""
        if not sets:
            return self
        chars = set(self._cs(sets[0]))
        for s in sets[1:]:
            chars &= set(self._cs(s))
        return RubyString("".join(c for c in self.data if c not in chars))

    def delete_prefix(self, prefix: Any) -> "RubyString":
        """Ruby ``delete_prefix`` — remove *prefix* if present."""
        p = prefix.data if isinstance(prefix, UserString) else str(prefix)
        return RubyString(self.data[len(p):]) if self.data.startswith(p) else self

    def delete_suffix(self, suffix: Any) -> "RubyString":
        """Ruby ``delete_suffix`` — remove *suffix* if present."""
        s = suffix.data if isinstance(suffix, UserString) else str(suffix)
        return RubyString(self.data[: -len(s)]) if s and self.data.endswith(s) else self

    def squeeze(self, *sets: Any) -> "RubyString":
        """Ruby ``squeeze`` — collapse runs of identical chars.

        With char-set args, only squeezes chars in the intersection of the sets.
        """
        if sets:
            allowed: set[str] | None = set()
            for s in sets:
                allowed |= set(self._cs(s))
        else:
            allowed = None
        out = []
        prev: str | None = None
        for c in self.data:
            if c == prev and (allowed is None or c in allowed):
                continue
            out.append(c)
            prev = c
        return RubyString("".join(out))

    def tr(self, from_str: Any, to_str: Any) -> "RubyString":
        """Ruby ``tr`` — character translation with a-z style ranges.

        Supports ``^`` negation (translate chars NOT in from_str) and
        range expansion (``a-z`` → all chars from a to z).
        """
        from_s = from_str.data if isinstance(from_str, UserString) else str(from_str)
        to_s = to_str.data if isinstance(to_str, UserString) else str(to_str)

        def expand(s: str) -> list[str]:
            out = []
            i = 0
            while i < len(s):
                if i + 2 < len(s) and s[i + 1] == "-":
                    out.extend(chr(c) for c in range(ord(s[i]), ord(s[i + 2]) + 1))
                    i += 3
                else:
                    out.append(s[i])
                    i += 1
            return out

        src = expand(from_s)
        neg = bool(src and src[0] == "^")
        if neg:
            src = src[1:]
        dst = expand(to_s)
        table: dict[str, str] = {}
        for i, c in enumerate(src):
            table[c] = dst[i] if i < len(dst) else (dst[-1] if dst else "")
        if neg:
            return RubyString(
                "".join(table.get(c, to_s[-1] if to_s else "") for c in self.data)
            )
        return RubyString("".join(table.get(c, c) for c in self.data))

    def center(self, width: int, padstr: Any = " ") -> "RubyString":
        """Ruby ``center`` — center self in a field of *width*, padded with *padstr*."""
        p = padstr.data if isinstance(padstr, UserString) else str(padstr)
        return RubyString(self.data.center(width, p[0] if p else " "))

    def ljust(self, width: int, padstr: Any = " ") -> "RubyString":
        """Ruby ``ljust`` — left-justify self in a field of *width*."""
        p = padstr.data if isinstance(padstr, UserString) else str(padstr)
        return RubyString(self.data.ljust(width, p[0] if p else " "))

    def rjust(self, width: int, padstr: Any = " ") -> "RubyString":
        """Ruby ``rjust`` — right-justify self in a field of *width*."""
        p = padstr.data if isinstance(padstr, UserString) else str(padstr)
        return RubyString(self.data.rjust(width, p[0] if p else " "))

    # --- splitting / slicing ---

    def split(self, sep: Any = None, limit: int | None = None) -> "Array":
        """Ruby ``split`` — split into an Array of RubyStrings.

        With ``sep=None`` or ``" "``, splits on whitespace. If *sep* is a
        compiled regex or a string with regex metacharacters, it's treated
        as a regex pattern.
        """
        if sep is None or (isinstance(sep, (str, UserString)) and str(sep) == " "):
            parts = self.data.split()
        elif isinstance(sep, _REGEX_TYPES):
            if sep.pattern == "":
                parts = list(self.data)
            else:
                parts = sep.split(self.data)
        else:
            sepstr = sep.data if isinstance(sep, UserString) else str(sep)
            if not any(c in sepstr for c in ".^$*+?()[]{}|\\"):
                parts = self.data.split(sepstr)
            else:
                parts = re.split(sepstr, self.data)
        return Array([RubyString(p) for p in parts])

    def chars(self) -> "Array":
        """Ruby ``chars`` — Array of single-character RubyStrings."""
        return Array([RubyString(c) for c in self.data])

    def bytes(self) -> "Array":
        """Ruby ``bytes`` — Array of integer byte values (UTF-8)."""
        return Array(list(self.data.encode("utf-8")))

    def lines(self, sep: str | None = None) -> "Array":
        """Ruby ``lines`` — Array of line strings (split on *sep*, default \\n)."""
        if sep is None:
            sep = "\n"
        return Array([RubyString(s) for s in self.data.split(sep)])

    def each_char(self, func: Any = None) -> "RubyString":
        """Ruby ``each_char`` — call *func* with each char. Returns self."""
        if func:
            from ..core.block_iter import BreakFromBlock, NextFromBlock

            for c in self.data:
                try:
                    func(RubyString(c))
                except NextFromBlock:
                    continue
                except BreakFromBlock as brk:
                    return brk.value
        return self

    def each_byte(self, func: Any = None) -> "RubyString":
        """Ruby ``each_byte`` — call *func* with each byte (UTF-8). Returns self."""
        if func:
            from ..core.block_iter import BreakFromBlock, NextFromBlock

            for b in self.data.encode("utf-8"):
                try:
                    func(b)
                except NextFromBlock:
                    continue
                except BreakFromBlock as brk:
                    return brk.value
        return self

    def each_line(self, func: Any = None, sep: str | None = None) -> "RubyString":
        """Ruby ``each_line`` — call *func* with each line. Returns self."""
        if func:
            from ..core.block_iter import BreakFromBlock, NextFromBlock

            for s in self.lines(sep):
                try:
                    func(s)
                except NextFromBlock:
                    continue
                except BreakFromBlock as brk:
                    return brk.value
        return self

    each = each_line

    def slice(self, *args: Any) -> "RubyString | None":
        """Ruby ``slice`` / ``[]`` — extract a substring (non-mutating).

        Forms: ``slice(int)``, ``slice(int, len)``, ``slice(range)``,
        ``slice(regex)``. Returns nil if out of bounds.
        """
        return self._slice(self.data, args)

    @staticmethod
    def _slice(data: str, args: tuple) -> "RubyString | None":
        """Shared slicing logic for ``slice`` and ``slice!`` (on a str)."""
        if len(args) == 1:
            a = args[0]
            if isinstance(a, range):
                try:
                    return (
                        RubyString(data[a.start:a.stop])
                        if a.stop is not None
                        else RubyString(data[a.start:])
                    )
                except IndexError:
                    return None
            if isinstance(a, int):
                if a < 0:
                    a = len(data) + a
                return RubyString(data[a]) if 0 <= a < len(data) else None
            if isinstance(a, _REGEX_TYPES):
                m = a.search(data)
                return RubyString(m.group(0)) if m else None
            # regex pattern string -> first match
            pat = a.data if isinstance(a, UserString) else str(a)
            m = re.search(pat, data)
            return RubyString(m.group(0)) if m else None
        if len(args) == 2:
            start, length = args
            if start < 0:
                start = len(data) + start
            if start < 0 or start > len(data) or length < 0:
                return None
            return RubyString(data[start:start + length])
        return None

    def __getitem__(self, key: int | slice | tuple) -> "RubyString | None":
        """Index access — returns RubyString or nil (not IndexError).

        Supports Ruby's two-arg form ``str[start, length]`` via a tuple key
        (the transpiler emits ``str[(start, length)]`` for ``str[start, length]``).
        Also supports ``str[regexp]`` (matched substring) and
        ``str[regexp, capture]`` (capture group) — Ruby ``String#[]`` regex forms.
        """
        data = self.data
        # str[regexp] -> first match (group 0), or nil
        if isinstance(key, _REGEX_TYPES):
            m = key.search(data)
            if m:
                self._set_match_globals(m)
                return RubyString(m.group(0))
            return None
        if isinstance(key, tuple):
            # str[regexp, capture] -> capture group, or nil
            if key and isinstance(key[0], _REGEX_TYPES):
                m = key[0].search(data)
                if m is None:
                    return None
                self._set_match_globals(m)
                capture = key[1] if len(key) > 1 else 0
                try:
                    grp = m.group(capture)
                except (IndexError, re.error):
                    return None
                return RubyString(grp) if grp is not None else None
            start, length = key
            if start < 0:
                start = len(data) + start
            if start < 0 or start > len(data) or length < 0:
                return None
            return RubyString(data[start:start + length])
        if isinstance(key, int):
            if key < 0:
                key = len(data) + key
            if 0 <= key < len(data):
                return RubyString(data[key])
            return None
        if isinstance(key, range):
            stop = None if (key.stop == 0 and key.start > 0) else key.stop
            return RubyString(data[slice(key.start, stop)])
        if isinstance(key, slice):
            return RubyString(data[key])
        return RubyString(data[key])

    # --- regex operations ---

    @staticmethod
    def _clear_match_globals() -> None:
        """Clear Ruby ``$1..$9`` (`g.group_1`..) to ``None`` when a regex does not match."""
        from ._globals import g

        for k in range(1, 10):
            setattr(g, f"group_{k}", None)

    @staticmethod
    def _set_match_globals(m: re.Match) -> None:
        """Populate Ruby ``$1..$9`` (`g.group_1`..) as ``RubyString | None``."""
        from ._globals import g

        for k in range(1, 10):
            setattr(g, f"group_{k}", None)
        for i, grp in enumerate(m.groups()):
            setattr(g, f"group_{i + 1}", RubyString(grp) if grp is not None else None)

    @staticmethod
    def _call_sub_block(replacement: Any, m: re.Match) -> str:
        """Set Ruby ``$1..$N`` globals from match *m* and invoke *replacement*."""
        RubyString._set_match_globals(m)
        res = replacement(RubyString(m.group(0)))
        return "" if res is None else str(res)

    def _sub_impl(self, pattern: Any, replacement: Any, count: int) -> tuple[str, bool]:
        """Shared implementation for `sub`/`sub!`/`gsub`/`gsub!` with Ruby `$1..$9` semantics."""
        rx = self._to_regex(pattern)
        if rx is None or replacement is None:
            return self.data, False
        self._clear_match_globals()
        matched = False
        if callable(replacement):
            def _cb(m: re.Match) -> str:
                nonlocal matched
                matched = True
                return self._call_sub_block(replacement, m)

            return rx.sub(_cb, self.data, count=count), matched
        if isinstance(replacement, dict):
            def _dcb(m: re.Match) -> str:
                nonlocal matched
                matched = True
                self._set_match_globals(m)
                return str(replacement.get(m.group(0), m.group(0)))

            return rx.sub(_dcb, self.data, count=count), matched
        rep = replacement.data if isinstance(replacement, UserString) else str(replacement)
        def _scb(m: re.Match) -> str:
            nonlocal matched
            matched = True
            self._set_match_globals(m)
            return m.expand(rep) if "\\" in rep else rep

        return rx.sub(_scb, self.data, count=count), matched

    def gsub(self, pattern: Any, replacement: Any = None, *rest: Any) -> "RubyString":
        """Ruby ``gsub`` — replace all matches of *pattern* (non-mutating)."""
        new, _ = self._sub_impl(pattern, replacement, 0)
        return RubyString(new)

    def sub(self, pattern: Any, replacement: Any = None, *rest: Any) -> "RubyString":
        """Ruby ``sub`` — replace first match of *pattern* (non-mutating)."""
        new, _ = self._sub_impl(pattern, replacement, 1)
        return RubyString(new)

    def scan(self, pattern: Any, block: Any = None) -> "Array | RubyString":
        """Ruby ``scan(pattern)`` / ``scan(pattern) { |m| ... }``.

        Without a block: returns an Array of matches (strings, or Arrays of
        capture groups if *pattern* has groups).
        With a block: yields each match (or group list) to *block*, populates
        ``$1..$9``, and returns ``self``.
        """
        from engine.core.block_iter import BreakFromBlock, NextFromBlock
        from engine.ruby.array import _invoke_block

        rx = self._to_regex(pattern)
        if rx is None:
            return self if block is not None else Array([])
        if block is not None:
            try:
                for m in rx.finditer(self.data):
                    self._clear_match_globals()
                    self._set_match_globals(m)
                    try:
                        if m.groups():
                            _invoke_block(
                                block,
                                Array([RubyString(grp) if grp is not None else None for grp in m.groups()]),
                            )
                        else:
                            _invoke_block(block, RubyString(m.group(0)))
                    except NextFromBlock:
                        continue
            except BreakFromBlock:
                pass
            return self
        result = Array([])
        for m in rx.finditer(self.data):
            if m.groups():
                result.append(
                    Array(
                        [RubyString(grp) if grp is not None else None for grp in m.groups()]
                    )
                )
            else:
                result.append(RubyString(m.group(0)))
        return result

    def match(self, pattern: Any) -> Any:
        """Ruby ``match`` — return a Match object and populate ``$1..$N``."""
        rx = self._to_regex(pattern)
        if rx is None:
            return None
        m = rx.search(self.data)
        if m:
            self._set_match_globals(m)
        else:
            self._clear_match_globals()
        return m

    def match_is(self, pattern: Any) -> bool:
        """Ruby ``match?`` — True if *pattern* matches."""
        return self.match(pattern) is not None

    def scan_is(self, pattern: Any) -> bool:
        """Ruby ``scan`` as a predicate — True if any match exists."""
        return len(self.scan(pattern)) > 0

    # --- in-place (!) methods — genuine collisions, explicit _bang defs ---

    def slice_bang(self, *args: Any) -> "RubyString | None":
        """Ruby ``slice!`` — remove a slice in place, return the removed part.

        Mutates self. Returns nil if nothing was removed (out of bounds / no match).
        """
        # Compute the removed substring and the new data together.
        data = self.data
        if len(args) == 1:
            a = args[0]
            if isinstance(a, range):
                lo = a.start if a.start >= 0 else len(data) + a.start
                hi = a.stop if (a.stop is not None and a.stop >= 0) else (
                    len(data) + a.stop if a.stop is not None else len(data)
                )
                if lo < 0 or lo > len(data):
                    return None
                removed = data[lo:hi]
                self.data = data[:lo] + data[hi:]
                return RubyString(removed)
            if isinstance(a, int):
                idx = a if a >= 0 else len(data) + a
                if 0 <= idx < len(data):
                    removed = data[idx]
                    self.data = data[:idx] + data[idx + 1:]
                    return RubyString(removed)
                return None
            # regex — remove first match (a may be a Pattern, RubyString, or str)
            rx = self._to_regex(a)
            if rx is None:
                return None
            m = rx.search(data)
            if not m:
                return None
            self._set_match_globals(m)
            removed = m.group(0)
            self.data = data[: m.start()] + data[m.end():]
            return RubyString(removed)
        if len(args) == 2:
            start, length = args
            if start < 0:
                start = len(data) + start
            if start < 0 or start > len(data) or length < 0:
                return None
            removed = data[start:start + length]
            self.data = data[:start] + data[start + length:]
            return RubyString(removed)
        return None

    def gsub_bang(
        self, pattern: Any, replacement: Any = None, *rest: Any
    ) -> "RubyString | None":
        """Ruby ``gsub!`` — replace all matches in place. Returns self, or nil if no change."""
        new, matched = self._sub_impl(pattern, replacement, 0)
        if not matched:
            return None
        self.data = new
        return self

    def sub_bang(
        self, pattern: Any, replacement: Any = None, *rest: Any
    ) -> "RubyString | None":
        """Ruby ``sub!`` — replace first match in place. Returns self, or nil if no change."""
        new, matched = self._sub_impl(pattern, replacement, 1)
        if not matched:
            return None
        self.data = new
        return self

    def delete_bang(self, *sets: Any) -> "RubyString | None":
        """Ruby ``delete!`` — remove chars in place. Returns self, or nil if no change."""
        if not sets:
            return None
        chars = set(self._cs(sets[0]))
        for s in sets[1:]:
            chars &= set(self._cs(s))
        new = "".join(c for c in self.data if c not in chars)
        if new == self.data:
            return None
        self.data = new
        return self

    def reverse_bang(self) -> "RubyString":
        """Ruby ``reverse!`` — reverse self in place. Returns self."""
        self.data = self.data[::-1]
        return self

    def chomp_bang(self, sep: str | None = None) -> "RubyString | None":
        """Ruby ``chomp!`` — remove trailing separator in place. Returns self, or nil if no change."""
        old = self.data
        if sep is None:
            if old.endswith("\r\n"):
                self.data = old[:-2]
            elif old.endswith("\n") or old.endswith("\r"):
                self.data = old[:-1]
        elif old.endswith(sep):
            self.data = old[: -len(sep)]
        return self if self.data != old else None

    def chop_bang(self) -> "RubyString | None":
        """Ruby ``chop!`` — remove last char in place. Returns self, or nil if empty."""
        if not self.data:
            return None
        self.data = self.data[:-1]
        return self

    def strip_bang(self) -> "RubyString | None":
        """Ruby ``strip!`` — strip whitespace in place. Returns self, or nil if no change."""
        new = self.data.strip()
        if new == self.data:
            return None
        self.data = new
        return self

    def lstrip_bang(self) -> "RubyString | None":
        """Ruby ``lstrip!`` — lstrip in place. Returns self, or nil if no change."""
        new = self.data.lstrip()
        if new == self.data:
            return None
        self.data = new
        return self

    def rstrip_bang(self) -> "RubyString | None":
        """Ruby ``rstrip!`` — rstrip in place. Returns self, or nil if no change."""
        new = self.data.rstrip()
        if new == self.data:
            return None
        self.data = new
        return self

    def upcase_bang(self) -> "RubyString | None":
        """Ruby ``upcase!`` — uppercase in place. Returns self, or nil if no change."""
        new = self.data.upper()
        if new == self.data:
            return None
        self.data = new
        return self

    def downcase_bang(self) -> "RubyString | None":
        """Ruby ``downcase!`` — lowercase in place. Returns self, or nil if no change."""
        new = self.data.lower()
        if new == self.data:
            return None
        self.data = new
        return self

    def capitalize_bang(self) -> "RubyString | None":
        """Ruby ``capitalize!`` — capitalize in place. Returns self, or nil if no change."""
        new = self.data.capitalize()
        if new == self.data:
            return None
        self.data = new
        return self

    def swapcase_bang(self) -> "RubyString | None":
        """Ruby ``swapcase!`` — swapcase in place. Returns self, or nil if no change."""
        new = self.data.swapcase()
        if new == self.data:
            return None
        self.data = new
        return self

    def squeeze_bang(self, *sets: Any) -> "RubyString | None":
        """Ruby ``squeeze!`` — squeeze runs in place. Returns self, or nil if no change."""
        if sets:
            allowed: set[str] | None = set()
            for s in sets:
                allowed |= set(self._cs(s))
        else:
            allowed = None
        out = []
        prev: str | None = None
        for c in self.data:
            if c == prev and (allowed is None or c in allowed):
                continue
            out.append(c)
            prev = c
        new = "".join(out)
        if new == self.data:
            return None
        self.data = new
        return self

    def tr_bang(self, from_str: Any, to_str: Any) -> "RubyString | None":
        """Ruby ``tr!`` — translate chars in place. Returns self, or nil if no change."""
        new = self.tr(from_str, to_str)
        if new.data == self.data:
            return None
        self.data = new.data
        return self

    # --- operators (return RubyString; << mutates) ---

    def __add__(self, other: Any) -> "RubyString":
        o = other.data if isinstance(other, UserString) else str(other)
        return RubyString(self.data + o)

    def __radd__(self, other: Any) -> "RubyString":
        o = other.data if isinstance(other, UserString) else str(other)
        return RubyString(o + self.data)

    def __mul__(self, n: int) -> "RubyString":
        return RubyString(self.data * n)

    def __lshift__(self, other: Any) -> "RubyString":
        """Ruby ``<<`` — append *other* in place, return self."""
        o = other.data if isinstance(other, UserString) else str(other)
        self.data = self.data + o
        return self

    def concat(self, other: Any) -> "RubyString":
        """Ruby ``String#concat`` — append *other* in place, return self."""
        o = other.data if isinstance(other, UserString) else str(other)
        self.data = self.data + o
        return self

    def __mod__(self, args: Any) -> "RubyString":
        """Ruby ``%`` — sprintf-style formatting (unpacks Array args, supports ``%N$``)."""
        from .functions import sprintf

        if isinstance(args, list):
            return sprintf(self.data, *args)
        return sprintf(self.data, args)

    def __call__(self, *a: Any, **k: Any) -> "RubyString":
        """Return self so transpiled ``obj.str_attr()`` returns the live RubyString."""
        return self

    def unpack(self, template: Any) -> Array:
        """Ruby ``String#unpack(template)`` — unpack binary string into an Array."""
        import struct

        raw = self.data.encode("latin1", "replace")
        fmt = _ruby_template_to_struct(str(template), len(raw))
        size = struct.calcsize(fmt)
        if len(raw) < size:
            raw = raw.ljust(size, b"\x00")
        return Array(list(struct.unpack(fmt, raw[:size])))

    # --- misc ---

    def dup(self) -> "RubyString":
        """Ruby ``dup`` — shallow copy."""
        return RubyString(self.data)

    def clone(self) -> "RubyString":
        """Ruby ``clone`` — shallow copy."""
        return RubyString(self.data)

    def freeze(self) -> "RubyString":
        """Ruby ``freeze`` — no-op. Returns self."""
        return self

    def untaint(self) -> "RubyString":
        """Ruby ``Object#untaint`` — no-op. Returns self."""
        return self

    def taint(self) -> "RubyString":
        return self

    def tainted(self) -> bool:
        return False

    def inspect(self) -> "RubyString":
        """Ruby ``inspect`` — quoted, escaped representation."""
        return RubyString('"' + self.data.replace('"', '\\"') + '"')

    def succ(self) -> "RubyString":
        """Ruby ``succ`` / ``next`` — successor string (e.g. "a" → "b", "z" → "aa")."""
        return RubyString(self._succ())

    def next(self) -> "RubyString":
        """Ruby ``next`` — alias for succ."""
        return self.succ()

    def _succ(self) -> str:
        """Compute the successor string."""
        if not self.data:
            return ""
        chars = list(self.data)
        i = len(chars) - 1
        while i >= 0:
            c = chars[i]
            if c == "z":
                chars[i] = "a"
                i -= 1
            elif c == "Z":
                chars[i] = "A"
                i -= 1
            elif c == "9":
                chars[i] = "0"
                i -= 1
            else:
                chars[i] = chr(ord(c) + 1)
                return "".join(chars)
        return (chars[0] if chars else "a") + "".join(chars)

    def count(self, *sets: Any) -> int:
        """Ruby ``count`` — count chars in the intersection of given char-sets."""
        if not sets:
            return len(self.data)
        chars = set(self._cs(sets[0]))
        for s in sets[1:]:
            chars &= set(self._cs(s))
        return sum(1 for c in self.data if c in chars)

    def sum(self) -> int:
        """Ruby ``sum`` — sum of byte values (UTF-8 encoded)."""
        return sum(self.data.encode("utf-8"))

    def encode(self, *args: Any) -> "RubyString":
        """Ruby ``String#encode`` — return a ``RubyString`` copy."""
        return RubyString(self.data)

    def force_encoding(self, _enc: Any) -> "RubyString":
        """Ruby ``String#force_encoding`` — return self."""
        return self

    @staticmethod
    def _cs(s: Any) -> str:
        """Coerce a char-set argument to a plain str."""
        return s.data if isinstance(s, UserString) else str(s)


def _ruby_template_to_struct(template: str, data_len: int = 0) -> str:
    """Convert a Ruby pack/unpack template (e.g. ``'l4'``, ``'ll'``, ``'C*'``)
    to a Python ``struct`` format string (little-endian)."""
    import re

    _MAP = {
        "l": "i",
        "L": "I",
        "i": "i",
        "I": "I",
        "s": "h",
        "S": "H",
        "v": "H",
        "V": "I",
        "c": "b",
        "C": "B",
        "q": "q",
        "Q": "Q",
        "f": "f",
        "d": "d",
        "x": "x",
    }
    out = ["<"]
    for m in re.finditer(r"([a-zA-Z])(\d+|\*)?", template):
        code, count = m.group(1), m.group(2)
        sc = _MAP.get(code, "B")
        if count == "*":
            import struct

            elem_sz = struct.calcsize("<" + sc)
            n = data_len // max(1, elem_sz)
            out.append(f"{n}{sc}")
        elif count:
            out.append(f"{count}{sc}")
        else:
            out.append(sc)
    return "".join(out)


# In Ruby the class is named ``String``. ``_reopen_class`` matches by
# ``__name__`` to detect ``class String`` reopens, so the Python class name
# must be ``String`` — otherwise reopening creates a subclass and
# ``isinstance(s, String)`` breaks for existing RubyString instances.
RubyString.__name__ = "String"

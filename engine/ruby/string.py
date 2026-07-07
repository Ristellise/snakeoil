"""Ruby String reimplemented as a str subclass.

String literals produce ``RubyString`` instances (via the transpiler), so Ruby
string methods (``to_i``, ``gsub``, ``index``, ``slice``, etc.) live here as
real methods. Custom ``def empty?`` / ``def include?`` in scripts override
these naturally. Operations return ``RubyString`` to preserve the type through
chains.

Ruby predicate methods (``empty?``, ``include?``, etc.) are suffixed ``_is``
by the transpiler (``?`` → ``_is``) and implemented here."""

from __future__ import annotations

import re
from typing import Any

from .array import Array


class RubyString(str):
    """A str subclass with Ruby String methods.

    All transformation methods return ``RubyString`` (not plain ``str``) so
    method chains preserve the Ruby type. Indexing returns ``RubyString`` for
    single chars or ``None`` for out-of-bounds (Ruby returns nil, not IndexError).
    """

    __slots__ = ()

    def __new__(cls, value: str = "") -> "RubyString":
        return super().__new__(cls, value)

    # --- conversions ---

    def to_i(self, base: int = 10) -> int:
        """Ruby ``to_i`` — parse leading integer, ignore trailing junk, 0 if none.

        With ``base=0``, auto-detects 0x/0b/0o prefixes.
        """
        s = self.lstrip()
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
        s = self.lstrip()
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
        return str(self)

    def chr(self) -> "RubyString":
        """Ruby ``chr`` — the first character as a string."""
        return RubyString(self[0]) if self else RubyString("")

    def ord(self) -> int:
        """Ruby ``ord`` — the codepoint of the first character."""
        return ord(self[0]) if self else 0

    def hex(self) -> int:
        """Ruby ``hex`` — parse as hexadecimal (delegates to to_i(16))."""
        return self.to_i(16)

    def oct(self) -> int:
        """Ruby ``oct`` — parse as octal (delegates to to_i(8))."""
        return self.to_i(8)

    # --- queries ---

    def empty_is(self) -> bool:
        """Ruby ``empty?`` — True if the string has length 0."""
        return len(self) == 0

    def clear(self) -> "RubyString":
        """Ruby ``String#clear`` — return an empty RubyString (str is immutable)."""
        return RubyString("")

    def include_is(self, other: Any) -> bool:
        """Ruby ``include?`` — True if *other* is a substring."""
        return other in self

    def size(self) -> int:
        """Ruby ``size`` — character count."""
        return len(self)

    def length(self) -> int:
        """Ruby ``length`` — alias for size."""
        return len(self)

    def bytesize(self) -> int:
        """Ruby ``bytesize`` — byte count (UTF-8 encoded)."""
        return len(self.encode("utf-8"))

    def index(self, sub: str, offset: int = 0) -> int | None:
        """Ruby ``index`` — find *sub* from *offset*, return position or nil.

        If *sub* is a regex pattern string, searches with that pattern.
        """
        if isinstance(sub, str):
            i = self.find(sub, offset)
            return None if i < 0 else i
        # sub is a regex pattern string
        m = re.compile(sub).search(self, offset)
        return m.start() if m else None

    def rindex(self, sub: str, offset: int | None = None) -> int | None:
        """Ruby ``rindex`` — rightmost index of *sub*, or nil if not found."""
        if isinstance(sub, str):
            i = self.rfind(sub, 0, offset) if offset is not None else self.rfind(sub)
            return None if i < 0 else i
        return None

    def start_with_is(self, *prefixes: str) -> bool:
        """Ruby ``start_with?`` — True if self starts with any of *prefixes*."""
        return self.startswith(prefixes)

    def end_with_is(self, *suffixes: str) -> bool:
        """Ruby ``end_with?`` — True if self ends with any of *suffixes*."""
        return self.endswith(suffixes)

    # --- case ---

    def upcase(self) -> "RubyString":
        """Ruby ``upcase`` — uppercase copy."""
        return RubyString(str.upper(self))

    def downcase(self) -> "RubyString":
        """Ruby ``downcase`` — lowercase copy."""
        return RubyString(str.lower(self))

    def capitalize(self) -> "RubyString":
        """Ruby ``capitalize`` — first char upper, rest lower."""
        return RubyString(str.capitalize(self))

    def swapcase(self) -> "RubyString":
        """Ruby ``swapcase`` — swap case of all chars."""
        return RubyString(str.swapcase(self))

    # --- strip ---

    def strip(self) -> "RubyString":
        """Ruby ``strip`` — remove leading/trailing whitespace."""
        return RubyString(str.strip(self))

    def lstrip(self) -> "RubyString":
        """Ruby ``lstrip`` — remove leading whitespace."""
        return RubyString(str.lstrip(self))

    def rstrip(self) -> "RubyString":
        """Ruby ``rstrip`` — remove trailing whitespace."""
        return RubyString(str.rstrip(self))

    def chomp(self, sep: str | None = None) -> "RubyString":
        """Ruby ``chomp`` — remove trailing record separator (\\n, \\r, or \\r\\n)."""
        if sep is None:
            if self.endswith("\r\n"):
                return RubyString(self[:-2])
            if self.endswith("\n") or self.endswith("\r"):
                return RubyString(self[:-1])
            return self
        return RubyString(self[: -len(sep)]) if self.endswith(sep) else self

    def chop(self) -> "RubyString":
        """Ruby ``chop`` — remove the last character."""
        return RubyString(self[:-1]) if self else self

    # --- transformation ---

    def reverse(self) -> "RubyString":
        """Ruby ``reverse`` — reversed copy."""
        return RubyString(self[::-1])

    def replace(self, other: str) -> "RubyString":
        """Ruby ``replace`` — return a new RubyString with *other*'s content.

        str is immutable, so we return a new instance rather than mutating.
        """
        return RubyString(other)

    def insert(self, index: int, other: str) -> "RubyString":
        """Ruby ``insert`` — insert *other* at *index* (negative = from end)."""
        if index < 0:
            index = max(0, len(self) + index)
        return RubyString(self[:index] + other + self[index:])

    def delete(self, *sets: str) -> "RubyString":
        """Ruby ``delete`` — remove chars in the intersection of given char-sets."""
        if not sets:
            return self
        chars = set(sets[0])
        for s in sets[1:]:
            chars &= set(s)
        return RubyString("".join(c for c in self if c not in chars))

    def delete_prefix(self, prefix: str) -> "RubyString":
        """Ruby ``delete_prefix`` — remove *prefix* if present."""
        return RubyString(self[len(prefix) :]) if self.startswith(prefix) else self

    def delete_suffix(self, suffix: str) -> "RubyString":
        """Ruby ``delete_suffix`` — remove *suffix* if present."""
        return (
            RubyString(self[: -len(suffix)])
            if suffix and self.endswith(suffix)
            else self
        )

    def squeeze(self, *sets: str) -> "RubyString":
        """Ruby ``squeeze`` — collapse runs of identical chars.

        With char-set args, only squeezes chars in the intersection of the sets.
        """
        if sets:
            allowed: set[str] | None = set()
            for s in sets:
                allowed |= set(s)
        else:
            allowed = None
        out = []
        prev: str | None = None
        for c in self:
            if c == prev and (allowed is None or c in allowed):
                continue
            out.append(c)
            prev = c
        return RubyString("".join(out))

    def tr(self, from_str: str, to_str: str) -> "RubyString":
        """Ruby ``tr`` — character translation with a-z style ranges.

        Supports ``^`` negation (translate chars NOT in from_str) and
        range expansion (``a-z`` → all chars from a to z).
        """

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

        src = expand(from_str)
        neg = bool(src and src[0] == "^")
        if neg:
            src = src[1:]
        dst = expand(to_str)
        table: dict[str, str] = {}
        for i, c in enumerate(src):
            table[c] = dst[i] if i < len(dst) else (dst[-1] if dst else "")
        if neg:
            return RubyString(
                "".join(table.get(c, to_str[-1] if to_str else "") for c in self)
            )
        return RubyString("".join(table.get(c, c) for c in self))

    def center(self, width: int, padstr: str = " ") -> "RubyString":
        """Ruby ``center`` — center self in a field of *width*, padded with *padstr*."""
        return RubyString(str.center(self, width, padstr[0] if padstr else " "))

    def ljust(self, width: int, padstr: str = " ") -> "RubyString":
        """Ruby ``ljust`` — left-justify self in a field of *width*."""
        return RubyString(str.ljust(self, width, padstr[0] if padstr else " "))

    def rjust(self, width: int, padstr: str = " ") -> "RubyString":
        """Ruby ``rjust`` — right-justify self in a field of *width*."""
        return RubyString(str.rjust(self, width, padstr[0] if padstr else " "))

    # --- splitting / slicing ---

    def split(self, sep: str | None = None, limit: int | None = None) -> "Array":
        """Ruby ``split`` — split into an Array of RubyStrings.

        With ``sep=None`` or ``" "``, splits on whitespace. If *sep* contains
        regex metacharacters, it's treated as a regex pattern.
        """
        if sep is None or sep == " ":
            parts = str.split(self) if sep == " " else str.split(self)
        elif isinstance(sep, str) and not any(c in sep for c in ".^$*+?()[]{}|\\"):
            parts = str.split(self, sep)
        else:
            # sep is a regex pattern string
            parts = re.split(sep, self)
        return Array([RubyString(p) for p in parts])

    def chars(self) -> "Array":
        """Ruby ``chars`` — Array of single-character RubyStrings."""
        return Array([RubyString(c) for c in self])

    def bytes(self) -> "Array":
        """Ruby ``bytes`` — Array of integer byte values (UTF-8)."""
        return Array(list(self.encode("utf-8")))

    def lines(self, sep: str | None = None) -> "Array":
        """Ruby ``lines`` — Array of line strings (split on *sep*, default \\n)."""
        if sep is None:
            sep = "\n"
        return Array([RubyString(s) for s in self.split(sep)])

    def each_char(self, func: Any = None) -> "RubyString":
        """Ruby ``each_char`` — call *func* with each char. Returns self."""
        if func:
            for c in self:
                func(RubyString(c))
        return self

    def each_line(self, func: Any = None, sep: str | None = None) -> "RubyString":
        """Ruby ``each_line`` — call *func* with each line. Returns self."""
        if func:
            for s in self.lines(sep):
                func(s)
        return self

    def slice(self, *args: Any) -> "RubyString | None":
        """Ruby ``slice`` / ``[]`` — extract a substring.

        Forms: ``slice(int)``, ``slice(int, len)``, ``slice(range)``,
        ``slice(regex)``. Returns nil if out of bounds.
        """
        if len(args) == 1:
            a = args[0]
            if isinstance(a, range):
                try:
                    return (
                        RubyString(self[a.start : a.stop])
                        if a.stop is not None
                        else RubyString(self[a.start :])
                    )
                except IndexError:
                    return None
            if isinstance(a, int):
                if a < 0:
                    a = len(self) + a
                return RubyString(self[a]) if 0 <= a < len(self) else None
            # regex pattern string -> first match
            m = re.search(a, self)
            return RubyString(m.group(0)) if m else None
        if len(args) == 2:
            start, length = args
            if start < 0:
                start = len(self) + start
            if start < 0 or start > len(self) or length < 0:
                return None
            return RubyString(self[start : start + length])
        return None

    def __getitem__(self, key: int | slice | tuple) -> "RubyString | None":
        """Index access — returns RubyString or nil (not IndexError).

        Supports Ruby's two-arg form ``str[start, length]`` via a tuple key
        (the transpiler emits ``str[(start, length)]`` for ``str[start, length]``).
        """
        if isinstance(key, tuple):
            # Ruby str[start, length] → substring of *length* chars from *start*
            start, length = key
            if start < 0:
                start = len(self) + start
            if start < 0 or start > len(self) or length < 0:
                return None
            return RubyString(super().__getitem__(slice(start, start + length)))
        if isinstance(key, int):
            if key < 0:
                key = len(self) + key
            if 0 <= key < len(self):
                return RubyString(super().__getitem__(key))
            return None
        if isinstance(key, slice):
            return RubyString(super().__getitem__(key))
        return super().__getitem__(key)  # type: ignore[return-value]

    # --- regex operations ---

    def gsub(self, pattern: str, replacement: Any = None, *rest: Any) -> "RubyString":
        """Ruby ``gsub`` — replace all matches of *pattern*.

        *replacement* can be a string (with ``\\1`` backrefs), a callable
        (called with each match), or a dict (match → replacement).
        """
        if replacement is None:
            # block form not supported here; return self unchanged
            return self
        if callable(replacement):
            return RubyString(re.sub(pattern, lambda m: replacement(m.group(0)), self))
        if isinstance(replacement, dict):
            return RubyString(
                re.sub(
                    pattern,
                    lambda m: str(replacement.get(m.group(0), m.group(0))),
                    self,
                )
            )
        # Ruby replacement strings use \1, \2 for backrefs; Python uses \1 too.
        return RubyString(re.sub(pattern, replacement, self))

    def gsub_bang(
        self, pattern: str, replacement: Any = None, *rest: Any
    ) -> "RubyString":
        """Ruby ``gsub!`` — in-place gsub (returns new RubyString since str is immutable)."""
        return self.gsub(pattern, replacement, *rest)

    def sub(self, pattern: str, replacement: Any = None, *rest: Any) -> "RubyString":
        """Ruby ``sub`` — replace first match of *pattern*."""
        if replacement is None:
            return self
        if callable(replacement):
            return RubyString(
                re.sub(pattern, lambda m: replacement(m.group(0)), self, count=1)
            )
        return RubyString(re.sub(pattern, replacement, self, count=1))

    def sub_bang(
        self, pattern: str, replacement: Any = None, *rest: Any
    ) -> "RubyString":
        """Ruby ``sub!`` — in-place sub (returns new RubyString since str is immutable)."""
        return self.sub(pattern, replacement, *rest)

    def scan(self, pattern: str) -> "Array":
        """Ruby ``scan`` — collect all matches of *pattern*.

        Without capture groups: Array of matched strings.
        With capture groups: Array of Arrays (one per match, one element per group).
        """
        rx = re.compile(pattern)
        result = Array([])
        for m in rx.finditer(self):
            if m.groups():
                result.append(
                    Array(
                        [RubyString(g) if g is not None else None for g in m.groups()]
                    )
                )
            else:
                result.append(RubyString(m.group(0)))
        return result

    def match(self, pattern: str) -> Any:
        """Ruby ``match`` — return a Match object (re.Match) or nil."""
        return re.search(pattern, self)

    def match_is(self, pattern: str) -> bool:
        """Ruby ``match?`` — True if *pattern* matches."""
        return self.match(pattern) is not None

    def scan_is(self, pattern: str) -> bool:
        """Ruby ``scan`` as a predicate — True if any match exists."""
        return len(self.scan(pattern)) > 0

    # --- operators (return RubyString) ---

    def __add__(self, other: str) -> "RubyString":
        return RubyString(super().__add__(other))

    def __radd__(self, other: str) -> "RubyString":
        return RubyString(other + str(self))

    def __mul__(self, n: int) -> "RubyString":
        return RubyString(super().__mul__(n))

    def __lshift__(self, other: Any) -> "RubyString":
        """Ruby ``<<`` — append *other*, return a new RubyString."""
        return RubyString(str(self) + str(other))

    def concat(self, other: Any) -> "RubyString":
        """Ruby ``String#concat`` — append *other*, return a new RubyString.

        Note: Ruby's ``concat`` modifies in place, but Python ``str`` is
        immutable. This returns a new string. Callers that chain
        (``s.concat(a).concat(b)``) work correctly; callers that rely on the
        original being modified do not (acceptable for crash-free execution).
        """
        return RubyString(str(self) + str(other))

    def __mod__(self, args: Any) -> "RubyString":
        """Ruby ``%`` — sprintf-style formatting."""
        return RubyString(super().__mod__(args))

    # --- misc ---

    def dup(self) -> "RubyString":
        """Ruby ``dup`` — shallow copy."""
        return RubyString(self)

    def clone(self) -> "RubyString":
        """Ruby ``clone`` — shallow copy."""
        return RubyString(self)

    def freeze(self) -> "RubyString":
        """Ruby ``freeze`` — no-op (strings are already immutable). Returns self."""
        return self

    def inspect(self) -> "RubyString":
        """Ruby ``inspect`` — quoted, escaped representation."""
        return RubyString('"' + self.replace('"', '\\"') + '"')

    def succ(self) -> "RubyString":
        """Ruby ``succ`` / ``next`` — successor string (e.g. "a" → "b", "z" → "aa")."""
        return RubyString(self._succ())

    def next(self) -> "RubyString":
        """Ruby ``next`` — alias for succ."""
        return self.succ()

    def _succ(self) -> str:
        """Compute the successor string."""
        if not self:
            return ""
        chars = list(self)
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

    def count(self, *sets: str) -> int:
        """Ruby ``count`` — count chars in the intersection of given char-sets."""
        if not sets:
            return len(self)
        chars = set(sets[0])
        for s in sets[1:]:
            chars &= set(s)
        return sum(1 for c in self if c in chars)

    def sum(self) -> int:
        """Ruby ``sum`` — sum of byte values (UTF-8 encoded)."""
        return sum(self.encode("utf-8"))

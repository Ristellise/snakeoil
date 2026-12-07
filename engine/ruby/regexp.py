"""Ruby ``Regexp`` wrapper, ``=~`` (``RE_MATCH``), and ``_re_compile``."""

from __future__ import annotations

import re
from typing import Any

from ._globals import g


class RubyRegexp:
    """Ruby ``Regexp`` wrapper around Python ``re.Pattern``.

    Provides Ruby ``Regexp#match``, ``match?``, ``source``, and ``===`` while
    delegating Python ``re.Pattern`` methods (``search``, ``sub``, ``split``,
    ``findall``, ``finditer``, ``pattern``, ``flags``) to the underlying
    compiled pattern.
    """

    def __init__(self, pattern: re.Pattern) -> None:
        self._pattern = pattern

    def __call__(self, *a: Any, **k: Any) -> RubyRegexp:
        return self

    @property
    def pattern(self) -> str:
        return self._pattern.pattern

    @property
    def flags(self) -> int:
        return self._pattern.flags

    def search(self, string: Any, *args: Any) -> Any:
        if string is None:
            return None
        return self._pattern.search(str(string), *args)

    def sub(self, repl: Any, string: Any, count: int = 0) -> str:
        return self._pattern.sub(repl, str(string), count=count)

    def split(self, string: Any, maxsplit: int = 0) -> list[str]:
        return self._pattern.split(str(string), maxsplit=maxsplit)

    def finditer(self, string: Any, *args: Any) -> Any:
        return self._pattern.finditer(str(string), *args)

    def findall(self, string: Any, *args: Any) -> list[Any]:
        return self._pattern.findall(str(string), *args)

    def match(self, string: Any, pos: int = 0) -> Any:
        """Ruby ``Regexp#match(str[, pos])`` — search anywhere in *str*, set ``$1..$N``."""
        if string is None:
            return None
        s = str(string)
        m = self._pattern.search(s, int(pos))
        if m:
            for i, grp in enumerate(m.groups()):
                setattr(g, f"group_{i + 1}", grp)
            return m
        return None

    def match_is(self, string: Any, pos: int = 0) -> bool:
        """Ruby ``Regexp#match?(str[, pos])`` — boolean match test."""
        if string is None:
            return False
        return self._pattern.search(str(string), int(pos)) is not None

    def source(self) -> Any:
        """Ruby ``Regexp#source`` — pattern source string."""
        from .string import RubyString

        return RubyString(self._pattern.pattern)

    def __getattr__(self, name: str) -> Any:
        from .metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __repr__(self) -> str:
        return f"/{self._pattern.pattern}/"


_REGEX_TYPES = (re.Pattern, RubyRegexp)


def RE_MATCH(a: Any, b: Any) -> int | None:
    """Ruby ``=~`` operator — regex search, sets ``$~`` capture groups on ``g``.

    Handles both ``string =~ /regex/`` and ``/regex/ =~ string``.
    Returns the match start index, or ``None`` if no match. Capture groups are
    stored as ``g.group_1``, ``g.group_2``, etc. (matching Ruby's ``$1``, ``$2``).
    """
    if a is None or b is None:
        return None
    if isinstance(b, _REGEX_TYPES):
        rx, target = b, str(a)
    elif isinstance(a, _REGEX_TYPES):
        rx, target = a, str(b)
    else:
        rx, target = re.compile(str(a)), str(b)
    match = rx.search(target)
    for k in range(1, 10):
        setattr(g, f"group_{k}", None)
    if match:
        from .string import RubyString

        for i, group in enumerate(match.groups()):
            setattr(g, f"group_{i + 1}", RubyString(group) if group is not None else None)
        return match.start()
    return None



def _re_compile(pattern: str, flags_str: str = "") -> Any:
    """Compile a regex pattern, falling back to the string on error.

    Ruby regex syntax differs from Python in edge cases (``\\e`` for ESC,
    ``^``/``$`` matching line boundaries by default, ``/m`` meaning DOTALL).
    If ``re.compile`` fails, return the pattern string so string methods can
    still use it as a literal search.
    """
    import re

    # Translate Ruby \e (ESC 0x1b) when not preceded by an escaped backslash
    pat = re.sub(r"(?<!\\)((?:\\\\)*)\\e", lambda m: m.group(1) + "\x1b", str(pattern))
    flags = re.MULTILINE
    if "i" in flags_str:
        flags |= re.IGNORECASE
    if "m" in flags_str:
        flags |= re.DOTALL
    if "x" in flags_str:
        flags |= re.VERBOSE
    try:
        return RubyRegexp(re.compile(pat, flags))
    except (re.error, Exception):
        return pat



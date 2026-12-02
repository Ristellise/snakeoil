"""Ruby ``Time`` reimplemented over Python ``datetime``.

Per ``.tmp/rgss/sc_time.html`` (RGSS3 = Ruby 1.9): ``Time`` extends
``Object``, includes ``Comparable``, and provides ``Time.now``, ``+``/``-``/
``<=>``, ``strftime``, and the accessors ``sec``/``min``/``hour``/``mday``/
``mon``/``year``/``wday``.

``Time.at`` (standard Ruby, not in the RGSS3 helpfile) is also provided — the
game uses it as a sentinel timestamp (``Time.at(0)``).

The epoch seconds (``_ts``) are the source of truth; a naive local
``datetime`` (``_dt``) is derived from it only for component access and
``strftime``. We do NOT round-trip via ``datetime.timestamp()`` — on Windows
that raises ``OSError`` for some instants (e.g. ``fromtimestamp(0)``) because
the C ``mktime`` path rejects them. ``strftime`` delegates to
``datetime.strftime`` since Ruby and Python share the documented directive
set (``%Y %m %d %H %M %S %j %A %a %B %b %p %w %U %W %X %x %Z %%``).
"""

from __future__ import annotations

import datetime as _dt
import time as _time
from typing import Any

from .metaprogramming import RubyObject


class Time(RubyObject):
    """Ruby ``Time`` — an instant in local time."""

    def __init__(self, ts: float) -> None:
        # ``_ts`` (epoch seconds) is the source of truth; ``_dt`` is the
        # naive local datetime for component access / strftime. Both names
        # start with ``_`` so ``RubyObject.__setattr__`` keeps them as-is.
        self._ts = float(ts)
        self._dt = _dt.datetime.fromtimestamp(self._ts)

    # --- class methods ---

    @classmethod
    def now(cls) -> "Time":
        """Ruby ``Time.now`` — the current local time."""
        return cls(_time.time())

    @classmethod
    def at(cls, epoch: Any) -> "Time":
        """Ruby ``Time.at(seconds)`` — a Time at the given epoch (local)."""
        return cls(float(epoch))

    # --- accessors ---

    def sec(self) -> int:
        return self._dt.second

    def usec(self) -> int:
        """Ruby ``Time#usec`` — microseconds (0..999999)."""
        return self._dt.microsecond

    tv_usec = usec

    def min(self) -> int:
        return self._dt.minute

    def hour(self) -> int:
        return self._dt.hour

    def mday(self) -> int:
        return self._dt.day

    def mon(self) -> int:
        return self._dt.month

    def month(self) -> int:
        """Alias for ``mon`` (Ruby accepts both)."""
        return self._dt.month

    def year(self) -> int:
        return self._dt.year

    def wday(self) -> int:
        """Day of the week: Sunday=0 .. Saturday=6 (Ruby convention)."""
        # Python weekday(): Monday=0 .. Sunday=6 → shift so Sunday=0.
        return (self._dt.weekday() + 1) % 7

    # --- conversions ---

    def to_i(self) -> int:
        return int(self._ts)

    def to_f(self) -> float:
        return self._ts

    def to_s(self) -> str:
        # Ruby Time#to_s (local): "YYYY-MM-DD HH:MM:SS" (offset omitted —
        # naive datetime has no zone).
        return self._dt.strftime("%Y-%m-%d %H:%M:%S")

    def inspect(self) -> str:
        return self._dt.strftime("%Y-%m-%d %H:%M:%S")

    def strftime(self, format: Any) -> str:
        """Ruby ``Time#strftime(format)`` — format per directive string."""
        return self._dt.strftime(str(format))

    # --- arithmetic ---

    def __add__(self, other: Any) -> "Time":
        # Time + numeric -> Time (later by other seconds).
        if isinstance(other, Time):
            return NotImplemented
        return Time(self._ts + float(other))

    def __sub__(self, other: Any) -> Any:
        if isinstance(other, Time):
            # Time - Time -> Float (seconds between them).
            return self._ts - other._ts
        # Time - numeric -> Time (earlier by other seconds).
        return Time(self._ts - float(other))

    # --- comparison (Comparable is a no-op, so provide operators directly) ---
    # Ruby's <=> accepts a Time or a numeric (seconds since epoch). We
    # implement rich comparisons so both ``Time < Time`` and the reflected
    # ``numeric < Time`` (e.g. float from File.mtime vs Time.at(0)) work.

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Time):
            return self._ts == other._ts
        if isinstance(other, (int, float)):
            return self._ts == float(other)
        return NotImplemented

    def __lt__(self, other: object) -> bool:
        if isinstance(other, Time):
            return self._ts < other._ts
        if isinstance(other, (int, float)):
            return self._ts < float(other)
        return NotImplemented

    def __le__(self, other: object) -> bool:
        if isinstance(other, Time):
            return self._ts <= other._ts
        if isinstance(other, (int, float)):
            return self._ts <= float(other)
        return NotImplemented

    def __gt__(self, other: object) -> bool:
        if isinstance(other, Time):
            return self._ts > other._ts
        if isinstance(other, (int, float)):
            return self._ts > float(other)
        return NotImplemented

    def __ge__(self, other: object) -> bool:
        if isinstance(other, Time):
            return self._ts >= other._ts
        if isinstance(other, (int, float)):
            return self._ts >= float(other)
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._ts)

    # Python display helpers (RubyObject.to_s/inspect are overridden above,
    # but ``str()``/``repr()`` go through these).
    def __str__(self) -> str:
        return self.to_s()

    def __repr__(self) -> str:
        return self.inspect()

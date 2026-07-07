"""RGSS engine-specific functions: data loading, message boxes, entry points.

``load_data`` reads Ruby Marshal files (``.rxdata``/``.rvdata``) via
``rubymarshal``. ``rgss_main`` is the RGSS entry point. ``msgbox``/``msgbox_p``
are debug message boxes (printed to stdout here)."""

from __future__ import annotations

import struct
from collections.abc import Callable
from typing import Any

import os

from rubymarshal import classes as _marshal_classes
from rubymarshal.reader import load as _marshal_load

# Candidate directories to search for data files (``.rvdata2``/``.rxdata``).
# The engine tries the filename as-is, then each prefix.
_DATA_SEARCH_PATHS: list[str] = [
    "",
    "unpacked_game/",
    "unpacked_game/Data/",
    "Data/",
    "../",
    "../Data/",
]


# --- Monkey-patch RubyObject for Ruby-style attribute access ---
# rubymarshal's RubyObject stores instance variables in ``.attributes`` with
# ``@``-prefixed keys (e.g. ``@start_map_id``). Ruby code accesses them as
# ``obj.start_map_id`` (no ``@``). The transpiler always emits ``()`` for
# method calls (Ruby doesn't distinguish method calls from attr reads), so
# attribute values must be callable — calling them returns the value.
_orig_getattr = getattr(_marshal_classes.RubyObject, "__getattr__", None)


class _RubyMethodMixin:
    """Mixin adding common Ruby methods to _make_callable dynamic subclasses.

    These methods work on any wrapped value type (int, float, str, etc.).
    """

    def zero_is(self) -> bool:
        """Ruby ``Numeric#zero?``."""
        return self == 0

    def nil_is(self) -> bool:
        """Ruby ``Object#nil?``."""
        return False

    def to_i(self) -> int:
        """Ruby ``Object#to_i``."""
        return int(self)

    def to_f(self) -> float:
        """Ruby ``Object#to_f``."""
        return float(self)

    def to_s(self) -> str:
        """Ruby ``Object#to_s``."""
        return str(self)

    def to_a(self) -> list:
        """Ruby ``Object#to_a``."""
        return [self]

    def next(self) -> Any:
        """Ruby ``Integer#next`` — returns self + 1."""
        return self + 1

    def pred(self) -> Any:
        """Ruby ``Integer#pred`` — returns self - 1."""
        return self - 1

    def abs(self) -> Any:
        """Ruby ``Numeric#abs``."""
        return abs(self)

    def inspect(self) -> str:
        """Ruby ``Object#inspect``."""
        return repr(self)

    def class_(self) -> type:
        """Ruby ``Object#class``."""
        return type(self).__bases__[0] if type(self).__name__ == "_C" else type(self)

    def is_a_is(self, cls: type) -> bool:
        """Ruby ``Object#is_a?``."""
        return isinstance(self, cls)

    def kind_of_is(self, cls: type) -> bool:
        """Ruby ``Object#kind_of?``."""
        return isinstance(self, cls)

    def instance_of_is(self, cls: type) -> bool:
        """Ruby ``Object#instance_of?``."""
        return type(self) is cls

    def respond_to_is(self, name: str) -> bool:
        """Ruby ``Object#respond_to?``."""
        return hasattr(self, name)


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable value so ``value()`` returns *value*.

    Uses a dynamic subclass of the value's type so all native operations
    (``==``, ``+``, ``[]``, ``len()``, etc.) work unchanged. Falls back to a
    proxy for types that can't be subclassed (``NoneType``, ``bool``).
    Adds Ruby methods (``zero?``, ``to_i``, ``to_s``, etc.) via mixin.
    """
    if callable(value):
        return value
    base = type(value)
    # NoneType and bool can't be subclassed — use proxies.
    if base is type(None):
        return _CallableNone
    if base is bool:
        return _CallableBool(value)
    try:
        return type(
            "_C",
            (base, _RubyMethodMixin),
            {"__call__": lambda self, *a, **k: self},
        )(value)
    except (TypeError, ValueError):
        return _CallableNone if value is None else value


class _CallableNoneType:
    """A callable None proxy: ``_CallableNone()`` returns ``None``.

    Behaves like ``None`` in truthiness and comparisons.
    """

    __bool__ = lambda self: False
    __eq__ = lambda self, other: other is None
    __ne__ = lambda self, other: other is not None
    __hash__ = lambda self: hash(None)
    __repr__ = lambda self: "None"
    __str__ = lambda self: "None"
    __call__ = lambda self, *a, **k: self

    def zero_is(self) -> bool:
        return False

    def nil_is(self) -> bool:
        return True

    def to_i(self) -> int:
        return 0

    def to_s(self) -> str:
        return ""

    def to_a(self) -> list:
        return []

    def to_f(self) -> float:
        return 0.0

    def inspect(self) -> str:
        return "nil"

    def class_(self) -> type:
        return type(None)

    def is_a_is(self, cls: type) -> bool:
        return cls is type(None)

    def kind_of_is(self, cls: type) -> bool:
        return cls is type(None)

    def instance_of_is(self, cls: type) -> bool:
        return cls is type(None)

    def respond_to_is(self, name: str) -> bool:
        return False


_CallableNone = _CallableNoneType()


class _CallableBool:
    """A callable bool proxy: ``_CallableBool(True)()`` returns ``True``.

    ``bool`` can't be subclassed in Python, so this proxy delegates the
    common bool operations. ``__call__`` returns the wrapped value.
    """

    __slots__ = ("_value",)

    def __init__(self, value: Any) -> None:
        self._value = bool(value)

    def __call__(self, *a: Any, **k: Any) -> "_CallableBool":
        return self

    def __bool__(self) -> bool:
        return self._value

    def __eq__(self, other: Any) -> bool:
        return self._value == other

    def __ne__(self, other: Any) -> bool:
        return self._value != other

    def zero_is(self) -> bool:
        return not self._value

    def nil_is(self) -> bool:
        return False

    def to_i(self) -> int:
        return int(self._value)

    def to_s(self) -> str:
        return str(self._value)

    def inspect(self) -> str:
        return repr(self._value)

    def is_a_is(self, cls: type) -> bool:
        return cls is bool

    def kind_of_is(self, cls: type) -> bool:
        return cls is bool

    def instance_of_is(self, cls: type) -> bool:
        return cls is bool

    def respond_to_is(self, name: str) -> bool:
        return hasattr(self, name)

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return repr(self._value)

    def __int__(self) -> int:
        return int(self._value)

    def __and__(self, other: Any) -> bool:
        return self._value and other

    def __or__(self, other: Any) -> bool:
        return self._value or other

    def __rand__(self, other: Any) -> bool:
        return other and self._value

    def __ror__(self, other: Any) -> bool:
        return other or self._value


def _ruby_object_getattr(self: Any, name: str) -> Any:
    # Try @-prefixed key first (Ruby instance variable).
    # The transpiler converts @list -> self._list, so when name starts with
    # '_', also check @{name[1:]} (the original Ruby ivar name).
    attrs = self.__dict__.get("attributes", {})
    if f"@{name}" in attrs:
        return _make_callable(_rubyfy(attrs[f"@{name}"]))
    if name.startswith("_") and f"@{name[1:]}" in attrs:
        return _make_callable(_rubyfy(attrs[f"@{name[1:]}"]))
    if name in attrs:
        return _make_callable(_rubyfy(attrs[name]))
    # Check if a Python class was defined for this ruby_class_name
    # (e.g. scripts reopen RPG::Event::Page and add methods). Look up
    # the class in the caller's globals and delegate method calls to it.
    ruby_name = self.__dict__.get("ruby_class_name", "")
    if ruby_name and not name.startswith("__"):
        import sys

        # Walk frames to find the shared namespace (has 'RPG' in globals)
        frame = sys._getframe(1)
        ns = None
        while frame is not None:
            if "RPG" in frame.f_globals:
                ns = frame.f_globals
                break
            frame = frame.f_back
        if ns is not None:
            parts = ruby_name.split("::")
            cls = ns.get(parts[0])
            for part in parts[1:]:
                cls = getattr(cls, part, None) if cls is not None else None
                if cls is None:
                    break
            if cls is not None and isinstance(cls, type):
                method = getattr(cls, name, None)
                if method is not None:
                    # Bind the method to this marshal object so `self` works
                    import types

                    bound = types.MethodType(method, self)
                    return bound
    # Ruby returns nil for missing instance vars
    return _CallableNone


# RubyObject itself should be callable (returns self) so nested attribute
# chains like ``obj.airship()`` work.
def _ruby_object_call(self: Any, *args: Any, **kwargs: Any) -> Any:
    return self


if _orig_getattr is None:
    _marshal_classes.RubyObject.__getattr__ = _ruby_object_getattr
    _marshal_classes.RubyObject.__call__ = _ruby_object_call


def _resolve_data_path(filename: str) -> str | None:
    """Search candidate directories for *filename*. Return the first match."""
    name = str(filename)
    for prefix in _DATA_SEARCH_PATHS:
        candidate = os.path.join(prefix, name) if prefix else name
        if os.path.isfile(candidate):
            return candidate
    return None


def _rubyfy(obj: Any) -> Any:
    """Recursively convert Marshal data to Ruby types.

    Converts plain ``list`` → ``Array``, ``dict`` → ``Hash``, ``str`` →
    ``RubyString``, and rubymarshal's ``RubyString`` (bytes wrapper) → our
    ``RubyString``. ``RubyObject`` instances have their ``.attributes`` values
    rubyfied in place so all nested data has Ruby methods.
    ``UserDef`` objects with known class names (e.g. ``Table``) are
    reconstructed into their engine counterparts.
    """
    from engine.ruby.array import Array
    from engine.ruby.hash import Hash
    from engine.ruby.string import RubyString

    # rubymarshal's RubyString wraps bytes in .text — convert to our RubyString
    if isinstance(obj, _marshal_classes.RubyString):
        raw = obj.__dict__.get("text", b"")
        try:
            return RubyString(raw.decode("utf-8"))
        except (UnicodeDecodeError, AttributeError):
            return RubyString(str(raw))
    if isinstance(obj, list) and not isinstance(obj, Array):
        return Array(_rubyfy(x) for x in obj)
    if isinstance(obj, dict) and not isinstance(obj, Hash):
        return Hash({_rubyfy(k): _rubyfy(v) for k, v in obj.items()})
    if isinstance(obj, str) and not isinstance(obj, RubyString):
        return RubyString(obj)
    # UserDef: reconstruct known classes (Table, Color, Tone, Rect)
    if isinstance(obj, _marshal_classes.UserDef):
        name = obj.__dict__.get("ruby_class_name", "")
        if name == "Table":
            return _load_table(obj._private_data)
    # RubyObject: rubyfy all attribute values in place
    if isinstance(obj, _marshal_classes.RubyObject):
        attrs = obj.__dict__.get("attributes", {})
        for k in list(attrs):
            attrs[k] = _rubyfy(attrs[k])
        return obj
    return obj


def _load_table(data: bytes) -> Any:
    """Reconstruct an RGSS ``Table`` from its Marshal ``_dump`` bytes.

    Format: ``dim(i32) xsize(i32) ysize(i32) zsize(i32) total(i32)`` followed
    by ``total`` little-endian ``int16`` values.
    """
    from engine.builtin import Table

    if len(data) < 20:
        return Table(1)
    dim, xsize, ysize, zsize, total = struct.unpack_from("<5i", data, 0)
    table = Table(xsize, ysize, zsize)
    values = struct.unpack_from(f"<{total}h", data, 20)
    table.data = list(values)
    return table


def load_data(filename: str) -> Any:
    """Ruby ``load_data`` — load a Ruby Marshal file. Returns ``None`` on failure."""
    path = _resolve_data_path(filename)
    if path is None:
        print(f"Failed to load data {filename}: file not found")
        return None
    try:
        with open(path, "rb") as f:
            return _rubyfy(_marshal_load(f))
    except Exception as e:
        print(f"Failed to load data {filename}: {e}")
        return None


def msgbox(msg: Any) -> None:
    """Ruby ``msgbox`` — print a message (debug)."""
    print(f"MSGBOX: {msg}")


def msgbox_p(*args: Any) -> None:
    """Ruby ``msgbox_p`` — print multiple values (debug)."""
    print(f"MSGBOX_P: {args}")


def rgss_main(func: Callable[[], Any]) -> None:
    """Ruby ``rgss_main`` — run the game's main block.

    On error, logs the full traceback to ``crash.log`` and exits the process
    with code 1 (a real crash, not a silent swallow). On normal completion,
    also exits — the game loop lives inside *func*, not in ``main()``.
    """
    from .. import crash_log

    try:
        func()
    except SystemExit:
        raise
    except Exception as e:
        crash_log.log_exception("rgss_main", e)
        print(f"\n*** RGSS Main error: {e} ***\nSee crash.log for details.")
        raise SystemExit(1) from e
    # Game ended normally — exit cleanly.
    raise SystemExit(0)


def rgss_stop() -> None:
    """Ruby ``rgss_stop`` — request the main loop to stop. No-op."""
    pass

"""RGSS engine-specific functions: data loading, message boxes, entry points.

``load_data`` reads Ruby Marshal files (``.rxdata``/``.rvdata``) via
``rubymarshal``. ``rgss_main`` is the RGSS entry point. ``msgbox``/``msgbox_p``
are debug message boxes (printed to stdout here)."""

from __future__ import annotations

import struct
from collections.abc import Callable
from typing import Any

import os
from io import BytesIO

from rubymarshal import classes as _marshal_classes
from rubymarshal.reader import load as _marshal_load

# Candidate directories to search for loose data files (development fallback).
_DATA_SEARCH_PATHS: list[str] = [
    "",
    "Data/",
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

    def zero(self) -> bool:
        """Ruby ``Numeric#zero?``."""
        return self == 0

    def nil(self) -> bool:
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

    def is_a(self, cls: type) -> bool:
        """Ruby ``Object#is_a?``."""
        return isinstance(self, cls)

    def kind_of(self, cls: type) -> bool:
        """Ruby ``Object#kind_of?``."""
        return isinstance(self, cls)

    def instance_of(self, cls: type) -> bool:
        """Ruby ``Object#instance_of?``."""
        return type(self) is cls

    def respond_to(self, name: str) -> bool:
        """Ruby ``Object#respond_to?``."""
        return hasattr(self, name)


_callable_class_cache: dict[type, type] = {}


def _return_none() -> None:
    return None


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable value so ``value()`` returns *value*.

    Uses a dynamic subclass of the value's type so all native operations
    (``==``, ``+``, ``[]``, ``len()``, etc.) work unchanged. Falls back to a
    proxy for types that can't be subclassed (``NoneType``, ``bool``).
    Adds Ruby methods (``zero?``, ``to_i``, ``to_s``, etc.) via mixin.

    The wrapper class is cached per type — creating a new class via
    ``type()`` on every call is extremely expensive.
    """
    if callable(value):
        from engine.ruby.metaprogramming import _RubyMethod
        import types

        if isinstance(value, (_RubyMethod, types.FunctionType, types.MethodType)):
            return lambda *a, _v=value, **k: _v
        return value
    base = type(value)
    # NoneType and bool can't be subclassed — use proxies.
    if base is type(None):
        return _CallableNone
    if base is bool:
        return _CallableBool(value)
    cls = _callable_class_cache.get(base)
    if cls is None:
        try:
            cls = type(
                "_C",
                (base, _RubyMethodMixin),
                {
                    "__call__": lambda self, *a, **k: self,
                    "__reduce__": lambda self, _b=base: (_b, (_b(self),)),
                },
            )
            _callable_class_cache[base] = cls
        except (TypeError, ValueError):
            return _CallableNone if value is None else value
    try:
        return cls(value)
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

    def __reduce__(self) -> tuple[Any, tuple[()]]:
        return (_return_none, ())

    def __getattr__(self, name: str) -> Any:
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def zero(self) -> bool:
        return False

    def nil(self) -> bool:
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

    def is_a(self, cls: type) -> bool:
        return cls is type(None)

    def kind_of(self, cls: type) -> bool:
        return cls is type(None)

    def instance_of(self, cls: type) -> bool:
        return cls is type(None)

    def respond_to(self, name: str) -> bool:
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

    def __reduce__(self) -> tuple[Any, tuple[bool]]:
        return (bool, (self._value,))

    def __getattr__(self, name: str) -> Any:
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __bool__(self) -> bool:
        return self._value

    def __eq__(self, other: Any) -> bool:
        return self._value == other

    def __ne__(self, other: Any) -> bool:
        return self._value != other

    def __xor__(self, other: Any) -> bool:
        return self._value ^ bool(other)

    def __rxor__(self, other: Any) -> bool:
        return bool(other) ^ self._value

    def __and__(self, other: Any) -> bool:
        return self._value and bool(other)

    def __rand__(self, other: Any) -> bool:
        return bool(other) and self._value

    def __or__(self, other: Any) -> bool:
        return self._value or bool(other)

    def __ror__(self, other: Any) -> bool:
        return bool(other) or self._value

    def zero(self) -> bool:
        return not self._value

    def nil(self) -> bool:
        return False

    def to_i(self) -> int:
        return int(self._value)

    def to_s(self) -> str:
        return str(self._value)

    def inspect(self) -> str:
        return repr(self._value)

    def is_a(self, cls: type) -> bool:
        return cls is bool

    def kind_of(self, cls: type) -> bool:
        return cls is bool

    def instance_of(self, cls: type) -> bool:
        return cls is bool

    def respond_to(self, name: str) -> bool:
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
    # Fallback: remap foo_is/foo_bang → foo (Ruby ?/! suffixes).
    if name.endswith("_is") and len(name) > 3:
        return _ruby_object_getattr(self, name[:-3])
    if name.endswith("_bang") and len(name) > 5:
        return _ruby_object_getattr(self, name[:-5])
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
    """Search loose-file directories (including active game_dir/RTP) for *filename*."""
    from . import archive

    name = str(filename).replace("\\", "/")
    candidates = [name]
    if not name.startswith("Data/"):
        candidates.append("Data/" + name)
    for cand in candidates:
        found = archive.resolve_loose(cand)
        if found is not None:
            return found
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
    # rubymarshal returns raw ``bytes`` for some strings (no encoding
    # wrapper, e.g. empty/event-name fields); treat them as Ruby strings.
    if isinstance(obj, (bytes, bytearray)):
        try:
            return RubyString(bytes(obj).decode("utf-8"))
        except UnicodeDecodeError:
            return RubyString(bytes(obj).decode("latin-1"))
    if isinstance(obj, list) and not isinstance(obj, Array):
        return Array(_rubyfy(x) for x in obj)
    if isinstance(obj, dict) and not isinstance(obj, Hash):
        return Hash({_rubyfy(k): _rubyfy(v) for k, v in obj.items()})
    if isinstance(obj, str) and not isinstance(obj, RubyString):
        return RubyString(obj)
    # UserDef: reconstruct known classes (Table, Color, Tone, Rect)
    if isinstance(obj, _marshal_classes.UserDef):
        from engine.builtin import Color, Rect, Tone

        name = obj.__dict__.get("ruby_class_name", "")
        raw_data = getattr(obj, "_private_data", b"")
        if name == "Table":
            return _load_table(raw_data)
        if name == "Tone" and len(raw_data) >= 32:
            r, g, b, gray = struct.unpack_from("<4d", raw_data, 0)
            return Tone(r, g, b, gray)
        if name == "Color" and len(raw_data) >= 32:
            r, g, b, a = struct.unpack_from("<4d", raw_data, 0)
            return Color(r, g, b, a)
        if name == "Rect" and len(raw_data) >= 16:
            x, y, w, h = struct.unpack_from("<4i", raw_data, 0)
            return Rect(x, y, w, h)
    # RubyObject: reconstruct into a real engine class if registered (e.g.
    # ``ruby_class_name == "RPG::Weapon"`` → ``RPG__Weapon`` instance), so
    # ``isinstance``/``class_()``/reopened methods work. Unknown names fall
    # through to the in-place rubyfy path.
    if isinstance(obj, _marshal_classes.RubyObject):
        from . import rpg as _rpg_data
        ruby_name = obj.__dict__.get("ruby_class_name", "")
        cls = _rpg_data.RUBY_CLASS_REGISTRY.get(ruby_name)
        if cls is not None:
            inst = cls.__new__(cls)  # skip __init__ — marshal has real values
            attrs = obj.__dict__.get("attributes", {})
            for k, v in attrs.items():
                # @name -> self._name (transpiler ivar convention)
                setattr(inst, "_" + k.lstrip("@"), _rubyfy(v))
            return inst
        # Unknown RubyObject: rubyfy all attribute values in place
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


# In-memory save store for runtime save_data / load_data calls.
_saved_data: dict[str, Any] = {}


def save_data(obj: Any, filename: str) -> None:
    """Ruby ``save_data(obj, filename)`` — save *obj* for *filename*."""
    import copy

    key = str(filename).replace("\\", "/")
    _saved_data[key] = copy.deepcopy(obj)


def load_data(filename: str) -> Any:
    """Ruby ``load_data`` — load a Ruby Marshal file. Returns ``None`` on failure.

    Tries in-memory ``save_data`` store first, then the RGSS3A archive, then
    loose files on disk.
    """
    name = str(filename).replace("\\", "/")
    if name in _saved_data:
        import copy

        return copy.deepcopy(_saved_data[name])
    from . import archive

    # Try archive — names are stored as "Data/Actors.rvdata2".
    # Scripts may pass "Data/Actors.rvdata2" or just "Actors.rvdata2".
    archive_names = [name]
    if not name.startswith("Data/"):
        archive_names.append("Data/" + name)
    for aname in archive_names:
        raw = archive.read(aname)
        if raw is not None:
            try:
                return _rubyfy(_marshal_load(BytesIO(raw)))
            except Exception as e:
                print(f"Failed to load data {filename}: {e}")
                return None

    # Fallback: loose file on disk.
    path = _resolve_data_path(name)
    if path is not None:
        try:
            with open(path, "rb") as f:
                return _rubyfy(_marshal_load(f))
        except Exception as e:
            print(f"Failed to load data {filename}: {e}")
            return None

    archive.log_missing_asset("data", str(filename))
    raise FileNotFoundError(str(filename))


def msgbox(msg: Any) -> None:
    """Ruby ``msgbox`` — print a message (debug)."""
    print(f"MSGBOX: {msg}")


def msgbox_p(*args: Any) -> None:
    """Ruby ``msgbox_p`` — print multiple values (debug)."""
    print(f"MSGBOX_P: {args}")


def save_crash_state(path: str = "crash_state.bin") -> str | None:
    """Serialize live ``$game_*`` objects via ``Marshal.dump`` for crash inspection/reload."""
    import io
    from engine.ruby import Marshal, g
    from engine.ruby.hash import Hash

    state = Hash()
    for key in (
        "game_system",
        "game_timer",
        "game_message",
        "game_switches",
        "game_variables",
        "game_self_switches",
        "game_actors",
        "game_party",
        "game_troop",
        "game_map",
        "game_player",
        "savec",
    ):
        val = getattr(g, key, None)
        if val is None:
            continue
        try:
            probe = io.BytesIO()
            Marshal.dump(val, probe)
            state[key] = val
        except Exception:
            continue
    if not state:
        return None
    try:
        buf = io.BytesIO()
        Marshal.dump(state, buf)
        data = buf.getvalue()
        if not data:
            return None
        with open(path, "wb") as f:
            f.write(data)
        return path
    except Exception:
        return None


def load_crash_state(path: str, namespace: dict) -> bool:
    """Restore ``$game_*`` objects from a ``crash_state.bin`` file or ``.tar.gz`` crash bundle."""
    import io
    import tarfile
    from engine.ruby import Marshal, g

    if not os.path.isfile(path):
        return False
    if tarfile.is_tarfile(path):
        with tarfile.open(path, "r:*") as tf:
            member = None
            for m in tf.getmembers():
                if os.path.basename(m.name) == "crash_state.bin":
                    member = m
                    break
            if member is None:
                return False
            extracted = tf.extractfile(member)
            if extracted is None:
                return False
            state = Marshal.load(io.BytesIO(extracted.read()), namespace=namespace)
    else:
        with open(path, "rb") as f:
            state = Marshal.load(f, namespace=namespace)
    if isinstance(state, dict):
        for k, v in state.items():
            setattr(g, str(k), v)
        return True
    return False


def _next_crash_bundle_path(crash_dir: str = "crashes") -> str:
    """Return a unique timestamped ``crashes/crash_YYYYMMDD_HHMMSS.tar.gz`` path."""
    from datetime import datetime

    os.makedirs(crash_dir, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    candidate = os.path.join(crash_dir, f"crash_{stamp}.tar.gz")
    suffix = 1
    while os.path.exists(candidate):
        candidate = os.path.join(crash_dir, f"crash_{stamp}_{suffix}.tar.gz")
        suffix += 1
    return candidate


def rgss_main(func: Callable[[], Any]) -> None:
    """Ruby ``rgss_main`` — run the game's main block.

    On error, packages a self-contained timestamped crash bundle
    (``crashes/crash_YYYYMMDD_HHMMSS.tar.gz``) containing:
    1. Screenshot of the last frame drawn (``crash_frame.png``)
    2. Deterministic TAS input replay script (``crash_repro.txt``)
    3. Serialized Marshal game-state snapshot (``crash_state.bin``)
    4. Full stack trace + per-frame locals + game context (``crash.log``)
    """
    import tarfile
    import tempfile
    from .. import crash_log
    from ..core.graphics import Graphics
    from ..core.input import Input

    try:
        func()
    except SystemExit:
        raise
    except Exception as e:
        bundle_path = _next_crash_bundle_path()
        included: list[str] = []
        with tempfile.TemporaryDirectory(prefix="snakeoil_crash_") as tmpdir:
            shot_file = Graphics.save_crash_screenshot(
                os.path.join(tmpdir, "crash_frame.png")
            )
            repro_file = Input.export_tas_script(
                os.path.join(tmpdir, "crash_repro.txt")
            )
            state_file = save_crash_state(os.path.join(tmpdir, "crash_state.bin"))
            log_file = os.path.join(tmpdir, "crash.log")
            crash_log.log_exception(
                "rgss_main",
                e,
                screenshot_path="crash_frame.png" if shot_file else None,
                repro_path="crash_repro.txt" if repro_file else None,
                state_path="crash_state.bin" if state_file else None,
                log_path=log_file,
            )
            with tarfile.open(bundle_path, "w:gz") as tf:
                for p in (log_file, shot_file, repro_file, state_file):
                    if p and os.path.isfile(p):
                        arcname = os.path.basename(p)
                        tf.add(p, arcname=arcname)
                        included.append(arcname)
        print(
            f"\n*** RGSS Main error: {e} ***\n"
            f"  - Crash bundle: {bundle_path} ({', '.join(included)})\n"
            f"  - Resume state: --load-state {bundle_path}"
        )
        from engine.ruby.exceptions import RubySystemExit

        raise RubySystemExit(1) from e
    # Game ended normally — exit cleanly.
    from engine.ruby.exceptions import RubySystemExit

    raise RubySystemExit(0)


def rgss_stop() -> None:
    """Ruby ``rgss_stop`` — request the main loop to stop. No-op."""
    pass

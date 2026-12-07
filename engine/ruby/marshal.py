"""Ruby ``Marshal`` module — serialization and deep copy.

Ruby's ``Marshal.dump``/``load`` serialize objects to a binary format. This
engine uses Marshal for two purposes (see ``todo/stdlib-01-missing-modules.md``
§1.3):

1. **Deep copy** — ``Marshal.load(Marshal.dump(x))``. Used by ``Object#dec``
   (``scripts/126``), equipment preview (``072``, ``284``, ``302``), ATB rate
   cloning (``169``), and text copy (``273``). 10 call sites total.
2. **Save files** — ``Marshal.dump(obj, file)`` / ``Marshal.load(file)`` in
   ``005_DataManager.rb``. 5 call sites.

There are no existing save files to be binary-compatible with (saves are
created at runtime), so file IO uses an internal format:

- **Deep copy** (no IO arg): ``copy.deepcopy`` handles every engine type
  (Array/Hash/RubyString subclasses, engine objects, cycles) — verified.
- **File IO**: engine objects defined via ``exec`` (the ``Game_*`` classes)
  are not picklable by default (their ``__module__`` is ``builtins`` and they
  are not importable by qualified name). They are normalized to ``_ObjMarker``
  placeholders; everything else (Array/Hash/RubyString/Table/Color/... — all
  importable) is pickled natively. On load, markers are rebuilt into real
  instances via ``__new__`` + ``__dict__`` (bypassing ``__init__``), with the
  class looked up by ``__qualname__`` in the shared namespace.
"""

from __future__ import annotations

import copy
import importlib
import pickle
import sys
from typing import Any


class _ObjMarker:
    """Placeholder for an exec-defined engine object during serialization.

    Defined in this importable module so ``pickle`` can round-trip it. ``cls``
    is the original class's ``__qualname__``; ``state`` is the normalized
    ``__dict__``.
    """

    __slots__ = ("cls", "state")

    def __init__(self, cls: str, state: dict[str, Any]) -> None:
        self.cls = cls
        self.state = state


class _ClassMarker:
    """Placeholder for an exec-defined class object stored as a value."""

    __slots__ = ("cls",)

    def __init__(self, cls: str) -> None:
        self.cls = cls


def _is_importable_class(cls: type) -> bool:
    mod_name = getattr(cls, "__module__", None)
    if not mod_name or mod_name in ("builtins", "engine.builtin"):
        # Note: engine.builtin has both static classes (Table, Color) and
        # dynamically injected game classes; check sys.modules attribute identity.
        if mod_name != "engine.builtin":
            return False
    mod = sys.modules.get(mod_name)
    if mod is None:
        try:
            mod = importlib.import_module(mod_name)
        except Exception:
            return False
    ref: Any = mod
    for part in cls.__qualname__.split("."):
        ref = getattr(ref, part, None)
        if ref is None:
            return False
    return ref is cls and mod_name != "engine.builtin" or (
        ref is cls and cls.__name__ in ("RubyObject", "Color", "Tone", "Rect", "Table")
    )


def _pickle_native(obj: Any) -> bool:
    """True if *obj*'s class is importable by qualified name (pickle-safe)."""
    return _is_importable_class(type(obj))


def _normalize(obj: Any, memo: dict[int, Any]) -> Any:
    """Recursively replace exec-defined engine objects with ``_ObjMarker``.

    ``Array``/``Hash`` are rebuilt with normalized contents (so engine
    objects nested inside become markers). ``RubyString``, primitives, and
    importable engine types (``Table`` etc.) are returned as-is for pickle.
    Cycles are handled via *memo* (``id`` → normalized form).
    """
    oid = id(obj)
    if oid in memo:
        return memo[oid]
    # Unpicklable runtime handles (Fiber threads, lambdas/Procs, SDL surfaces/sprites) -> None
    import ctypes
    import types

    from ..core.renderables import Bitmap, Plane, Sprite, Tilemap, Viewport, Window
    from .metaprogramming import _RubyMethod
    from .rb_fiber import Fiber

    if isinstance(
        obj,
        (
            Fiber,
            _RubyMethod,
            types.FunctionType,
            types.MethodType,
            Bitmap,
            Sprite,
            Window,
            Viewport,
            Tilemap,
            Plane,
            ctypes._SimpleCData,
            ctypes._Pointer,
        ),
    ):
        return None
    if isinstance(obj, type):
        if _is_importable_class(obj):
            return obj
        return _ClassMarker(obj.__qualname__)
    if type(obj).__module__.startswith("engine.core"):
        return None
    # Engine object: has __dict__, not a basic builtin, not pickle-native.
    if (
        hasattr(obj, "__dict__")
        and not isinstance(obj, (bool, int, float, str, bytes, list, dict, tuple))
        and not _pickle_native(obj)
    ):
        marker = _ObjMarker(type(obj).__qualname__, {})
        memo[oid] = marker
        for k, v in obj.__dict__.items():
            marker.state[k] = _normalize(v, memo)
        return marker
    # Array (list subclass): rebuild with normalized elements.
    if isinstance(obj, list):
        new = type(obj)()
        memo[oid] = new
        for x in obj:
            new.append(_normalize(x, memo))
        return new
    # Hash (dict subclass): rebuild with normalized keys/values.
    if isinstance(obj, dict):
        new = type(obj)()
        memo[oid] = new
        for k, v in obj.items():
            new[_normalize(k, memo)] = _normalize(v, memo)
        return new
    if isinstance(obj, tuple):
        return tuple(_normalize(x, memo) for x in obj)
    # Primitives, RubyString, Symbol, importable engine types → as-is.
    return obj


def _find_shared_namespace() -> dict:
    """Walk the call stack for the shared namespace (the one holding ``RPG``).

    Mirrors the frame walk in ``engine.rgss.functions._ruby_object_getattr``.
    """
    frame = sys._getframe(1)
    while frame is not None:
        if "RPG" in frame.f_globals:
            return frame.f_globals
        frame = frame.f_back
    return {}


def _lookup_class(qualname: str, namespace: dict) -> type:
    """Look up a class by dotted ``__qualname__`` walking *namespace*."""
    ref: Any = namespace
    for part in qualname.split("."):
        if isinstance(ref, dict):
            ref = ref.get(part)
        else:
            ref = getattr(ref, part, None)
        if ref is None:
            raise KeyError(
                f"Marshal.load: class {qualname!r} not found in namespace"
            )
    return ref


def _denormalize(
    obj: Any, memo: dict[int, Any], namespace: dict
) -> Any:
    """Recursively rebuild engine objects from ``_ObjMarker`` placeholders.

    Walks into lists/dicts to replace markers nested inside Array/Hash.
    Cycles are handled via *memo* (``id`` → rebuilt instance).
    """
    if isinstance(obj, _ClassMarker):
        return _lookup_class(obj.cls, namespace)
    if isinstance(obj, _ObjMarker):
        oid = id(obj)
        if oid in memo:
            return memo[oid]
        cls = _lookup_class(obj.cls, namespace)
        inst = cls.__new__(cls)
        memo[oid] = inst
        for k, v in obj.state.items():
            inst.__dict__[k] = _denormalize(v, memo, namespace)
        if obj.cls == "Game_Interpreter" and inst.__dict__.get("_list"):
            create_fiber = getattr(inst, "create_fiber", None)
            if callable(create_fiber):
                create_fiber()
        return inst
    if isinstance(obj, list):
        oid = id(obj)
        if oid in memo:
            return memo[oid]
        memo[oid] = obj
        for i in range(len(obj)):
            obj[i] = _denormalize(obj[i], memo, namespace)
        return obj
    if isinstance(obj, dict):
        oid = id(obj)
        if oid in memo:
            return memo[oid]
        memo[oid] = obj
        items = list(obj.items())
        obj.clear()
        for k, v in items:
            obj[_denormalize(k, memo, namespace)] = _denormalize(v, memo, namespace)
        return obj
    return obj


class _Marshal:
    """The Ruby ``Marshal`` module.

    Ruby API:
    - ``Marshal.dump(obj[, port][, limit])`` — with a ``port`` (IO), write to
      it and return it; without, return a serialized form (here: a deep copy).
    - ``Marshal.load(port)`` — read back from an IO (or the dump return).
    """

    def dump(self, obj: Any, io: Any = None, limit: int = -1) -> Any:
        if io is None:
            # Deep-copy pattern: Marshal.load(Marshal.dump(x)). Return an
            # independent copy; load() hands it straight back.
            return copy.deepcopy(obj)
        fp = getattr(io, "_fp", io)
        pickle.dump(_normalize(obj, {}), fp)
        return io

    def load(self, src: Any, namespace: dict | None = None) -> Any:
        # A file/IO object has .read; a deep-copied object does not.
        if hasattr(src, "read"):
            if namespace is None:
                namespace = _find_shared_namespace()
            fp = getattr(src, "_fp", src)
            return _denormalize(pickle.load(fp), {}, namespace)
        # Deep-copy pattern: src is the object handed back by dump().
        return src


Marshal = _Marshal()

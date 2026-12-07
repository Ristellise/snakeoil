"""RGSS Font class — font for text rendering on bitmaps.

Per the RGSS3 manual: ``Font`` is a property of ``Bitmap``. It holds a name
(possibly an array of fallback names), size, bold/italic/outline/shadow flags,
a color, and an outline color. Class-level defaults (``Font.default_*``) are
used when a new Font is created without explicit values.

The transpiler emits ``font.size()`` for reads and ``font.size = x`` for
writes. To support both, Font stores property values in ``_data`` and uses
``__getattr__`` (returning callable wrappers for reads) + ``__setattr__``
(redirecting property writes to ``_data``). ``font.size`` reads are routed
by the transpiler to ``len(font)``, so ``__len__`` returns the size.

SDL2_ttf is used for actual text rendering (see ``Bitmap.draw_text``).
"""

from __future__ import annotations

import os
from collections import UserString
from typing import Any

import sdl2.sdlttf as sdlttf

from ..builtin import Color
from ..ruby.metaprogramming import RubyClassMeta

# Track TTF init state.
_ttf_initialized = False

# Cache of opened TTF fonts: (name, size, bold, italic) -> sdl2.ext.Font
_font_cache: dict[tuple, Any] = {}

# Search paths for font files (game Fonts, RTP Fonts, Windows/Linux system Fonts).
def _font_search_paths() -> list[str]:
    from engine.rgss import archive

    game_dir = archive.get_game_dir()
    rtp_dir = archive.get_rtp_dir()
    return [
        os.path.join(game_dir, "Fonts") if game_dir else "",
        os.path.join(rtp_dir, "Fonts", "VLGothic") if rtp_dir else "",
        os.path.join(rtp_dir, "Fonts") if rtp_dir else "",
        "Fonts",
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"),
        "/usr/share/fonts/koruri",
        "/usr/share/fonts/noto-cjk",
        "/usr/share/fonts/TTF",
        "/usr/share/fonts",
    ]


def _ensure_ttf() -> None:
    """Initialize SDL2_ttf once."""
    global _ttf_initialized
    if not _ttf_initialized:
        sdlttf.TTF_Init()
        _ttf_initialized = True


_FONT_ALIASES: dict[str, str] = {
    "vl gothic": "VL-Gothic-Regular",
    "vl pgothic": "VL-PGothic-Regular",
}


def _resolve_font_file(name: str) -> str | None:
    """Find a font file for *name* on disk.

    Tries exact match, then common extensions (``.ttf``, ``.ttc``, ``.otf``),
    case-insensitively, in each search path.
    """
    mapped = _FONT_ALIASES.get(name.strip().lower(), name)
    candidates = [mapped] if mapped == name else [name, mapped]
    for q in candidates:
        for d in _font_search_paths():
            if not os.path.isdir(d):
                continue
            cand = os.path.join(d, q)
            if os.path.isfile(cand):
                return cand
            for ext in (".ttf", ".ttc", ".otf", ".fon"):
                cand = os.path.join(d, q + ext)
                if os.path.isfile(cand):
                    return cand
            target = q.lower()
            for fn in os.listdir(d):
                base = os.path.splitext(fn)[0]
                if base.lower() == target:
                    return os.path.join(d, fn)
    return None


_callable_class_cache: dict[type, type] = {}


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable value so ``value()`` returns *value*.

    Mirrors the helper in ``engine.rgss.functions``. Used so transpiled
    ``font.color()`` reads work on plain Color/int/bool values.

    The wrapper class is cached per type — creating a new class via
    ``type()`` on every call (as the original did) is extremely expensive
    and dominated frame time when sorting renderables by ``.z``.
    """
    if callable(value):
        return value
    base = type(value)
    if base is type(None):
        return _CallableNone
    if base is bool:
        return _CallableBool(value)
    cls = _callable_class_cache.get(base)
    if cls is None:
        try:
            cls = type("_C", (base,), {"__call__": lambda self, *a, **k: self})
            _callable_class_cache[base] = cls
        except (TypeError, ValueError):
            return lambda *a, _v=value, **k: _v
    try:
        return cls(value)
    except (TypeError, ValueError):
        return lambda *a, _v=value, **k: _v


class _CallableNoneType:
    """Callable None proxy."""

    def __bool__(self) -> bool:
        return False

    def __eq__(self, other: object) -> bool:
        return other is None

    def __ne__(self, other: object) -> bool:
        return other is not None

    def __hash__(self) -> int:
        return hash(None)

    def __repr__(self) -> str:
        return "None"

    def __call__(self, *a: Any, **k: Any) -> None:
        return None


_CallableNone = _CallableNoneType()


class _CallableBool:
    """Callable bool proxy (bool can't be subclassed)."""

    __slots__ = ("_value",)

    def __init__(self, value: Any) -> None:
        self._value = bool(value)

    def __call__(self, *a: Any, **k: Any) -> bool:
        return self._value

    def __bool__(self) -> bool:
        return self._value

    def __eq__(self, other: Any) -> bool:
        return self._value == other

    def __ne__(self, other: Any) -> bool:
        return self._value != other

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return repr(self._value)


_DEFAULT_PROPS = frozenset(
    {
        "default_name",
        "default_size",
        "default_bold",
        "default_italic",
        "default_outline",
        "default_shadow",
        "default_color",
        "default_out_color",
    }
)


class _FontMeta(RubyClassMeta):
    """Metaclass for ``Font`` so ``Font.default_size = 20`` updates ``_default_size``
    instead of clobbering the ``Font.default_size()`` getter method."""

    def __setattr__(cls, name: str, value: Any) -> None:
        if name in _DEFAULT_PROPS:
            if name == "default_name" and not isinstance(value, (list, tuple)):
                value = [str(value)]
            elif name == "default_size":
                value = int(value)
            elif name in ("default_bold", "default_italic", "default_outline", "default_shadow"):
                value = bool(value)
            type.__setattr__(cls, "_" + name, value)
            return
        super().__setattr__(name, value)


class Font(metaclass=_FontMeta):
    """RGSS Font — text font for ``Bitmap#draw_text``.

    Properties (per manual): ``name``, ``size``, ``bold``, ``italic``,
    ``outline``, ``shadow``, ``color``, ``out_color``.
    Class defaults: ``Font.default_name``, ``default_size``, etc.
    """

    # --- Class-level defaults (read via Font.default_* static methods) ---
    _default_name: list = ["Meiryo", "MS Gothic", "MS Mincho", "Verdana", "Arial", "Courier New"]
    _default_size: int = 24
    _default_bold: bool = False
    _default_italic: bool = False
    _default_outline: bool = True
    _default_shadow: bool = False
    _default_color: Color = None  # set after class def
    _default_out_color: Color = None  # set after class def

    def __init__(self, name: Any = None, size: Any = None) -> None:
        # _data holds the property values; __getattr__/__setattr__ use it.
        object.__setattr__(self, "_data", {})
        d = self._data
        d["name"] = list(name) if name is not None else list(Font._default_name)
        d["size"] = int(size) if size is not None else Font._default_size
        d["bold"] = bool(Font._default_bold)
        d["italic"] = bool(Font._default_italic)
        d["outline"] = bool(Font._default_outline)
        d["shadow"] = bool(Font._default_shadow)
        d["color"] = (
            Color(255, 255, 255, 255)
            if Font._default_color is None
            else Color(Font._default_color)
        )
        d["out_color"] = (
            Color(0, 0, 0, 128)
            if Font._default_out_color is None
            else Color(Font._default_out_color)
        )

    # --- Property access via __getattr__ / __setattr__ ---
    # The transpiler emits ``font.prop()`` for reads and ``font.prop = x``
    # for writes. Writes go to _data; reads return callable wrappers.

    def __getattr__(self, name: str) -> Any:
        """Return a callable wrapper for a property in ``_data``.

        Only called when normal attribute lookup fails (i.e. the name is a
        Font property stored in ``_data``, not a real method/attr).
        """
        data = self.__dict__.get("_data", {})
        if name in data:
            return _make_callable(data[name])
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __setattr__(self, name: str, value: Any) -> None:
        """Redirect property writes to ``_data``; underscore attrs to normal."""
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            self._data[name] = value

    def __len__(self) -> int:
        """``len(font)`` returns the font size (transpiler routes ``.size`` → ``len``)."""
        return self._data.get("size", 0)

    def __call__(self, *a: Any, **k: Any) -> Font:
        """Return self so transpiled ``bitmap.font()`` works without wrapping."""
        return self

    # --- Class methods ---

    @staticmethod
    def exist(name: str) -> bool:
        """Ruby ``Font.exist?`` — true if the font file exists on disk."""
        n = str(name)
        # Accept a single name or first of an array
        if isinstance(name, (list, tuple)) and name:
            n = str(name[0])
        return _resolve_font_file(n) is not None

    # --- Class default properties (read-only, accessed as Font.default_*) ---

    @staticmethod
    def default_name() -> list:
        return Font._default_name

    @staticmethod
    def default_size() -> int:
        return Font._default_size

    @staticmethod
    def default_bold() -> bool:
        return Font._default_bold

    @staticmethod
    def default_italic() -> bool:
        return Font._default_italic

    @staticmethod
    def default_shadow() -> bool:
        return Font._default_shadow

    @staticmethod
    def default_outline() -> bool:
        return Font._default_outline

    @staticmethod
    def default_color() -> Color:
        return Font._default_color

    @staticmethod
    def default_out_color() -> Color:
        return Font._default_out_color

    # --- TTF font opening (used by Bitmap.draw_text) ---

    def _open_ttf(self) -> Any:
        """Open (or fetch cached) SDL2_ttf font for this Font's settings.

        Tries each name in ``self.name`` (array) until one is found.
        Returns an ``sdl2.ext.Font`` or ``None`` if no font could be opened.
        """
        _ensure_ttf()
        names = self._data["name"]
        if isinstance(names, (str, UserString)):
            names = [str(names)]
        # RGSS3 Font#size is in pixels (default 24px); SDL2_ttf TTF_OpenFont
        # takes point size at 72 DPI (24px @ 96 DPI = 18pt).
        size = max(1, int(round(int(self._data["size"]) * 0.75)))
        bold = 1 if self._data["bold"] else 0
        italic = 1 if self._data["italic"] else 0
        key = (None, size, bold, italic)
        for n in names:
            path = _resolve_font_file(str(n))
            if path is None:
                continue
            key = (path, size, bold, italic)
            if key in _font_cache:
                return _font_cache[key]
            try:
                font = sdlttf.TTF_OpenFont(path.encode("utf-8"), size)
                if font:
                    sdlttf.TTF_SetFontStyle(
                        font,
                        (sdlttf.TTF_STYLE_BOLD if bold else 0)
                        | (sdlttf.TTF_STYLE_ITALIC if italic else 0),
                    )
                    _font_cache[key] = font
                    return font
            except Exception:
                continue
        # Fallback: try bundled game fonts & common Japanese/CJK fonts
        for n in [
            "VL-Gothic-Regular",
            "VL-PGothic-Regular",
            "Koruri-Regular",
            "NotoSansCJK-Regular",
            "meiryo",
            "msgothic",
            "msmincho",
            "YuGothic",
            "arial",
            "verdana",
        ]:
            path = _resolve_font_file(n)
            if path:
                key = (path, size, bold, italic)
                if key in _font_cache:
                    return _font_cache[key]
                try:
                    font = sdlttf.TTF_OpenFont(path.encode("utf-8"), size)
                    if font:
                        sdlttf.TTF_SetFontStyle(
                            font,
                            (sdlttf.TTF_STYLE_BOLD if bold else 0)
                            | (sdlttf.TTF_STYLE_ITALIC if italic else 0),
                        )
                        _font_cache[key] = font
                        return font
                except Exception:
                    pass
        from engine.rgss import archive

        archive.log_missing_asset("font", str(names))
        return None


# Set default colors after class definition (Color must exist).
Font._default_color = Color(255, 255, 255, 255)
Font._default_out_color = Color(0, 0, 0, 128)

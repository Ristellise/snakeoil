"""RGSS built-in value types: Rect, Color, Tone, Table.

These are plain data containers matching RPG Maker's RGSS built-in classes.
They are injected into the shared script namespace via ``builtin.__dict__``
in main.py, and also re-exported through ``engine.core``."""

from __future__ import annotations

from typing import Any, overload

_callable_class_cache: dict[type, type] = {}


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable value so ``value()`` returns *value*.

    Wrapper class is cached per type (see ``engine.core.font._make_callable``).
    """
    if callable(value):
        return value
    if value is None:
        return lambda *a, **k: None
    if isinstance(value, bool):
        return lambda *a, _v=value, **k: _v
    base = type(value)
    cls = _callable_class_cache.get(base)
    if cls is None:
        try:
            cls = type(
                "_C",
                (base,),
                {
                    "__call__": lambda self, *a, _b=base, **k: _b(self),
                    "__reduce__": lambda self, _b=base: (_b, (_b(self),)),
                },
            )
            _callable_class_cache[base] = cls
        except (TypeError, ValueError):
            return lambda *a, _v=value, **k: _v
    try:
        return cls(value)
    except (TypeError, ValueError):
        return lambda *a, _v=value, **k: _v


class _AttrMixin:
    """Mixin providing the ``__getattr__``/``__setattr__`` pattern.

    Non-underscore attribute names are stored with ``_`` prefix; reads return
    a callable wrapper so transpiled ``obj.attr()`` works. Internal code uses
    the ``_`` prefix directly.
    """

    def __call__(self, *a: Any, **k: Any) -> Any:
        """Return self so transpiled ``sprite.src_rect()`` returns the live object."""
        return self

    def clone(self) -> Any:
        """Ruby ``clone`` — return a copy of this Rect/Color/Tone."""
        return type(self)(self)

    def dup(self) -> Any:
        """Ruby ``dup`` — alias for ``clone``."""
        return type(self)(self)

    def __getattr__(self, name: str) -> Any:
        if name.startswith("_"):
            raise AttributeError(name)
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            raise AttributeError(name) from None

    def __setattr__(self, name: str, value: Any) -> None:
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            object.__setattr__(self, "_" + name, value)


class Rect(_AttrMixin):
    """A rectangle with x, y, width, height (integers)."""

    x: int
    y: int
    width: int
    height: int

    def __init__(self, x: int = 0, y: int = 0, width: int = 0, height: int = 0) -> None:
        self.set(x, y, width, height)

    def set(
        self,
        x: Rect | int,
        y: int = 0,
        width: int | None = None,
        height: int | None = None,
    ) -> None:
        """Set from another Rect or from explicit x, y, width, height."""
        if isinstance(x, Rect):
            self.x = x._x
            self.y = x._y
            self.width = x._width
            self.height = x._height
        else:
            self.x = x
            self.y = y
            self.width = width if width is not None else 0
            self.height = height if height is not None else 0

    def empty(self) -> None:
        """Zero out all fields."""
        self.x = self.y = self.width = self.height = 0

    def __repr__(self) -> str:
        return f"Rect({self._x}, {self._y}, {self._width}, {self._height})"


class Color(_AttrMixin):
    """An RGBA color. Components are floats in the range 0–255."""

    red: float
    green: float
    blue: float
    alpha: float

    def __init__(
        self,
        red: Color | float | None = None,
        green: float = 0,
        blue: float | None = None,
        alpha: float | None = None,
    ) -> None:
        if red is None:
            self.red = 0.0
            self.green = 0.0
            self.blue = 0.0
            self.alpha = 0.0
        else:
            self.set(red, green, blue, alpha)

    def set(
        self,
        red: Color | float | None = None,
        green: float = 0,
        blue: float | None = None,
        alpha: float | None = None,
    ) -> None:
        """Set from another Color, a Marshal RubyObject, or explicit r, g, b[, a]."""
        if red is None:
            self.red = 0.0
            self.green = 0.0
            self.blue = 0.0
            self.alpha = 0.0
        elif isinstance(red, Color):
            self.red = red._red
            self.green = red._green
            self.blue = red._blue
            self.alpha = red._alpha
        elif hasattr(red, "attributes"):  # Marshal-loaded RubyObject
            attrs = red.attributes
            self.red = float(attrs.get("@red", 0))
            self.green = float(attrs.get("@green", 0))
            self.blue = float(attrs.get("@blue", 0))
            self.alpha = float(attrs.get("@alpha", 0))
        else:
            self.red = float(red)
            self.green = float(green)
            self.blue = float(blue if blue is not None else 0)
            self.alpha = float(alpha if alpha is not None else 255)

    def __repr__(self) -> str:
        return f"Color({self._red}, {self._green}, {self._blue}, {self._alpha})"


class Tone(_AttrMixin):
    """An RGSS Tone (color tint). Components are floats in the range -255–255."""

    red: float
    green: float
    blue: float
    gray: float

    def __init__(
        self, red: float = 0, green: float = 0, blue: float = 0, gray: float = 0
    ) -> None:
        self.set(red, green, blue, gray)

    def set(
        self, red: Tone | float, green: float = 0, blue: float = 0, gray: float = 0
    ) -> None:
        """Set from another Tone, a Marshal RubyObject, or explicit r, g, b, gray."""
        if isinstance(red, Tone):
            self.red = red._red
            self.green = red._green
            self.blue = red._blue
            self.gray = red._gray
        elif hasattr(red, "attributes"):  # Marshal-loaded RubyObject
            attrs = red.attributes
            self.red = float(attrs.get("@red", 0))
            self.green = float(attrs.get("@green", 0))
            self.blue = float(attrs.get("@blue", 0))
            self.gray = float(attrs.get("@gray", 0))
        else:
            self.red = float(red)
            self.green = float(green)
            self.blue = float(blue)
            self.gray = float(gray)

    def __repr__(self) -> str:
        return f"Tone({self._red}, {self._green}, {self._blue}, {self._gray})"


class Table:
    """A 1D/2D/3D integer data table (RGSS Table).

    Data is stored flat in row-major (x, y, z) order. Supports both
    single-index and tuple-index access: ``t[x]``, ``t[x, y]``, ``t[x, y, z]``.
    """

    xsize: int
    ysize: int
    zsize: int
    data: list[int]

    def __init__(self, xsize: int, ysize: int = 1, zsize: int = 1) -> None:
        self.xsize = xsize
        self.ysize = ysize
        self.zsize = zsize
        self.data = [0] * (xsize * ysize * zsize)
        self._version = 0

    def _checked_index(self, key: Any) -> int | None:
        """Return flat index for ``x`` or ``(x[, y[, z]])``, or ``None`` if out of bounds."""
        if isinstance(key, tuple):
            x = int(key[0])
            y = int(key[1]) if len(key) > 1 else 0
            z = int(key[2]) if len(key) > 2 else 0
        else:
            x, y, z = int(key), 0, 0
        if (
            x < 0
            or x >= self.xsize
            or y < 0
            or y >= self.ysize
            or z < 0
            or z >= self.zsize
        ):
            return None
        return x + y * self.xsize + z * self.xsize * self.ysize

    @overload
    def __getitem__(self, key: int) -> int | None: ...
    @overload
    def __getitem__(self, key: tuple[int, ...]) -> int | None: ...
    def __getitem__(self, key):
        """Get element by ``x`` or ``(x, y[, z])``; returns ``None`` out of bounds (RGSS3)."""
        idx = self._checked_index(key)
        return None if idx is None else self.data[idx]

    def __call__(self, *a: Any, **k: Any) -> Table:
        """Return self — makes ``Table`` callable so ``_make_callable`` passes
        it through unchanged (transpiled code calls ``obj.data()``)."""
        return self

    @overload
    def __setitem__(self, key: int, value: int) -> None: ...
    @overload
    def __setitem__(self, key: tuple[int, ...], value: int) -> None: ...
    def __setitem__(self, key, value):
        """Set 16-bit signed element by ``x`` or ``(x, y[, z])``; out-of-bounds is a no-op."""
        idx = self._checked_index(key)
        if idx is None:
            return
        v = int(value) & 0xFFFF
        self.data[idx] = v - 0x10000 if v >= 0x8000 else v
        self._version = getattr(self, "_version", 0) + 1

    def resize(self, x: int, y: int = 1, z: int = 1) -> None:
        """Resize the table, preserving overlapping data."""
        old_data = self.data
        old_x, old_y, old_z = self.xsize, self.ysize, self.zsize

        self.xsize, self.ysize, self.zsize = x, y, z
        self.data = [0] * (x * y * z)
        self._version = getattr(self, "_version", 0) + 1

        # Naive copy (re-mapping data)
        for i in range(min(x, old_x)):
            for j in range(min(y, old_y)):
                for k in range(min(z, old_z)):
                    self[i, j, k] = old_data[i + j * old_x + k * old_x * old_y]

    def clone(self) -> Table:
        """Ruby ``Object#clone`` / ``dup`` — return an independent copy of the Table."""
        t = Table(self.xsize, self.ysize, self.zsize)
        t.data = list(self.data)
        return t

    dup = clone

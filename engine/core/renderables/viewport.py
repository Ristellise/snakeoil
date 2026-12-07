"""RGSS3 ``Viewport``: clipping rect, offset, z-order, color/tone, and flash."""

from __future__ import annotations

from typing import Any

import sdl2
import sdl2.ext

from engine.builtin import Color, Rect, Tone
from engine.ruby.callable_value import _make_callable

from .. import _state
from .base import _next_creation_id


class Viewport:
    """A rectangular clipping region with its own z-order and offset.

    Sprites/Windows can be assigned to a viewport to share its rect/offset.
    Uses the ``__getattr__``/``__setattr__`` pattern so transpiled
    ``viewport.z()`` reads work.
    """

    _RGSS_PROPS: frozenset[str] = frozenset({
        "rect", "z", "ox", "oy", "visible", "color", "tone", "disposed",
    })

    def __init__(
        self,
        x: Rect | int = 0,
        y: int = 0,
        width: int | None = None,
        height: int | None = None,
    ) -> None:
        if isinstance(x, Rect):
            self._rgss_rect = x
        else:
            from ..graphics import Graphics

            w = Graphics._width if width is None else width
            h = Graphics._height if height is None else height
            self._rgss_rect = Rect(x, y, w, h)
        self._rgss_z = 0
        self._rgss_ox = 0
        self._rgss_oy = 0
        self._rgss_visible = True
        self._rgss_color = Color(0, 0, 0, 0)
        self._rgss_tone = Tone(0, 0, 0, 0)
        self._rgss_disposed = False
        self._flash_color: Color | None = None
        self._flash_duration: int = 0
        self._flash_max_duration: int = 1
        self._flash_hide: bool = False
        self._creation_id: int = _next_creation_id()
        _state._elements.append(self)

    def __getattr__(self, name: str) -> Any:
        if name.startswith("__"):
            raise AttributeError(name)
        if name.startswith("_"):
            return None
        if name in type(self)._RGSS_PROPS:
            return _make_callable(object.__getattribute__(self, "_rgss_" + name))
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            pass
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __setattr__(self, name: str, value: Any) -> None:
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        elif name in type(self)._RGSS_PROPS:
            object.__setattr__(self, "_rgss_" + name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark this viewport as disposed (removed from rendering)."""
        self._rgss_disposed = True
        if self in _state._elements:
            _state._elements.remove(self)

    def disposed(self) -> bool:
        """Ruby ``disposed?``."""
        return self._rgss_disposed

    def visible(self) -> bool:
        """Ruby ``visible``."""
        return self._rgss_visible

    def render(self, renderer: Any) -> None:
        """Render viewport color/tone overlays over the viewport rect."""
        if not self._rgss_visible or self._rgss_disposed:
            return
        r = self._rgss_rect
        rx, ry, rw, rh = int(r._x), int(r._y), int(r._width), int(r._height)
        if rw <= 0 or rh <= 0:
            return
        sdl2.SDL_SetRenderDrawBlendMode(
            renderer.sdlrenderer, sdl2.SDL_BLENDMODE_BLEND
        )
        # Tone overlay (darken for negative tone, brighten for positive)
        t = self._rgss_tone
        if t is not None:
            tr, tg, tb = float(t._red), float(t._green), float(t._blue)
            avg = (tr + tg + tb) / 3.0
            if avg < -1.0:
                alpha = max(0, min(255, int(-avg)))
                renderer.fill((rx, ry, rw, rh), sdl2.ext.Color(0, 0, 0, alpha))
            elif avg > 1.0:
                alpha = max(0, min(255, int(avg)))
                cr = max(0, min(255, int(max(0.0, tr))))
                cg = max(0, min(255, int(max(0.0, tg))))
                cb = max(0, min(255, int(max(0.0, tb))))
                renderer.fill((rx, ry, rw, rh), sdl2.ext.Color(cr, cg, cb, alpha))
        # Color overlay (flash / brightness fade via viewport3.color)
        c = self._rgss_color
        if c is not None and c._alpha > 0:
            alpha = max(0, min(255, int(c._alpha)))
            cr = max(0, min(255, int(c._red)))
            cg = max(0, min(255, int(c._green)))
            cb = max(0, min(255, int(c._blue)))
            renderer.fill((rx, ry, rw, rh), sdl2.ext.Color(cr, cg, cb, alpha))
        # Viewport#flash overlay (decays linearly over flash_duration)
        if self._flash_duration > 0 and self._flash_color is not None:
            fc = self._flash_color
            fa = max(0, min(255, int(fc._alpha * (self._flash_duration / self._flash_max_duration))))
            if fa > 0:
                renderer.fill(
                    (rx, ry, rw, rh),
                    sdl2.ext.Color(
                        max(0, min(255, int(fc._red))),
                        max(0, min(255, int(fc._green))),
                        max(0, min(255, int(fc._blue))),
                        fa,
                    ),
                )

    def flash(self, color: Color | None, duration: int) -> None:
        """Ruby ``Viewport#flash(color, duration)`` — begin flashing the viewport.

        If *color* is ``None``, the viewport hides for *duration* frames.
        """
        dur = max(0, int(duration))
        self._flash_duration = dur
        self._flash_max_duration = max(1, dur)
        if color is None:
            self._flash_color = None
            self._flash_hide = dur > 0
        else:
            self._flash_color = Color(color._red, color._green, color._blue, color._alpha)
            self._flash_hide = False

    def update(self) -> None:
        """Per-frame update — advances viewport flash timer."""
        if self._flash_duration > 0:
            self._flash_duration -= 1
            if self._flash_duration <= 0:
                self._flash_color = None
                self._flash_hide = False

    def __call__(self, *a: Any, **k: Any) -> Viewport:
        """Return self so transpiled ``sprite.viewport()`` works without wrapping."""
        return self



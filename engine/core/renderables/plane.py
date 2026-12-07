"""RGSS3 ``Plane``: repeating tiled bitmap filling its viewport or screen."""

from __future__ import annotations

from typing import Any

import sdl2

from engine.builtin import Color, Tone

from .base import Renderable
from .bitmap import Bitmap
from .viewport import Viewport


class Plane(Renderable):
    """A tiling plane — repeats a bitmap to fill the viewport."""

    _RGSS_PROPS: frozenset[str] = Renderable._RGSS_PROPS | frozenset({
        "bitmap", "zoom_x", "zoom_y", "opacity", "blend_type", "color", "tone",
    })

    bitmap: Bitmap | None

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self._rgss_bitmap = None
        self._rgss_zoom_x = 1.0
        self._rgss_zoom_y = 1.0
        self._rgss_opacity = 255
        self._rgss_blend_type = 0
        self._rgss_color = Color(0, 0, 0, 0)
        self._rgss_tone = Tone(0, 0, 0, 0)

    def set_bitmap(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_bitmap", value)

    def set_zoom_x(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_zoom_x", value)

    def set_zoom_y(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_zoom_y", value)

    def set_opacity(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_opacity", max(0, min(255, int(value))))

    def set_blend_type(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_blend_type", value)

    def set_color(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_color", value)

    def set_tone(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_tone", value)

    def render(self, renderer: Any) -> None:
        if not self._rgss_bitmap or not self._rgss_visible or self._rgss_bitmap.disposed():
            return
        op = int(self._rgss_opacity) if self._rgss_opacity is not None else 255
        if op <= 0:
            return
        bw = self._rgss_bitmap.width()
        bh = self._rgss_bitmap.height()
        if bw <= 0 or bh <= 0:
            return
        tw = max(1, int(bw * self._rgss_zoom_x))
        th = max(1, int(bh * self._rgss_zoom_y))
        texture = self._rgss_bitmap.get_texture(renderer)
        if not texture:
            return

        sdl2.SDL_SetTextureAlphaMod(texture.tx, max(0, min(255, op)))
        blend = (
            sdl2.SDL_BLENDMODE_ADD
            if self._rgss_blend_type == 1
            else sdl2.SDL_BLENDMODE_BLEND
        )
        sdl2.SDL_SetTextureBlendMode(texture.tx, blend)

        vp = self._rgss_viewport
        if vp:
            rx, ry, rw, rh = int(vp._rgss_rect.x), int(vp._rgss_rect.y), int(vp._rgss_rect.width), int(vp._rgss_rect.height)
        else:
            from ..graphics import Graphics
            rx, ry, rw, rh = 0, 0, Graphics.width(), Graphics.height()

        ox = int(self._rgss_ox) % tw
        oy = int(self._rgss_oy) % th
        start_x = rx - ox
        start_y = ry - oy

        y = start_y
        while y < ry + rh:
            x = start_x
            while x < rx + rw:
                renderer.copy(texture, dstrect=(x, y, tw, th))
                x += tw
            y += th



"""RGSS renderable objects: Viewport, Bitmap, Renderable, Sprite, Plane, Window.

All renderables register themselves in ``_state._elements`` on creation and
are rendered each frame by ``Graphics.update()`` (sorted by z-order). Disposing
an element removes it from the render list."""

from __future__ import annotations

from collections import UserString
from typing import Any

import sdl2
import sdl2.ext
import sdl2.sdlttf as sdlttf
from ctypes import byref as _byref

from ..builtin import Color, Rect, Tone
from ..ruby.metaprogramming import RubyClassMeta, RubyObject
from . import _state
from .font import Font, _make_callable
from engine.debug_stub import stub_log


_creation_seq: int = 0


def _next_creation_id() -> int:
    """Return a monotonically increasing creation timestamp for RGSS3 z-order."""
    global _creation_seq
    _creation_seq += 1
    return _creation_seq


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
            from .graphics import Graphics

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

    def __call__(self, *a: Any, **k: Any) -> "Viewport":
        """Return self so transpiled ``sprite.viewport()`` works without wrapping."""
        return self


_img_init_done = False


def _load_image_from_bytes(data: bytes) -> Any:
    """Load an SDL surface from raw image bytes (PNG/JPG/etc.)."""
    global _img_init_done
    if not _img_init_done:
        sdl2.sdlimage.IMG_Init(sdl2.sdlimage.IMG_INIT_PNG | sdl2.sdlimage.IMG_INIT_JPG)
        _img_init_done = True
    rwops = sdl2.SDL_RWFromMem(data, len(data))
    surface = sdl2.sdlimage.IMG_Load_RW(rwops, 0)
    sdl2.SDL_FreeRW(rwops)
    if surface:
        return surface.contents
    return None


class Bitmap:
    """A pixel surface that can be drawn to and rendered as a texture.

    Can be created from a file path (loads an image) or from explicit
    width/height (creates a blank transparent surface).
    """

    _sdl_surface: Any  # SDL_Surface | None
    _cached_texture: Any  # sdl2.ext.Texture | None
    _font: Any  # Font | None

    def __init__(self, filename_or_width: str | int, height: int | None = None) -> None:
        self._sdl_surface = None
        self._cached_texture = None
        self._font = Font()

        if isinstance(filename_or_width, (str, UserString)):
            self._sdl_surface = self._load_image_file(str(filename_or_width))
            if self._sdl_surface is None:
                # Create 32x32 error bitmap as fallback
                self._sdl_surface = sdl2.SDL_CreateRGBSurface(
                    0, 32, 32, 32, 0, 0, 0, 0
                ).contents
        else:
            w = int(filename_or_width)
            h = int(height) if height else 32
            # Create a blank transparent surface (RGBA8888)
            self._sdl_surface = sdl2.SDL_CreateRGBSurface(
                0, w, h, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000
            ).contents

    def __getattr__(self, name: str) -> Any:
        """Remap ``foo_is``/``foo_bang`` → ``foo`` (Ruby ``?``/``!`` suffixes)."""
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __call__(self, *a: Any, **k: Any) -> "Bitmap":
        """Return self so transpiled ``sprite.bitmap()`` works without wrapping."""
        return self

    @staticmethod
    def _load_image_file(path: str) -> Any:
        """Load an image file from the RGSS3A archive or game directory.

        RGSS3 passes paths like ``Graphics/System/IconSet`` (no extension).
        We try ``.png``, ``.jpg``, ``.bmp`` etc. in the archive first,
        then as loose files in the game directory.
        """
        import os
        from engine.rgss import archive

        _, ext = os.path.splitext(path)
        if ext:
            names_to_try = [path]
        else:
            names_to_try = [path + e for e in (".png", ".jpg", ".jpeg", ".bmp", ".gif")]

        # Try archive first.
        for name in names_to_try:
            raw = archive.read(name)
            if raw is not None:
                surface = _load_image_from_bytes(raw)
                if surface is not None:
                    return surface

        # Fallback: loose files in game dir, RTP dir, and CWD.
        for name in names_to_try:
            loose = archive.resolve_loose(name)
            if loose is not None:
                try:
                    return sdl2.ext.load_image(loose)
                except Exception:
                    pass
            if os.path.isfile(name):
                try:
                    return sdl2.ext.load_image(name)
                except Exception:
                    pass
        archive.log_missing_asset("image", path)
        return None

    def width(self) -> int:
        """Bitmap width in pixels."""
        return self._sdl_surface.w if self._sdl_surface else 0

    def height(self) -> int:
        """Bitmap height in pixels."""
        return self._sdl_surface.h if self._sdl_surface else 0

    def dispose(self) -> None:
        """Free the bitmap's surface."""
        self._sdl_surface = None
        self._cached_texture = None

    def disposed(self) -> bool:
        """Ruby ``disposed?`` — True if the bitmap has been freed."""
        return self._sdl_surface is None

    def dup(self) -> "Bitmap":
        """Ruby ``Bitmap#dup`` — return a copy of this bitmap with its own surface."""
        w = max(1, self.width())
        h = max(1, self.height())
        copy_bmp = Bitmap(w, h)
        if self._sdl_surface is not None and copy_bmp._sdl_surface is not None:
            sdl2.SDL_BlitSurface(self._sdl_surface, None, copy_bmp._sdl_surface, None)
        return copy_bmp

    def clone(self) -> "Bitmap":
        """Ruby ``Bitmap#clone`` — alias for ``dup``."""
        return self.dup()

    def hue_change(self, hue: int) -> None:
        """Ruby ``Bitmap#hue_change(hue)`` — rotate RGB hue by *hue* degrees in place."""
        import ctypes
        import math

        deg = int(hue) % 360
        if deg == 0 or not self._sdl_surface:
            return
        conv = sdl2.SDL_ConvertSurfaceFormat(
            self._sdl_surface, sdl2.SDL_PIXELFORMAT_ARGB8888, 0
        )
        if not conv:
            return
        try:
            s = conv.contents
            w, h, pitch = int(s.w), int(s.h), int(s.pitch)
            raw = bytearray(ctypes.string_at(s.pixels, h * pitch))
            rad = math.radians(deg)
            cos_a = math.cos(rad)
            sin_a = math.sin(rad)
            # Luminance-preserving RGB hue rotation matrix (scaled by 1024)
            m00 = int((0.299 + 0.701 * cos_a + 0.168 * sin_a) * 1024)
            m01 = int((0.587 - 0.587 * cos_a + 0.330 * sin_a) * 1024)
            m02 = int((0.114 - 0.114 * cos_a - 0.497 * sin_a) * 1024)
            m10 = int((0.299 - 0.299 * cos_a - 0.328 * sin_a) * 1024)
            m11 = int((0.587 + 0.413 * cos_a + 0.035 * sin_a) * 1024)
            m12 = int((0.114 - 0.114 * cos_a + 0.292 * sin_a) * 1024)
            m20 = int((0.299 - 0.300 * cos_a + 1.250 * sin_a) * 1024)
            m21 = int((0.587 - 0.588 * cos_a - 1.050 * sin_a) * 1024)
            m22 = int((0.114 + 0.886 * cos_a - 0.203 * sin_a) * 1024)
            # Little-endian ARGB8888 in memory is [B, G, R, A]
            for y in range(h):
                row_off = y * pitch
                for p in range(row_off, row_off + w * 4, 4):
                    if raw[p + 3] == 0:
                        continue
                    b, g_v, r = raw[p], raw[p + 1], raw[p + 2]
                    nr = (m00 * r + m01 * g_v + m02 * b) >> 10
                    ng = (m10 * r + m11 * g_v + m12 * b) >> 10
                    nb = (m20 * r + m21 * g_v + m22 * b) >> 10
                    raw[p] = 0 if nb < 0 else (255 if nb > 255 else nb)
                    raw[p + 1] = 0 if ng < 0 else (255 if ng > 255 else ng)
                    raw[p + 2] = 0 if nr < 0 else (255 if nr > 255 else nr)
            ctypes.memmove(s.pixels, bytes(raw), len(raw))
            self._sdl_surface = sdl2.SDL_ConvertSurfaceFormat(
                conv, sdl2.SDL_PIXELFORMAT_ARGB8888, 0
            ).contents
            self._cached_texture = None
        finally:
            sdl2.SDL_FreeSurface(conv)

    def blur(self, passes: int = 2) -> None:
        """Ruby ``Bitmap#blur`` — GPU Dual Kawase blur (5-tap downsample + 8-tap upsample).

        Implements the Marius Bjorge (SIGGRAPH 2015) / AcerolaFX Dual Kawase
        pyramid (`Full -> Half -> Quarter -> Half -> Full`) using hardware
        linear-filtered render targets (`SDL_ScaleModeLinear` + `SDL_RenderCopyF`
        + additive tap accumulation).
        """
        if not self._sdl_surface:
            return
        w, h = self.width(), self.height()
        if w < 4 or h < 4 or _state._renderer is None:
            return

        sdlr = _state._renderer.sdlrenderer
        prev_target = sdl2.SDL_GetRenderTarget(sdlr)
        prev_clip_enabled = sdl2.SDL_RenderIsClipEnabled(sdlr)
        prev_clip = sdl2.SDL_Rect()
        if prev_clip_enabled:
            sdl2.SDL_RenderGetClipRect(sdlr, _byref(prev_clip))
            sdl2.SDL_RenderSetClipRect(sdlr, None)

        src_tex = sdl2.SDL_CreateTextureFromSurface(sdlr, self._sdl_surface)
        if not src_tex:
            return

        hw, hh = max(1, (w + 1) // 2), max(1, (h + 1) // 2)
        qw, qh = max(1, (hw + 1) // 2), max(1, (hh + 1) // 2)

        def _make_rt(tw: int, th: int) -> Any:
            t = sdl2.SDL_CreateTexture(
                sdlr,
                sdl2.SDL_PIXELFORMAT_ARGB8888,
                sdl2.SDL_TEXTUREACCESS_TARGET,
                tw,
                th,
            )
            if t:
                sdl2.SDL_SetTextureScaleMode(t, sdl2.SDL_ScaleModeLinear)
                sdl2.SDL_SetTextureBlendMode(t, sdl2.SDL_BLENDMODE_ADD)
            return t

        full_rt = _make_rt(w, h)
        half_rt = _make_rt(hw, hh)
        quarter_rt = _make_rt(qw, qh) if passes >= 2 else None

        def _kawase_down(s_tex: Any, d_tex: Any, dw: int, dh: int) -> None:
            # 5-tap Dual Kawase downsample: (4*C + TL + TR + BL + BR) / 8
            sdl2.SDL_SetRenderTarget(sdlr, d_tex)
            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
            sdl2.SDL_RenderClear(sdlr)
            sdl2.SDL_SetTextureScaleMode(s_tex, sdl2.SDL_ScaleModeLinear)
            sdl2.SDL_SetTextureBlendMode(s_tex, sdl2.SDL_BLENDMODE_ADD)
            sdl2.SDL_SetTextureAlphaMod(s_tex, 255)
            fw, fh = float(dw), float(dh)
            sdl2.SDL_SetTextureColorMod(s_tex, 128, 128, 128)  # 4/8
            sdl2.SDL_RenderCopyF(sdlr, s_tex, None, sdl2.SDL_FRect(0.0, 0.0, fw, fh))
            sdl2.SDL_SetTextureColorMod(s_tex, 32, 32, 32)     # 1/8 each (128 + 4*32 = 256)
            for ox, oy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
                sdl2.SDL_RenderCopyF(sdlr, s_tex, None, sdl2.SDL_FRect(ox, oy, fw, fh))

        def _kawase_up(s_tex: Any, d_tex: Any, dw: int, dh: int) -> None:
            # 8-tap Dual Kawase upsample: (N + S + E + W + 2*(NW + NE + SW + SE)) / 12
            sdl2.SDL_SetRenderTarget(sdlr, d_tex)
            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
            sdl2.SDL_RenderClear(sdlr)
            sdl2.SDL_SetTextureScaleMode(s_tex, sdl2.SDL_ScaleModeLinear)
            sdl2.SDL_SetTextureBlendMode(s_tex, sdl2.SDL_BLENDMODE_ADD)
            sdl2.SDL_SetTextureAlphaMod(s_tex, 255)
            fw, fh = float(dw), float(dh)
            sdl2.SDL_SetTextureColorMod(s_tex, 21, 21, 21)     # 1/12 each
            for ox, oy in ((-1.0, 0.0), (1.0, 0.0), (0.0, -1.0), (0.0, 1.0)):
                sdl2.SDL_RenderCopyF(sdlr, s_tex, None, sdl2.SDL_FRect(ox, oy, fw, fh))
            sdl2.SDL_SetTextureColorMod(s_tex, 43, 43, 43)     # 2/12 each (4*21 + 4*43 = 256)
            for ox, oy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
                sdl2.SDL_RenderCopyF(sdlr, s_tex, None, sdl2.SDL_FRect(ox, oy, fw, fh))

        try:
            if full_rt and half_rt:
                _kawase_down(src_tex, half_rt, hw, hh)
                if quarter_rt is not None:
                    _kawase_down(half_rt, quarter_rt, qw, qh)
                    _kawase_up(quarter_rt, half_rt, hw, hh)
                _kawase_up(half_rt, full_rt, w, h)

                out_surf = sdl2.SDL_CreateRGBSurfaceWithFormat(
                    0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
                )
                if out_surf:
                    sdl2.SDL_SetRenderTarget(sdlr, full_rt)
                    sdl2.SDL_RenderReadPixels(
                        sdlr,
                        None,
                        sdl2.SDL_PIXELFORMAT_ARGB8888,
                        out_surf.contents.pixels,
                        out_surf.contents.pitch,
                    )
                    self._sdl_surface = out_surf.contents
                    self._cached_texture = None
        finally:
            sdl2.SDL_DestroyTexture(src_tex)
            for t in (full_rt, half_rt, quarter_rt):
                if t is not None:
                    sdl2.SDL_DestroyTexture(t)
            sdl2.SDL_SetRenderTarget(sdlr, prev_target)
            if prev_clip_enabled:
                sdl2.SDL_RenderSetClipRect(sdlr, prev_clip)

    def radial_blur(self, angle: int = 0, division: int = 2) -> None:
        """Ruby ``Bitmap#radial_blur(angle, division)`` — Dual Kawase blur pass."""
        self.blur(passes=2)

    def rect(self) -> Rect:
        """A Rect covering the full bitmap (0, 0, width, height)."""
        return Rect(0, 0, self.width(), self.height())

    def blt(
        self, x: int, y: int, src_bitmap: Bitmap, src_rect: Rect, opacity: int = 255
    ) -> None:
        """Blit a sub-rect of *src_bitmap* onto this bitmap at (x, y)."""
        if not self._sdl_surface or not src_bitmap._sdl_surface:
            return
        op = max(0, min(255, int(opacity)))
        if op <= 0:
            return
        dst_rect = sdl2.SDL_Rect(
            int(x), int(y), int(src_rect.width), int(src_rect.height)
        )
        src_sdl_rect = sdl2.SDL_Rect(
            int(src_rect.x), int(src_rect.y), int(src_rect.width), int(src_rect.height)
        )
        if op < 255:
            sdl2.SDL_SetSurfaceAlphaMod(src_bitmap._sdl_surface, op)
        sdl2.SDL_BlitSurface(
            src_bitmap._sdl_surface, src_sdl_rect, self._sdl_surface, dst_rect
        )
        if op < 255:
            sdl2.SDL_SetSurfaceAlphaMod(src_bitmap._sdl_surface, 255)
        self._cached_texture = None  # Invalidate texture cache

    def stretch_blt(
        self, dest_rect: Rect, src_bitmap: Bitmap, src_rect: Rect, opacity: int = 255
    ) -> None:
        """Blit *src_bitmap* scaled to fill *dest_rect*."""
        if not self._sdl_surface or not src_bitmap._sdl_surface:
            return
        op = max(0, min(255, int(opacity)))
        if op <= 0:
            return
        dst_sdl_rect = sdl2.SDL_Rect(
            int(dest_rect.x),
            int(dest_rect.y),
            int(dest_rect.width),
            int(dest_rect.height),
        )
        src_sdl_rect = sdl2.SDL_Rect(
            int(src_rect.x), int(src_rect.y), int(src_rect.width), int(src_rect.height)
        )
        if op < 255:
            sdl2.SDL_SetSurfaceAlphaMod(src_bitmap._sdl_surface, op)
        sdl2.SDL_BlitScaled(
            src_bitmap._sdl_surface, src_sdl_rect, self._sdl_surface, dst_sdl_rect
        )
        if op < 255:
            sdl2.SDL_SetSurfaceAlphaMod(src_bitmap._sdl_surface, 255)
        self._cached_texture = None

    def fill_rect(
        self,
        x: Rect | int,
        y: Color | int,
        width: int | None = None,
        height: int | None = None,
        color: Color | None = None,
    ) -> None:
        """Fill a rectangle with a color.

        Two call forms: ``fill_rect(x, y, w, h, color)`` or
        ``fill_rect(rect, color)``.
        """
        if isinstance(x, Rect):
            r, c = x, y  # type: ignore[assignment]
            x, y, width, height = r.x, r.y, r.width, r.height
        else:
            c = color  # type: ignore[assignment]

        if not self._sdl_surface:
            return
        sdl_rect = sdl2.SDL_Rect(int(x), int(y), int(width), int(height))
        sdl_color = sdl2.SDL_MapRGBA(
            self._sdl_surface.format,
            int(c.red),  # type: ignore[union-attr]
            int(c.green),  # type: ignore[union-attr]
            int(c.blue),  # type: ignore[union-attr]
            int(c.alpha),  # type: ignore[union-attr]
        )
        sdl2.SDL_FillRect(self._sdl_surface, sdl_rect, sdl_color)
        self._cached_texture = None

    def clear(self) -> None:
        """Clear the entire bitmap to transparent."""
        self.fill_rect(self.rect(), Color(0, 0, 0, 0))

    def gradient_fill_rect(
        self,
        x: Rect | int,
        y: Color | int,
        width: Color | int | None = None,
        height: Color | int | None = None,
        color1: Color | None = None,
        color2: Color | None = None,
        vertical: bool = False,
    ) -> None:
        """Fill a rectangle with a gradient from *color1* to *color2*.

        Two call forms: ``gradient_fill_rect(x, y, w, h, c1, c2, vertical)``
        or ``gradient_fill_rect(rect, c1, c2, vertical)``.
        """
        if isinstance(x, Rect):
            r = x
            c1, c2 = y, width  # type: ignore[assignment]
            vertical = bool(height) if height is not None else False
            x, y, width, height = r.x, r.y, r.width, r.height
        else:
            c1, c2 = color1, color2  # type: ignore[assignment]
            if height is not None and not isinstance(height, bool):
                # 7-arg form: x,y,w,h,c1,c2,vertical — vertical already bound
                pass

        if not self._sdl_surface or not c1 or not c2:
            return
        w, h = int(width), int(height)
        if w <= 0 or h <= 0:
            return
        steps = (h if vertical else w)
        for i in range(steps):
            t = i / max(steps - 1, 1)
            r = int(c1.red + (c2.red - c1.red) * t)  # type: ignore[union-attr]
            g = int(c1.green + (c2.green - c1.green) * t)  # type: ignore[union-attr]
            b = int(c1.blue + (c2.blue - c1.blue) * t)  # type: ignore[union-attr]
            a = int(c1.alpha + (c2.alpha - c1.alpha) * t)  # type: ignore[union-attr]
            if vertical:
                rect = sdl2.SDL_Rect(int(x), int(y) + i, w, 1)
            else:
                rect = sdl2.SDL_Rect(int(x) + i, int(y), 1, h)
            color = sdl2.SDL_MapRGBA(
                self._sdl_surface.format, r, g, b, a
            )
            sdl2.SDL_FillRect(self._sdl_surface, rect, color)
        self._cached_texture = None

    def font(self) -> Font:
        """The font used by ``draw_text``. Lazily created on first access."""
        if self._font is None:
            self._font = Font()
        return self._font

    def get_texture(self, renderer: Any) -> Any:
        """Get (or create) the cached SDL2 texture for this bitmap."""
        if not self._cached_texture:
            self._cached_texture = sdl2.ext.Texture(renderer, self._sdl_surface)
        return self._cached_texture

    def draw_text(
        self,
        x: Rect | int,
        y: str | int,
        width: int | None = None,
        height: int | str | None = None,
        str_: str | None = None,
        align: int = 0,
    ) -> None:
        """Draw *str* onto the bitmap.

        Two call forms: ``draw_text(x, y, w, h, str[, align])`` or
        ``draw_text(rect, str[, align])``. ``align``: 0=left, 1=center, 2=right.
        """
        if isinstance(x, Rect):
            rect, text = x, y
            align = int(width) if width is not None else 0
        else:
            rect = Rect(int(x), int(y), int(width), int(height))
            text = str_
            align = int(align)
        text = "" if text is None else str(text)
        font = self._font if self._font is not None else Font()
        ttf = font._open_ttf()
        if ttf is None:
            return
        color = font._data.get("color") or Color(255, 255, 255, 255)
        sdl_color = sdl2.SDL_Color(int(color.red), int(color.green), int(color.blue), int(color.alpha))
        surf_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sdl_color)
        if not surf_ptr:
            return
        surf = surf_ptr.contents
        # RGSS3 shrinks text horizontally when wider than rect.width (down to 60%)
        draw_w = int(surf.w)
        draw_h = int(surf.h)
        if rect.width > 0 and draw_w > rect.width:
            draw_w = max(int(surf.w * 0.6), int(rect.width))
        tx = rect.x
        if align == 1:
            tx = rect.x + (rect.width - draw_w) // 2
        elif align == 2:
            tx = rect.x + rect.width - draw_w
        ty = rect.y + (rect.height - draw_h) // 2

        def _blit_text_surf(s_ptr: Any, dx: int, dy: int) -> None:
            s = s_ptr.contents
            dst = sdl2.SDL_Rect(int(dx), int(dy), int(draw_w), int(draw_h))
            if draw_w != s.w:
                sdl2.SDL_BlitScaled(s, None, self._sdl_surface, dst)
            else:
                sdl2.SDL_BlitSurface(s, None, self._sdl_surface, dst)

        # Render outline (4-neighbor 1px offset) if enabled
        if font._data.get("outline"):
            out_color = font._data.get("out_color") or Color(0, 0, 0, 128)
            oc = sdl2.SDL_Color(
                int(out_color.red),
                int(out_color.green),
                int(out_color.blue),
                int(out_color.alpha),
            )
            out_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), oc)
            if out_ptr:
                sdl2.SDL_SetSurfaceAlphaMod(out_ptr.contents, int(out_color.alpha))
                for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    _blit_text_surf(out_ptr, tx + ox, ty + oy)
                sdl2.SDL_FreeSurface(out_ptr.contents)

        # Render drop shadow if enabled
        if font._data.get("shadow"):
            sh_color = sdl2.SDL_Color(0, 0, 0, 128)
            sh_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sh_color)
            if sh_ptr:
                sdl2.SDL_SetSurfaceAlphaMod(sh_ptr.contents, 128)
                _blit_text_surf(sh_ptr, tx + 1, ty + 1)
                sdl2.SDL_FreeSurface(sh_ptr.contents)

        sdl2.SDL_SetSurfaceAlphaMod(surf, int(color.alpha))
        _blit_text_surf(surf_ptr, tx, ty)
        sdl2.SDL_FreeSurface(surf)
        self._cached_texture = None

    def text_size(self, str_: str) -> Rect:
        """Get the Rect needed to draw *str* with the current font."""
        text = "" if str_ is None else str(str_)
        font = self._font if self._font is not None else Font()
        ttf = font._open_ttf()
        if ttf is None:
            return Rect(0, 0, 0, 0)
        w, h = sdlttf.c_int(0), sdlttf.c_int(0)
        sdlttf.TTF_SizeUTF8(ttf, text.encode("utf-8"), _byref(w), _byref(h))
        return Rect(0, 0, int(w.value), int(h.value))

    def clear_rect(self, x: Rect | int, y: int = 0, width: int = 0, height: int = 0) -> None:
        """Clear a rectangle to transparent."""
        if isinstance(x, Rect):
            r = x
            x, y, width, height = r.x, r.y, r.width, r.height
        self.fill_rect(int(x), int(y), int(width), int(height), Color(0, 0, 0, 0))

    def get_pixel(self, x: int, y: int) -> Color:
        """Get the color at (x, y)."""
        import ctypes

        surf = self._sdl_surface
        if not surf:
            return Color(0, 0, 0, 0)
        ix, iy = int(x), int(y)
        if ix < 0 or iy < 0 or ix >= surf.w or iy >= surf.h:
            return Color(0, 0, 0, 0)
        fmt = surf.format.contents
        bpp = fmt.BytesPerPixel
        addr = surf.pixels + iy * surf.pitch + ix * bpp
        pixel = int.from_bytes(ctypes.string_at(addr, bpp), "little")
        r, g, b, a = (
            ctypes.c_uint8(),
            ctypes.c_uint8(),
            ctypes.c_uint8(),
            ctypes.c_uint8(),
        )
        sdl2.SDL_GetRGBA(
            pixel,
            surf.format,
            _byref(r),
            _byref(g),
            _byref(b),
            _byref(a),
        )
        return Color(r.value, g.value, b.value, a.value)

    def set_pixel(self, x: int, y: int, color: Color) -> None:
        """Set the pixel at (x, y) to *color*."""
        self.fill_rect(int(x), int(y), 1, 1, color)


class Renderable(RubyObject, metaclass=RubyClassMeta):
    """Base class for all renderable objects (Sprite, Plane, Window).

    On creation, registers itself in ``_state._elements``. Subclasses
    implement ``render(renderer)`` to draw themselves.

    The transpiler emits ``obj.attr()`` for reads and ``obj.attr = x`` for
    writes. To support both, non-underscore attribute names are stored with
    an ``_`` prefix (``self.x`` → ``self._x``), and ``__getattr__`` returns
    a callable wrapper so ``obj.attr()`` returns the value. Internal engine
    code accesses attributes via the ``_`` prefix directly.
    """

    _RGSS_PROPS: frozenset[str] = frozenset({
        "viewport", "x", "y", "z", "ox", "oy", "visible", "disposed",
    })

    def __init__(self, viewport: Viewport | None = None) -> None:
        self._rgss_viewport = viewport
        self._rgss_x = 0
        self._rgss_y = 0
        self._rgss_z = 0
        self._rgss_ox = 0
        self._rgss_oy = 0
        self._rgss_visible = True
        self._rgss_disposed = False
        self._creation_id: int = _next_creation_id()
        _state._elements.append(self)

    def object_id(self) -> int:
        """Ruby ``Object#object_id`` — unique integer identity."""
        return id(self)

    def __getattr__(self, name: str) -> Any:
        """Return a callable wrapper for a RGSS property or Ruby attribute.

        RGSS C-struct properties (``_RGSS_PROPS``) live in ``_rgss_<name>`` so
        Ruby subclass ``@ivars`` (``_<name>``) never collide with them.
        Unset instance variables (``_``-prefixed) return ``None`` (Ruby nil).
        """
        if name.startswith("__"):
            raise AttributeError(name)
        if name.startswith("_"):
            # Unset Ruby instance variable → nil
            return None
        if name in type(self)._RGSS_PROPS:
            try:
                return _make_callable(object.__getattribute__(self, "_rgss_" + name))
            except AttributeError:
                pass
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            pass
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __setattr__(self, name: str, value: Any) -> None:
        """Route RGSS properties to ``_rgss_`` prefix; Ruby ``@ivars`` as-is.

        If a 1-arg ``set_<name>`` method exists (from a Ruby ``def name=`` setter or
        ``alias _foo= bar=``), call it instead — Ruby setter semantics.
        """
        if name.startswith("cls_"):
            cls = self if isinstance(self, type) else type(self)
            for klass in cls.__mro__:
                if name in klass.__dict__:
                    setattr(klass, name, value)
                    return
            setattr(cls, name, value)
            return
        if not name.startswith("__"):
            from engine.ruby.metaprogramming import _accepts_setter_arg

            cls = type(self)
            for klass in cls.__mro__:
                setter = "set_" + name
                raw_setter = klass.__dict__.get(setter)
                if (
                    raw_setter is not None
                    and not getattr(raw_setter, "_is_attr_setter", False)
                    and _accepts_setter_arg(raw_setter)
                ):
                    raw_setter.__get__(self, cls)(value)
                    return
                if name in klass.__dict__ and isinstance(klass.__dict__[name], property):
                    object.__setattr__(self, name, value)
                    return
                if raw_setter is not None and _accepts_setter_arg(raw_setter):
                    raw_setter.__get__(self, cls)(value)
                    return
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        elif name in type(self)._RGSS_PROPS:
            object.__setattr__(self, "_rgss_" + name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark as disposed and remove from the render list."""
        self._rgss_disposed = True
        if self in _state._elements:
            _state._elements.remove(self)

    # Explicit set_ methods for the standard RGSS attributes. Scripts override
    # ``def x=``/``def y=``/``def viewport=``/etc. and call ``super``; without
    # these, ``super().set_viewport(v)`` fails because the engine uses
    # __setattr__ (not set_ methods) for assignment.
    def set_viewport(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_viewport", value)

    def set_x(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_x", value)

    def set_y(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_y", value)

    def set_z(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_z", value)

    def set_ox(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_ox", value)

    def set_oy(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_oy", value)

    def set_visible(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_visible", value)

    def disposed(self) -> bool:
        """Ruby ``disposed?`` — True if this element has been disposed."""
        return self._rgss_disposed

    def update(self) -> None:
        """Per-frame update — no-op for plain renderables."""
        pass

    def render(self, renderer: Any) -> None:
        """Draw this element. Override in subclasses."""
        pass

    def __call__(self, *a: Any, **k: Any) -> "Renderable":
        """Return self so transpiled attribute reads returning a Renderable work."""
        return self


class Sprite(Renderable):
    """A sprite: a bitmap drawn at a position with optional transform."""

    _RGSS_PROPS: frozenset[str] = Renderable._RGSS_PROPS | frozenset({
        "bitmap", "src_rect", "opacity", "angle", "zoom_x", "zoom_y",
        "color", "tone", "blend_type", "mirror",
        "wave_amp", "wave_length", "wave_speed", "wave_phase",
        "bush_depth", "bush_opacity",
    })

    bitmap: Bitmap | None
    src_rect: Rect
    opacity: int
    angle: float
    zoom_x: float
    zoom_y: float

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self._rgss_src_rect = Rect(0, 0, 0, 0)
        self._rgss_bitmap = None
        self._rgss_opacity = 255
        self._rgss_angle = 0
        self._rgss_zoom_x = 1.0
        self._rgss_zoom_y = 1.0
        # RGSS Sprite attributes (helpfile gc_sprite.html) not yet set above.
        self._rgss_color = Color(0, 0, 0, 0)
        self._rgss_tone = Tone(0, 0, 0, 0)
        self._rgss_blend_type = 0
        self._rgss_mirror = False
        self._rgss_wave_amp = 0
        self._rgss_wave_length = 180
        self._rgss_wave_speed = 360
        self._rgss_wave_phase = 0.0
        self._rgss_bush_depth = 0
        self._rgss_bush_opacity = 128
        self._flash_color: Color | None = None
        self._flash_duration: int = 0
        self._flash_max_duration: int = 1
        self._flash_hide: bool = False
        self._tinted_tex: Any = None
        self._tinted_key: tuple | None = None

    def dispose(self) -> None:
        if getattr(self, "_tinted_tex", None) is not None:
            sdl2.SDL_DestroyTexture(self._tinted_tex)
            self._tinted_tex = None
            self._tinted_key = None
        super().dispose()

    def __setattr__(self, name: str, value: Any) -> None:
        """When bitmap is set, auto-update src_rect to full bitmap if zero."""
        super().__setattr__(name, value)
        if name == "bitmap" and value is not None:
            try:
                sr = self._rgss_src_rect
                if sr.width == 0 or sr.height == 0:
                    self._rgss_src_rect = Rect(0, 0, value.width(), value.height())
            except AttributeError:
                pass  # src_rect not set yet (during __init__)

    def flash(self, color: Color | None, duration: int) -> None:
        """Ruby ``Sprite#flash(color, duration)`` — begin flashing the sprite.

        If *color* is ``None``, the sprite disappears for *duration* frames.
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
        """Per-frame update — advances flash timer and wave_phase."""
        if self._flash_duration > 0:
            self._flash_duration -= 1
            if self._flash_duration <= 0:
                self._flash_color = None
                self._flash_hide = False
        if self._rgss_wave_amp and float(self._rgss_wave_amp) != 0:
            self._rgss_wave_phase = (float(self._rgss_wave_phase) + float(self._rgss_wave_speed) / 60.0) % 360.0

    # Explicit set_ methods for Sprite attributes so subclass ``super`` calls
    # (``def angle=; super; end``) resolve. Sprite.__setattr__ handles the
    # bitmap auto-src_rect side effect, so set_bitmap routes through it.
    def set_opacity(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_opacity", max(0, min(255, int(value))))

    def set_bush_opacity(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_bush_opacity", max(0, min(255, int(value))))

    def set_angle(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_angle", value)

    def set_zoom_x(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_zoom_x", value)

    def set_zoom_y(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_zoom_y", value)

    def set_color(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_color", value)

    def set_tone(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_tone", value)

    def set_blend_type(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_blend_type", value)

    def set_mirror(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_mirror", value)

    def set_bitmap(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_bitmap", value)
        # Auto-update src_rect to full bitmap if zero (matches __setattr__).
        if value is not None:
            try:
                sr = self._rgss_src_rect
                if sr.width == 0 or sr.height == 0:
                    self._rgss_src_rect = Rect(0, 0, value.width(), value.height())
            except AttributeError:
                pass

    def set_src_rect(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_src_rect", value)

    def width(self) -> int:
        """Ruby ``Sprite#width`` — equivalent to ``src_rect.width``."""
        return self._rgss_src_rect.width

    def height(self) -> int:
        """Ruby ``Sprite#height`` — equivalent to ``src_rect.height``."""
        return self._rgss_src_rect.height

    def _get_tinted_subtexture(
        self,
        renderer: Any,
        sx: int,
        sy: int,
        sw: int,
        sh: int,
        tr: int,
        tg: int,
        tb: int,
        tgray: int,
        cr: int,
        cg: int,
        cb: int,
        ca: int,
    ) -> Any:
        """Build or return a cached ``sw x sh`` ``SDL_Texture`` with RGSS3 ``tone`` + ``color`` applied."""
        import ctypes

        surf = self._rgss_bitmap._sdl_surface  # type: ignore[union-attr]
        key = (id(surf), sx, sy, sw, sh, tr, tg, tb, tgray, cr, cg, cb, ca)
        if self._tinted_key == key and self._tinted_tex is not None:
            return self._tinted_tex

        if self._tinted_tex is not None:
            sdl2.SDL_DestroyTexture(self._tinted_tex)
            self._tinted_tex = None

        sub = sdl2.SDL_CreateRGBSurfaceWithFormat(
            0, sw, sh, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
        )
        if not sub:
            return None
        try:
            sdl2.SDL_SetSurfaceBlendMode(surf, sdl2.SDL_BLENDMODE_NONE)
            sdl2.SDL_BlitSurface(
                surf, sdl2.SDL_Rect(sx, sy, sw, sh), sub, sdl2.SDL_Rect(0, 0, sw, sh)
            )
            sdl2.SDL_SetSurfaceBlendMode(surf, sdl2.SDL_BLENDMODE_BLEND)

            s = sub.contents
            pitch = int(s.pitch)
            raw = bytearray(ctypes.string_at(s.pixels, sh * pitch))
            inv_ca = 255 - ca
            cc_r, cc_g, cc_b = cr * ca, cg * ca, cb * ca
            for y_row in range(sh):
                ro = y_row * pitch
                for p in range(ro, ro + sw * 4, 4):
                    if raw[p + 3] == 0:
                        continue
                    b_v, g_v, r_v = raw[p], raw[p + 1], raw[p + 2]
                    if tgray > 0:
                        lum = (r_v * 77 + g_v * 150 + b_v * 29) >> 8
                        r_v += ((lum - r_v) * tgray) // 255
                        g_v += ((lum - g_v) * tgray) // 255
                        b_v += ((lum - b_v) * tgray) // 255
                    r_v = 0 if r_v + tr < 0 else (255 if r_v + tr > 255 else r_v + tr)
                    g_v = 0 if g_v + tg < 0 else (255 if g_v + tg > 255 else g_v + tg)
                    b_v = 0 if b_v + tb < 0 else (255 if b_v + tb > 255 else b_v + tb)
                    if ca > 0:
                        r_v = (r_v * inv_ca + cc_r) // 255
                        g_v = (g_v * inv_ca + cc_g) // 255
                        b_v = (b_v * inv_ca + cc_b) // 255
                    raw[p], raw[p + 1], raw[p + 2] = b_v, g_v, r_v
            ctypes.memmove(s.pixels, bytes(raw), len(raw))
            tex = sdl2.SDL_CreateTextureFromSurface(renderer.sdlrenderer, sub)
            self._tinted_tex = tex
            self._tinted_key = key
            return tex
        finally:
            sdl2.SDL_FreeSurface(sub)

    _SUB_BLEND: Any = None

    def render(self, renderer: Any) -> None:
        """Render the sprite's bitmap (if visible) to the renderer."""
        import math

        if not self._rgss_bitmap or not self._rgss_visible or self._flash_hide or self._rgss_bitmap.disposed():
            return
        op = max(0, min(255, int(self._rgss_opacity) if self._rgss_opacity is not None else 255))
        if op <= 0:
            return

        bw = self._rgss_bitmap.width()
        bh = self._rgss_bitmap.height()
        if bw <= 0 or bh <= 0:
            return

        sx = int(self._rgss_src_rect.x)
        sy = int(self._rgss_src_rect.y)
        sw = int(self._rgss_src_rect.width) if self._rgss_src_rect.width > 0 else bw
        sh = int(self._rgss_src_rect.height) if self._rgss_src_rect.height > 0 else bh
        # Clamp src_rect within bitmap bounds
        if sx < 0:
            sw += sx
            sx = 0
        if sy < 0:
            sh += sy
            sy = 0
        if sx + sw > bw:
            sw = bw - sx
        if sy + sh > bh:
            sh = bh - sy
        if sw <= 0 or sh <= 0:
            return

        t = self._rgss_tone
        c = self._rgss_color
        tr = int(t._red) if t is not None else 0
        tg = int(t._green) if t is not None else 0
        tb = int(t._blue) if t is not None else 0
        tgray = int(t._gray) if t is not None else 0
        cr = int(c._red) if c is not None else 0
        cg = int(c._green) if c is not None else 0
        cb = int(c._blue) if c is not None else 0
        ca = int(c._alpha) if c is not None else 0
        if self._flash_duration > 0 and self._flash_color is not None:
            fc = self._flash_color
            fa = max(0, min(255, int(fc._alpha * (self._flash_duration / self._flash_max_duration))))
            if fa > ca:
                cr = int(fc._red)
                cg = int(fc._green)
                cb = int(fc._blue)
                ca = fa

        use_tinted = bool(tr or tg or tb or tgray or ca > 0)
        if use_tinted:
            tx_ptr = self._get_tinted_subtexture(
                renderer, sx, sy, sw, sh, tr, tg, tb, tgray, cr, cg, cb, ca
            )
            if not tx_ptr:
                return
            tex_sx, tex_sy = 0, 0
        else:
            texture = self._rgss_bitmap.get_texture(renderer)
            if not texture:
                return
            tx_ptr = texture.tx
            tex_sx, tex_sy = sx, sy

        bt = int(self._rgss_blend_type) if self._rgss_blend_type is not None else 0
        if bt == 1:
            blend = sdl2.SDL_BLENDMODE_ADD
        elif bt == 2:
            if Sprite._SUB_BLEND is None:
                Sprite._SUB_BLEND = sdl2.SDL_ComposeCustomBlendMode(
                    sdl2.SDL_BLENDFACTOR_SRC_ALPHA,
                    sdl2.SDL_BLENDFACTOR_ONE,
                    sdl2.SDL_BLENDOPERATION_REV_SUBTRACT,
                    sdl2.SDL_BLENDFACTOR_ZERO,
                    sdl2.SDL_BLENDFACTOR_ONE,
                    sdl2.SDL_BLENDOPERATION_ADD,
                )
            blend = Sprite._SUB_BLEND
        else:
            blend = sdl2.SDL_BLENDMODE_BLEND
        sdl2.SDL_SetTextureBlendMode(tx_ptr, blend)

        vp = self._rgss_viewport
        vx = vp._rgss_rect.x - vp._rgss_ox if vp else 0
        vy = vp._rgss_rect.y - vp._rgss_oy if vp else 0
        zx = float(self._rgss_zoom_x) if self._rgss_zoom_x is not None else 1.0
        zy = float(self._rgss_zoom_y) if self._rgss_zoom_y is not None else 1.0
        if zx <= 0 or zy <= 0:
            return

        dst_x = int(self._rgss_x + vx - self._rgss_ox * zx)
        dst_y = int(self._rgss_y + vy - self._rgss_oy * zy)
        dst_w = max(1, int(sw * zx))
        dst_h = max(1, int(sh * zy))
        # RGSS3 angle is counter-clockwise degrees; SDL_RenderCopyEx is clockwise
        angle = -float(self._rgss_angle) if self._rgss_angle else 0.0
        flip = sdl2.SDL_FLIP_HORIZONTAL if self._rgss_mirror else sdl2.SDL_FLIP_NONE
        center = sdl2.SDL_Point(int(self._rgss_ox * zx), int(self._rgss_oy * zy))
        sdlr = renderer.sdlrenderer

        from engine import mods

        if mods.enabled("shadows"):
            from engine.mods.shadows import maybe_render_foot_shadow

            maybe_render_foot_shadow(self, sdlr, dst_x, dst_y, dst_w, dst_h, op)

        # Wave distortion path (4px horizontal scanline strips)
        w_amp = float(self._rgss_wave_amp) if self._rgss_wave_amp else 0.0
        if w_amp > 0 and angle == 0.0:
            w_len = max(1.0, float(self._rgss_wave_length or 180))
            w_phase = float(self._rgss_wave_phase or 0.0)
            sdl2.SDL_SetTextureAlphaMod(tx_ptr, op)
            step = 4
            for row in range(0, sh, step):
                rh = min(step, sh - row)
                dx_wave = int(w_amp * math.sin(math.radians(w_phase + row * 360.0 / w_len)))
                s_r = sdl2.SDL_Rect(tex_sx, tex_sy + row, sw, rh)
                d_r = sdl2.SDL_Rect(
                    dst_x + dx_wave,
                    dst_y + int(row * zy),
                    dst_w,
                    max(1, int(rh * zy)),
                )
                sdl2.SDL_RenderCopyEx(sdlr, tx_ptr, s_r, d_r, 0.0, None, flip)
            return

        # Bush depth path (bottom bush_depth pixels drawn at bush_opacity)
        b_depth = int(self._rgss_bush_depth) if self._rgss_bush_depth else 0
        if 0 < b_depth < sh and angle == 0.0:
            top_h = sh - b_depth
            top_dst_h = int(top_h * zy)
            bush_dst_h = dst_h - top_dst_h
            sdl2.SDL_SetTextureAlphaMod(tx_ptr, op)
            if top_h > 0 and top_dst_h > 0:
                sdl2.SDL_RenderCopyEx(
                    sdlr,
                    tx_ptr,
                    sdl2.SDL_Rect(tex_sx, tex_sy, sw, top_h),
                    sdl2.SDL_Rect(dst_x, dst_y, dst_w, top_dst_h),
                    0.0,
                    None,
                    flip,
                )
            b_op = max(0, min(255, int(self._rgss_bush_opacity if self._rgss_bush_opacity is not None else 128)))
            bush_alpha = (op * b_op) // 255
            if bush_alpha > 0 and bush_dst_h > 0:
                sdl2.SDL_SetTextureAlphaMod(tx_ptr, bush_alpha)
                sdl2.SDL_RenderCopyEx(
                    sdlr,
                    tx_ptr,
                    sdl2.SDL_Rect(tex_sx, tex_sy + top_h, sw, b_depth),
                    sdl2.SDL_Rect(dst_x, dst_y + top_dst_h, dst_w, bush_dst_h),
                    0.0,
                    None,
                    flip,
                )
                sdl2.SDL_SetTextureAlphaMod(tx_ptr, 255)
            return

        sdl2.SDL_SetTextureAlphaMod(tx_ptr, op)
        sdl2.SDL_RenderCopyEx(
            sdlr,
            tx_ptr,
            sdl2.SDL_Rect(tex_sx, tex_sy, sw, sh),
            sdl2.SDL_Rect(dst_x, dst_y, dst_w, dst_h),
            angle,
            center,
            flip,
        )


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
            from .graphics import Graphics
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


class _TilemapUpperLayer(Renderable):
    """Companion renderable at ``z = 200`` that draws star-priority (`0x0010`) overhead tiles."""

    def __init__(self, owner: "Tilemap", viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self._owner = owner
        self._rgss_z = 200

    def render(self, renderer: Any) -> None:
        owner = self._owner
        if owner is None or owner._rgss_disposed or not owner._rgss_visible:
            return
        self._rgss_viewport = owner._rgss_viewport
        owner._render_pass(renderer, upper=True)


class Tilemap(Renderable):
    """RGSS3 ``Tilemap`` with GPU-prebaked full-map chunks, layer-3 shadows,
    table-counter skirts (`0x0080`), overhead star tiles (`0x0010` at `z=200`),
    and `flash_data` overlays.
    """

    _RGSS_PROPS: frozenset[str] = Renderable._RGSS_PROPS | frozenset({
        "bitmaps", "map_data", "flash_data", "flags",
    })
    _CHUNK_TILES = 64  # 64x64 tiles = 2048x2048 px per GPU texture chunk

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        from ..ruby.array import Array

        self._rgss_bitmaps = Array([None] * 9)
        self._rgss_map_data = None
        self._rgss_flash_data = None
        self._rgss_flags = None
        self._upper_layer = _TilemapUpperLayer(self, viewport)
        self._baked_key: tuple | None = None
        # _baked_frames[anim_idx] = (lower_chunks, upper_chunks)
        # where each list contains (chunk_px_x, chunk_px_y, cw_px, ch_px, sdl_tex_or_None)
        self._baked_frames: list[tuple[list[tuple[int, int, int, int, Any]], list[tuple[int, int, int, int, Any]]]] = []

    def dispose(self) -> None:
        self._free_baked()
        if getattr(self, "_upper_layer", None) is not None:
            self._upper_layer.dispose()
        super().dispose()

    def _free_baked(self) -> None:
        for lower_list, upper_list in getattr(self, "_baked_frames", ()):
            for *_, tex in lower_list:
                if tex is not None:
                    sdl2.SDL_DestroyTexture(tex)
            for *_, tex in upper_list:
                if tex is not None:
                    sdl2.SDL_DestroyTexture(tex)
        self._baked_frames = []
        self._baked_key = None

    _FLOOR_AUTOTILE = (
        ((2, 4), (1, 4), (2, 3), (1, 3)), ((2, 0), (1, 4), (2, 3), (1, 3)),
        ((2, 4), (3, 0), (2, 3), (1, 3)), ((2, 0), (3, 0), (2, 3), (1, 3)),
        ((2, 4), (1, 4), (2, 3), (3, 1)), ((2, 0), (1, 4), (2, 3), (3, 1)),
        ((2, 4), (3, 0), (2, 3), (3, 1)), ((2, 0), (3, 0), (2, 3), (3, 1)),
        ((2, 4), (1, 4), (2, 1), (1, 3)), ((2, 0), (1, 4), (2, 1), (1, 3)),
        ((2, 4), (3, 0), (2, 1), (1, 3)), ((2, 0), (3, 0), (2, 1), (1, 3)),
        ((2, 4), (1, 4), (2, 1), (3, 1)), ((2, 0), (1, 4), (2, 1), (3, 1)),
        ((2, 4), (3, 0), (2, 1), (3, 1)), ((2, 0), (3, 0), (2, 1), (3, 1)),
        ((0, 4), (1, 4), (0, 3), (1, 3)), ((0, 4), (3, 0), (0, 3), (1, 3)),
        ((0, 4), (1, 4), (0, 3), (3, 1)), ((0, 4), (3, 0), (0, 3), (3, 1)),
        ((2, 2), (1, 2), (2, 3), (1, 3)), ((2, 2), (1, 2), (2, 3), (3, 1)),
        ((2, 2), (1, 2), (2, 1), (1, 3)), ((2, 2), (1, 2), (2, 1), (3, 1)),
        ((2, 4), (3, 4), (2, 3), (3, 3)), ((2, 4), (3, 4), (2, 1), (3, 3)),
        ((2, 0), (3, 4), (2, 3), (3, 3)), ((2, 0), (3, 4), (2, 1), (3, 3)),
        ((2, 4), (1, 4), (2, 5), (1, 5)), ((2, 0), (1, 4), (2, 5), (1, 5)),
        ((2, 4), (3, 0), (2, 5), (1, 5)), ((2, 0), (3, 0), (2, 5), (1, 5)),
        ((0, 4), (3, 4), (0, 3), (3, 3)), ((2, 2), (1, 2), (2, 5), (1, 5)),
        ((0, 2), (1, 2), (0, 3), (1, 3)), ((0, 2), (1, 2), (0, 3), (3, 1)),
        ((2, 2), (3, 2), (2, 3), (3, 3)), ((2, 2), (3, 2), (2, 1), (3, 3)),
        ((2, 4), (3, 4), (2, 5), (3, 5)), ((2, 0), (3, 4), (2, 5), (3, 5)),
        ((0, 4), (1, 4), (0, 5), (1, 5)), ((0, 4), (3, 0), (0, 5), (1, 5)),
        ((0, 2), (3, 2), (0, 3), (3, 3)), ((0, 2), (1, 2), (0, 5), (1, 5)),
        ((0, 4), (3, 4), (0, 5), (3, 5)), ((2, 2), (3, 2), (2, 5), (3, 5)),
        ((0, 2), (3, 2), (0, 5), (3, 5)), ((0, 0), (1, 0), (0, 1), (1, 1)),
    )

    _WALL_AUTOTILE = (
        ((2, 2), (1, 2), (2, 1), (1, 1)), ((0, 2), (1, 2), (0, 1), (1, 1)),
        ((2, 0), (1, 0), (2, 1), (1, 1)), ((0, 0), (1, 0), (0, 1), (1, 1)),
        ((2, 2), (3, 2), (2, 1), (3, 1)), ((0, 2), (3, 2), (0, 1), (3, 1)),
        ((2, 0), (3, 0), (2, 1), (3, 1)), ((0, 0), (3, 0), (0, 1), (3, 1)),
        ((2, 2), (1, 2), (2, 3), (1, 3)), ((0, 2), (1, 2), (0, 3), (1, 3)),
        ((2, 0), (1, 0), (2, 3), (1, 3)), ((0, 0), (1, 0), (0, 3), (1, 3)),
        ((2, 2), (3, 2), (2, 3), (3, 3)), ((0, 2), (3, 2), (0, 3), (3, 3)),
        ((2, 0), (3, 0), (2, 3), (3, 3)), ((0, 0), (3, 0), (0, 3), (3, 3)),
    )

    _WATERFALL_AUTOTILE = (
        ((2, 0), (1, 0), (2, 1), (1, 1)),
        ((0, 0), (1, 0), (0, 1), (1, 1)),
        ((2, 0), (3, 0), (2, 1), (3, 1)),
        ((0, 0), (3, 0), (0, 1), (3, 1)),
    )

    def _compute_bake_key(self) -> tuple:
        from engine import mods

        md = self._rgss_map_data
        fl = self._rgss_flags
        bmps = tuple(
            (id(b), id(getattr(b, "_sdl_surface", None))) if b is not None else None
            for b in self._rgss_bitmaps[:9]
        )
        return (
            id(md),
            getattr(md, "_version", 0),
            id(fl),
            getattr(fl, "_version", 0),
            bmps,
            mods.enabled("ao"),
        )

    def _ensure_baked(self, renderer: Any) -> None:
        key = self._compute_bake_key()
        if self._baked_key == key and self._baked_frames:
            return
        self._free_baked()
        md = self._rgss_map_data
        if md is None or md.xsize <= 0 or md.ysize <= 0:
            return

        mw, mh, mz = md.xsize, md.ysize, md.zsize
        flags_data = self._rgss_flags.data if self._rgss_flags is not None else []
        flags_len = len(flags_data)

        # Detect whether the map contains any animated A1 tiles (2048..2815 except kinds 2,3)
        has_anim = False
        for tid in md.data[: mw * mh * min(3, mz)]:
            if 2048 <= tid < 2816:
                k = (tid - 2048) // 48
                if k not in (2, 3):
                    has_anim = True
                    break

        sdlr = renderer.sdlrenderer
        prev_target = sdl2.SDL_GetRenderTarget(sdlr)
        prev_clip_enabled = sdl2.SDL_RenderIsClipEnabled(sdlr)
        prev_clip = sdl2.SDL_Rect()
        if prev_clip_enabled:
            sdl2.SDL_RenderGetClipRect(sdlr, _byref(prev_clip))
            sdl2.SDL_RenderSetClipRect(sdlr, None)

        bake_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_SRC_ALPHA,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
        )
        premult_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
        )

        # Prepare sheet textures with bake_blend
        sheet_tex: list[Any] = [None] * 9
        for i in range(min(9, len(self._rgss_bitmaps))):
            bmp = self._rgss_bitmaps[i]
            if bmp is not None and not bmp.disposed():
                t = bmp.get_texture(renderer)
                if t is not None:
                    sdl2.SDL_SetTextureAlphaMod(t.tx, 255)
                    sdl2.SDL_SetTextureBlendMode(t.tx, bake_blend)
                    sheet_tex[i] = t.tx

        def _draw_single_tile(tid: int, dx: int, dy: int, anim_f: int, ty_map: int, tx_map: int, z_layer: int) -> None:
            if tid < 2048:
                s_idx, sx, sy = self._resolve_normal_tile(tid)
                if 0 <= s_idx < 9 and sheet_tex[s_idx] is not None:
                    src_r = sdl2.SDL_Rect(sx, sy, 32, 32)
                    dst_r = sdl2.SDL_Rect(dx, dy, 32, 32)
                    sdl2.SDL_RenderCopy(sdlr, sheet_tex[s_idx], src_r, dst_r)
            else:
                s_idx, bx, by, tbl, pat = self._resolve_autotile(tid, anim_f)
                if 0 <= s_idx < 9 and sheet_tex[s_idx] is not None:
                    tx_ptr = sheet_tex[s_idx]
                    q = tbl[pat % len(tbl)]
                    # RGSS3 table-counter (0x0080) bottom edge: shift bottom quarters
                    # down 8px into the floor tile below and bridge the 8px gap with
                    # row 4 tabletop surface. Skip the overhang when the tile below
                    # is another table or an A3/A4 wall/ceiling tile so tables don't
                    # bleed into solid walls.
                    is_table_edge = False
                    if (
                        s_idx == 1
                        and tid < flags_len
                        and (flags_data[tid] & 0x0080) != 0
                        and q[2][1] == 5
                    ):
                        below_blocks = False
                        if ty_map + 1 < mh:
                            btid = md[tx_map, ty_map + 1, z_layer]
                            if btid > 0 and btid < flags_len and (flags_data[btid] & 0x0080) != 0:
                                below_blocks = True
                            btid0 = md[tx_map, ty_map + 1, 0]
                            if 4352 <= btid0 < 8192:
                                below_blocks = True
                        is_table_edge = not below_blocks

                    for qi, (ox_q, oy_q) in enumerate(((0, 0), (16, 0), (0, 16), (16, 16))):
                        if is_table_edge and qi >= 2:
                            # 8px bridge from row 4 (same column preserves left/right borders)
                            src_mid = sdl2.SDL_Rect(bx + q[qi][0] * 16, by + 4 * 16 + 8, 16, 8)
                            dst_mid = sdl2.SDL_Rect(dx + ox_q, dy + 16, 16, 8)
                            sdl2.SDL_RenderCopy(sdlr, tx_ptr, src_mid, dst_mid)
                            # Single copy of row 5 skirt/legs shifted down 8px (dy+24..dy+40)
                            src_bot = sdl2.SDL_Rect(bx + q[qi][0] * 16, by + 5 * 16, 16, 16)
                            dst_bot = sdl2.SDL_Rect(dx + ox_q, dy + 24, 16, 16)
                            sdl2.SDL_RenderCopy(sdlr, tx_ptr, src_bot, dst_bot)
                        else:
                            src_r = sdl2.SDL_Rect(bx + q[qi][0] * 16, by + q[qi][1] * 16, 16, 16)
                            dst_r = sdl2.SDL_Rect(dx + ox_q, dy + oy_q, 16, 16)
                            sdl2.SDL_RenderCopy(sdlr, tx_ptr, src_r, dst_r)

        ct = self._CHUNK_TILES
        num_frames = 3 if has_anim else 1
        try:
            for af in range(num_frames):
                lower_chunks: list[tuple[int, int, int, int, Any]] = []
                upper_chunks: list[tuple[int, int, int, int, Any]] = []
                for cy0 in range(0, mh, ct):
                    ch_t = min(ct, mh - cy0)
                    ch_px = ch_t * 32
                    for cx0 in range(0, mw, ct):
                        cw_t = min(ct, mw - cx0)
                        cw_px = cw_t * 32

                        # --- Bake Lower Chunk (z = 0) ---
                        l_tex = sdl2.SDL_CreateTexture(
                            sdlr,
                            sdl2.SDL_PIXELFORMAT_ARGB8888,
                            sdl2.SDL_TEXTUREACCESS_TARGET,
                            cw_px,
                            ch_px,
                        )
                        sdl2.SDL_SetRenderTarget(sdlr, l_tex)
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 0)
                        sdl2.SDL_RenderClear(sdlr)

                        has_upper = False
                        # Pass 1: z=0 and z=1 ground tiles (non-star)
                        for z_l in (0, 1):
                            if z_l >= mz:
                                continue
                            # Include 1 row above chunk top so table-counter 8px skirts cross chunk seams cleanly
                            ty_start = max(0, cy0 - 1)
                            for ty in range(ty_start, cy0 + ch_t):
                                dy = (ty - cy0) * 32
                                for tx in range(cx0, cx0 + cw_t):
                                    tid = md[tx, ty, z_l]
                                    if tid <= 0:
                                        continue
                                    is_star = tid < flags_len and (flags_data[tid] & 0x0010) != 0
                                    if is_star:
                                        if ty >= cy0:
                                            has_upper = True
                                        continue
                                    _draw_single_tile(tid, (tx - cx0) * 32, dy, af, ty, tx, z_l)

                        # Pass 2: Layer-3 shadows (soft +5px directional Dual-Kawase penumbra under --mods ao, else vanilla 16x16)
                        from engine import mods

                        if mods.enabled("ao"):
                            from engine.mods.ao import render_soft_shadows_and_ao

                            render_soft_shadows_and_ao(
                                sdlr, l_tex, md, cx0, cy0, cw_t, ch_t
                            )
                        elif mz >= 4:
                            sdl2.SDL_SetRenderDrawBlendMode(sdlr, bake_blend)
                            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 128)
                            for ty in range(cy0, cy0 + ch_t):
                                dy = (ty - cy0) * 32
                                for tx in range(cx0, cx0 + cw_t):
                                    sh_bits = md[tx, ty, 3] & 0x0F
                                    if sh_bits:
                                        dx = (tx - cx0) * 32
                                        if sh_bits & 1:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy, 16, 16))
                                        if sh_bits & 2:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 16, dy, 16, 16))
                                        if sh_bits & 4:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + 16, 16, 16))
                                        if sh_bits & 8:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 16, dy + 16, 16, 16))

                        # Pass 3: z=2 upper B..E non-star tiles
                        if mz >= 3:
                            for ty in range(cy0, cy0 + ch_t):
                                dy = (ty - cy0) * 32
                                for tx in range(cx0, cx0 + cw_t):
                                    tid = md[tx, ty, 2]
                                    if tid <= 0:
                                        continue
                                    is_star = tid < flags_len and (flags_data[tid] & 0x0010) != 0
                                    if is_star:
                                        has_upper = True
                                        continue
                                    _draw_single_tile(tid, (tx - cx0) * 32, dy, af, ty, tx, 2)

                        sdl2.SDL_SetTextureBlendMode(l_tex, premult_blend)
                        lower_chunks.append((cx0 * 32, cy0 * 32, cw_px, ch_px, l_tex))

                        # --- Bake Upper / Overhead Chunk (z = 200) if any star tiles exist ---
                        if has_upper:
                            u_tex = sdl2.SDL_CreateTexture(
                                sdlr,
                                sdl2.SDL_PIXELFORMAT_ARGB8888,
                                sdl2.SDL_TEXTUREACCESS_TARGET,
                                cw_px,
                                ch_px,
                            )
                            sdl2.SDL_SetRenderTarget(sdlr, u_tex)
                            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 0)
                            sdl2.SDL_RenderClear(sdlr)
                            for z_l in range(min(3, mz)):
                                for ty in range(cy0, cy0 + ch_t):
                                    dy = (ty - cy0) * 32
                                    for tx in range(cx0, cx0 + cw_t):
                                        tid = md[tx, ty, z_l]
                                        if tid > 0 and tid < flags_len and (flags_data[tid] & 0x0010) != 0:
                                            _draw_single_tile(tid, (tx - cx0) * 32, dy, af, ty, tx, z_l)
                            sdl2.SDL_SetTextureBlendMode(u_tex, premult_blend)
                            upper_chunks.append((cx0 * 32, cy0 * 32, cw_px, ch_px, u_tex))

                self._baked_frames.append((lower_chunks, upper_chunks))
        finally:
            # Restore standard blend mode on cached bitmap textures
            for i in range(min(9, len(self._rgss_bitmaps))):
                bmp = self._rgss_bitmaps[i]
                if bmp is not None and not bmp.disposed() and bmp._cached_texture is not None:
                    sdl2.SDL_SetTextureBlendMode(bmp._cached_texture.tx, sdl2.SDL_BLENDMODE_BLEND)
            sdl2.SDL_SetRenderTarget(sdlr, prev_target)
            if prev_clip_enabled:
                sdl2.SDL_RenderSetClipRect(sdlr, prev_clip)

        self._baked_key = key

    def render(self, renderer: Any) -> None:
        self._render_pass(renderer, upper=False)

    def _render_pass(self, renderer: Any, upper: bool = False) -> None:
        if not self._rgss_visible or self._rgss_disposed or self._rgss_map_data is None:
            return
        md = self._rgss_map_data
        mw, mh = md.xsize, md.ysize
        if mw <= 0 or mh <= 0:
            return

        self._ensure_baked(renderer)
        if not self._baked_frames:
            return

        from .graphics import Graphics

        # RGSS3 water animation ping-pongs 0 -> 1 -> 2 -> 1 every 16/30 frames
        step = (int(Graphics._props.get("frame_count", 0)) // 20) % 4
        anim_idx = (0, 1, 2, 1)[step] if len(self._baked_frames) > 1 else 0
        lower_chunks, upper_chunks = self._baked_frames[anim_idx]
        chunks = upper_chunks if upper else lower_chunks

        from engine.mods.runtime import get_map_zoom

        zoom = get_map_zoom()
        vp = self._rgss_viewport
        vx = int(vp._rgss_rect.x - vp._rgss_ox) if vp else 0
        vy = int(vp._rgss_rect.y - vp._rgss_oy) if vp else 0
        vw = int((vp._rgss_rect.width if vp else Graphics.width()) / zoom)
        vh = int((vp._rgss_rect.height if vp else Graphics.height()) / zoom)
        ox = int(self._rgss_ox)
        oy = int(self._rgss_oy)

        # RGSS3 wraps horizontal/vertical map scrolling when ox/oy exceed bounds or go negative
        map_w_px = mw * 32
        map_h_px = mh * 32
        sdlr = renderer.sdlrenderer

        for cpx, cpy, cw_px, ch_px, tex in chunks:
            dx = vx + cpx - ox
            dy = vy + cpy - oy
            if dx + cw_px <= vx or dx >= vx + vw or dy + ch_px <= vy or dy >= vy + vh:
                # Check wrapped positions if map scrolls seamlessly
                pass
            dst_r = sdl2.SDL_Rect(dx, dy, cw_px, ch_px)
            if dx + cw_px > vx and dx < vx + vw and dy + ch_px > vy and dy < vy + vh:
                sdl2.SDL_RenderCopy(sdlr, tex, None, dst_r)

        # Render flash_data overlay on the lower pass if present
        if not upper and self._rgss_flash_data is not None:
            fd = self._rgss_flash_data
            alpha = int(64 + 64 * abs(((int(Graphics._props.get("frame_count", 0)) % 40) - 20) / 20.0))
            sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
            start_tx = max(0, ox // 32)
            end_tx = min(fd.xsize, (ox + vw) // 32 + 2)
            start_ty = max(0, oy // 32)
            end_ty = min(fd.ysize, (oy + vh) // 32 + 2)
            for ty in range(start_ty, end_ty):
                dy = vy + ty * 32 - oy
                for tx in range(start_tx, end_tx):
                    val = fd[tx, ty]
                    if val > 0:
                        r = ((val >> 8) & 0xF) * 17
                        g_c = ((val >> 4) & 0xF) * 17
                        b = (val & 0xF) * 17
                        sdl2.SDL_SetRenderDrawColor(sdlr, r, g_c, b, alpha)
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(vx + tx * 32 - ox, dy, 32, 32)
                        )

    @staticmethod
    def _resolve_normal_tile(tid: int) -> tuple[int, int, int]:
        """Map a non-autotile RGSS3 tile ID (`B`..`E` or `A5`) to ``(sheet, sx, sy)``."""
        if 1 <= tid < 1024:
            sheet = 5 + tid // 256
            sx = (tid // 128 % 2 * 8 + tid % 8) * 32
            sy = (tid % 256 // 8 % 16) * 32
            return (sheet, sx, sy)
        if 1536 <= tid < 1664:
            sub = tid - 1536
            return (4, (sub % 8) * 32, (sub // 8) * 32)
        return (-1, 0, 0)

    @classmethod
    def _resolve_autotile(
        cls, tid: int, anim_frame: int = 0
    ) -> tuple[int, int, int, tuple, int]:
        """Map an RGSS3 autotile ID (`>= 2048`) to ``(sheet, bx, by, table, pattern)``."""
        kind, pat = divmod(tid - 2048, 48)
        if kind < 16:
            # A1 sheet (index 0): water, animated water, waterfalls
            if kind in (0, 1, 2, 3):
                # Animated water / deep water / lotus
                if kind == 0:
                    bx, by = anim_frame * 64, 0
                elif kind == 1:
                    bx, by = anim_frame * 64, 96
                elif kind == 2:
                    bx, by = 192, 0
                else:
                    bx, by = 192, 96
                return (0, bx, by, cls._FLOOR_AUTOTILE, pat)
            # Standard RGSS3 A1 layout (8-column editor palette order):
            # Row 0 right half (kinds 4..7):  (4,5)->(256,0)/(448,0), (6,7)->(256,96)/(448,96)
            # Row 1 left half  (kinds 8..11): (8,9)->(0,192)/(192,192), (10,11)->(0,288)/(192,288)
            # Row 1 right half (kinds 12..15):(12,13)->(256,192)/(448,192), (14,15)->(256,288)/(448,288)
            is_waterfall = (kind % 2) == 1
            a1_pos = (
                (256, 0), (448, 0),
                (256, 96), (448, 96),
                (0, 192), (192, 192),
                (0, 288), (192, 288),
                (256, 192), (448, 192),
                (256, 288), (448, 288),
            )
            bx, by = a1_pos[kind - 4]
            if is_waterfall:
                return (0, bx, by + (anim_frame % 3) * 32, cls._WATERFALL_AUTOTILE, pat)
            return (0, bx + anim_frame * 64, by, cls._FLOOR_AUTOTILE, pat)
        if kind < 48:
            # A2 sheet (index 1): 8x4 blocks of 64x96
            k = kind - 16
            return (1, (k % 8) * 64, (k // 8) * 96, cls._FLOOR_AUTOTILE, pat)
        if kind < 80:
            # A3 sheet (index 2): 8x4 blocks of 64x64 walls/roofs
            k = kind - 48
            return (2, (k % 8) * 64, (k // 8) * 64, cls._WALL_AUTOTILE, pat)
        if kind < 128:
            # A4 sheet (index 3): 8x6 blocks (even rows 64x96 ceiling, odd rows 64x64 wall)
            k = kind - 80
            col = k % 8
            row = k // 8
            bx = col * 64
            by = (row // 2) * 160 + (96 if row % 2 else 0)
            tbl = cls._WALL_AUTOTILE if (row % 2) else cls._FLOOR_AUTOTILE
            return (3, bx, by, tbl, pat)
        return (-1, 0, 0, cls._FLOOR_AUTOTILE, 0)


class Window(Renderable):
    """A window with a windowskin and contents bitmap."""

    _RGSS_PROPS: frozenset[str] = Renderable._RGSS_PROPS | frozenset({
        "windowskin", "contents", "cursor_rect", "active", "arrows_visible",
        "pause", "width", "height", "padding", "padding_bottom",
        "opacity", "back_opacity", "contents_opacity", "openness", "tone",
    })

    def __init__(
        self,
        x: int = 0,
        y: int = 0,
        width: int = 0,
        height: int = 0,
        viewport: Viewport | None = None,
    ) -> None:
        super().__init__(viewport)
        self._rgss_windowskin = None
        self._rgss_contents = Bitmap(1, 1)
        self._rgss_x = x
        self._rgss_y = y
        self._rgss_width = width
        self._rgss_height = height
        self._rgss_z = 100
        self._index = -1
        self._rgss_cursor_rect = Rect(0, 0, 0, 0)
        self._rgss_active = True
        self._rgss_openness = 255
        self._rgss_padding = 12
        self._rgss_padding_bottom = 12
        self._rgss_opacity = 255
        self._rgss_back_opacity = 200
        self._rgss_contents_opacity = 255
        self._rgss_tone = Tone(0, 0, 0, 0)
        from ..ruby.array import Array
        from ..ruby.hash import Hash

        if "_handler" not in self.__dict__:
            self._handler = Hash()
        if "_list" not in self.__dict__:
            self._list = Array()
        self._rgss_arrows_visible = True
        self._rgss_pause = False

    def render(self, renderer: Any) -> None:
        """Render the window: windowskin background + contents bitmap."""
        if not self._rgss_visible:
            return
        openness = max(0, min(255, int(self._rgss_openness)))
        if openness <= 0:
            return

        # Apply viewport offset if assigned
        vp = self._rgss_viewport
        vx = vp._rgss_rect.x - vp._rgss_ox if vp else 0
        vy = vp._rgss_rect.y - vp._rgss_oy if vp else 0

        wx = int(self._rgss_x + vx)
        wy = int(self._rgss_y + vy)
        ww = int(self._rgss_width)
        wh = int(self._rgss_height)
        if ww <= 0 or wh <= 0:
            return

        open_h = (wh * openness) // 255
        open_y = wy + (wh - open_h) // 2

        # Draw window background from windowskin (if available)
        if self._rgss_windowskin and self._rgss_opacity > 0 and open_h > 0:
            self._render_background(renderer, wx, open_y, ww, open_h)

        if openness < 255:
            return

        # Draw contents bitmap (only when completely open)
        if self._rgss_contents and self._rgss_contents_opacity > 0:
            texture = self._rgss_contents.get_texture(renderer)
            if texture:
                sdl2.SDL_SetTextureAlphaMod(
                    texture.tx, max(0, min(255, int(self._rgss_contents_opacity)))
                )
                pad = int(self._rgss_padding)
                cx = wx + pad
                cy = wy + pad
                cw = max(0, ww - pad * 2)
                ch = max(0, wh - pad - int(self._rgss_padding_bottom))
                renderer.copy(
                    texture,
                    srcrect=(int(self._rgss_ox), int(self._rgss_oy), cw, ch),
                    dstrect=(cx, cy, cw, ch),
                )

        # Draw cursor rectangle (selection highlight)
        if self._rgss_cursor_rect and self._rgss_windowskin:
            self._render_cursor(renderer, wx, wy)

        # Draw scroll arrows and message pause indicator
        if self._rgss_windowskin:
            self._render_arrows_and_pause(renderer, wx, wy, ww, wh)

    def _render_arrows_and_pause(
        self, renderer: Any, wx: int, wy: int, ww: int, wh: int
    ) -> None:
        """Render scroll arrows (`arrows_visible`) and message `pause` indicator."""
        skin = self._rgss_windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return
        from .graphics import Graphics

        fc = int(Graphics._props.get("frame_count", 0))
        sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(texture.tx, 255)

        if self._rgss_arrows_visible and self._rgss_contents and self._rgss_opacity > 0:
            pad = int(self._rgss_padding)
            cw = max(0, ww - pad * 2)
            ch = max(0, wh - pad - int(self._rgss_padding_bottom))
            ox = int(self._rgss_ox)
            oy = int(self._rgss_oy)
            if self._rgss_contents.height() - oy > ch:
                renderer.copy(
                    texture,
                    srcrect=(88, 40, 16, 8),
                    dstrect=(wx + ww // 2 - 8, wy + wh - 12, 16, 8),
                )
            if oy > 0:
                renderer.copy(
                    texture,
                    srcrect=(88, 16, 16, 8),
                    dstrect=(wx + ww // 2 - 8, wy + 4, 16, 8),
                )
            if self._rgss_contents.width() - ox > cw:
                renderer.copy(
                    texture,
                    srcrect=(104, 24, 8, 16),
                    dstrect=(wx + ww - 12, wy + wh // 2 - 8, 8, 16),
                )
            if ox > 0:
                renderer.copy(
                    texture,
                    srcrect=(80, 24, 8, 16),
                    dstrect=(wx + 4, wy + wh // 2 - 8, 8, 16),
                )

        if self._rgss_pause:
            p_frame = (fc // 8) % 4
            psx = 96 + (p_frame % 2) * 16
            psy = 64 + (p_frame // 2) * 16
            renderer.copy(
                texture,
                srcrect=(psx, psy, 16, 16),
                dstrect=(wx + ww // 2 - 8, wy + wh - 16, 16, 16),
            )

    def _render_cursor(self, renderer: Any, wx: int, wy: int) -> None:
        """Draw the cursor rectangle from the windowskin (with RGSS3 active pulse)."""
        cr = self._rgss_cursor_rect
        if cr is None:
            return
        cw = int(cr.width)
        ch = int(cr.height)
        if cw <= 0 or ch <= 0:
            return
        skin = self._rgss_windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return

        from .graphics import Graphics

        fc = int(Graphics._props.get("frame_count", 0))
        if self._rgss_active:
            step = (fc % 40)
            tri = step if step < 20 else (40 - step)
            c_alpha = max(128, 255 - tri * 4)
        else:
            c_alpha = 128
        sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(texture.tx, c_alpha)

        pad = int(self._rgss_padding)
        cx = wx + pad + int(cr.x)
        cy = wy + pad + int(cr.y)

        # 9-slice from (64, 64, 32, 32), border thickness 2px
        b = 2
        sx, sy = 64, 64
        sw, sh = 32, 32
        iw, ih = sw - b * 2, sh - b * 2

        if cw > b * 2 and ch > b * 2:
            renderer.copy(
                texture,
                srcrect=(sx + b, sy + b, iw, ih),
                dstrect=(cx + b, cy + b, cw - b * 2, ch - b * 2),
            )
        renderer.copy(texture, srcrect=(sx, sy, b, b), dstrect=(cx, cy, b, b))
        renderer.copy(texture, srcrect=(sx + sw - b, sy, b, b), dstrect=(cx + cw - b, cy, b, b))
        renderer.copy(texture, srcrect=(sx, sy + sh - b, b, b), dstrect=(cx, cy + ch - b, b, b))
        renderer.copy(texture, srcrect=(sx + sw - b, sy + sh - b, b, b), dstrect=(cx + cw - b, cy + ch - b, b, b))
        if cw > b * 2:
            renderer.copy(texture, srcrect=(sx + b, sy, iw, b), dstrect=(cx + b, cy, cw - b * 2, b))
            renderer.copy(texture, srcrect=(sx + b, sy + sh - b, iw, b), dstrect=(cx + b, cy + ch - b, cw - b * 2, b))
        if ch > b * 2:
            renderer.copy(texture, srcrect=(sx, sy + b, b, ih), dstrect=(cx, cy + b, b, ch - b * 2))
            renderer.copy(texture, srcrect=(sx + sw - b, sy + b, b, ih), dstrect=(cx + cw - b, cy + b, b, ch - b * 2))
        sdl2.SDL_SetTextureAlphaMod(texture.tx, 255)

    def _render_background(
        self, renderer: Any, x: int, y: int, w: int, h: int
    ) -> None:
        """Draw the window background (gradient + tone + tiled pattern) and 9-slice border."""
        skin = self._rgss_windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return

        win_op = max(0, min(255, int(self._rgss_opacity)))
        back_op = max(0, min(255, int(self._rgss_back_opacity)))
        bg_alpha = (win_op * back_op) // 255

        bx, by, bw, bh = x + 2, y + 2, max(0, w - 4), max(0, h - 4)
        if bg_alpha > 0 and bw > 0 and bh > 0:
            tone = self._rgss_tone
            tr = int(tone._red) if tone is not None else 0
            tg = int(tone._green) if tone is not None else 0
            tb = int(tone._blue) if tone is not None else 0
            sdl2.SDL_SetTextureColorMod(
                texture.tx,
                max(0, min(255, 255 + min(0, tr))),
                max(0, min(255, 255 + min(0, tg))),
                max(0, min(255, 255 + min(0, tb))),
            )
            sdl2.SDL_SetTextureAlphaMod(texture.tx, bg_alpha)
            renderer.copy(
                texture,
                srcrect=(0, 0, 64, 64),
                dstrect=(bx, by, bw, bh),
            )
            # Positive window tone highlight
            if tr > 0 or tg > 0 or tb > 0:
                sdlr = renderer.sdlrenderer
                sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_ADD)
                sdl2.SDL_SetRenderDrawColor(
                    sdlr,
                    min(255, max(0, tr) * bg_alpha // 255),
                    min(255, max(0, tg) * bg_alpha // 255),
                    min(255, max(0, tb) * bg_alpha // 255),
                    255,
                )
                sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(bx, by, bw, bh))
                sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)

            # Tiled pattern overlay from (0, 64, 64, 64)
            if skin.height() >= 128:
                sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
                sdl2.SDL_SetTextureAlphaMod(texture.tx, bg_alpha)
                for ty_off in range(0, bh, 64):
                    th_p = min(64, bh - ty_off)
                    for tx_off in range(0, bw, 64):
                        tw_p = min(64, bw - tx_off)
                        renderer.copy(
                            texture,
                            srcrect=(0, 64, tw_p, th_p),
                            dstrect=(bx + tx_off, by + ty_off, tw_p, th_p),
                        )

        # Frame: 9-slice border from (64, 0) 64x64 region at window opacity
        sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(texture.tx, win_op)
        renderer.copy(texture, srcrect=(64, 0, 16, 16), dstrect=(x, y, 16, 16))
        renderer.copy(
            texture, srcrect=(112, 0, 16, 16), dstrect=(x + w - 16, y, 16, 16)
        )
        # Bottom-left corner
        renderer.copy(
            texture, srcrect=(64, 48, 16, 16), dstrect=(x, y + h - 16, 16, 16)
        )
        # Bottom-right corner
        renderer.copy(
            texture,
            srcrect=(112, 48, 16, 16),
            dstrect=(x + w - 16, y + h - 16, 16, 16),
        )
        # Top edge
        if w > 32:
            renderer.copy(
                texture,
                srcrect=(80, 0, 32, 16),
                dstrect=(x + 16, y, w - 32, 16),
            )
        # Bottom edge
        if w > 32:
            renderer.copy(
                texture,
                srcrect=(80, 48, 32, 16),
                dstrect=(x + 16, y + h - 16, w - 32, 16),
            )
        # Left edge
        if h > 32:
            renderer.copy(
                texture,
                srcrect=(64, 16, 16, 32),
                dstrect=(x, y + 16, 16, h - 32),
            )
        # Right edge
        if h > 32:
            renderer.copy(
                texture,
                srcrect=(112, 16, 16, 32),
                dstrect=(x + w - 16, y + 16, 16, h - 32),
            )
        sdl2.SDL_SetTextureAlphaMod(texture.tx, 255)

    def standard_padding(self) -> int:
        """Ruby ``Window_Base#standard_padding``."""
        return 12

    def set_width(self, value: int) -> None:
        """Ruby ``Window#width=``."""
        self._rgss_width = int(value)

    def set_height(self, value: int) -> None:
        """Ruby ``Window#height=``."""
        self._rgss_height = int(value)

    def set_padding(self, value: int) -> None:
        """Ruby ``Window#padding=``."""
        self._rgss_padding = int(value)

    def set_padding_bottom(self, value: int) -> None:
        """Ruby ``Window#padding_bottom=``."""
        self._rgss_padding_bottom = int(value)

    def set_active(self, value: bool) -> None:
        """Ruby ``Window#active=``."""
        self._rgss_active = bool(value)

    def set_opacity(self, value: int) -> None:
        """Ruby ``Window#opacity=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_opacity = max(0, min(255, int(value)))

    def set_back_opacity(self, value: int) -> None:
        """Ruby ``Window#back_opacity=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_back_opacity = max(0, min(255, int(value)))

    def set_contents_opacity(self, value: int) -> None:
        """Ruby ``Window#contents_opacity=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_contents_opacity = max(0, min(255, int(value)))

    def set_openness(self, value: int) -> None:
        """Ruby ``Window#openness=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_openness = max(0, min(255, int(value)))

    def set_windowskin(self, value: Any) -> None:
        """Ruby ``Window#windowskin=``."""
        object.__setattr__(self, "_rgss_windowskin", value)

    def set_contents(self, value: Any) -> None:
        """Ruby ``Window#contents=``."""
        object.__setattr__(self, "_rgss_contents", value)

    def set_cursor_rect(self, value: Any) -> None:
        """Ruby ``Window#cursor_rect=``."""
        object.__setattr__(self, "_rgss_cursor_rect", value)

    def set_tone(self, value: Any) -> None:
        """Ruby ``Window#tone=``."""
        object.__setattr__(self, "_rgss_tone", value)

    def set_arrows_visible(self, value: Any) -> None:
        """Ruby ``Window#arrows_visible=``."""
        object.__setattr__(self, "_rgss_arrows_visible", bool(value))

    def set_pause(self, value: Any) -> None:
        """Ruby ``Window#pause=``."""
        object.__setattr__(self, "_rgss_pause", bool(value))

    def padding(self) -> int:
        """Ruby ``Window#padding``."""
        return self._rgss_padding

    def padding_bottom(self) -> int:
        """Ruby ``Window#padding_bottom``."""
        return self._rgss_padding_bottom

    def update_padding(self) -> None:
        """Ruby ``Window_Base#update_padding``."""
        pass

    def update(self) -> None:
        """Per-frame update."""
        pass

    def open_is(self) -> bool:
        """Ruby ``Window#open?``."""
        return self._rgss_openness >= 255

    def close_is(self) -> bool:
        """Ruby ``Window#close?``."""
        return self._rgss_openness <= 0

    def activate(self) -> "Window":
        """Ruby ``Window#activate``."""
        self._rgss_active = True
        return self

    def deactivate(self) -> "Window":
        """Ruby ``Window#deactivate``."""
        self._rgss_active = False
        return self

    def index(self) -> int:
        """Ruby ``Window_Selectable#index``."""
        return self._index

    def select(self, index: int) -> None:
        """Ruby ``Window_Selectable#select``."""
        self._index = int(index)

    def item_max(self) -> int:
        """Ruby ``Window_Selectable#item_max``."""
        return len(self._list)

    def create_contents(self) -> None:
        """Ruby ``Window_Base#create_contents``."""
        w = max(0, self._rgss_width - self._rgss_padding * 2)
        h = max(0, self._rgss_height - self._rgss_padding * 2)
        self.contents = Bitmap(w, h)

    def dispose(self) -> None:
        """Dispose the window."""
        if "_fiber" in self.__dict__:
            self._fiber = None
        super().dispose()

    def item_height(self) -> int:
        """Ruby ``Window_Selectable#item_height``."""
        return 24

    def row_max(self) -> int:
        """Ruby ``Window_Selectable#row_max``."""
        return (self.item_max() + self.col_max() - 1) // max(1, self.col_max())

    def col_max(self) -> int:
        """Ruby ``Window_Selectable#col_max``."""
        return 1

    def fitting_height(self, line_number: int) -> int:
        """Ruby ``Window_Base#fitting_height``."""
        return int(line_number) * 24 + self.standard_padding() * 2

    def contents_width(self) -> int:
        """Ruby ``Window_Selectable#contents_width``."""
        return max(0, self._rgss_width - self._rgss_padding * 2)

    def contents_height(self) -> int:
        """Ruby ``Window_Selectable#contents_height``."""
        return max(0, self._rgss_height - self._rgss_padding * 2)

    def draw_text(self, *args: Any) -> None:
        """Ruby ``Bitmap#draw_text`` — delegate to contents bitmap."""
        if self._rgss_contents:
            self._rgss_contents.draw_text(*args)

    def text_size(self, str_: str) -> Rect:
        """Ruby ``Bitmap#text_size`` — delegate to contents bitmap."""
        if self._rgss_contents:
            return self._rgss_contents.text_size(str_)
        return Rect(0, 0, 0, 0)

    def change_color(self, *args: Any) -> None:
        """Ruby ``Window_Base#change_color``."""
        pass

    def normal_color(self) -> Color:
        """Ruby ``Window_Base#normal_color``."""
        return Color(255, 255, 255, 255)

    def item_rect_for_text(self, index: int) -> Rect:
        """Ruby ``Window_Selectable#item_rect_for_text``."""
        rect = self.item_rect(index)
        rect._x += 4
        rect._width -= 8
        return rect

    def item_rect(self, index: int) -> Rect:
        """Ruby ``Window_Selectable#item_rect``."""
        rect = Rect(0, 0, 0, 0)
        rect._width = self._rgss_width - self._rgss_padding * 2
        rect._height = self.item_height()
        rect._y = int(index) * self.item_height()
        return rect

    def handle(self, *args: Any) -> bool:
        """Ruby ``Window_Selectable#handle?``."""
        return False

    def call_handler(self, *args: Any) -> None:
        """Ruby ``Window_Selectable#call_handler``."""
        pass

    def set_handler(self, *args: Any) -> None:
        """Ruby ``Window_Selectable#set_handler``."""
        pass

    def update_cursor(self) -> None:
        """Ruby ``Window_Selectable#update_cursor``."""
        pass

    def refresh(self) -> None:
        """Ruby ``Window#refresh``."""
        pass

    def move(self, x: int, y: int, width: int, height: int) -> None:
        """Ruby ``Window#move``."""
        self.x = x
        self.y = y
        self.width = width
        self.height = height

"""RGSS3 ``Bitmap``: pixel buffer, image loading, blt/gradient, TTF text, and Dual Kawase blur."""

from __future__ import annotations

from collections import UserString
from ctypes import byref as _byref
from typing import Any

import sdl2
import sdl2.ext
import sdl2.sdlttf as sdlttf

from engine.builtin import Color, Rect
from engine.ruby.metaprogramming import RubyClassMeta

from .. import _state
from ..font import Font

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


class Bitmap(metaclass=RubyClassMeta):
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
        """Return ``None`` for unset Ruby ``@ivar``s and remap ``?``/``!`` suffixes."""
        if name.startswith("_") and not name.startswith("__"):
            return None
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __call__(self, *a: Any, **k: Any) -> Bitmap:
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

    def dup(self) -> Bitmap:
        """Ruby ``Bitmap#dup`` — return a copy of this bitmap with its own surface."""
        w = max(1, self.width())
        h = max(1, self.height())
        copy_bmp = Bitmap(w, h)
        if self._sdl_surface is not None and copy_bmp._sdl_surface is not None:
            sdl2.SDL_BlitSurface(self._sdl_surface, None, copy_bmp._sdl_surface, None)
        return copy_bmp

    def clone(self) -> Bitmap:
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



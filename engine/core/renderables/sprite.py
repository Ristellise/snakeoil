"""RGSS3 ``Sprite``: bitmap transform, tone/color tinting, wave, bush depth, and flash."""

from __future__ import annotations

from typing import Any

import sdl2

from engine.builtin import Color, Rect, Tone

from .base import Renderable
from .bitmap import Bitmap
from .viewport import Viewport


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
                    object.__setattr__(
                        self, "_rgss_src_rect", Rect(0, 0, value.width(), value.height())
                    )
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



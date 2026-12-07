"""HiDPI `@3x` SDL2_ttf vector text layer and `Bitmap` monkeypatch hooks."""

from __future__ import annotations

from collections import UserString
from typing import Any

import sdl2
import sdl2.sdlttf as sdlttf

_HIDPI_SCALE: int = 3
_orig: dict[tuple[type, str], Any] = {}


def _open_ttf_scaled(font: Any, scale: int) -> Any:
    """Open (or fetch cached) SDL2_ttf font at ``size * scale`` without touching `Font`."""
    from engine.core.font import _ensure_ttf, _font_cache, _resolve_font_file

    _ensure_ttf()
    names = font._data["name"]
    if isinstance(names, (str, UserString)):
        names = [str(names)]
    size = max(1, int(round(int(font._data["size"]) * 0.75 * scale)))
    bold = 1 if font._data["bold"] else 0
    italic = 1 if font._data["italic"] else 0

    candidates = [str(n) for n in names] + [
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
    ]
    for n in candidates:
        path = _resolve_font_file(n)
        if not path:
            continue
        key = (path, size, bold, italic)
        cached = _font_cache.get(key)
        if cached is not None:
            return cached
        try:
            f = sdlttf.TTF_OpenFont(path.encode("utf-8"), size)
            if f:
                sdlttf.TTF_SetFontStyle(
                    f,
                    (sdlttf.TTF_STYLE_BOLD if bold else 0)
                    | (sdlttf.TTF_STYLE_ITALIC if italic else 0),
                )
                _font_cache[key] = f
                return f
        except Exception:
            continue
    return None


def _ensure_hi_surf(bmp: Any) -> Any:
    hi = bmp.__dict__.get("_hi_surf")
    if hi is None and bmp._sdl_surface is not None:
        w3 = max(1, int(bmp._sdl_surface.w) * _HIDPI_SCALE)
        h3 = max(1, int(bmp._sdl_surface.h) * _HIDPI_SCALE)
        ptr = sdl2.SDL_CreateRGBSurfaceWithFormat(
            0, w3, h3, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
        )
        if ptr:
            sdl2.SDL_SetSurfaceBlendMode(ptr.contents, sdl2.SDL_BLENDMODE_BLEND)
            hi = ptr.contents
            bmp.__dict__["_hi_surf"] = hi
    return hi


def _invalidate_hi_tex(bmp: Any) -> None:
    tex = bmp.__dict__.pop("_hi_tex", None)
    if tex is not None:
        sdl2.SDL_DestroyTexture(tex)
    parts = bmp.__dict__.pop("_hi_skin_parts", None)
    if parts is not None:
        for t in parts:
            if t is not None:
                sdl2.SDL_DestroyTexture(t)



def _get_hi_tex(bmp: Any, renderer: Any) -> Any:
    hi = bmp.__dict__.get("_hi_surf")
    if hi is None:
        return None
    tex = bmp.__dict__.get("_hi_tex")
    if tex is None:
        tex = sdl2.SDL_CreateTextureFromSurface(renderer.sdlrenderer, hi)
        if tex:
            sdl2.SDL_SetTextureScaleMode(tex, sdl2.SDL_ScaleModeLinear)
            sdl2.SDL_SetTextureBlendMode(tex, sdl2.SDL_BLENDMODE_BLEND)
            bmp.__dict__["_hi_tex"] = tex
    return tex


# ---------------------------------------------------------------------------
# Monkeypatched Bitmap methods
# ---------------------------------------------------------------------------

def _bmp_draw_text(
    self: Any,
    x: Any,
    y: Any,
    width: int | None = None,
    height: int | str | None = None,
    str_: str | None = None,
    align: int = 0,
) -> None:
    from engine.builtin import Color, Rect
    from engine.core.font import Font

    if isinstance(x, Rect):
        rect, text = x, y
        align = int(width) if width is not None else 0
    else:
        rect = Rect(int(x), int(y), int(width), int(height))
        text = str_
        align = int(align)
    text = "" if text is None else str(text)
    if not text:
        return

    target_surf = _ensure_hi_surf(self)
    if target_surf is None:
        return

    sc = _HIDPI_SCALE
    font = self._font if self._font is not None else Font()
    ttf = _open_ttf_scaled(font, sc)
    if ttf is None:
        return

    color = font._data.get("color") or Color(255, 255, 255, 255)
    sdl_color = sdl2.SDL_Color(
        int(color.red), int(color.green), int(color.blue), int(color.alpha)
    )
    surf_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sdl_color)
    if not surf_ptr:
        return
    surf = surf_ptr.contents

    rx, ry = int(rect.x) * sc, int(rect.y) * sc
    rw, rh = int(rect.width) * sc, int(rect.height) * sc
    draw_w = int(surf.w)
    draw_h = int(surf.h)
    if rw > 0 and draw_w > rw:
        draw_w = max(int(surf.w * 0.6), rw)
    tx = rx
    if align == 1:
        tx = rx + (rw - draw_w) // 2
    elif align == 2:
        tx = rx + rw - draw_w
    ty = ry + (rh - draw_h) // 2

    def _blit(s_ptr: Any, dx: int, dy: int) -> None:
        s = s_ptr.contents
        dst = sdl2.SDL_Rect(int(dx), int(dy), int(draw_w), int(draw_h))
        if draw_w != s.w:
            sdl2.SDL_BlitScaled(s, None, target_surf, dst)
        else:
            sdl2.SDL_BlitSurface(s, None, target_surf, dst)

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
            d_c = sc
            d_d = max(1, round(sc * 0.7))
            for ox, oy in (
                (-d_c, 0), (d_c, 0), (0, -d_c), (0, d_c),
                (-d_d, -d_d), (d_d, -d_d), (-d_d, d_d), (d_d, d_d),
            ):
                _blit(out_ptr, tx + ox, ty + oy)
            sdl2.SDL_FreeSurface(out_ptr.contents)

    if font._data.get("shadow"):
        sh_color = sdl2.SDL_Color(0, 0, 0, 128)
        sh_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sh_color)
        if sh_ptr:
            sdl2.SDL_SetSurfaceAlphaMod(sh_ptr.contents, 128)
            _blit(sh_ptr, tx + sc, ty + sc)
            sdl2.SDL_FreeSurface(sh_ptr.contents)

    sdl2.SDL_SetSurfaceAlphaMod(surf, int(color.alpha))
    _blit(surf_ptr, tx, ty)
    sdl2.SDL_FreeSurface(surf)
    _invalidate_hi_tex(self)


def _bmp_fill_rect(
    self: Any,
    x: Any,
    y: Any,
    width: int | None = None,
    height: int | None = None,
    color: Any = None,
) -> None:
    from engine.builtin import Rect
    from engine.core.renderables import Bitmap

    _orig[(Bitmap, "fill_rect")](self, x, y, width, height, color)
    hi = self.__dict__.get("_hi_surf")
    if hi is None:
        return
    if isinstance(x, Rect):
        r, c = x, y
        rx, ry, rw, rh = int(r.x), int(r.y), int(r.width), int(r.height)
    else:
        c = color
        rx, ry, rw, rh = int(x), int(y), int(width), int(height)
    if c is not None and (int(c.alpha) == 0 or int(c.alpha) >= 250):
        sc = _HIDPI_SCALE
        sdl2.SDL_FillRect(hi, sdl2.SDL_Rect(rx * sc, ry * sc, rw * sc, rh * sc), 0)
        _invalidate_hi_tex(self)


def _bmp_blt(
    self: Any, x: int, y: int, src_bitmap: Any, src_rect: Any, opacity: int = 255
) -> None:
    from engine.core.renderables import Bitmap

    _orig[(Bitmap, "blt")](self, x, y, src_bitmap, src_rect, opacity)
    src_hi = src_bitmap.__dict__.get("_hi_surf") if src_bitmap is not None else None
    if src_hi is None:
        return
    op = max(0, min(255, int(opacity)))
    if op <= 0:
        return
    dst_hi = _ensure_hi_surf(self)
    if dst_hi is None:
        return
    sc = _HIDPI_SCALE
    s_r = sdl2.SDL_Rect(
        int(src_rect.x) * sc, int(src_rect.y) * sc,
        int(src_rect.width) * sc, int(src_rect.height) * sc,
    )
    d_r = sdl2.SDL_Rect(
        int(x) * sc, int(y) * sc,
        int(src_rect.width) * sc, int(src_rect.height) * sc,
    )
    if op < 255:
        sdl2.SDL_SetSurfaceAlphaMod(src_hi, op)
    sdl2.SDL_BlitSurface(src_hi, s_r, dst_hi, d_r)
    if op < 255:
        sdl2.SDL_SetSurfaceAlphaMod(src_hi, 255)
    _invalidate_hi_tex(self)


def _bmp_stretch_blt(
    self: Any, dest_rect: Any, src_bitmap: Any, src_rect: Any, opacity: int = 255
) -> None:
    from engine.core.renderables import Bitmap

    _orig[(Bitmap, "stretch_blt")](self, dest_rect, src_bitmap, src_rect, opacity)
    src_hi = src_bitmap.__dict__.get("_hi_surf") if src_bitmap is not None else None
    if src_hi is None:
        return
    op = max(0, min(255, int(opacity)))
    if op <= 0:
        return
    dst_hi = _ensure_hi_surf(self)
    if dst_hi is None:
        return
    sc = _HIDPI_SCALE
    s_r = sdl2.SDL_Rect(
        int(src_rect.x) * sc, int(src_rect.y) * sc,
        int(src_rect.width) * sc, int(src_rect.height) * sc,
    )
    d_r = sdl2.SDL_Rect(
        int(dest_rect.x) * sc, int(dest_rect.y) * sc,
        int(dest_rect.width) * sc, int(dest_rect.height) * sc,
    )
    if op < 255:
        sdl2.SDL_SetSurfaceAlphaMod(src_hi, op)
    sdl2.SDL_BlitScaled(src_hi, s_r, dst_hi, d_r)
    if op < 255:
        sdl2.SDL_SetSurfaceAlphaMod(src_hi, 255)
    _invalidate_hi_tex(self)


def _bmp_dup(self: Any) -> Any:
    from engine.core.renderables import Bitmap

    copy_bmp = _orig[(Bitmap, "dup")](self)
    src_hi = self.__dict__.get("_hi_surf")
    if src_hi is not None:
        dst_hi = _ensure_hi_surf(copy_bmp)
        if dst_hi is not None:
            sdl2.SDL_SetSurfaceBlendMode(src_hi, sdl2.SDL_BLENDMODE_NONE)
            sdl2.SDL_BlitSurface(src_hi, None, dst_hi, None)
            sdl2.SDL_SetSurfaceBlendMode(src_hi, sdl2.SDL_BLENDMODE_BLEND)
    return copy_bmp


def _bmp_dispose(self: Any) -> None:
    from engine.core.renderables import Bitmap

    _invalidate_hi_tex(self)
    hi = self.__dict__.pop("_hi_surf", None)
    if hi is not None:
        sdl2.SDL_FreeSurface(hi)
    _orig[(Bitmap, "dispose")](self)


# ---------------------------------------------------------------------------
# HiDPI Window & Sprite text rendering onto physical backbuffer
# ---------------------------------------------------------------------------


def _render_sprite_hidpi_text(
    sprite: Any,
    renderer: Any,
    vp_x: int,
    vp_y: int,
    scale: float,
    out_tex: Any,
    clip_logical: Any = None,
) -> None:
    """Composite a `Sprite`'s `@3x` vector text layer directly at display DPI."""
    bmp = sprite._rgss_bitmap
    if (
        not bmp
        or not sprite._rgss_visible
        or bmp.disposed()
        or bmp.__dict__.get("_hi_surf") is None
    ):
        return
    op = max(0, min(255, int(sprite._rgss_opacity) if sprite._rgss_opacity is not None else 255))
    if op <= 0:
        return
    hi_tx = _get_hi_tex(bmp, renderer)
    if not hi_tx:
        return

    bw, bh = bmp.width(), bmp.height()
    sx = int(sprite._rgss_src_rect.x)
    sy = int(sprite._rgss_src_rect.y)
    sw = int(sprite._rgss_src_rect.width) if sprite._rgss_src_rect.width > 0 else bw
    sh = int(sprite._rgss_src_rect.height) if sprite._rgss_src_rect.height > 0 else bh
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

    vp = sprite._rgss_viewport
    vx = vp._rgss_rect.x - vp._rgss_ox if vp else 0
    vy = vp._rgss_rect.y - vp._rgss_oy if vp else 0
    zx = float(sprite._rgss_zoom_x) if sprite._rgss_zoom_x is not None else 1.0
    zy = float(sprite._rgss_zoom_y) if sprite._rgss_zoom_y is not None else 1.0
    if zx <= 0 or zy <= 0:
        return

    dst_x = vp_x + (sprite._rgss_x + vx - sprite._rgss_ox * zx) * scale
    dst_y = vp_y + (sprite._rgss_y + vy - sprite._rgss_oy * zy) * scale
    dst_w = max(1.0, sw * zx * scale)
    dst_h = max(1.0, sh * zy * scale)
    angle = -float(sprite._rgss_angle) if sprite._rgss_angle else 0.0
    flip = sdl2.SDL_FLIP_HORIZONTAL if sprite._rgss_mirror else sdl2.SDL_FLIP_NONE
    center = sdl2.SDL_FPoint(
        float(sprite._rgss_ox * zx * scale), float(sprite._rgss_oy * zy * scale)
    )

    sdlr = renderer.sdlrenderer
    sdl2.SDL_SetRenderTarget(sdlr, out_tex)
    if clip_logical is not None:
        sdl2.SDL_RenderSetClipRect(
            sdlr,
            sdl2.SDL_Rect(
                round(vp_x + clip_logical.x * scale),
                round(vp_y + clip_logical.y * scale),
                max(0, round(clip_logical.w * scale)),
                max(0, round(clip_logical.h * scale)),
            ),
        )
    else:
        sdl2.SDL_RenderSetClipRect(sdlr, None)

    sc = _HIDPI_SCALE
    sdl2.SDL_SetTextureAlphaMod(hi_tx, op)
    sdl2.SDL_RenderCopyExF(
        sdlr,
        hi_tx,
        sdl2.SDL_Rect(sx * sc, sy * sc, sw * sc, sh * sc),
        sdl2.SDL_FRect(float(dst_x), float(dst_y), float(dst_w), float(dst_h)),
        angle,
        center,
        flip,
    )
    sdl2.SDL_SetTextureAlphaMod(hi_tx, 255)
    sdl2.SDL_RenderSetClipRect(sdlr, None)


# ---------------------------------------------------------------------------
# Monkeypatched Graphics methods
# ---------------------------------------------------------------------------


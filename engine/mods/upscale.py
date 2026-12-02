"""`upscale` mod — Self-contained Sharp Bilinear + HiDPI UI monkeypatch mod.

Zero HiDPI/upscaling code lives in `engine/core/*`. Calling `install()` patches
`Bitmap` and `Graphics` in-place via Python introspection; `uninstall()` restores
the original methods cleanly.

Pipeline (Option A — Native HiDPI Vector Text + Smooth Window Frames):
1. **Pixel-art world** (`Tilemap`, map `Sprite`s, pictures, `bloom`, `xray`):
   rendered at native `(gw, gh)` to an offscreen framebuffer, then upscaled to
   the physical window via 2-pass **Sharp Bilinear** ("Nearest Neighbor
   (Antialiased)": `100% -> ceil(scale) Nearest -> exact target Bilinear`).
2. **UI `Window`s**:
   - Windowskin background, tiled pattern, 9-slice border, cursor, arrows, and
     pause indicator are rendered smoothly at physical display DPI.
   - `contents` pixel-art layer (`IconSet` icons, faces, gauges) is upscaled
     with premultiplied 2-pass Sharp Bilinear (crisp pixel art, no dark halos).
   - `Bitmap#draw_text` renders onto a lazy `@3x` HiDPI `SDL2_ttf` vector text
     layer (`_hi_surf` / `_hi_tex`) and composites directly at physical display
     resolution for razor-sharp Japanese/English typography.
3. Also enables free window resizing, auto-sizing tiny `544x416`/`640x480`
   windows to ~78% desktop height, and `F11` / `Alt+Enter` fullscreen.
"""

from __future__ import annotations

import ctypes
import math
import time
from collections import UserString
from typing import Any

import sdl2
import sdl2.ext
import sdl2.sdlttf as sdlttf

_HIDPI_SCALE: int = 3

# Offscreen GPU textures owned by this mod
_fb_tex: Any = None
_fb_size: tuple[int, int] = (0, 0)

_nn_tex: Any = None
_nn_size: tuple[int, int] = (0, 0)

_sub_nn_tex: Any = None
_sub_nn_size: tuple[int, int] = (0, 0)

_premult_copy_blend: int | None = None
_premult_over_blend: int | None = None

_configured_logical_size: tuple[int, int] = (0, 0)
_fullscreen: bool = False

# Saved originals for clean uninstall()
_installed: bool = False
_orig: dict[tuple[type, str], Any] = {}


# ---------------------------------------------------------------------------
# Window sizing & fullscreen
# ---------------------------------------------------------------------------

def toggle_fullscreen(sdl_window: Any) -> None:
    """Toggle borderless desktop fullscreen (`F11` or `Alt+Enter`)."""
    global _fullscreen
    if not sdl_window:
        return
    _fullscreen = not _fullscreen
    flags = sdl2.SDL_WINDOW_FULLSCREEN_DESKTOP if _fullscreen else 0
    sdl2.SDL_SetWindowFullscreen(sdl_window, flags)


def ensure_window_upscaled(sdl_window: Any, gw: int, gh: int) -> None:
    """Make *sdl_window* resizable and auto-size once per native `(gw, gh)` to ~78% desktop height."""
    global _configured_logical_size
    if not sdl_window or _configured_logical_size == (gw, gh):
        return
    _configured_logical_size = (gw, gh)

    sdl2.SDL_SetWindowResizable(sdl_window, sdl2.SDL_TRUE)
    sdl2.SDL_SetWindowMinimumSize(sdl_window, gw, gh)

    mode = sdl2.SDL_DisplayMode()
    if sdl2.SDL_GetDesktopDisplayMode(0, ctypes.byref(mode)) == 0 and mode.w > 0 and mode.h > 0:
        max_w = int(mode.w * 0.82)
        max_h = int(mode.h * 0.78)
        scale = max(1.0, min(max_w / gw, max_h / gh))
        win_w = max(gw, round(gw * scale))
        win_h = max(gh, round(gh * scale))
        if not _fullscreen and (win_w > gw or win_h > gh):
            sdl2.SDL_SetWindowSize(sdl_window, win_w, win_h)
            sdl2.SDL_SetWindowPosition(
                sdl_window,
                sdl2.SDL_WINDOWPOS_CENTERED,
                sdl2.SDL_WINDOWPOS_CENTERED,
            )


# ---------------------------------------------------------------------------
# Sharp Bilinear GPU blitters
# ---------------------------------------------------------------------------

def _get_premult_blends() -> tuple[int, int]:
    global _premult_copy_blend, _premult_over_blend
    if _premult_copy_blend is None:
        _premult_copy_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_SRC_ALPHA,
            sdl2.SDL_BLENDFACTOR_ZERO,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ZERO,
            sdl2.SDL_BLENDOPERATION_ADD,
        )
    if _premult_over_blend is None:
        _premult_over_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
        )
    return _premult_copy_blend, _premult_over_blend


def blit_sharp_bilinear(
    sdlr: Any,
    src_tex: Any,
    gw: int,
    gh: int,
    dst_target: Any,
    out_w: int,
    out_h: int,
) -> tuple[int, int, int, int, float]:
    """Blit opaque `src_tex` (`gw x gh`) onto `dst_target` (`out_w x out_h`) via Sharp Bilinear.

    Returns ``(dx, dy, dw, dh, scale)`` of the destination game viewport.
    """
    global _nn_tex, _nn_size

    scale = min(out_w / gw, out_h / gh)
    dw = max(1, round(gw * scale))
    dh = max(1, round(gh * scale))
    dx = (out_w - dw) // 2
    dy = (out_h - dh) // 2
    dst_rect = sdl2.SDL_Rect(dx, dy, dw, dh)

    int_scale = max(1, math.ceil(scale))
    iw = gw * int_scale
    ih = gh * int_scale

    sdl2.SDL_SetTextureScaleMode(src_tex, sdl2.SDL_ScaleModeNearest)
    sdl2.SDL_SetTextureBlendMode(src_tex, sdl2.SDL_BLENDMODE_NONE)

    # Exact integer multiple (100%, 200%, 300%, ...): single Nearest-Neighbor pass
    if dw == iw and dh == ih:
        sdl2.SDL_SetRenderTarget(sdlr, dst_target)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
        sdl2.SDL_RenderClear(sdlr)
        sdl2.SDL_RenderCopy(sdlr, src_tex, None, dst_rect)
        return dx, dy, dw, dh, scale

    if _nn_tex is None or _nn_size != (iw, ih):
        if _nn_tex is not None:
            sdl2.SDL_DestroyTexture(_nn_tex)
        _nn_tex = sdl2.SDL_CreateTexture(
            sdlr,
            sdl2.SDL_PIXELFORMAT_ARGB8888,
            sdl2.SDL_TEXTUREACCESS_TARGET,
            iw,
            ih,
        )
        if _nn_tex:
            sdl2.SDL_SetTextureScaleMode(_nn_tex, sdl2.SDL_ScaleModeLinear)
            sdl2.SDL_SetTextureBlendMode(_nn_tex, sdl2.SDL_BLENDMODE_NONE)
            _nn_size = (iw, ih)
        else:
            _nn_size = (0, 0)
            sdl2.SDL_SetRenderTarget(sdlr, dst_target)
            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
            sdl2.SDL_RenderClear(sdlr)
            sdl2.SDL_RenderCopy(sdlr, src_tex, None, dst_rect)
            return dx, dy, dw, dh, scale

    # Pass 1: Nearest Neighbor 100% -> ceil(scale) * 100%
    sdl2.SDL_SetRenderTarget(sdlr, _nn_tex)
    sdl2.SDL_RenderCopy(sdlr, src_tex, None, None)

    # Pass 2: Bilinear downscale ceil(scale) * 100% -> exact target (dw, dh)
    sdl2.SDL_SetRenderTarget(sdlr, dst_target)
    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
    sdl2.SDL_RenderClear(sdlr)
    sdl2.SDL_RenderCopy(sdlr, _nn_tex, None, dst_rect)
    return dx, dy, dw, dh, scale


def _blit_alpha_subrect_sharp_bilinear(
    sdlr: Any,
    src_tex: Any,
    src_rect: Any,
    dst_target: Any,
    dst_rect: Any,
    scale: float,
    opacity: int = 255,
    clip_rect: Any = None,
) -> None:
    """Alpha-preserving Sharp Bilinear blit for transparent pixel-art layers (e.g. Window icons)."""
    global _sub_nn_tex, _sub_nn_size

    int_scale = max(1, math.ceil(scale))
    iw = max(1, int(src_rect.w) * int_scale)
    ih = max(1, int(src_rect.h) * int_scale)

    sdl2.SDL_SetTextureScaleMode(src_tex, sdl2.SDL_ScaleModeNearest)

    # Exact integer multiple -> direct Nearest Neighbor alpha blend
    if dst_rect.w == iw and dst_rect.h == ih:
        sdl2.SDL_SetRenderTarget(sdlr, dst_target)
        sdl2.SDL_RenderSetClipRect(sdlr, clip_rect)
        sdl2.SDL_SetTextureBlendMode(src_tex, sdl2.SDL_BLENDMODE_BLEND)
        sdl2.SDL_SetTextureAlphaMod(src_tex, opacity)
        sdl2.SDL_RenderCopy(sdlr, src_tex, src_rect, dst_rect)
        sdl2.SDL_SetTextureAlphaMod(src_tex, 255)
        sdl2.SDL_RenderSetClipRect(sdlr, None)
        return

    # Grow reusable scratch target only as needed
    if _sub_nn_tex is None or _sub_nn_size[0] < iw or _sub_nn_size[1] < ih:
        tw = max(iw, _sub_nn_size[0])
        th = max(ih, _sub_nn_size[1])
        if _sub_nn_tex is not None:
            sdl2.SDL_DestroyTexture(_sub_nn_tex)
        _sub_nn_tex = sdl2.SDL_CreateTexture(
            sdlr,
            sdl2.SDL_PIXELFORMAT_ARGB8888,
            sdl2.SDL_TEXTUREACCESS_TARGET,
            tw,
            th,
        )
        if _sub_nn_tex:
            sdl2.SDL_SetTextureScaleMode(_sub_nn_tex, sdl2.SDL_ScaleModeLinear)
            _sub_nn_size = (tw, th)
        else:
            _sub_nn_size = (0, 0)
            sdl2.SDL_SetRenderTarget(sdlr, dst_target)
            sdl2.SDL_RenderSetClipRect(sdlr, clip_rect)
            sdl2.SDL_SetTextureBlendMode(src_tex, sdl2.SDL_BLENDMODE_BLEND)
            sdl2.SDL_SetTextureAlphaMod(src_tex, opacity)
            sdl2.SDL_RenderCopy(sdlr, src_tex, src_rect, dst_rect)
            sdl2.SDL_SetTextureAlphaMod(src_tex, 255)
            sdl2.SDL_RenderSetClipRect(sdlr, None)
            return

    premult_copy, premult_over = _get_premult_blends()

    # Pass 1: Premultiply + Nearest Neighbor upscale into scratch texture
    sdl2.SDL_SetRenderTarget(sdlr, _sub_nn_tex)
    sdl2.SDL_RenderSetClipRect(sdlr, None)
    sdl2.SDL_SetTextureBlendMode(src_tex, premult_copy)
    sdl2.SDL_SetTextureAlphaMod(src_tex, 255)
    sdl2.SDL_RenderCopy(sdlr, src_tex, src_rect, sdl2.SDL_Rect(0, 0, iw, ih))
    sdl2.SDL_SetTextureBlendMode(src_tex, sdl2.SDL_BLENDMODE_BLEND)

    # Pass 2: Bilinear downscale onto output with premultiplied Porter-Duff Over
    sdl2.SDL_SetRenderTarget(sdlr, dst_target)
    sdl2.SDL_RenderSetClipRect(sdlr, clip_rect)
    sdl2.SDL_SetTextureBlendMode(_sub_nn_tex, premult_over)
    sdl2.SDL_SetTextureColorMod(_sub_nn_tex, opacity, opacity, opacity)
    sdl2.SDL_SetTextureAlphaMod(_sub_nn_tex, opacity)
    sdl2.SDL_RenderCopy(sdlr, _sub_nn_tex, sdl2.SDL_Rect(0, 0, iw, ih), dst_rect)
    sdl2.SDL_SetTextureColorMod(_sub_nn_tex, 255, 255, 255)
    sdl2.SDL_SetTextureAlphaMod(_sub_nn_tex, 255)
    sdl2.SDL_RenderSetClipRect(sdlr, None)


# ---------------------------------------------------------------------------
# HiDPI @3x vector text helpers (stored on Bitmap instances dynamically)
# ---------------------------------------------------------------------------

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


def _get_hidpi_skin_parts(skin: Any, renderer: Any) -> tuple[Any, Any, Any] | None:
    """Return isolated `(bg_64, pat_66_wrapped, frame_64)` linear textures for a `128x128` windowskin.

    Isolating the quadrants eliminates bilinear atlas bleed along `x=64` / `y=64`,
    and the 1px wraparound border on `pat_66` makes tiled patterns (e.g. hex grids)
    100% seamless under linear filtering.
    """
    parts = skin.__dict__.get("_hi_skin_parts")
    if parts is not None:
        return parts
    if skin._sdl_surface is None or skin.width() < 128 or skin.height() < 128:
        return None
    base_tex = skin.get_texture(renderer)
    if base_tex is None:
        return None
    sdlr = renderer.sdlrenderer
    prev_target = sdl2.SDL_GetRenderTarget(sdlr)

    def _make_target(w: int, h: int) -> Any:
        t = sdl2.SDL_CreateTexture(
            sdlr, sdl2.SDL_PIXELFORMAT_ARGB8888, sdl2.SDL_TEXTUREACCESS_TARGET, w, h
        )
        if t:
            sdl2.SDL_SetTextureScaleMode(t, sdl2.SDL_ScaleModeLinear)
            sdl2.SDL_SetTextureBlendMode(t, sdl2.SDL_BLENDMODE_BLEND)
        return t

    bg_t = _make_target(64, 64)
    pat_t = _make_target(66, 66)
    frm_t = _make_target(64, 64)
    if not (bg_t and pat_t and frm_t):
        for t in (bg_t, pat_t, frm_t):
            if t:
                sdl2.SDL_DestroyTexture(t)
        return None

    sdl2.SDL_SetTextureScaleMode(base_tex.tx, sdl2.SDL_ScaleModeNearest)
    sdl2.SDL_SetTextureBlendMode(base_tex.tx, sdl2.SDL_BLENDMODE_NONE)
    sdl2.SDL_SetTextureAlphaMod(base_tex.tx, 255)
    sdl2.SDL_SetTextureColorMod(base_tex.tx, 255, 255, 255)
    try:
        # 1. Background (0, 0, 64, 64)
        sdl2.SDL_SetRenderTarget(sdlr, bg_t)
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 0, 64, 64), None)

        # 2. Tiled pattern (0, 64, 64, 64) with 1px wraparound border into 66x66
        sdl2.SDL_SetRenderTarget(sdlr, pat_t)
        # Center 64x64
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 64, 64, 64), sdl2.SDL_Rect(1, 1, 64, 64))
        # Left / Right wrap strips
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(63, 64, 1, 64), sdl2.SDL_Rect(0, 1, 1, 64))
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 64, 1, 64), sdl2.SDL_Rect(65, 1, 1, 64))
        # Top / Bottom wrap strips
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 127, 64, 1), sdl2.SDL_Rect(1, 0, 64, 1))
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 64, 64, 1), sdl2.SDL_Rect(1, 65, 64, 1))
        # 4 wrap corners
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(63, 127, 1, 1), sdl2.SDL_Rect(0, 0, 1, 1))
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 127, 1, 1), sdl2.SDL_Rect(65, 0, 1, 1))
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(63, 64, 1, 1), sdl2.SDL_Rect(0, 65, 1, 1))
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(0, 64, 1, 1), sdl2.SDL_Rect(65, 65, 1, 1))

        # 3. 9-slice Frame (64, 0, 64, 64) — clear inner (16, 16, 32, 32)
        # where the 4 scroll arrows live so linear filtering on the stretched
        # top/bottom/left/right border edges never bleeds arrow pixels into the box.
        sdl2.SDL_SetRenderTarget(sdlr, frm_t)
        sdl2.SDL_RenderCopy(sdlr, base_tex.tx, sdl2.SDL_Rect(64, 0, 64, 64), None)
        sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_NONE)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 0)
        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(16, 16, 32, 32))
        sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
    finally:
        sdl2.SDL_SetTextureBlendMode(base_tex.tx, sdl2.SDL_BLENDMODE_BLEND)
        sdl2.SDL_SetRenderTarget(sdlr, prev_target)

    parts = (bg_t, pat_t, frm_t)
    skin.__dict__["_hi_skin_parts"] = parts
    return parts


def _render_window_bg_seamless(
    win: Any,
    renderer: Any,
    x: int,
    y: int,
    w: int,
    h: int,
) -> None:
    """Draw Window background, seamless tiled pattern, and 9-slice frame using isolated linear textures."""
    skin = win._rgss_windowskin
    parts = _get_hidpi_skin_parts(skin, renderer)
    if parts is None:
        win._render_background(renderer, x, y, w, h)
        return
    bg_t, pat_t, frm_t = parts
    sdlr = renderer.sdlrenderer
    op = max(0, min(255, int(win._rgss_opacity)))
    back_op = max(0, min(255, (int(win._rgss_back_opacity) * op) // 255))

    if back_op > 0 and w > 4 and h > 4:
        bx, by, bw, bh = x + 2, y + 2, w - 4, h - 4
        tone = win._rgss_tone
        tr = int(tone._red) if tone is not None else 0
        tg = int(tone._green) if tone is not None else 0
        tb = int(tone._blue) if tone is not None else 0
        sdl2.SDL_SetTextureColorMod(
            bg_t,
            max(0, min(255, 255 + min(0, tr))),
            max(0, min(255, 255 + min(0, tg))),
            max(0, min(255, 255 + min(0, tb))),
        )
        sdl2.SDL_SetTextureAlphaMod(bg_t, back_op)
        sdl2.SDL_RenderCopy(sdlr, bg_t, None, sdl2.SDL_Rect(bx, by, bw, bh))
        sdl2.SDL_SetTextureColorMod(bg_t, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(bg_t, 255)

        if tr > 0 or tg > 0 or tb > 0:
            sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_ADD)
            sdl2.SDL_SetRenderDrawColor(
                sdlr,
                min(255, max(0, tr) * back_op // 255),
                min(255, max(0, tg) * back_op // 255),
                min(255, max(0, tb) * back_op // 255),
                255,
            )
            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(bx, by, bw, bh))
            sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)

        sdl2.SDL_SetTextureAlphaMod(pat_t, back_op)
        ty = by
        while ty < by + bh:
            th = min(64, by + bh - ty)
            tx = bx
            while tx < bx + bw:
                tw = min(64, bx + bw - tx)
                sdl2.SDL_RenderCopy(
                    sdlr,
                    pat_t,
                    sdl2.SDL_Rect(1, 1, tw, th),
                    sdl2.SDL_Rect(tx, ty, tw, th),
                )
                tx += 64
            ty += 64
        sdl2.SDL_SetTextureAlphaMod(pat_t, 255)

    sdl2.SDL_SetTextureAlphaMod(frm_t, op)
    # 4 corners (16x16)
    sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(0, 0, 16, 16), sdl2.SDL_Rect(x, y, 16, 16))
    sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(48, 0, 16, 16), sdl2.SDL_Rect(x + w - 16, y, 16, 16))
    sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(0, 48, 16, 16), sdl2.SDL_Rect(x, y + h - 16, 16, 16))
    sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(48, 48, 16, 16), sdl2.SDL_Rect(x + w - 16, y + h - 16, 16, 16))
    # Top & Bottom edges
    if w > 32:
        sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(16, 0, 32, 16), sdl2.SDL_Rect(x + 16, y, w - 32, 16))
        sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(16, 48, 32, 16), sdl2.SDL_Rect(x + 16, y + h - 16, w - 32, 16))
    # Left & Right edges
    if h > 32:
        sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(0, 16, 16, 32), sdl2.SDL_Rect(x, y + 16, 16, h - 32))
        sdl2.SDL_RenderCopy(sdlr, frm_t, sdl2.SDL_Rect(48, 16, 16, 32), sdl2.SDL_Rect(x + w - 16, y + 16, 16, h - 32))
    sdl2.SDL_SetTextureAlphaMod(frm_t, 255)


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

def _render_window_hidpi(
    win: Any,
    renderer: Any,
    vp_x: int,
    vp_y: int,
    vp_w: int,
    vp_h: int,
    scale: float,
    out_tex: Any,
    clip_logical: Any = None,
) -> None:
    """Render a `Window`: smooth display-DPI skin + Sharp-Bilinear icons + @3x vector text."""
    if not win._rgss_visible:
        return
    openness = max(0, min(255, int(win._rgss_openness)))
    if openness <= 0:
        return

    vp = win._rgss_viewport
    vx = vp._rgss_rect.x - vp._rgss_ox if vp else 0
    vy = vp._rgss_rect.y - vp._rgss_oy if vp else 0
    wx = int(win._rgss_x + vx)
    wy = int(win._rgss_y + vy)
    ww = int(win._rgss_width)
    wh = int(win._rgss_height)
    if ww <= 0 or wh <= 0:
        return

    sdlr = renderer.sdlrenderer
    skin = win._rgss_windowskin
    skin_tex = skin.get_texture(renderer) if (skin and skin._sdl_surface) else None
    if skin_tex is not None:
        sdl2.SDL_SetTextureScaleMode(skin_tex.tx, sdl2.SDL_ScaleModeLinear)

    def _enter_scaled() -> None:
        sdl2.SDL_SetRenderTarget(sdlr, out_tex)
        sdl2.SDL_RenderSetViewport(sdlr, sdl2.SDL_Rect(vp_x, vp_y, vp_w, vp_h))
        sdl2.SDL_RenderSetScale(sdlr, float(scale), float(scale))
        sdl2.SDL_RenderSetClipRect(sdlr, clip_logical)

    def _exit_scaled() -> None:
        sdl2.SDL_RenderSetClipRect(sdlr, None)
        sdl2.SDL_RenderSetScale(sdlr, 1.0, 1.0)
        sdl2.SDL_RenderSetViewport(sdlr, None)

    open_h = (wh * openness) // 255
    open_y = wy + (wh - open_h) // 2

    # 1. Smooth window background + seamless tiled pattern + 9-slice frame
    _enter_scaled()
    if skin_tex is not None and win._rgss_opacity > 0 and open_h > 0:
        _render_window_bg_seamless(win, renderer, wx, open_y, ww, open_h)
    _exit_scaled()

    if openness < 255:
        return

    # 2. Contents: Sharp-Bilinear pixel-art (icons/gauges/faces) + @3x HiDPI vector text
    contents = win._rgss_contents
    if contents and not contents.disposed() and win._rgss_contents_opacity > 0:
        c_op = max(0, min(255, int(win._rgss_contents_opacity)))
        pad = int(win._rgss_padding)
        cx = wx + pad
        cy = wy + pad
        cw = max(0, ww - pad * 2)
        ch = max(0, wh - pad - int(win._rgss_padding_bottom))
        ox = int(win._rgss_ox)
        oy = int(win._rgss_oy)
        if cw > 0 and ch > 0:
            dx_out = round(vp_x + cx * scale)
            dy_out = round(vp_y + cy * scale)
            dw_out = max(1, round(cw * scale))
            dh_out = max(1, round(ch * scale))
            c_clip = sdl2.SDL_Rect(dx_out, dy_out, dw_out, dh_out)
            if clip_logical is not None:
                # Intersect with viewport clip rect in physical coordinates
                cl_x = round(vp_x + clip_logical.x * scale)
                cl_y = round(vp_y + clip_logical.y * scale)
                cl_x2 = round(vp_x + (clip_logical.x + clip_logical.w) * scale)
                cl_y2 = round(vp_y + (clip_logical.y + clip_logical.h) * scale)
                ix1 = max(dx_out, cl_x)
                iy1 = max(dy_out, cl_y)
                ix2 = min(dx_out + dw_out, cl_x2)
                iy2 = min(dy_out + dh_out, cl_y2)
                c_clip = sdl2.SDL_Rect(ix1, iy1, max(0, ix2 - ix1), max(0, iy2 - iy1))

            avail_w = max(0, min(cw, contents.width() - ox))
            avail_h = max(0, min(ch, contents.height() - oy))
            if avail_w > 0 and avail_h > 0 and c_clip.w > 0 and c_clip.h > 0:
                adw = max(1, round(avail_w * scale))
                adh = max(1, round(avail_h * scale))

                # 2a. 1x pixel-art contents layer via Sharp Bilinear
                c_tex = contents.get_texture(renderer)
                if c_tex is not None:
                    _blit_alpha_subrect_sharp_bilinear(
                        sdlr,
                        c_tex.tx,
                        sdl2.SDL_Rect(ox, oy, avail_w, avail_h),
                        out_tex,
                        sdl2.SDL_Rect(dx_out, dy_out, adw, adh),
                        scale,
                        c_op,
                        c_clip,
                    )

                # 2b. @3x vector text layer directly at display DPI
                hi_tx = _get_hi_tex(contents, renderer)
                if hi_tx is not None:
                    sc = _HIDPI_SCALE
                    sdl2.SDL_SetRenderTarget(sdlr, out_tex)
                    sdl2.SDL_RenderSetClipRect(sdlr, c_clip)
                    sdl2.SDL_SetTextureAlphaMod(hi_tx, c_op)
                    sdl2.SDL_RenderCopyF(
                        sdlr,
                        hi_tx,
                        sdl2.SDL_Rect(ox * sc, oy * sc, avail_w * sc, avail_h * sc),
                        sdl2.SDL_FRect(float(dx_out), float(dy_out), float(adw), float(adh)),
                    )
                    sdl2.SDL_SetTextureAlphaMod(hi_tx, 255)
                    sdl2.SDL_RenderSetClipRect(sdlr, None)

    # 3. Cursor, scroll arrows, pause indicator
    _enter_scaled()
    if win._rgss_cursor_rect and skin_tex is not None:
        win._render_cursor(renderer, wx, wy)
    if skin_tex is not None:
        win._render_arrows_and_pause(renderer, wx, wy, ww, wh)
    _exit_scaled()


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

def _ensure_fb_tex(sdlr: Any, gw: int, gh: int) -> Any:
    global _fb_tex, _fb_size
    if _fb_tex is None or _fb_size != (gw, gh):
        if _fb_tex is not None:
            sdl2.SDL_DestroyTexture(_fb_tex)
        _fb_tex = sdl2.SDL_CreateTexture(
            sdlr,
            sdl2.SDL_PIXELFORMAT_ARGB8888,
            sdl2.SDL_TEXTUREACCESS_TARGET,
            gw,
            gh,
        )
        if _fb_tex:
            sdl2.SDL_SetTextureScaleMode(_fb_tex, sdl2.SDL_ScaleModeNearest)
            sdl2.SDL_SetTextureBlendMode(_fb_tex, sdl2.SDL_BLENDMODE_NONE)
            _fb_size = (gw, gh)
        else:
            _fb_size = (0, 0)
            return None
    return _fb_tex


def _clip_rect_for_vp(vp: Any) -> Any:
    if vp is None:
        return None
    r = vp._rgss_rect
    return sdl2.SDL_Rect(
        int(r._x), int(r._y), max(0, int(r._width)), max(0, int(r._height))
    )


def _gfx_resize_screen(width: int, height: int) -> None:
    from engine.core import _state
    from engine.core.graphics import Graphics

    Graphics._width = width
    Graphics._height = height
    try:
        if _state._window is not None:
            ensure_window_upscaled(_state._window.window, width, height)
    except Exception:
        pass


def render_frame_to_target(
    out_tex: Any,
    out_w: int,
    out_h: int,
) -> tuple[int, int, int, int, float]:
    """Render the complete scene (Sharp-Bilinear world + HiDPI UI) onto `out_tex` (`out_w x out_h`)."""
    from engine import mods
    from engine.core import _state
    from engine.core.graphics import Graphics, _element_sort_key
    from engine.core.renderables import Sprite, Viewport, Window
    from engine.mods.runtime import get_map_zoom, render_xray_overlay

    sdlr = _state._renderer.sdlrenderer
    # pysdl2's sdl2.ext.Renderer.__init__ sets SDL_RenderSetLogicalSize(w, h)
    # behind the scenes. Disable it so our physical-pixel Sharp Bilinear +
    # HiDPI pipeline never gets double-scaled on scenes with no visible Window.
    sdl2.SDL_RenderSetLogicalSize(sdlr, 0, 0)
    gw, gh = Graphics._width, Graphics._height
    fb_tex = _ensure_fb_tex(sdlr, gw, gh)

    active_elements = [e for e in _state._elements if not e.disposed()]
    active_elements.sort(key=_element_sort_key)

    # Filter to visible elements in visible viewports
    visible_elements: list[Any] = []
    for el in active_elements:
        vp = getattr(el, "_rgss_viewport", None)
        if vp is not None and (vp.disposed() or not vp._rgss_visible or getattr(vp, "_flash_hide", False)):
            continue
        if not el.visible():
            continue
        visible_elements.append(el)

    # Split at the first visible Window so the pixel-art world below all Windows
    # renders into native `_fb_tex` (and gets Sharp Bilinear + bloom), while
    # Windows and any higher-z UI elements composite cleanly in exact z-order at display DPI.
    first_win_idx = len(visible_elements)
    for idx, el in enumerate(visible_elements):
        if isinstance(el, Window):
            first_win_idx = idx
            break

    world_els = visible_elements[:first_win_idx]
    ui_els = visible_elements[first_win_idx:]

    # --- Pass 1: Render native (gw, gh) pixel-art world into `_fb_tex` ---
    sdl2.SDL_SetRenderTarget(sdlr, fb_tex)
    sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
    sdl2.SDL_RenderClear(sdlr)

    active_clip_vp: Any = None
    map_zoom = get_map_zoom()
    active_scale: float = 1.0
    world_hidpi_sprites: list[tuple[Any, Any]] = []

    for element in world_els:
        vp = getattr(element, "_rgss_viewport", None)
        clip_vp = None if isinstance(element, Viewport) else vp
        if clip_vp is not active_clip_vp:
            active_clip_vp = clip_vp
            sdl2.SDL_RenderSetClipRect(sdlr, _clip_rect_for_vp(clip_vp))

        want_scale = (
            map_zoom
            if (
                map_zoom != 1.0
                and vp is not None
                and int(vp._rgss_z) == 0
                and not isinstance(element, Viewport)
            )
            else 1.0
        )
        if want_scale != active_scale:
            active_scale = want_scale
            sdl2.SDL_RenderSetScale(sdlr, active_scale, active_scale)

        element.render(_state._renderer)

        if (
            isinstance(element, Sprite)
            and element._rgss_bitmap is not None
            and element._rgss_bitmap.__dict__.get("_hi_surf") is not None
        ):
            world_hidpi_sprites.append((element, _clip_rect_for_vp(clip_vp)))

    if active_scale != 1.0:
        sdl2.SDL_RenderSetScale(sdlr, 1.0, 1.0)
    if active_clip_vp is not None:
        sdl2.SDL_RenderSetClipRect(sdlr, None)

    if mods.enabled("xray"):
        render_xray_overlay(sdlr, gw, gh)

    if mods.enabled("bloom"):
        from engine.mods.bloom import apply_bloom

        apply_bloom(sdlr, gw, gh, target_tex=fb_tex)

    # --- Pass 2: Sharp Bilinear upscale of `_fb_tex` onto `out_tex` ---
    dx, dy, dw, dh, scale = blit_sharp_bilinear(
        sdlr, fb_tex, gw, gh, out_tex, out_w, out_h
    )

    # --- Pass 3: HiDPI vector text on world/title sprites ---
    for sp, clip_l in world_hidpi_sprites:
        _render_sprite_hidpi_text(sp, _state._renderer, dx, dy, scale, out_tex, clip_l)

    # --- Pass 4: Windows & higher-z UI elements in exact RGSS3 z-order ---
    for element in ui_els:
        vp = getattr(element, "_rgss_viewport", None)
        clip_l = None if isinstance(element, Viewport) else _clip_rect_for_vp(vp)
        if isinstance(element, Window):
            _render_window_hidpi(
                element, _state._renderer, dx, dy, dw, dh, scale, out_tex, clip_l
            )
        else:
            sdl2.SDL_SetRenderTarget(sdlr, out_tex)
            sdl2.SDL_RenderSetViewport(sdlr, sdl2.SDL_Rect(dx, dy, dw, dh))
            sdl2.SDL_RenderSetScale(sdlr, float(scale), float(scale))
            sdl2.SDL_RenderSetClipRect(sdlr, clip_l)
            element.render(_state._renderer)
            sdl2.SDL_RenderSetClipRect(sdlr, None)
            sdl2.SDL_RenderSetScale(sdlr, 1.0, 1.0)
            sdl2.SDL_RenderSetViewport(sdlr, None)
            if (
                isinstance(element, Sprite)
                and element._rgss_bitmap is not None
                and element._rgss_bitmap.__dict__.get("_hi_surf") is not None
            ):
                _render_sprite_hidpi_text(
                    element, _state._renderer, dx, dy, scale, out_tex, clip_l
                )

    # --- Pass 5: Frozen transition overlay & screen brightness fade ---
    sdl2.SDL_SetRenderTarget(sdlr, out_tex)
    game_dst = sdl2.SDL_Rect(dx, dy, dw, dh)
    if Graphics._frozen_texture is not None and Graphics._frozen_alpha > 0:
        sdl2.SDL_SetTextureAlphaMod(
            Graphics._frozen_texture, int(Graphics._frozen_alpha)
        )
        sdl2.SDL_RenderCopy(sdlr, Graphics._frozen_texture, None, game_dst)

    brightness = Graphics._props.get("brightness", 255)
    if brightness < 255:
        alpha = int(255 - brightness)
        sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
        sdl2.SDL_RenderFillRect(sdlr, game_dst)

    return dx, dy, dw, dh, scale


def _gfx_update() -> None:
    from engine.core import _state
    from engine.core import input as _inp
    from engine.core.graphics import Graphics
    from engine.core import debug_hud
    from engine.mods.runtime import is_turbo_active

    _state._frame_count += 1
    Graphics._props["frame_count"] = _state._frame_count
    debug_hud.begin_render()

    fc = int(Graphics._props.get("frame_count", 0))
    turbo = is_turbo_active()
    if (
        turbo
        and (fc % 3 != 0)
        and not Graphics._pending_screenshots
        and not Graphics._exit_after_present
        and Graphics._frozen_texture is None
    ):
        return

    sdlr = _state._renderer.sdlrenderer
    if _state._window is not None:
        ensure_window_upscaled(_state._window.window, Graphics._width, Graphics._height)

    out_w = ctypes.c_int(Graphics._width)
    out_h = ctypes.c_int(Graphics._height)
    sdl2.SDL_GetRendererOutputSize(sdlr, ctypes.byref(out_w), ctypes.byref(out_h))
    ow, oh = max(1, out_w.value), max(1, out_h.value)

    render_frame_to_target(None, ow, oh)
    debug_hud.end_render_and_draw(sdlr)

    if Graphics._pending_screenshots:
        paths = list(Graphics._pending_screenshots)
        Graphics._pending_screenshots.clear()
        for spath in paths:
            _write_upscaled_screenshot(spath, ow, oh)

    _state._renderer.present()

    if Graphics._exit_after_present:
        Graphics._exit_after_present = False
        from engine.ruby.exceptions import RubySystemExit

        raise RubySystemExit(0)

    if not turbo and _inp._tas_player is None:
        target_delay = 1.0 / max(1, Graphics._props.get("frame_rate", 60))
        now = time.time()
        elapsed = now - Graphics._last_time
        if elapsed < target_delay:
            time.sleep(target_delay - elapsed)
    Graphics._last_time = time.time()
    debug_hud.end_present()


def _write_upscaled_screenshot(path: str, w: int, h: int) -> None:
    import os
    import sys
    import sdl2.sdlimage as sdlimage
    from engine.core import _state

    if _state._renderer is None:
        return
    surf_ptr = sdl2.SDL_CreateRGBSurfaceWithFormat(
        0, w, h, 32, sdl2.SDL_PIXELFORMAT_ABGR8888
    )
    if not surf_ptr:
        return
    try:
        sdl2.SDL_RenderReadPixels(
            _state._renderer.sdlrenderer,
            None,
            sdl2.SDL_PIXELFORMAT_ABGR8888,
            surf_ptr.contents.pixels,
            surf_ptr.contents.pitch,
        )
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        sdlimage.IMG_SavePNG(surf_ptr, path.encode("utf-8"))
        print(f"[TAS] Screenshot saved: {path} ({w}x{h})", file=sys.stderr, flush=True)
    finally:
        sdl2.SDL_FreeSurface(surf_ptr)


def _capture_native_pixels() -> Any:
    """Render the current scene at native `(gw, gh)` (including UI) into a new ARGB8888 surface."""
    from engine.core import _state
    from engine.core.graphics import Graphics

    if _state._renderer is None:
        return None
    sdlr = _state._renderer.sdlrenderer
    w, h = Graphics._width, Graphics._height
    cap_tex = sdl2.SDL_CreateTexture(
        sdlr, sdl2.SDL_PIXELFORMAT_ARGB8888, sdl2.SDL_TEXTUREACCESS_TARGET, w, h
    )
    if not cap_tex:
        return None
    surf = sdl2.SDL_CreateRGBSurfaceWithFormat(
        0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
    )
    if not surf:
        sdl2.SDL_DestroyTexture(cap_tex)
        return None
    prev_target = sdl2.SDL_GetRenderTarget(sdlr)
    try:
        render_frame_to_target(cap_tex, w, h)
        sdl2.SDL_SetRenderTarget(sdlr, cap_tex)
        res = sdl2.SDL_RenderReadPixels(
            sdlr,
            None,
            sdl2.SDL_PIXELFORMAT_ARGB8888,
            surf.contents.pixels,
            surf.contents.pitch,
        )
        if res != 0:
            sdl2.SDL_FreeSurface(surf)
            return None
        return surf
    finally:
        sdl2.SDL_SetRenderTarget(sdlr, prev_target)
        sdl2.SDL_DestroyTexture(cap_tex)


def _gfx_freeze() -> None:
    from engine.core import _state
    from engine.core.graphics import Graphics

    if _state._renderer is None:
        return
    if Graphics._frozen_texture is not None:
        sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
        Graphics._frozen_texture = None
    Graphics._frozen_pixels = None

    surf = _capture_native_pixels()
    if not surf:
        return
    try:
        h = Graphics._height
        Graphics._frozen_pixels = ctypes.string_at(
            surf.contents.pixels, h * surf.contents.pitch
        )
        tex = sdl2.SDL_CreateTextureFromSurface(_state._renderer.sdlrenderer, surf)
        if tex:
            sdl2.SDL_SetTextureBlendMode(tex, sdl2.SDL_BLENDMODE_BLEND)
            Graphics._frozen_texture = tex
            Graphics._frozen_alpha = 255
    finally:
        sdl2.SDL_FreeSurface(surf)


def _gfx_snap_to_bitmap() -> Any:
    from engine.core.graphics import Graphics
    from engine.core.renderables import Bitmap

    w, h = Graphics._width, Graphics._height
    bmp = Bitmap(w, h)
    surf = _capture_native_pixels()
    if surf:
        try:
            sdl2.SDL_BlitSurface(surf, None, bmp._sdl_surface, None)
            bmp._cached_texture = None
        finally:
            sdl2.SDL_FreeSurface(surf)
    return bmp


# ---------------------------------------------------------------------------
# Install / Uninstall monkeypatches
# ---------------------------------------------------------------------------

def _patch(cls: type, name: str, replacement: Any) -> None:
    key = (cls, name)
    if key not in _orig:
        _orig[key] = cls.__dict__[name]
    setattr(cls, name, replacement)


def _gfx_write_screenshot(path: str) -> None:
    from engine.core import _state
    from engine.core.graphics import Graphics

    if _state._renderer is None:
        return
    out_w = ctypes.c_int(Graphics._width)
    out_h = ctypes.c_int(Graphics._height)
    sdl2.SDL_GetRendererOutputSize(
        _state._renderer.sdlrenderer, ctypes.byref(out_w), ctypes.byref(out_h)
    )
    _write_upscaled_screenshot(path, max(1, out_w.value), max(1, out_h.value))


def install() -> None:
    """Install Sharp Bilinear + HiDPI UI monkeypatches onto `Bitmap` and `Graphics`."""
    global _installed
    if _installed:
        return
    from engine.core.graphics import Graphics
    from engine.core.renderables import Bitmap

    _patch(Bitmap, "draw_text", _bmp_draw_text)
    _patch(Bitmap, "fill_rect", _bmp_fill_rect)
    _patch(Bitmap, "blt", _bmp_blt)
    _patch(Bitmap, "stretch_blt", _bmp_stretch_blt)
    _patch(Bitmap, "dup", _bmp_dup)
    _patch(Bitmap, "dispose", _bmp_dispose)

    _patch(Graphics, "resize_screen", staticmethod(_gfx_resize_screen))
    _patch(Graphics, "update", staticmethod(_gfx_update))
    _patch(Graphics, "freeze", staticmethod(_gfx_freeze))
    _patch(Graphics, "snap_to_bitmap", staticmethod(_gfx_snap_to_bitmap))
    _patch(Graphics, "_write_screenshot", staticmethod(_gfx_write_screenshot))
    _installed = True


def uninstall() -> None:
    """Restore original `Bitmap` and `Graphics` methods cleanly."""
    global _installed, _configured_logical_size
    if not _installed:
        return
    for (cls, name), orig_attr in list(_orig.items()):
        setattr(cls, name, orig_attr)
    _orig.clear()
    _configured_logical_size = (0, 0)
    _installed = False

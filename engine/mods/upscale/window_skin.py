"""HiDPI seamless `Window` 9-slice skin & contents renderer."""

from __future__ import annotations

from typing import Any

import sdl2

from .hidpi_text import _HIDPI_SCALE, _get_hi_tex
from .sharp_bilinear import _blit_alpha_subrect_sharp_bilinear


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



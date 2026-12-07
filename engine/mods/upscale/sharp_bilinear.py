"""Sharp Bilinear (antialiased Nearest Neighbor) GPU blitters for pixel-art world & UI layers."""

from __future__ import annotations

import math
from typing import Any

import sdl2

_nn_tex: Any = None
_nn_size: tuple[int, int] = (0, 0)
_sub_nn_tex: Any = None
_sub_nn_size: tuple[int, int] = (0, 0)
_premult_copy_blend: int | None = None
_premult_over_blend: int | None = None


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


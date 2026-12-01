"""`upscale` mod — Sharp Bilinear ("Nearest Neighbor (Antialiased)") upscaler.

Upscales low-resolution RGSS3 games (`544x416`, `640x480`) cleanly to modern
high-DPI / resizable / fullscreen windows in two GPU passes:

1. **Nearest Neighbor** from native `(gw, gh)` (`100%`) up to the **ceiling
   integer factor** `(gw * ceil(s), gh * ceil(s))` (e.g. `100% -> 300%` when
   displaying at `240%`, or `100% -> 700%` when displaying at `632%`).
2. **Bilinear** downscale from that integer multiple to the exact target
   aspect-preserved viewport `(dw, dh)` (`700% -> 632%`).

This preserves crisp blocky pixel-art interiors without shimmer or uneven fat
pixels at fractional window/fullscreen ratios while antialiasing 1-screen-pixel
texel boundaries. Also enables free window resizing and `F11` / `Alt+Enter`
borderless fullscreen.
"""

from __future__ import annotations

import ctypes
import math
from typing import Any

import sdl2

_fb_tex: Any = None
_fb_size: tuple[int, int] = (0, 0)

_nn_tex: Any = None
_nn_size: tuple[int, int] = (0, 0)

_configured_logical_size: tuple[int, int] = (0, 0)
_fullscreen: bool = False


def get_framebuffer_texture() -> Any:
    """Return the active native-resolution framebuffer texture (or ``None``)."""
    return _fb_tex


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
        # Target ~78% of desktop height (preserving exact game aspect ratio),
        # e.g. 544x416 -> ~1100x842 on 1080p (~202%), ~1468x1123 on 1440p (~270%).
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


def begin_frame(sdlr: Any, sdl_window: Any, gw: int, gh: int) -> Any:
    """Bind the native `(gw, gh)` offscreen framebuffer texture for rendering."""
    global _fb_tex, _fb_size

    ensure_window_upscaled(sdl_window, gw, gh)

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

    sdl2.SDL_SetRenderTarget(sdlr, _fb_tex)
    return _fb_tex


def blit_sharp_bilinear(
    sdlr: Any,
    src_tex: Any,
    gw: int,
    gh: int,
    dst_target: Any,
    out_w: int,
    out_h: int,
) -> None:
    """Blit `src_tex` (`gw x gh`, Nearest) onto `dst_target` (`out_w x out_h`) via Sharp Bilinear."""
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

    # Exact integer multiple (e.g. 100%, 200%, 300%): single Nearest-Neighbor pass
    if dw == iw and dh == ih:
        sdl2.SDL_SetRenderTarget(sdlr, dst_target)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
        sdl2.SDL_RenderClear(sdlr)
        sdl2.SDL_RenderCopy(sdlr, src_tex, None, dst_rect)
        return

    # Fractional factor (e.g. 100% -> ceil 300% Nearest Neighbor -> 239% Bilinear)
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
            return

    # Pass 1: Nearest Neighbor 100% -> ceil(scale) * 100%
    sdl2.SDL_SetRenderTarget(sdlr, _nn_tex)
    sdl2.SDL_RenderCopy(sdlr, src_tex, None, None)

    # Pass 2: Bilinear downscale ceil(scale) * 100% -> exact target (dw, dh)
    sdl2.SDL_SetRenderTarget(sdlr, dst_target)
    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
    sdl2.SDL_RenderClear(sdlr)
    sdl2.SDL_RenderCopy(sdlr, _nn_tex, None, dst_rect)


def present_upscaled(sdlr: Any, gw: int, gh: int) -> None:
    """Resolve the native `(gw, gh)` framebuffer onto the physical window backbuffer."""
    if _fb_tex is None:
        return
    out_w = ctypes.c_int(gw)
    out_h = ctypes.c_int(gh)
    sdl2.SDL_GetRendererOutputSize(sdlr, ctypes.byref(out_w), ctypes.byref(out_h))
    ow = max(1, out_w.value)
    oh = max(1, out_h.value)
    blit_sharp_bilinear(sdlr, _fb_tex, gw, gh, None, ow, oh)

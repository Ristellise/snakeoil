"""`bloom` mod — Subtle high-threshold Dual Kawase highlight glow (opt-in).

Extracts only bright highlights (`C^4` self-multiply bright pass so midtones
and text are never washed out), blurs via a 2-level Dual Kawase pyramid, and
adds a gentle halo back onto the frame.
"""

from __future__ import annotations

from typing import Any

import sdl2

_cache_dims: tuple[int, int] = (0, 0)
_rt_scene: Any = None
_rt_bright: Any = None
_rt_half: Any = None
_rt_quarter: Any = None


def _ensure_targets(sdlr: Any, w: int, h: int) -> bool:
    global _cache_dims, _rt_scene, _rt_bright, _rt_half, _rt_quarter
    if _cache_dims == (w, h) and _rt_scene is not None:
        return True
    for t in (_rt_scene, _rt_bright, _rt_half, _rt_quarter):
        if t is not None:
            sdl2.SDL_DestroyTexture(t)
    hw, hh = max(1, (w + 1) // 2), max(1, (h + 1) // 2)
    qw, qh = max(1, (hw + 1) // 2), max(1, (hh + 1) // 2)

    def _mk(tw: int, th: int) -> Any:
        t = sdl2.SDL_CreateTexture(
            sdlr,
            sdl2.SDL_PIXELFORMAT_ARGB8888,
            sdl2.SDL_TEXTUREACCESS_TARGET,
            tw,
            th,
        )
        if t:
            sdl2.SDL_SetTextureScaleMode(t, sdl2.SDL_ScaleModeLinear)
        return t

    _rt_scene = _mk(w, h)
    _rt_bright = _mk(hw, hh)
    _rt_half = _mk(hw, hh)
    _rt_quarter = _mk(qw, qh)
    _cache_dims = (w, h)
    return all((_rt_scene, _rt_bright, _rt_half, _rt_quarter))


def apply_bloom(sdlr: Any, w: int, h: int, target_tex: Any = None) -> None:
    """Apply subtle highlight-only Dual Kawase bloom onto *target_tex* (or backbuffer)."""
    if w < 16 or h < 16 or not _ensure_targets(sdlr, w, h):
        return

    hw, hh = max(1, (w + 1) // 2), max(1, (h + 1) // 2)
    qw, qh = max(1, (hw + 1) // 2), max(1, (hh + 1) // 2)

    # Read current target into _rt_scene via surface upload
    surf = sdl2.SDL_CreateRGBSurfaceWithFormat(0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888)
    if not surf:
        return
    try:
        sdl2.SDL_SetRenderTarget(sdlr, target_tex)
        if (
            sdl2.SDL_RenderReadPixels(
                sdlr,
                None,
                sdl2.SDL_PIXELFORMAT_ARGB8888,
                surf.contents.pixels,
                surf.contents.pitch,
            )
            != 0
        ):
            return
        sdl2.SDL_UpdateTexture(
            _rt_scene, None, surf.contents.pixels, surf.contents.pitch
        )
    finally:
        sdl2.SDL_FreeSurface(surf)

    # 1. High-threshold bright pass: C^4 (multiply _rt_scene with itself 3x at half res)
    sdl2.SDL_SetRenderTarget(sdlr, _rt_bright)
    sdl2.SDL_SetTextureBlendMode(_rt_scene, sdl2.SDL_BLENDMODE_NONE)
    sdl2.SDL_SetTextureColorMod(_rt_scene, 255, 255, 255)
    sdl2.SDL_RenderCopy(sdlr, _rt_scene, None, None)
    sdl2.SDL_SetTextureBlendMode(_rt_scene, sdl2.SDL_BLENDMODE_MUL)
    for _ in range(3):
        sdl2.SDL_RenderCopy(sdlr, _rt_scene, None, None)

    # 2. Dual Kawase Downsample: _rt_bright (half) -> _rt_quarter
    sdl2.SDL_SetRenderTarget(sdlr, _rt_quarter)
    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
    sdl2.SDL_RenderClear(sdlr)
    sdl2.SDL_SetTextureBlendMode(_rt_bright, sdl2.SDL_BLENDMODE_ADD)
    fw, fh = float(qw), float(qh)
    sdl2.SDL_SetTextureColorMod(_rt_bright, 128, 128, 128)
    sdl2.SDL_RenderCopyF(sdlr, _rt_bright, None, sdl2.SDL_FRect(0.0, 0.0, fw, fh))
    sdl2.SDL_SetTextureColorMod(_rt_bright, 32, 32, 32)
    for ox, oy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
        sdl2.SDL_RenderCopyF(sdlr, _rt_bright, None, sdl2.SDL_FRect(ox, oy, fw, fh))

    # 3. Dual Kawase Upsample: _rt_quarter -> _rt_half
    sdl2.SDL_SetRenderTarget(sdlr, _rt_half)
    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
    sdl2.SDL_RenderClear(sdlr)
    sdl2.SDL_SetTextureBlendMode(_rt_quarter, sdl2.SDL_BLENDMODE_ADD)
    fw2, fh2 = float(hw), float(hh)
    sdl2.SDL_SetTextureColorMod(_rt_quarter, 21, 21, 21)
    for ox, oy in ((-1.0, 0.0), (1.0, 0.0), (0.0, -1.0), (0.0, 1.0)):
        sdl2.SDL_RenderCopyF(sdlr, _rt_quarter, None, sdl2.SDL_FRect(ox, oy, fw2, fh2))
    sdl2.SDL_SetTextureColorMod(_rt_quarter, 43, 43, 43)
    for ox, oy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
        sdl2.SDL_RenderCopyF(sdlr, _rt_quarter, None, sdl2.SDL_FRect(ox, oy, fw2, fh2))

    # 4. Subtle additive composite onto target (~16% intensity)
    sdl2.SDL_SetRenderTarget(sdlr, target_tex)
    sdl2.SDL_SetTextureBlendMode(_rt_half, sdl2.SDL_BLENDMODE_ADD)
    sdl2.SDL_SetTextureColorMod(_rt_half, 40, 40, 44)
    sdl2.SDL_RenderCopy(sdlr, _rt_half, None, None)

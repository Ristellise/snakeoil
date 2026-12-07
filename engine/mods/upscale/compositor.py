"""Multi-pass Sharp Bilinear + HiDPI UI compositor, window sizing, and `install`/`uninstall`."""

from __future__ import annotations

import ctypes
import time
from typing import Any

import sdl2

from .hidpi_text import (
    _bmp_blt,
    _bmp_dispose,
    _bmp_draw_text,
    _bmp_dup,
    _bmp_fill_rect,
    _bmp_stretch_blt,
    _orig,
    _render_sprite_hidpi_text,
)
from .sharp_bilinear import blit_sharp_bilinear
from .window_skin import _render_window_hidpi

_fb_tex: Any = None
_fb_size: tuple[int, int] = (0, 0)
_configured_logical_size: tuple[int, int] = (0, 0)
_fullscreen: bool = False
_installed: bool = False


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
    from engine.core import _state, debug_hud
    from engine.core import input as _inp
    from engine.core.graphics import Graphics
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

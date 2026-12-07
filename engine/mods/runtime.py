"""Runtime interactive mods: `turbo` (Tab/F4), `zoom` (-/=/0/wheel), `xray` (F10)."""

from __future__ import annotations

import sys
from typing import Any

import sdl2

from . import enabled

_turbo_toggled: bool = False
_turbo_held: bool = False
_zoom_index: int = 2
_ZOOM_LEVELS: tuple[float, ...] = (0.5, 0.75, 1.0, 1.5, 2.0)
_xray_active: bool = False


def is_turbo_active() -> bool:
    return enabled("turbo") and (_turbo_toggled or _turbo_held)


def get_map_zoom() -> float:
    return _ZOOM_LEVELS[_zoom_index] if enabled("zoom") else 1.0


def is_xray_active() -> bool:
    return enabled("xray") and _xray_active


def handle_sdl_event(event: Any) -> None:
    """Process mod hotkeys (`Tab`, `F4`, `-`, `=`, `0`, mouse wheel, `F10`) on SDL events."""
    global _turbo_toggled, _turbo_held, _zoom_index, _xray_active

    if event.type == sdl2.SDL_KEYDOWN:
        sym = event.key.keysym.sym
        repeat = bool(event.key.repeat)
        alt_held = bool(event.key.keysym.mod & sdl2.KMOD_ALT)
        if sym == sdl2.SDLK_F3 and not repeat:
            from engine.core import debug_hud

            debug_hud.toggle()
        if enabled("turbo"):
            if sym == sdl2.SDLK_TAB:
                _turbo_held = True
            elif sym == sdl2.SDLK_F4 and not alt_held and not repeat:
                _turbo_toggled = not _turbo_toggled
                print(
                    f"[Mods] Turbo {'ON' if _turbo_toggled else 'OFF'}",
                    file=sys.stderr,
                )
        if enabled("zoom") and not repeat:
            if sym in (sdl2.SDLK_MINUS, sdl2.SDLK_KP_MINUS):
                _zoom_index = max(0, _zoom_index - 1)
                print(f"[Mods] Zoom: {_ZOOM_LEVELS[_zoom_index]:.2f}x", file=sys.stderr)
            elif sym in (sdl2.SDLK_EQUALS, sdl2.SDLK_PLUS, sdl2.SDLK_KP_PLUS):
                _zoom_index = min(len(_ZOOM_LEVELS) - 1, _zoom_index + 1)
                print(f"[Mods] Zoom: {_ZOOM_LEVELS[_zoom_index]:.2f}x", file=sys.stderr)
            elif sym in (sdl2.SDLK_0, sdl2.SDLK_KP_0):
                _zoom_index = 2
                print("[Mods] Zoom reset: 1.00x", file=sys.stderr)
        if enabled("xray") and sym == sdl2.SDLK_F10 and not repeat:
            _xray_active = not _xray_active
            print(f"[Mods] X-Ray {'ON' if _xray_active else 'OFF'}", file=sys.stderr)
        if enabled("upscale") and not repeat:
            if sym == sdl2.SDLK_F11 or (sym == sdl2.SDLK_RETURN and alt_held):
                from engine.core import _state

                from .upscale import toggle_fullscreen

                if _state._window is not None:
                    toggle_fullscreen(_state._window.window)

    elif event.type == sdl2.SDL_KEYUP:
        if enabled("turbo") and event.key.keysym.sym == sdl2.SDLK_TAB:
            _turbo_held = False

    elif event.type == sdl2.SDL_MOUSEWHEEL and enabled("zoom"):
        if event.wheel.y > 0:
            _zoom_index = min(len(_ZOOM_LEVELS) - 1, _zoom_index + 1)
        elif event.wheel.y < 0:
            _zoom_index = max(0, _zoom_index - 1)


def render_xray_overlay(sdlr: Any, screen_w: int, screen_h: int) -> None:
    """Draw passability & event trigger indicators over the current map."""
    if not is_xray_active():
        return
    from engine.ruby import g

    gm = getattr(g, "game_map", None)
    if gm is None or getattr(gm, "_map", None) is None:
        return
    try:
        disp_x = float(gm.display_x())
        disp_y = float(gm.display_y())
        mw = int(gm.width())
        mh = int(gm.height())
    except Exception:
        return

    zoom = get_map_zoom()
    vis_w = int(screen_w / zoom)
    vis_h = int(screen_h / zoom)
    ox = int(disp_x * 32)
    oy = int(disp_y * 32)
    start_tx = max(0, ox // 32)
    end_tx = min(mw, (ox + vis_w) // 32 + 2)
    start_ty = max(0, oy // 32)
    end_ty = min(mh, (oy + vis_h) // 32 + 2)

    sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
    if zoom != 1.0:
        sdl2.SDL_RenderSetScale(sdlr, zoom, zoom)
    try:
        for ty in range(start_ty, end_ty):
            dy = ty * 32 - oy
            for tx in range(start_tx, end_tx):
                dx = tx * 32 - ox
                try:
                    ok = any(bool(gm.passable_is(tx, ty, d)) for d in (2, 4, 6, 8))
                except Exception:
                    continue
                if ok:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 40, 220, 120, 48)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 2, dy + 2, 28, 28))
                else:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 220, 50, 50, 32)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 8, dy + 8, 16, 16))

        # Highlight active map events in cyan/gold
        events = getattr(gm, "_events", None)
        if isinstance(events, dict):
            for ev in events.values():
                try:
                    ex = int(float(ev.real_x()) * 32) - ox
                    ey = int(float(ev.real_y()) * 32) - oy
                    sdl2.SDL_SetRenderDrawColor(sdlr, 255, 215, 0, 170)
                    sdl2.SDL_RenderDrawRect(sdlr, sdl2.SDL_Rect(ex + 1, ey + 1, 30, 30))
                    sdl2.SDL_RenderDrawRect(sdlr, sdl2.SDL_Rect(ex + 2, ey + 2, 28, 28))
                except Exception:
                    pass
    finally:
        if zoom != 1.0:
            sdl2.SDL_RenderSetScale(sdlr, 1.0, 1.0)

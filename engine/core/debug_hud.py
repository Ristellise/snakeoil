"""Minecraft-style F3 performance & scene debug overlay (toggle with F3).

Zero overhead when disabled. When enabled via ``F3``, measures per-frame
Ruby/Logic time, SDL2 Render time, and Present/Wait time, displays live scene/
map/element counts + recent spike attribution, and draws a 90-frame sparkline
graph directly on the SDL2 backbuffer.
"""

from __future__ import annotations

from collections import deque
import ctypes
import sys
import time
from typing import Any

import sdl2

_enabled: bool = False

# Per-frame timing state (seconds via perf_counter)
_last_frame_end: float = 0.0
_render_start: float = 0.0
_render_end: float = 0.0
_logic_ms: float = 0.0
_render_ms: float = 0.0
_wait_ms: float = 0.0
_total_ms: float = 0.0

# Ring buffer of recent frames: (total_ms, logic_ms, render_ms)
_HISTORY_LEN = 90
_history: deque[tuple[float, float, float]] = deque(maxlen=_HISTORY_LEN)
_last_spike: tuple[float, float, float, float] | None = None  # (wall_t, total, logic, render)

# Cached text panel texture (refreshed every ~6 frames for crisp, near-zero-cost text)
_panel_tex: Any = None
_panel_w: int = 0
_panel_h: int = 0
_panel_renderer_id: int = 0
_panel_tick: int = 0

# Compact 5x7 uppercase/ASCII bitmap font (each glyph: 7 rows of 5-bit masks)
_FONT_5X7: dict[str, tuple[int, ...]] = {
    " ": (0, 0, 0, 0, 0, 0, 0),
    "!": (4, 4, 4, 4, 4, 0, 4),
    "%": (25, 25, 2, 4, 8, 19, 19),
    "(": (2, 4, 8, 8, 8, 4, 2),
    ")": (8, 4, 2, 2, 2, 4, 8),
    "+": (0, 4, 4, 31, 4, 4, 0),
    ",": (0, 0, 0, 0, 0, 4, 8),
    "-": (0, 0, 0, 31, 0, 0, 0),
    ".": (0, 0, 0, 0, 0, 12, 12),
    "/": (1, 1, 2, 4, 8, 16, 16),
    "0": (14, 17, 19, 21, 25, 17, 14),
    "1": (4, 12, 4, 4, 4, 4, 14),
    "2": (14, 17, 1, 6, 8, 16, 31),
    "3": (31, 2, 4, 2, 1, 17, 14),
    "4": (2, 6, 10, 18, 31, 2, 2),
    "5": (31, 16, 30, 1, 1, 17, 14),
    "6": (6, 8, 16, 30, 17, 17, 14),
    "7": (31, 1, 2, 4, 8, 8, 8),
    "8": (14, 17, 17, 14, 17, 17, 14),
    "9": (14, 17, 17, 15, 1, 2, 12),
    ":": (0, 12, 12, 0, 12, 12, 0),
    "<": (2, 4, 8, 16, 8, 4, 2),
    "=": (0, 0, 31, 0, 31, 0, 0),
    ">": (8, 4, 2, 1, 2, 4, 8),
    "?": (14, 17, 1, 2, 4, 0, 4),
    "[": (14, 8, 8, 8, 8, 8, 14),
    "]": (14, 2, 2, 2, 2, 2, 14),
    "_": (0, 0, 0, 0, 0, 0, 31),
    "|": (4, 4, 4, 4, 4, 4, 4),
    "A": (14, 17, 17, 31, 17, 17, 17),
    "B": (30, 17, 17, 30, 17, 17, 30),
    "C": (14, 17, 16, 16, 16, 17, 14),
    "D": (28, 18, 17, 17, 17, 18, 28),
    "E": (31, 16, 16, 30, 16, 16, 31),
    "F": (31, 16, 16, 30, 16, 16, 16),
    "G": (14, 17, 16, 23, 17, 17, 15),
    "H": (17, 17, 17, 31, 17, 17, 17),
    "I": (14, 4, 4, 4, 4, 4, 14),
    "J": (7, 2, 2, 2, 2, 18, 12),
    "K": (17, 18, 20, 24, 20, 18, 17),
    "L": (16, 16, 16, 16, 16, 16, 31),
    "M": (17, 27, 21, 21, 17, 17, 17),
    "N": (17, 17, 25, 21, 19, 17, 17),
    "O": (14, 17, 17, 17, 17, 17, 14),
    "P": (30, 17, 17, 30, 16, 16, 16),
    "Q": (14, 17, 17, 17, 21, 18, 13),
    "R": (30, 17, 17, 30, 20, 18, 17),
    "S": (15, 16, 16, 14, 1, 1, 30),
    "T": (31, 4, 4, 4, 4, 4, 4),
    "U": (17, 17, 17, 17, 17, 17, 14),
    "V": (17, 17, 17, 17, 17, 10, 4),
    "W": (17, 17, 17, 21, 21, 27, 17),
    "X": (17, 17, 10, 4, 10, 17, 17),
    "Y": (17, 17, 10, 4, 4, 4, 4),
    "Z": (31, 1, 2, 4, 8, 16, 31),
    "a": (0, 0, 14, 1, 15, 17, 15),
    "b": (16, 16, 22, 25, 17, 17, 30),
    "c": (0, 0, 14, 16, 16, 17, 14),
    "d": (1, 1, 13, 19, 17, 17, 15),
    "e": (0, 0, 14, 17, 31, 16, 14),
    "f": (6, 9, 8, 28, 8, 8, 8),
    "g": (0, 15, 17, 17, 15, 1, 14),
    "h": (16, 16, 22, 25, 17, 17, 17),
    "i": (4, 0, 12, 4, 4, 4, 14),
    "j": (2, 0, 6, 2, 2, 18, 12),
    "k": (16, 16, 18, 20, 24, 20, 18),
    "l": (12, 4, 4, 4, 4, 4, 14),
    "m": (0, 0, 26, 21, 21, 17, 17),
    "n": (0, 0, 22, 25, 17, 17, 17),
    "o": (0, 0, 14, 17, 17, 17, 14),
    "p": (0, 0, 30, 17, 30, 16, 16),
    "q": (0, 0, 13, 19, 15, 1, 1),
    "r": (0, 0, 22, 25, 16, 16, 16),
    "s": (0, 0, 14, 16, 14, 1, 30),
    "t": (8, 8, 28, 8, 8, 9, 6),
    "u": (0, 0, 17, 17, 17, 19, 13),
    "v": (0, 0, 17, 17, 17, 10, 4),
    "w": (0, 0, 17, 17, 21, 21, 10),
    "x": (0, 0, 17, 10, 4, 10, 17),
    "y": (0, 0, 17, 17, 15, 1, 14),
    "z": (0, 0, 31, 2, 4, 8, 31),
}


def is_enabled() -> bool:
    return _enabled


def toggle() -> bool:
    global _enabled, _last_frame_end, _panel_tick, _last_spike
    _enabled = not _enabled
    _last_frame_end = 0.0
    _panel_tick = 0
    _last_spike = None
    _history.clear()
    print(f"[Debug] F3 HUD {'ON' if _enabled else 'OFF'}", file=sys.stderr)
    return _enabled


def set_enabled(flag: bool) -> None:
    global _enabled, _last_frame_end, _panel_tick, _last_spike
    _enabled = bool(flag)
    _last_frame_end = 0.0
    _panel_tick = 0
    _last_spike = None
    _history.clear()


def begin_render() -> None:
    """Call at the start of ``Graphics.update()`` rendering work."""
    global _render_start, _logic_ms
    if not _enabled:
        return
    now = time.perf_counter()
    _render_start = now
    if _last_frame_end > 0.0:
        _logic_ms = max(0.0, (now - _last_frame_end) * 1000.0)


def end_present() -> None:
    """Call right after ``SDL_RenderPresent`` + frame pacing finishes."""
    global _last_frame_end, _wait_ms, _total_ms, _last_spike
    if not _enabled:
        return
    now = time.perf_counter()
    if _render_end > 0.0:
        _wait_ms = max(0.0, (now - _render_end) * 1000.0)
    if _last_frame_end > 0.0:
        _total_ms = max(0.0, (now - _last_frame_end) * 1000.0)
        _history.append((_total_ms, _logic_ms, _render_ms))
        if _logic_ms + _render_ms >= 25.0 or _total_ms >= 30.0:
            _last_spike = (now, _total_ms, _logic_ms, _render_ms)
    _last_frame_end = now


def _collect_lines() -> list[tuple[str, tuple[int, int, int]]]:
    """Gather F3 telemetry lines with RGB colors."""
    from engine import mods
    from engine.core import _state
    from engine.core.graphics import Graphics
    from engine.core.renderables import Sprite, Tilemap, Viewport, Window
    from engine.mods.runtime import get_map_zoom, is_turbo_active
    from engine.ruby import g

    if _history:
        avg_ms = sum(h[0] for h in _history) / len(_history)
        fps = 1000.0 / avg_ms if avg_ms > 0.0 else 0.0
        max_ms = max(h[0] for h in _history)
        avg_logic = sum(h[1] for h in _history) / len(_history)
        avg_render = sum(h[2] for h in _history) / len(_history)
    else:
        avg_ms = _total_ms
        fps = 0.0
        max_ms = 0.0
        avg_logic = _logic_ms
        avg_render = _render_ms

    fps_col = (120, 255, 140) if fps >= 55.0 else ((255, 220, 90) if fps >= 35.0 else (255, 100, 100))

    # Scene / Map / Player
    scene_name = "?"
    try:
        sns = getattr(_state, "_shared_ns", None)
        sm = sns.get("SceneManager") if isinstance(sns, dict) else None
        if sm is not None:
            sc = sm.scene()
            if sc is not None:
                scene_name = type(sc).__name__
    except Exception:
        pass

    map_id = 0
    px = py = 0
    ev_count = 0
    gm = getattr(g, "game_map", None)
    if gm is not None:
        map_id = int(getattr(gm, "_map_id", 0) or 0)
        evs = getattr(gm, "_events", None)
        if evs is not None:
            ev_count = len(evs)
    gp = getattr(g, "game_player", None)
    if gp is not None:
        px = int(getattr(gp, "_x", 0) or 0)
        py = int(getattr(gp, "_y", 0) or 0)

    # Active renderables breakdown
    n_spr = n_win = n_vp = n_tm = 0
    active_n = 0
    for e in _state._elements:
        if getattr(e, "_disposed", False):
            continue
        active_n += 1
        if isinstance(e, Sprite):
            n_spr += 1
        elif isinstance(e, Window):
            n_win += 1
        elif isinstance(e, Viewport):
            n_vp += 1
        elif isinstance(e, Tilemap):
            n_tm += 1

    active_mods = ", ".join(mods.active_mods()) or "vanilla"
    lines: list[tuple[str, tuple[int, int, int]]] = [
        (
            f"SnakeOil F3 | FPS {fps:5.1f} | {avg_ms:4.1f}ms (max {max_ms:4.1f}ms)",
            fps_col,
        ),
        (
            f"Work: Logic {avg_logic:4.1f}ms | Render {avg_render:4.1f}ms | Wait {_wait_ms:4.1f}ms",
            (225, 235, 245),
        ),
        (
            f"Scene: {scene_name} | Map {map_id} ({px},{py}) Ev:{ev_count} | F:{_state._frame_count}",
            (215, 230, 255),
        ),
        (
            f"Elems: {active_n} (Spr:{n_spr} Win:{n_win} Vp:{n_vp} Tm:{n_tm}) | Zoom:{get_map_zoom():.2f}x | Turbo:{'ON' if is_turbo_active() else 'OFF'}",
            (205, 215, 225),
        ),
        (
            f"Mods: {active_mods}",
            (180, 200, 215),
        ),
    ]
    if _last_spike is not None and (time.perf_counter() - _last_spike[0]) < 8.0:
        _, st, sl, sr = _last_spike
        culprit = "LOGIC" if sl >= sr else "RENDER"
        lines.append(
            (
                f"Spike ({culprit}): {st:5.1f}ms (L:{sl:4.1f} R:{sr:4.1f})",
                (255, 140, 110),
            )
        )
    return lines


def _rebuild_panel_texture(
    sdlr: Any, lines: list[tuple[str, tuple[int, int, int]]], scale: int
) -> None:
    """Rasterize the F3 text block into a cached ARGB8888 texture."""
    global _panel_tex, _panel_w, _panel_h, _panel_renderer_id
    rid = int(ctypes.cast(sdlr, ctypes.c_void_p).value or 0)
    if _panel_tex is not None:
        sdl2.SDL_DestroyTexture(_panel_tex)
        _panel_tex = None

    max_chars = max((len(t) for t, _ in lines), default=1)
    pad_x = 8
    pad_y = 6
    char_w = 6 * scale
    line_h = 9 * scale
    w = max(240, max_chars * char_w + pad_x * 2)
    h = len(lines) * line_h + pad_y * 2

    surf = sdl2.SDL_CreateRGBSurfaceWithFormat(0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888)
    if not surf:
        return
    try:
        s = surf.contents
        pitch = int(s.pitch)
        buf = bytearray(h * pitch)
        # Translucent dark charcoal backdrop (BGRA in little-endian ARGB8888)
        bg = bytes((18, 14, 12, 185))
        row_bg = bg * w
        for y in range(h):
            ro = y * pitch
            buf[ro : ro + w * 4] = row_bg

        # Draw each glyph with 1px drop shadow
        for li, (text, (r, g_c, b)) in enumerate(lines):
            base_y = pad_y + li * line_h
            for ci, ch in enumerate(text):
                glyph = _FONT_5X7.get(ch) or _FONT_5X7.get(ch.upper())
                if glyph is None:
                    continue
                base_x = pad_x + ci * char_w
                for gy, mask in enumerate(glyph):
                    if not mask:
                        continue
                    for gx in range(5):
                        if not (mask & (1 << (4 - gx))):
                            continue
                        px0 = base_x + gx * scale
                        py0 = base_y + gy * scale
                        # Drop shadow (+1, +1)
                        sy0 = py0 + 1
                        sx0 = px0 + 1
                        for dy in range(scale):
                            yy = sy0 + dy
                            if 0 <= yy < h:
                                ro = yy * pitch
                                for dx in range(scale):
                                    xx = sx0 + dx
                                    if 0 <= xx < w:
                                        o = ro + xx * 4
                                        buf[o] = 0
                                        buf[o + 1] = 0
                                        buf[o + 2] = 0
                                        buf[o + 3] = 230
                        # Foreground pixel
                        for dy in range(scale):
                            yy = py0 + dy
                            if 0 <= yy < h:
                                ro = yy * pitch
                                for dx in range(scale):
                                    xx = px0 + dx
                                    if 0 <= xx < w:
                                        o = ro + xx * 4
                                        buf[o] = b
                                        buf[o + 1] = g_c
                                        buf[o + 2] = r
                                        buf[o + 3] = 255

        ctypes.memmove(s.pixels, bytes(buf), len(buf))
        tex = sdl2.SDL_CreateTextureFromSurface(sdlr, surf)
        if tex:
            sdl2.SDL_SetTextureBlendMode(tex, sdl2.SDL_BLENDMODE_BLEND)
            _panel_tex = tex
            _panel_w = w
            _panel_h = h
            _panel_renderer_id = rid
    finally:
        sdl2.SDL_FreeSurface(surf)


def end_render_and_draw(sdlr: Any) -> None:
    """Record render end time and draw the F3 HUD + frametime sparkline on ``sdlr``."""
    global _render_end, _render_ms, _panel_tick
    if not _enabled:
        return

    now = time.perf_counter()
    _render_end = now
    if _render_start > 0.0:
        _render_ms = max(0.0, (now - _render_start) * 1000.0)

    # Save/reset clip & scale so HUD renders crisply in physical output pixels
    sdl2.SDL_RenderSetClipRect(sdlr, None)
    prev_sx = ctypes.c_float(1.0)
    prev_sy = ctypes.c_float(1.0)
    sdl2.SDL_RenderGetScale(sdlr, ctypes.byref(prev_sx), ctypes.byref(prev_sy))
    sdl2.SDL_RenderSetScale(sdlr, 1.0, 1.0)
    try:
        out_w = ctypes.c_int(640)
        out_h = ctypes.c_int(480)
        sdl2.SDL_GetRendererOutputSize(sdlr, ctypes.byref(out_w), ctypes.byref(out_h))
        scale = 2 if out_w.value >= 960 else 1

        rid = int(ctypes.cast(sdlr, ctypes.c_void_p).value or 0)
        if _panel_tex is None or _panel_renderer_id != rid or (_panel_tick % 6) == 0:
            _rebuild_panel_texture(sdlr, _collect_lines(), scale)
        _panel_tick += 1

        margin = 6 * scale
        if _panel_tex is not None:
            sdl2.SDL_RenderCopy(
                sdlr, _panel_tex, None, sdl2.SDL_Rect(margin, margin, _panel_w, _panel_h)
            )

        # Frametime sparkline directly below text panel (90 frames, 0..50ms)
        bar_w = 2 * scale
        graph_w = _HISTORY_LEN * bar_w + 4
        graph_h = 34 * scale
        gx = margin
        gy = margin + (_panel_h + 2 * scale if _panel_tex is not None else 0)

        sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
        sdl2.SDL_SetRenderDrawColor(sdlr, 12, 14, 18, 185)
        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(gx, gy, graph_w, graph_h))

        # 16.67ms (60 FPS) guide line
        y_60 = gy + graph_h - int((16.67 / 50.0) * (graph_h - 4)) - 2
        sdl2.SDL_SetRenderDrawColor(sdlr, 120, 220, 140, 95)
        sdl2.SDL_RenderDrawLine(sdlr, gx + 2, y_60, gx + graph_w - 2, y_60)

        # Draw each frame bar (render portion brighter at bottom, logic above)
        for i, (tot_ms, log_ms, ren_ms) in enumerate(_history):
            work_ms = min(50.0, log_ms + ren_ms)
            tot_h = max(1, int((min(50.0, tot_ms) / 50.0) * (graph_h - 4)))
            work_h = max(1, int((work_ms / 50.0) * (graph_h - 4)))
            ren_h = max(0, int((min(50.0, ren_ms) / 50.0) * (graph_h - 4)))
            bx = gx + 2 + i * bar_w

            # Faint total-frame bar (including wait/vsync)
            sdl2.SDL_SetRenderDrawColor(sdlr, 80, 95, 115, 110)
            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(bx, gy + graph_h - 2 - tot_h, max(1, bar_w - 1), tot_h))

            # Active work bar (Logic + Render) color-coded by budget
            if work_ms <= 12.0:
                col = (95, 230, 125, 220)
            elif work_ms <= 24.0:
                col = (245, 210, 80, 230)
            else:
                col = (255, 85, 85, 240)
            sdl2.SDL_SetRenderDrawColor(sdlr, *col)
            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(bx, gy + graph_h - 2 - work_h, max(1, bar_w - 1), work_h))

            # Render portion highlight (cyan-blue at base)
            if ren_h > 0:
                sdl2.SDL_SetRenderDrawColor(sdlr, 90, 195, 255, 235)
                sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(bx, gy + graph_h - 2 - ren_h, max(1, bar_w - 1), ren_h))
    finally:
        sdl2.SDL_RenderSetScale(sdlr, prev_sx.value, prev_sy.value)

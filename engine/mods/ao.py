"""`ao` mod — Soft wall/ceiling ambient occlusion & abyss drop-off bevels.

Runs once during `Tilemap` GPU chunk baking (zero per-frame runtime cost).
Adds:
1. Soft multi-step contact shadow at the base of `A3`/`A4` wall faces where
   they meet walkable floor below.
2. Subtle eave/overhang shading along `A4` ceiling edges.
3. Stepped dark bevel/lip where walkable floor meets black abyss/void tiles
   (e.g. Shift-painted chasms like Map 122) when no cliff stamp covers the edge.
"""

from __future__ import annotations

import ctypes
from typing import Any

import sdl2


def _detect_dark_a5_tiles(a5_bmp: Any) -> set[int]:
    """Return the set of `TileA5` tile IDs (`1536..1663`) that are solid near-black void."""
    dark_ids: set[int] = set()
    if a5_bmp is None or a5_bmp.disposed() or not a5_bmp._sdl_surface:
        return dark_ids
    conv = sdl2.SDL_ConvertSurfaceFormat(
        a5_bmp._sdl_surface, sdl2.SDL_PIXELFORMAT_ARGB8888, 0
    )
    if not conv:
        return dark_ids
    try:
        s = conv.contents
        w, h, pitch = int(s.w), int(s.h), int(s.pitch)
        raw = ctypes.string_at(s.pixels, h * pitch)
        for sub in range(128):
            tx0 = (sub % 8) * 32
            ty0 = (sub // 8) * 32
            if tx0 + 32 > w or ty0 + 32 > h:
                continue
            max_ch = 0
            min_a = 255
            for y in range(ty0, ty0 + 32, 4):
                ro = y * pitch
                for x in range(tx0, tx0 + 32, 4):
                    p = ro + x * 4
                    b, g_v, r, a = raw[p], raw[p + 1], raw[p + 2], raw[p + 3]
                    if a < min_a:
                        min_a = a
                    m = r if r > g_v else g_v
                    if b > m:
                        m = b
                    if m > max_ch:
                        max_ch = m
            if min_a >= 250 and max_ch <= 16:
                dark_ids.add(1536 + sub)
    finally:
        sdl2.SDL_FreeSurface(conv)
    return dark_ids


def _is_wall_face_tid(tid: int) -> bool:
    """True if *tid* is an `A3` building wall or `A4` odd-row dungeon/interior wall face."""
    if 4352 <= tid < 5888:
        return True
    if 5888 <= tid < 8192:
        k = (tid - 5888) // 48
        return (k // 8) % 2 == 1
    return False


def _is_ceiling_tid(tid: int) -> bool:
    """True if *tid* is an `A4` even-row ceiling / wall-top autotile."""
    if 5888 <= tid < 8192:
        k = (tid - 5888) // 48
        return (k // 8) % 2 == 0
    return False


def bake_chunk_ao(
    sdlr: Any,
    md: Any,
    flags_data: list[int],
    a5_bmp: Any,
    cx0: int,
    cy0: int,
    cw_t: int,
    ch_t: int,
    bake_blend: Any,
) -> None:
    """Render soft ambient occlusion gradients onto the currently bound lower chunk target."""
    mw, mh, mz = md.xsize, md.ysize, md.zsize
    dark_a5 = _detect_dark_a5_tiles(a5_bmp)
    sdl2.SDL_SetRenderDrawBlendMode(sdlr, bake_blend)

    def _cell_info(tx: int, ty: int) -> tuple[bool, bool, bool, int]:
        """Return `(is_void, is_wall, is_ceiling, z2_tid)` for map cell `(tx, ty)`."""
        if tx < 0 or tx >= mw or ty < 0 or ty >= mh:
            return (False, False, False, 0)
        t0 = md[tx, ty, 0]
        t1 = md[tx, ty, 1] if mz >= 2 else 0
        t2 = md[tx, ty, 2] if mz >= 3 else 0
        if (t0 == 0 and t1 == 0 and t2 == 0) or (t0 in dark_a5 and t1 == 0 and t2 == 0):
            return (True, False, False, t2)
        is_w = _is_wall_face_tid(t0) or _is_wall_face_tid(t1)
        is_c = (not is_w) and (_is_ceiling_tid(t0) or _is_ceiling_tid(t1))
        return (False, is_w, is_c, t2)

    for ty in range(cy0, cy0 + ch_t):
        dy = (ty - cy0) * 32
        for tx in range(cx0, cx0 + cw_t):
            is_void, is_wall, is_ceil, t2 = _cell_info(tx, ty)
            if is_void or is_ceil:
                continue
            dx = (tx - cx0) * 32

            n_void, n_wall, n_ceil, _ = _cell_info(tx, ty - 1)
            s_void, s_wall, s_ceil, _ = _cell_info(tx, ty + 1)
            w_void, w_wall, w_ceil, _ = _cell_info(tx - 1, ty)
            e_void, e_wall, e_ceil, _ = _cell_info(tx + 1, ty)

            if is_wall:
                # Subtle eave shadow at top of wall face right under ceiling lip
                if n_ceil:
                    for off_y, h_px, alpha in ((0, 2, 44), (2, 2, 22), (4, 2, 10)):
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + off_y, 32, h_px))
                continue

            # --- Walkable / Floor Tile ---
            # 1. Wall-base contact shadow from wall face (or ceiling) directly North
            if n_wall or n_ceil:
                bands = (
                    ((0, 2, 56), (2, 3, 36), (5, 4, 18), (9, 4, 8))
                    if n_wall
                    else ((0, 2, 38), (2, 3, 20), (5, 3, 8))
                )
                for off_y, h_px, alpha in bands:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + off_y, 32, h_px))

            # 2. Subtle side contact shadow next to walls/ceilings (West, East, South)
            if w_wall or w_ceil:
                for off_x, w_px, alpha in ((0, 2, 36), (2, 2, 18), (4, 2, 8)):
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + off_x, dy, w_px, 32))
            if e_wall or e_ceil:
                for off_x, w_px, alpha in ((30, 2, 36), (28, 2, 18), (26, 2, 8)):
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + off_x, dy, w_px, 32))
            if s_ceil:
                for off_y, h_px, alpha in ((30, 2, 34), (28, 2, 16), (26, 2, 7)):
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + off_y, 32, h_px))

            # 3. Abyss / Void drop-off lip (softens sharp Shift-painted pit edges when t2 == 0)
            if t2 == 0:
                lip_bands = ((0, 2, 130), (2, 3, 78), (5, 3, 38), (8, 3, 15))
                if n_void:
                    for off, sz, alpha in lip_bands:
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + off, 32, sz))
                if s_void:
                    for off, sz, alpha in lip_bands:
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(dx, dy + 32 - off - sz, 32, sz)
                        )
                if w_void:
                    for off, sz, alpha in lip_bands:
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + off, dy, sz, 32))
                if e_void:
                    for off, sz, alpha in lip_bands:
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, alpha)
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(dx + 32 - off - sz, dy, sz, 32)
                        )
                # Outer convex corner chamfer into void
                if n_void and w_void:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 140)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy, 5, 5))
                if n_void and e_void:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 140)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 27, dy, 5, 5))
                if s_void and w_void:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 140)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + 27, 5, 5))
                if s_void and e_void:
                    sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 140)
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 27, dy + 27, 5, 5))

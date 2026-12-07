"""RGSS3 ``Tilemap``: GPU-prebaked 64x64 chunks, autotiles, shadows, skirts, and star layer."""

from __future__ import annotations

from ctypes import byref as _byref
from typing import Any

import sdl2

from .base import Renderable
from .viewport import Viewport


class _TilemapUpperLayer(Renderable):
    """Companion renderable at ``z = 200`` that draws star-priority (`0x0010`) overhead tiles."""

    def __init__(self, owner: Tilemap, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self._owner = owner
        self._rgss_z = 200

    def render(self, renderer: Any) -> None:
        owner = self._owner
        if owner is None or owner._rgss_disposed or not owner._rgss_visible:
            return
        self._rgss_viewport = owner._rgss_viewport
        owner._render_pass(renderer, upper=True)


class Tilemap(Renderable):
    """RGSS3 ``Tilemap`` with GPU-prebaked full-map chunks, layer-3 shadows,
    table-counter skirts (`0x0080`), overhead star tiles (`0x0010` at `z=200`),
    and `flash_data` overlays.
    """

    _RGSS_PROPS: frozenset[str] = Renderable._RGSS_PROPS | frozenset({
        "bitmaps", "map_data", "flash_data", "flags",
    })
    _CHUNK_TILES = 64  # 64x64 tiles = 2048x2048 px per GPU texture chunk

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        from engine.ruby.array import Array

        self._rgss_bitmaps = Array([None] * 9)
        self._rgss_map_data = None
        self._rgss_flash_data = None
        self._rgss_flags = None
        self._upper_layer = _TilemapUpperLayer(self, viewport)
        self._baked_key: tuple | None = None
        # _baked_frames[anim_idx] = (lower_chunks, upper_chunks)
        # where each list contains (chunk_px_x, chunk_px_y, cw_px, ch_px, sdl_tex_or_None)
        self._baked_frames: list[tuple[list[tuple[int, int, int, int, Any]], list[tuple[int, int, int, int, Any]]]] = []

    def dispose(self) -> None:
        self._free_baked()
        if getattr(self, "_upper_layer", None) is not None:
            self._upper_layer.dispose()
        super().dispose()

    def _free_baked(self) -> None:
        for lower_list, upper_list in getattr(self, "_baked_frames", ()):
            for *_, tex in lower_list:
                if tex is not None:
                    sdl2.SDL_DestroyTexture(tex)
            for *_, tex in upper_list:
                if tex is not None:
                    sdl2.SDL_DestroyTexture(tex)
        self._baked_frames = []
        self._baked_key = None

    _FLOOR_AUTOTILE = (
        ((2, 4), (1, 4), (2, 3), (1, 3)), ((2, 0), (1, 4), (2, 3), (1, 3)),
        ((2, 4), (3, 0), (2, 3), (1, 3)), ((2, 0), (3, 0), (2, 3), (1, 3)),
        ((2, 4), (1, 4), (2, 3), (3, 1)), ((2, 0), (1, 4), (2, 3), (3, 1)),
        ((2, 4), (3, 0), (2, 3), (3, 1)), ((2, 0), (3, 0), (2, 3), (3, 1)),
        ((2, 4), (1, 4), (2, 1), (1, 3)), ((2, 0), (1, 4), (2, 1), (1, 3)),
        ((2, 4), (3, 0), (2, 1), (1, 3)), ((2, 0), (3, 0), (2, 1), (1, 3)),
        ((2, 4), (1, 4), (2, 1), (3, 1)), ((2, 0), (1, 4), (2, 1), (3, 1)),
        ((2, 4), (3, 0), (2, 1), (3, 1)), ((2, 0), (3, 0), (2, 1), (3, 1)),
        ((0, 4), (1, 4), (0, 3), (1, 3)), ((0, 4), (3, 0), (0, 3), (1, 3)),
        ((0, 4), (1, 4), (0, 3), (3, 1)), ((0, 4), (3, 0), (0, 3), (3, 1)),
        ((2, 2), (1, 2), (2, 3), (1, 3)), ((2, 2), (1, 2), (2, 3), (3, 1)),
        ((2, 2), (1, 2), (2, 1), (1, 3)), ((2, 2), (1, 2), (2, 1), (3, 1)),
        ((2, 4), (3, 4), (2, 3), (3, 3)), ((2, 4), (3, 4), (2, 1), (3, 3)),
        ((2, 0), (3, 4), (2, 3), (3, 3)), ((2, 0), (3, 4), (2, 1), (3, 3)),
        ((2, 4), (1, 4), (2, 5), (1, 5)), ((2, 0), (1, 4), (2, 5), (1, 5)),
        ((2, 4), (3, 0), (2, 5), (1, 5)), ((2, 0), (3, 0), (2, 5), (1, 5)),
        ((0, 4), (3, 4), (0, 3), (3, 3)), ((2, 2), (1, 2), (2, 5), (1, 5)),
        ((0, 2), (1, 2), (0, 3), (1, 3)), ((0, 2), (1, 2), (0, 3), (3, 1)),
        ((2, 2), (3, 2), (2, 3), (3, 3)), ((2, 2), (3, 2), (2, 1), (3, 3)),
        ((2, 4), (3, 4), (2, 5), (3, 5)), ((2, 0), (3, 4), (2, 5), (3, 5)),
        ((0, 4), (1, 4), (0, 5), (1, 5)), ((0, 4), (3, 0), (0, 5), (1, 5)),
        ((0, 2), (3, 2), (0, 3), (3, 3)), ((0, 2), (1, 2), (0, 5), (1, 5)),
        ((0, 4), (3, 4), (0, 5), (3, 5)), ((2, 2), (3, 2), (2, 5), (3, 5)),
        ((0, 2), (3, 2), (0, 5), (3, 5)), ((0, 0), (1, 0), (0, 1), (1, 1)),
    )

    _WALL_AUTOTILE = (
        ((2, 2), (1, 2), (2, 1), (1, 1)), ((0, 2), (1, 2), (0, 1), (1, 1)),
        ((2, 0), (1, 0), (2, 1), (1, 1)), ((0, 0), (1, 0), (0, 1), (1, 1)),
        ((2, 2), (3, 2), (2, 1), (3, 1)), ((0, 2), (3, 2), (0, 1), (3, 1)),
        ((2, 0), (3, 0), (2, 1), (3, 1)), ((0, 0), (3, 0), (0, 1), (3, 1)),
        ((2, 2), (1, 2), (2, 3), (1, 3)), ((0, 2), (1, 2), (0, 3), (1, 3)),
        ((2, 0), (1, 0), (2, 3), (1, 3)), ((0, 0), (1, 0), (0, 3), (1, 3)),
        ((2, 2), (3, 2), (2, 3), (3, 3)), ((0, 2), (3, 2), (0, 3), (3, 3)),
        ((2, 0), (3, 0), (2, 3), (3, 3)), ((0, 0), (3, 0), (0, 3), (3, 3)),
    )

    _WATERFALL_AUTOTILE = (
        ((2, 0), (1, 0), (2, 1), (1, 1)),
        ((0, 0), (1, 0), (0, 1), (1, 1)),
        ((2, 0), (3, 0), (2, 1), (3, 1)),
        ((0, 0), (3, 0), (0, 1), (3, 1)),
    )

    def _compute_bake_key(self) -> tuple:
        from engine import mods

        md = self._rgss_map_data
        fl = self._rgss_flags
        bmps = tuple(
            (id(b), id(getattr(b, "_sdl_surface", None))) if b is not None else None
            for b in self._rgss_bitmaps[:9]
        )
        return (
            id(md),
            getattr(md, "_version", 0),
            id(fl),
            getattr(fl, "_version", 0),
            bmps,
            mods.enabled("ao"),
        )

    def _ensure_baked(self, renderer: Any) -> None:
        key = self._compute_bake_key()
        if self._baked_key == key and self._baked_frames:
            return
        self._free_baked()
        md = self._rgss_map_data
        if md is None or md.xsize <= 0 or md.ysize <= 0:
            return

        mw, mh, mz = md.xsize, md.ysize, md.zsize
        flags_data = self._rgss_flags.data if self._rgss_flags is not None else []
        flags_len = len(flags_data)

        # Detect whether the map contains any animated A1 tiles (2048..2815 except kinds 2,3)
        has_anim = False
        for tid in md.data[: mw * mh * min(3, mz)]:
            if 2048 <= tid < 2816:
                k = (tid - 2048) // 48
                if k not in (2, 3):
                    has_anim = True
                    break

        sdlr = renderer.sdlrenderer
        prev_target = sdl2.SDL_GetRenderTarget(sdlr)
        prev_clip_enabled = sdl2.SDL_RenderIsClipEnabled(sdlr)
        prev_clip = sdl2.SDL_Rect()
        if prev_clip_enabled:
            sdl2.SDL_RenderGetClipRect(sdlr, _byref(prev_clip))
            sdl2.SDL_RenderSetClipRect(sdlr, None)

        bake_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_SRC_ALPHA,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
        )
        premult_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,
            sdl2.SDL_BLENDOPERATION_ADD,
        )

        # Prepare sheet textures with bake_blend
        sheet_tex: list[Any] = [None] * 9
        for i in range(min(9, len(self._rgss_bitmaps))):
            bmp = self._rgss_bitmaps[i]
            if bmp is not None and not bmp.disposed():
                t = bmp.get_texture(renderer)
                if t is not None:
                    sdl2.SDL_SetTextureAlphaMod(t.tx, 255)
                    sdl2.SDL_SetTextureBlendMode(t.tx, bake_blend)
                    sheet_tex[i] = t.tx

        def _draw_single_tile(tid: int, dx: int, dy: int, anim_f: int, ty_map: int, tx_map: int, z_layer: int) -> None:
            if tid < 2048:
                s_idx, sx, sy = self._resolve_normal_tile(tid)
                if 0 <= s_idx < 9 and sheet_tex[s_idx] is not None:
                    src_r = sdl2.SDL_Rect(sx, sy, 32, 32)
                    dst_r = sdl2.SDL_Rect(dx, dy, 32, 32)
                    sdl2.SDL_RenderCopy(sdlr, sheet_tex[s_idx], src_r, dst_r)
            else:
                s_idx, bx, by, tbl, pat = self._resolve_autotile(tid, anim_f)
                if 0 <= s_idx < 9 and sheet_tex[s_idx] is not None:
                    tx_ptr = sheet_tex[s_idx]
                    q = tbl[pat % len(tbl)]
                    # RGSS3 table-counter (0x0080) bottom edge: shift bottom quarters
                    # down 8px into the floor tile below and bridge the 8px gap with
                    # row 4 tabletop surface. Skip the overhang when the tile below
                    # is another table or an A3/A4 wall/ceiling tile so tables don't
                    # bleed into solid walls.
                    is_table_edge = False
                    if (
                        s_idx == 1
                        and tid < flags_len
                        and (flags_data[tid] & 0x0080) != 0
                        and q[2][1] == 5
                    ):
                        below_blocks = False
                        if ty_map + 1 < mh:
                            btid = md[tx_map, ty_map + 1, z_layer]
                            if btid > 0 and btid < flags_len and (flags_data[btid] & 0x0080) != 0:
                                below_blocks = True
                            btid0 = md[tx_map, ty_map + 1, 0]
                            if 4352 <= btid0 < 8192:
                                below_blocks = True
                        is_table_edge = not below_blocks

                    for qi, (ox_q, oy_q) in enumerate(((0, 0), (16, 0), (0, 16), (16, 16))):
                        if is_table_edge and qi >= 2:
                            # 8px bridge from row 4 (same column preserves left/right borders)
                            src_mid = sdl2.SDL_Rect(bx + q[qi][0] * 16, by + 4 * 16 + 8, 16, 8)
                            dst_mid = sdl2.SDL_Rect(dx + ox_q, dy + 16, 16, 8)
                            sdl2.SDL_RenderCopy(sdlr, tx_ptr, src_mid, dst_mid)
                            # Single copy of row 5 skirt/legs shifted down 8px (dy+24..dy+40)
                            src_bot = sdl2.SDL_Rect(bx + q[qi][0] * 16, by + 5 * 16, 16, 16)
                            dst_bot = sdl2.SDL_Rect(dx + ox_q, dy + 24, 16, 16)
                            sdl2.SDL_RenderCopy(sdlr, tx_ptr, src_bot, dst_bot)
                        else:
                            src_r = sdl2.SDL_Rect(bx + q[qi][0] * 16, by + q[qi][1] * 16, 16, 16)
                            dst_r = sdl2.SDL_Rect(dx + ox_q, dy + oy_q, 16, 16)
                            sdl2.SDL_RenderCopy(sdlr, tx_ptr, src_r, dst_r)

        ct = self._CHUNK_TILES
        num_frames = 3 if has_anim else 1
        try:
            for af in range(num_frames):
                lower_chunks: list[tuple[int, int, int, int, Any]] = []
                upper_chunks: list[tuple[int, int, int, int, Any]] = []
                for cy0 in range(0, mh, ct):
                    ch_t = min(ct, mh - cy0)
                    ch_px = ch_t * 32
                    for cx0 in range(0, mw, ct):
                        cw_t = min(ct, mw - cx0)
                        cw_px = cw_t * 32

                        # --- Bake Lower Chunk (z = 0) ---
                        l_tex = sdl2.SDL_CreateTexture(
                            sdlr,
                            sdl2.SDL_PIXELFORMAT_ARGB8888,
                            sdl2.SDL_TEXTUREACCESS_TARGET,
                            cw_px,
                            ch_px,
                        )
                        sdl2.SDL_SetRenderTarget(sdlr, l_tex)
                        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 0)
                        sdl2.SDL_RenderClear(sdlr)

                        has_upper = False
                        # Pass 1: z=0 and z=1 ground tiles (non-star)
                        for z_l in (0, 1):
                            if z_l >= mz:
                                continue
                            # Include 1 row above chunk top so table-counter 8px skirts cross chunk seams cleanly
                            ty_start = max(0, cy0 - 1)
                            for ty in range(ty_start, cy0 + ch_t):
                                dy = (ty - cy0) * 32
                                for tx in range(cx0, cx0 + cw_t):
                                    tid = md[tx, ty, z_l]
                                    if tid <= 0:
                                        continue
                                    is_star = tid < flags_len and (flags_data[tid] & 0x0010) != 0
                                    if is_star:
                                        if ty >= cy0:
                                            has_upper = True
                                        continue
                                    _draw_single_tile(tid, (tx - cx0) * 32, dy, af, ty, tx, z_l)

                        # Pass 2: Layer-3 shadows (soft +5px directional Dual-Kawase penumbra under --mods ao, else vanilla 16x16)
                        from engine import mods

                        if mods.enabled("ao"):
                            from engine.mods.ao import render_soft_shadows_and_ao

                            render_soft_shadows_and_ao(
                                sdlr, l_tex, md, cx0, cy0, cw_t, ch_t
                            )
                        elif mz >= 4:
                            sdl2.SDL_SetRenderDrawBlendMode(sdlr, bake_blend)
                            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 128)
                            for ty in range(cy0, cy0 + ch_t):
                                dy = (ty - cy0) * 32
                                for tx in range(cx0, cx0 + cw_t):
                                    sh_bits = md[tx, ty, 3] & 0x0F
                                    if sh_bits:
                                        dx = (tx - cx0) * 32
                                        if sh_bits & 1:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy, 16, 16))
                                        if sh_bits & 2:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 16, dy, 16, 16))
                                        if sh_bits & 4:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx, dy + 16, 16, 16))
                                        if sh_bits & 8:
                                            sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(dx + 16, dy + 16, 16, 16))

                        # Pass 3: z=2 upper B..E non-star tiles
                        if mz >= 3:
                            for ty in range(cy0, cy0 + ch_t):
                                dy = (ty - cy0) * 32
                                for tx in range(cx0, cx0 + cw_t):
                                    tid = md[tx, ty, 2]
                                    if tid <= 0:
                                        continue
                                    is_star = tid < flags_len and (flags_data[tid] & 0x0010) != 0
                                    if is_star:
                                        has_upper = True
                                        continue
                                    _draw_single_tile(tid, (tx - cx0) * 32, dy, af, ty, tx, 2)

                        sdl2.SDL_SetTextureBlendMode(l_tex, premult_blend)
                        lower_chunks.append((cx0 * 32, cy0 * 32, cw_px, ch_px, l_tex))

                        # --- Bake Upper / Overhead Chunk (z = 200) if any star tiles exist ---
                        if has_upper:
                            u_tex = sdl2.SDL_CreateTexture(
                                sdlr,
                                sdl2.SDL_PIXELFORMAT_ARGB8888,
                                sdl2.SDL_TEXTUREACCESS_TARGET,
                                cw_px,
                                ch_px,
                            )
                            sdl2.SDL_SetRenderTarget(sdlr, u_tex)
                            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 0)
                            sdl2.SDL_RenderClear(sdlr)
                            for z_l in range(min(3, mz)):
                                for ty in range(cy0, cy0 + ch_t):
                                    dy = (ty - cy0) * 32
                                    for tx in range(cx0, cx0 + cw_t):
                                        tid = md[tx, ty, z_l]
                                        if tid > 0 and tid < flags_len and (flags_data[tid] & 0x0010) != 0:
                                            _draw_single_tile(tid, (tx - cx0) * 32, dy, af, ty, tx, z_l)
                            sdl2.SDL_SetTextureBlendMode(u_tex, premult_blend)
                            upper_chunks.append((cx0 * 32, cy0 * 32, cw_px, ch_px, u_tex))

                self._baked_frames.append((lower_chunks, upper_chunks))
        finally:
            # Restore standard blend mode on cached bitmap textures
            for i in range(min(9, len(self._rgss_bitmaps))):
                bmp = self._rgss_bitmaps[i]
                if bmp is not None and not bmp.disposed() and bmp._cached_texture is not None:
                    sdl2.SDL_SetTextureBlendMode(bmp._cached_texture.tx, sdl2.SDL_BLENDMODE_BLEND)
            sdl2.SDL_SetRenderTarget(sdlr, prev_target)
            if prev_clip_enabled:
                sdl2.SDL_RenderSetClipRect(sdlr, prev_clip)

        self._baked_key = key

    def render(self, renderer: Any) -> None:
        self._render_pass(renderer, upper=False)

    def _render_pass(self, renderer: Any, upper: bool = False) -> None:
        if not self._rgss_visible or self._rgss_disposed or self._rgss_map_data is None:
            return
        md = self._rgss_map_data
        mw, mh = md.xsize, md.ysize
        if mw <= 0 or mh <= 0:
            return

        self._ensure_baked(renderer)
        if not self._baked_frames:
            return

        from ..graphics import Graphics

        # RGSS3 water animation ping-pongs 0 -> 1 -> 2 -> 1 every 16/30 frames
        step = (int(Graphics._props.get("frame_count", 0)) // 20) % 4
        anim_idx = (0, 1, 2, 1)[step] if len(self._baked_frames) > 1 else 0
        lower_chunks, upper_chunks = self._baked_frames[anim_idx]
        chunks = upper_chunks if upper else lower_chunks

        from engine.mods.runtime import get_map_zoom

        zoom = get_map_zoom()
        vp = self._rgss_viewport
        vx = int(vp._rgss_rect.x - vp._rgss_ox) if vp else 0
        vy = int(vp._rgss_rect.y - vp._rgss_oy) if vp else 0
        vw = int((vp._rgss_rect.width if vp else Graphics.width()) / zoom)
        vh = int((vp._rgss_rect.height if vp else Graphics.height()) / zoom)
        ox = int(self._rgss_ox)
        oy = int(self._rgss_oy)
        sdlr = renderer.sdlrenderer

        for cpx, cpy, cw_px, ch_px, tex in chunks:
            dx = vx + cpx - ox
            dy = vy + cpy - oy
            if dx + cw_px <= vx or dx >= vx + vw or dy + ch_px <= vy or dy >= vy + vh:
                # Check wrapped positions if map scrolls seamlessly
                pass
            dst_r = sdl2.SDL_Rect(dx, dy, cw_px, ch_px)
            if dx + cw_px > vx and dx < vx + vw and dy + ch_px > vy and dy < vy + vh:
                sdl2.SDL_RenderCopy(sdlr, tex, None, dst_r)

        # Render flash_data overlay on the lower pass if present
        if not upper and self._rgss_flash_data is not None:
            fd = self._rgss_flash_data
            alpha = int(64 + 64 * abs(((int(Graphics._props.get("frame_count", 0)) % 40) - 20) / 20.0))
            sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)
            start_tx = max(0, ox // 32)
            end_tx = min(fd.xsize, (ox + vw) // 32 + 2)
            start_ty = max(0, oy // 32)
            end_ty = min(fd.ysize, (oy + vh) // 32 + 2)
            for ty in range(start_ty, end_ty):
                dy = vy + ty * 32 - oy
                for tx in range(start_tx, end_tx):
                    val = fd[tx, ty]
                    if val > 0:
                        r = ((val >> 8) & 0xF) * 17
                        g_c = ((val >> 4) & 0xF) * 17
                        b = (val & 0xF) * 17
                        sdl2.SDL_SetRenderDrawColor(sdlr, r, g_c, b, alpha)
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(vx + tx * 32 - ox, dy, 32, 32)
                        )

    @staticmethod
    def _resolve_normal_tile(tid: int) -> tuple[int, int, int]:
        """Map a non-autotile RGSS3 tile ID (`B`..`E` or `A5`) to ``(sheet, sx, sy)``."""
        if 1 <= tid < 1024:
            sheet = 5 + tid // 256
            sx = (tid // 128 % 2 * 8 + tid % 8) * 32
            sy = (tid % 256 // 8 % 16) * 32
            return (sheet, sx, sy)
        if 1536 <= tid < 1664:
            sub = tid - 1536
            return (4, (sub % 8) * 32, (sub // 8) * 32)
        return (-1, 0, 0)

    @classmethod
    def _resolve_autotile(
        cls, tid: int, anim_frame: int = 0
    ) -> tuple[int, int, int, tuple, int]:
        """Map an RGSS3 autotile ID (`>= 2048`) to ``(sheet, bx, by, table, pattern)``."""
        kind, pat = divmod(tid - 2048, 48)
        if kind < 16:
            # A1 sheet (index 0): water, animated water, waterfalls
            if kind in (0, 1, 2, 3):
                # Animated water / deep water / lotus
                if kind == 0:
                    bx, by = anim_frame * 64, 0
                elif kind == 1:
                    bx, by = anim_frame * 64, 96
                elif kind == 2:
                    bx, by = 192, 0
                else:
                    bx, by = 192, 96
                return (0, bx, by, cls._FLOOR_AUTOTILE, pat)
            # Standard RGSS3 A1 layout (8-column editor palette order):
            # Row 0 right half (kinds 4..7):  (4,5)->(256,0)/(448,0), (6,7)->(256,96)/(448,96)
            # Row 1 left half  (kinds 8..11): (8,9)->(0,192)/(192,192), (10,11)->(0,288)/(192,288)
            # Row 1 right half (kinds 12..15):(12,13)->(256,192)/(448,192), (14,15)->(256,288)/(448,288)
            is_waterfall = (kind % 2) == 1
            a1_pos = (
                (256, 0), (448, 0),
                (256, 96), (448, 96),
                (0, 192), (192, 192),
                (0, 288), (192, 288),
                (256, 192), (448, 192),
                (256, 288), (448, 288),
            )
            bx, by = a1_pos[kind - 4]
            if is_waterfall:
                return (0, bx, by + (anim_frame % 3) * 32, cls._WATERFALL_AUTOTILE, pat)
            return (0, bx + anim_frame * 64, by, cls._FLOOR_AUTOTILE, pat)
        if kind < 48:
            # A2 sheet (index 1): 8x4 blocks of 64x96
            k = kind - 16
            return (1, (k % 8) * 64, (k // 8) * 96, cls._FLOOR_AUTOTILE, pat)
        if kind < 80:
            # A3 sheet (index 2): 8x4 blocks of 64x64 walls/roofs
            k = kind - 48
            return (2, (k % 8) * 64, (k // 8) * 64, cls._WALL_AUTOTILE, pat)
        if kind < 128:
            # A4 sheet (index 3): 8x6 blocks (even rows 64x96 ceiling, odd rows 64x64 wall)
            k = kind - 80
            col = k % 8
            row = k // 8
            bx = col * 64
            by = (row // 2) * 160 + (96 if row % 2 else 0)
            tbl = cls._WALL_AUTOTILE if (row % 2) else cls._FLOOR_AUTOTILE
            return (3, bx, by, tbl, pat)
        return (-1, 0, 0, cls._FLOOR_AUTOTILE, 0)



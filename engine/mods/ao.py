"""`ao` mod — Directional +5px extended & Dual-Kawase-softened shadow mask + wall-base AO.

When `--mods ao` is active, instead of drawing razor-sharp 16x16 blocky Layer-3
shadow rectangles, `Tilemap` bakes a padded shadow-mask texture per chunk:
1. Draws all RGSS3 Layer-3 shadow quads (`md[tx, ty, 3] & 0x0F`).
2. Directionally detects open cast edges (East / South / SE where a shadowed
   16x16 sub-quad borders an unshadowed sub-quad) and extends the shadow mask
   outward by 5 pixels, plus a subtle 5px south contact shadow at wall bases.
3. Blurs the extended mask on the GPU via a Dual Kawase downsample + upsample
   pass (~5px smooth penumbra), reinforces the wall-contact core so no light
   leaks between wall and shadow, clears unshadowed wall/ceiling casters so
   blur never bleeds backward onto walls, and multiplies `(1 - S)` onto the
   ground chunk while preserving chunk alpha.
"""

from __future__ import annotations

from typing import Any

import sdl2


def _is_wall_face_tid(tid: int) -> bool:
    """True if *tid* is an `A3` building wall or `A4` odd-row wall face."""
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


def render_soft_shadows_and_ao(
    sdlr: Any,
    l_tex: Any,
    md: Any,
    cx0: int,
    cy0: int,
    cw_t: int,
    ch_t: int,
) -> None:
    """Render directionally +5px extended & Dual-Kawase-blurred shadows + wall-base AO onto *l_tex*."""
    mw, mh, mz = md.xsize, md.ysize, md.zsize
    pad = 16  # 16px border padding around chunk so blur never clips at chunk seams
    pw = cw_t * 32 + pad * 2
    ph = ch_t * 32 + pad * 2
    hw, hh = max(1, (pw + 1) // 2), max(1, (ph + 1) // 2)

    mask_tex = sdl2.SDL_CreateTexture(
        sdlr, sdl2.SDL_PIXELFORMAT_ARGB8888, sdl2.SDL_TEXTUREACCESS_TARGET, pw, ph
    )
    half_tex = sdl2.SDL_CreateTexture(
        sdlr, sdl2.SDL_PIXELFORMAT_ARGB8888, sdl2.SDL_TEXTUREACCESS_TARGET, hw, hh
    )
    blur_tex = sdl2.SDL_CreateTexture(
        sdlr, sdl2.SDL_PIXELFORMAT_ARGB8888, sdl2.SDL_TEXTUREACCESS_TARGET, pw, ph
    )
    if not (mask_tex and half_tex and blur_tex):
        for t in (mask_tex, half_tex, blur_tex):
            if t:
                sdl2.SDL_DestroyTexture(t)
        return

    def _has_sh_sub(hx: int, hy: int) -> bool:
        """True if half-tile `(hx, hy)` (`16x16` grid) has its Layer-3 shadow bit set."""
        if mz < 4 or hx < 0 or hy < 0 or hx >= mw * 2 or hy >= mh * 2:
            return False
        tx, qx = hx >> 1, hx & 1
        ty, qy = hy >> 1, hy & 1
        bit = (1 if qx == 0 else 2) if qy == 0 else (4 if qx == 0 else 8)
        return (md[tx, ty, 3] & bit) != 0

    def _is_caster(tx: int, ty: int) -> bool:
        if tx < 0 or ty < 0 or tx >= mw or ty >= mh:
            return False
        t0 = md[tx, ty, 0]
        t1 = md[tx, ty, 1] if mz >= 2 else 0
        return (
            _is_wall_face_tid(t0)
            or _is_wall_face_tid(t1)
            or _is_ceiling_tid(t0)
            or _is_ceiling_tid(t1)
        )

    try:
        # --- Step 1: Build raw shadow + directional +5px extension + wall-base contact mask ---
        sdl2.SDL_SetRenderTarget(sdlr, mask_tex)
        sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_NONE)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
        sdl2.SDL_RenderClear(sdlr)

        # Intensity 128 = 50% darkening (matching RGSS3 shadow alpha 128)
        sh_val = 128
        ext_px = 5

        # Scan 1 tile beyond chunk bounds so shadows crossing chunk seams blur seamlessly
        ty0 = max(0, cy0 - 1)
        ty1 = min(mh, cy0 + ch_t + 1)
        tx0 = max(0, cx0 - 1)
        tx1 = min(mw, cx0 + cw_t + 1)

        # 1a. Subtle wall-base south contact strip (5px) where wall/ceiling meets floor below
        sdl2.SDL_SetRenderDrawColor(sdlr, 68, 68, 68, 255)
        for ty in range(ty0, ty1):
            for tx in range(tx0, tx1):
                if not _is_caster(tx, ty) and _is_caster(tx, ty - 1):
                    px = pad + (tx - cx0) * 32
                    py = pad + (ty - cy0) * 32
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(px, py, 32, ext_px))

        # 1b. Layer-3 shadow sub-quads + directional +5px outward extension on open cast edges
        if mz >= 4:
            sdl2.SDL_SetRenderDrawColor(sdlr, sh_val, sh_val, sh_val, 255)
            for hy in range(ty0 * 2, ty1 * 2):
                py = pad + (hy - cy0 * 2) * 16
                for hx in range(tx0 * 2, tx1 * 2):
                    if not _has_sh_sub(hx, hy):
                        continue
                    px = pad + (hx - cx0 * 2) * 16
                    # Core 16x16 shadow quad
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(px, py, 16, 16))
                    open_e = not _has_sh_sub(hx + 1, hy)
                    open_s = not _has_sh_sub(hx, hy + 1)
                    # Extend +5px East if East neighbor is unshadowed (and not a wall caster)
                    if open_e and not _is_caster((hx + 1) >> 1, hy >> 1):
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(px + 16, py, ext_px, 16)
                        )
                    # Extend +5px South if South neighbor is unshadowed (and not a wall caster)
                    if open_s and not _is_caster(hx >> 1, (hy + 1) >> 1):
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(px, py + 16, 16, ext_px)
                        )
                    if (
                        open_e
                        and open_s
                        and not _is_caster((hx + 1) >> 1, (hy + 1) >> 1)
                    ):
                        sdl2.SDL_RenderFillRect(
                            sdlr, sdl2.SDL_Rect(px + 16, py + 16, ext_px, ext_px)
                        )

        # --- Step 2: Dual Kawase Downsample + Upsample (~5px smooth penumbra) ---
        sdl2.SDL_SetTextureScaleMode(mask_tex, sdl2.SDL_ScaleModeLinear)
        sdl2.SDL_SetTextureBlendMode(mask_tex, sdl2.SDL_BLENDMODE_ADD)
        sdl2.SDL_SetRenderTarget(sdlr, half_tex)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
        sdl2.SDL_RenderClear(sdlr)
        fw, fh = float(hw), float(hh)
        sdl2.SDL_SetTextureColorMod(mask_tex, 128, 128, 128)
        sdl2.SDL_RenderCopyF(sdlr, mask_tex, None, sdl2.SDL_FRect(0.0, 0.0, fw, fh))
        sdl2.SDL_SetTextureColorMod(mask_tex, 32, 32, 32)
        for ox, oy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
            sdl2.SDL_RenderCopyF(sdlr, mask_tex, None, sdl2.SDL_FRect(ox, oy, fw, fh))

        sdl2.SDL_SetTextureScaleMode(half_tex, sdl2.SDL_ScaleModeLinear)
        sdl2.SDL_SetTextureBlendMode(half_tex, sdl2.SDL_BLENDMODE_ADD)
        sdl2.SDL_SetRenderTarget(sdlr, blur_tex)
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
        sdl2.SDL_RenderClear(sdlr)
        fw2, fh2 = float(pw), float(ph)
        sdl2.SDL_SetTextureColorMod(half_tex, 21, 21, 21)
        for ox, oy in ((-1.0, 0.0), (1.0, 0.0), (0.0, -1.0), (0.0, 1.0)):
            sdl2.SDL_RenderCopyF(sdlr, half_tex, None, sdl2.SDL_FRect(ox, oy, fw2, fh2))
        sdl2.SDL_SetTextureColorMod(half_tex, 43, 43, 43)
        for ox, oy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
            sdl2.SDL_RenderCopyF(sdlr, half_tex, None, sdl2.SDL_FRect(ox, oy, fw2, fh2))

        # --- Step 3: Keep wall-contact edge crisp & prevent backward bleed onto unshadowed walls ---
        sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_NONE)
        if mz >= 4:
            # Reinforce the flush 4px strip where a shadow touches its West/North caster
            sdl2.SDL_SetRenderDrawColor(sdlr, sh_val, sh_val, sh_val, 255)
            for hy in range(ty0 * 2, ty1 * 2):
                py = pad + (hy - cy0 * 2) * 16
                for hx in range(tx0 * 2, tx1 * 2):
                    if not _has_sh_sub(hx, hy):
                        continue
                    px = pad + (hx - cx0 * 2) * 16
                    if not _has_sh_sub(hx - 1, hy):
                        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(px, py, 6, 16))
                    if not _has_sh_sub(hx, hy - 1):
                        sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(px, py, 16, 6))

        # Clear blur bleed on unshadowed wall/ceiling caster tiles
        sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
        for ty in range(ty0, ty1):
            for tx in range(tx0, tx1):
                sh_cell = (md[tx, ty, 3] & 0x0F) if mz >= 4 else 0
                if sh_cell == 0 and _is_caster(tx, ty):
                    px = pad + (tx - cx0) * 32
                    py = pad + (ty - cy0) * 32
                    sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(px, py, 32, 32))

        # --- Step 4: Multiply `(1 - blur_tex)` onto premultiplied lower chunk `l_tex` ---
        atten_blend = sdl2.SDL_ComposeCustomBlendMode(
            sdl2.SDL_BLENDFACTOR_ZERO,
            sdl2.SDL_BLENDFACTOR_ONE_MINUS_SRC_COLOR,
            sdl2.SDL_BLENDOPERATION_ADD,
            sdl2.SDL_BLENDFACTOR_ZERO,
            sdl2.SDL_BLENDFACTOR_ONE,
            sdl2.SDL_BLENDOPERATION_ADD,
        )
        sdl2.SDL_SetRenderTarget(sdlr, l_tex)
        sdl2.SDL_SetTextureBlendMode(blur_tex, atten_blend)
        sdl2.SDL_SetTextureColorMod(blur_tex, 255, 255, 255)
        src_crop = sdl2.SDL_Rect(pad, pad, cw_t * 32, ch_t * 32)
        dst_full = sdl2.SDL_Rect(0, 0, cw_t * 32, ch_t * 32)
        sdl2.SDL_RenderCopy(sdlr, blur_tex, src_crop, dst_full)
    finally:
        for t in (mask_tex, half_tex, blur_tex):
            sdl2.SDL_DestroyTexture(t)

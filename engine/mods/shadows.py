"""`shadows` mod — Soft elliptical foot shadows under characters and battle enemies.

In RPG Maker VX / VX Ace, neither map characters/NPCs/roaming monsters
(`Sprite_Character`) nor front-view battle enemies (`Sprite_Battler`) had
ground shadows (only the airship had one; MV/MZ later added `Shadow1`/`Shadow2`).

Respects RGSS3's `!` object-character filename convention (`!Door`, `!Chest`,
`!Crystal`, `!Flame`) and `bush_depth > 0` (water/tall grass) so static map
props and wading characters don't get foot shadows.
"""

from __future__ import annotations

import ctypes
import math
from typing import Any

import sdl2

_shadow_tex: Any = None
_shadow_renderer_id: int = 0


def _get_shadow_texture(sdlr: Any) -> Any:
    """Return a cached 64x32 smooth radial-falloff shadow ellipse texture."""
    global _shadow_tex, _shadow_renderer_id
    rid = int(ctypes.cast(sdlr, ctypes.c_void_p).value or 0)
    if _shadow_tex is not None and _shadow_renderer_id == rid:
        return _shadow_tex
    if _shadow_tex is not None:
        sdl2.SDL_DestroyTexture(_shadow_tex)
        _shadow_tex = None

    w, h = 64, 32
    surf = sdl2.SDL_CreateRGBSurfaceWithFormat(
        0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
    )
    if not surf:
        return None
    try:
        s = surf.contents
        pitch = int(s.pitch)
        buf = bytearray(h * pitch)
        cx, cy = (w - 1) / 2.0, (h - 1) / 2.0
        for y in range(h):
            dy = (y - cy) / cy
            ro = y * pitch
            for x in range(w):
                dx = (x - cx) / cx
                r2 = dx * dx + dy * dy
                if r2 < 1.0:
                    # MV-style fuller oval shadow body with soft outer feather
                    falloff = (1.0 - r2) ** 1.15
                    a = int(155 * falloff)
                    buf[ro + x * 4 + 3] = a
        ctypes.memmove(s.pixels, bytes(buf), len(buf))
        tex = sdl2.SDL_CreateTextureFromSurface(sdlr, surf)
        if tex:
            sdl2.SDL_SetTextureBlendMode(tex, sdl2.SDL_BLENDMODE_BLEND)
            sdl2.SDL_SetTextureScaleMode(tex, sdl2.SDL_ScaleModeLinear)
            _shadow_tex = tex
            _shadow_renderer_id = rid
        return tex
    finally:
        sdl2.SDL_FreeSurface(surf)


def maybe_render_foot_shadow(
    sprite: Any,
    sdlr: Any,
    dst_x: int,
    dst_y: int,
    dst_w: int,
    dst_h: int,
    opacity: int,
) -> None:
    """Render a soft elliptical shadow beneath character and enemy sprites."""
    cls_name = type(sprite).__name__

    # 1. Map characters / NPCs / roaming monsters (Sprite_Character)
    char = sprite.__dict__.get("_character")
    if char is not None:
        if sprite.__dict__.get("_tile_id", 0):
            return
        if int(sprite.__dict__.get("_rgss_bush_depth") or 0) > 0:
            return
        cname = str(getattr(char, "_character_name", "") or "")
        # Skip empty graphics and RGSS3 '!' / '!$' object sprites (doors, chests, billboards, arrows)
        if not cname or cname.lstrip("$").startswith("!"):
            return
        # Only normal character-layer entities (priority_type == 1) cast foot shadows;
        # priority_type == 0 ("Below characters") are flat floor props (starfish, rugs, traps).
        if int(char.__dict__.get("_priority_type", 1)) != 1:
            return
        # Skip direction-locked static prop events (shells, cones, wall stickers, parked props)
        if (
            type(char).__name__ == "Game_Event"
            and bool(char.__dict__.get("_direction_fix", False))
            and not bool(char.__dict__.get("_step_anime", False))
        ):
            return
        # Skip jumping characters high in the air? Actually shrinking shadow slightly on jump looks great!
        jump_h = 0
        try:
            jump_h = int(char.jump_height())
        except Exception:
            pass
        tex = _get_shadow_texture(sdlr)
        if not tex:
            return
        scale = max(0.5, 1.0 - jump_h / 64.0)
        sw = max(16, int(dst_w * 0.94 * scale))
        sh = max(8, int(sw * 0.45))
        sx = dst_x + (dst_w - sw) // 2
        sy = dst_y + dst_h + jump_h - sh // 2 - 2
        sdl2.SDL_SetTextureAlphaMod(tex, int(opacity * scale))
        sdl2.SDL_RenderCopy(sdlr, tex, None, sdl2.SDL_Rect(sx, sy, sw, sh))
        return

    # 2. Battle enemies / battlers (Sprite_Battler)
    battler = sprite.__dict__.get("_battler")
    if battler is not None or "Battler" in cls_name:
        if dst_w < 16 or dst_h < 16:
            return
        if battler is not None:
            bname = str(getattr(battler, "_battler_name", "") or "")
            if not bname and hasattr(battler, "battler_name"):
                try:
                    bname = str(battler.battler_name() or "")
                except Exception:
                    bname = ""
            if not bname:
                return
        tex = _get_shadow_texture(sdlr)
        if not tex:
            return
        sw = max(24, int(dst_w * 0.85))
        sh = max(10, int(sw * 0.34))
        sx = dst_x + (dst_w - sw) // 2
        sy = dst_y + dst_h - sh // 2 - 2
        sdl2.SDL_SetTextureAlphaMod(tex, opacity)
        sdl2.SDL_RenderCopy(sdlr, tex, None, sdl2.SDL_Rect(sx, sy, sw, sh))

"""RGSS Graphics module: window creation, frame loop, rendering dispatch.

The ``Graphics`` class is the heart of the engine. ``Graphics.update()`` is
called once per frame: it polls input, clears the screen, renders all live
elements sorted by z-order, and enforces the target frame rate.

Module properties (``frame_count``, ``frame_rate``, ``brightness``) are both
read (``Graphics.frame_count()`` — transpiler adds ``()``) and written
(``Graphics.frame_count = 0``). A metaclass makes these callable on read and
assignable on write, storing values in a class-level dict.
"""

from __future__ import annotations

import time
from typing import Any

import sdl2
import sdl2.ext

from . import _state
from .input import Input
from engine.debug_stub import stub_log
from engine.ruby.metaprogramming import RubyClassMeta


_callable_class_cache: dict[type, type] = {}


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable so ``value()`` returns *value*.

    Wrapper class is cached per type (see ``engine.core.font._make_callable``).
    """
    if callable(value):
        return value
    base = type(value)
    if base is type(None):
        return lambda *a, **k: None
    if base is bool:
        return lambda *a, _v=value, **k: _v
    cls = _callable_class_cache.get(base)
    if cls is None:
        try:
            cls = type(
                "_C",
                (base,),
                {
                    "__call__": lambda self, *a, _b=base, **k: _b(self),
                    "__reduce__": lambda self, _b=base: (_b, (_b(self),)),
                },
            )
            _callable_class_cache[base] = cls
        except (TypeError, ValueError):
            return lambda *a, _v=value, **k: value
    try:
        return cls(value)
    except (TypeError, ValueError):
        return lambda *a, _v=value, **k: value


def _element_sort_key(e: Any) -> tuple[int, int, int, int, int, int, int]:
    """RGSS3 draw-order sort key.

    Top-level objects (``Viewport``s and viewport-less ``Renderable``s) sort by
    ``(z, y_if_sprite, creation_id)``. Inside a ``Viewport``, children draw
    before the viewport's own color/tone/flash overlay (stage 0 vs 1), sorted
    by ``(child_z, child_y_if_sprite, child_creation_id)``.

    Per ``.tmp/rgss/gc_sprite.html``, ``gc_window.html``, ``gc_viewport.html``:
    only ``Sprite`` tie-breaks equal ``z`` by ``y``; ``Window``, ``Viewport``,
    ``Plane``, and ``Tilemap`` tie-break strictly by creation order.
    """
    from .renderables import Sprite, Viewport

    cid = int(getattr(e, "_creation_id", 0))
    if isinstance(e, Viewport):
        return (int(getattr(e, "_rgss_z", 0)), 0, cid, 1, 0, 0, 0)
    ey = int(getattr(e, "_rgss_y", 0) or 0) if isinstance(e, Sprite) else 0
    vp = getattr(e, "_rgss_viewport", None)
    if vp is not None:
        vp_cid = int(getattr(vp, "_creation_id", 0))
        return (int(getattr(vp, "_rgss_z", 0)), 0, vp_cid, 0, int(getattr(e, "_rgss_z", 0)), ey, cid)
    return (int(getattr(e, "_rgss_z", 0)), ey, cid, 0, 0, 0, 0)


class _GraphicsMeta(RubyClassMeta):
    """Metaclass making ``frame_count``/``frame_rate``/``brightness`` callable+assignable."""

    _props: dict[str, Any] = {"frame_count": 0, "frame_rate": 60, "brightness": 255}

    def __getattr__(cls, name: str) -> Any:
        # Called when normal class attribute lookup fails.
        props = cls._props
        if name in props:
            return _make_callable(props[name])
        # Fallback: remap foo_is/foo_bang → foo (inherited from RubyClassMeta).
        return super().__getattr__(name)

    def __setattr__(cls, name: str, value: Any) -> None:
        if name in cls._props:
            if name == "brightness":
                value = max(0, min(255, int(value))) if value is not None else 255
            elif name == "frame_count":
                value = int(value) if value is not None else 0
            elif name == "frame_rate":
                value = int(value) if value is not None else 60
            cls._props[name] = value
        else:
            super().__setattr__(name, value)


class Graphics(metaclass=_GraphicsMeta):
    """RGSS Graphics module — static methods, no instances."""

    _width: int = 544
    _height: int = 416
    _last_time: float = 0.0
    _pending_screenshots: list[str] = []
    _exit_after_present: bool = False

    @staticmethod
    def width() -> int:
        """Ruby ``Graphics.width`` — screen width in pixels."""
        return Graphics._width

    @staticmethod
    def height() -> int:
        """Ruby ``Graphics.height`` — screen height in pixels."""
        return Graphics._height

    @staticmethod
    def resize_screen(width: int, height: int) -> None:
        """Ruby ``Graphics.resize_screen(w, h)`` — resize the game window."""
        Graphics._width = width
        Graphics._height = height
        try:
            _state._window.size = (width, height)
            if _state._renderer is not None:
                sdl2.SDL_RenderSetLogicalSize(
                    _state._renderer.sdlrenderer, int(width), int(height)
                )
        except Exception:
            pass  # Window not yet created — ignore

    @staticmethod
    def play_movie(filename: str) -> None:
        """Ruby ``Graphics.play_movie(filename)`` (RGSS3) — stub no-op."""
        stub_log(f"Graphics.play_movie({filename!r})")

    @staticmethod
    def init(
        width: int = 544, height: int = 416, title: str = "SnakeOil Engine"
    ) -> None:
        """Create the SDL2 window and renderer. Called on engine import."""
        Graphics._width = width
        Graphics._height = height
        _state._window = sdl2.ext.Window(title, size=(width, height))
        _state._window.show()
        _state._renderer = sdl2.ext.Renderer(
            _state._window, flags=sdl2.SDL_RENDERER_ACCELERATED
        )
        Graphics._last_time = time.time()

    @staticmethod
    def update() -> None:
        """Advance one frame: render all elements, enforce frame rate.

        Note: ``Input.update()`` is NOT called here. RGSS3 scripts call
        ``Input.update`` separately (typically in ``Scene_Base#update_basic``).
        Calling it here too would double-poll and clear triggers early.
        """
        _state._frame_count += 1
        Graphics._props["frame_count"] = _state._frame_count

        from engine.core import debug_hud

        debug_hud.begin_render()

        # --- Rendering ---
        from engine import mods
        from engine.mods.runtime import (
            get_map_zoom,
            is_turbo_active,
            render_xray_overlay,
        )

        fc = int(Graphics._props.get("frame_count", 0))
        turbo = is_turbo_active()
        # In turbo mode, skip GPU rendering on 2 out of every 3 frames unless a screenshot/exit is queued
        if (
            turbo
            and (fc % 3 != 0)
            and not Graphics._pending_screenshots
            and not Graphics._exit_after_present
            and Graphics._frozen_texture is None
        ):
            return

        _state._renderer.clear(sdl2.ext.Color(0, 0, 0))
        sdl2.SDL_SetRenderDrawBlendMode(
            _state._renderer.sdlrenderer, sdl2.SDL_BLENDMODE_BLEND
        )

        from .renderables import Viewport

        active_elements = [e for e in _state._elements if not e.disposed()]
        active_elements.sort(key=_element_sort_key)
        sdlr = _state._renderer.sdlrenderer
        active_clip_vp: Any = None
        map_zoom = get_map_zoom()
        active_scale: float = 1.0
        for element in active_elements:
            vp = getattr(element, "_rgss_viewport", None)
            if vp is not None and (vp.disposed() or not vp._rgss_visible or getattr(vp, "_flash_hide", False)):
                continue
            if not element.visible():
                continue
            clip_vp = None if isinstance(element, Viewport) else vp
            if clip_vp is not active_clip_vp:
                active_clip_vp = clip_vp
                if clip_vp is not None:
                    r = clip_vp._rgss_rect
                    sdl2.SDL_RenderSetClipRect(
                        sdlr,
                        sdl2.SDL_Rect(
                            int(r._x),
                            int(r._y),
                            max(0, int(r._width)),
                            max(0, int(r._height)),
                        ),
                    )
                else:
                    sdl2.SDL_RenderSetClipRect(sdlr, None)
            # Apply live map zoom to @viewport1 (z == 0) elements when active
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
        if active_scale != 1.0:
            sdl2.SDL_RenderSetScale(sdlr, 1.0, 1.0)
        if active_clip_vp is not None:
            sdl2.SDL_RenderSetClipRect(sdlr, None)

        if mods.enabled("xray"):
            render_xray_overlay(sdlr, Graphics._width, Graphics._height)

        if mods.enabled("bloom"):
            from engine.mods.bloom import apply_bloom

            apply_bloom(sdlr, Graphics._width, Graphics._height, target_tex=None)

        # Brightness overlay (dim the screen if brightness < 255)
        # If frozen via Graphics.freeze, overlay the frozen snapshot texture
        if Graphics._frozen_texture is not None and Graphics._frozen_alpha > 0:
            sdl2.SDL_SetTextureAlphaMod(
                Graphics._frozen_texture, int(Graphics._frozen_alpha)
            )
            sdl2.SDL_RenderCopy(
                _state._renderer.sdlrenderer,
                Graphics._frozen_texture,
                None,
                None,
            )

        brightness = Graphics._props.get("brightness", 255)
        if brightness < 255:
            alpha = int(255 - brightness)
            _state._renderer.fill(
                (0, 0, Graphics._width, Graphics._height),
                sdl2.ext.Color(0, 0, 0, alpha),
            )

        debug_hud.end_render_and_draw(sdlr)

        # Save any queued screenshots before SDL_RenderPresent swaps the backbuffer
        if Graphics._pending_screenshots:
            paths = list(Graphics._pending_screenshots)
            Graphics._pending_screenshots.clear()
            for spath in paths:
                Graphics._write_screenshot(spath)

        _state._renderer.present()

        if Graphics._exit_after_present:
            Graphics._exit_after_present = False
            from engine.ruby.exceptions import RubySystemExit

            raise RubySystemExit(0)

        # --- Frame rate control (skip wall-clock sleep during deterministic TAS replay) ---
        from engine.core import input as _inp

        if not turbo and _inp._tas_player is None:
            target_delay = 1.0 / max(1, Graphics._props.get("frame_rate", 60))
            now = time.time()
            elapsed = now - Graphics._last_time
            if elapsed < target_delay:
                time.sleep(target_delay - elapsed)
        Graphics._last_time = time.time()
        debug_hud.end_present()

    _frozen_texture: Any = None
    _frozen_pixels: bytes | None = None
    _frozen_alpha: int = 0

    @staticmethod
    def wait(duration: int) -> None:
        """Ruby ``Graphics.wait(n)`` — call update() *n* times."""
        for _ in range(int(duration)):
            Graphics.update()

    @staticmethod
    def freeze() -> None:
        """Ruby ``Graphics.freeze`` — capture the current screen into a frozen texture."""
        if _state._renderer is None:
            return
        if Graphics._frozen_texture is not None:
            sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
            Graphics._frozen_texture = None
        Graphics._frozen_pixels = None

        import ctypes

        w, h = Graphics._width, Graphics._height
        surface = sdl2.SDL_CreateRGBSurfaceWithFormat(
            0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
        )
        if not surface:
            return
        try:
            res = sdl2.SDL_RenderReadPixels(
                _state._renderer.sdlrenderer,
                None,
                sdl2.SDL_PIXELFORMAT_ARGB8888,
                surface.contents.pixels,
                surface.contents.pitch,
            )
            if res == 0:
                Graphics._frozen_pixels = ctypes.string_at(
                    surface.contents.pixels, h * surface.contents.pitch
                )
                tex = sdl2.SDL_CreateTextureFromSurface(
                    _state._renderer.sdlrenderer, surface
                )
                if tex:
                    sdl2.SDL_SetTextureBlendMode(tex, sdl2.SDL_BLENDMODE_BLEND)
                    Graphics._frozen_texture = tex
                    Graphics._frozen_alpha = 255
        finally:
            sdl2.SDL_FreeSurface(surface)

    @staticmethod
    def transition(duration: int = 10, filename: str = "", vague: int = 40) -> None:
        """Ruby ``Graphics.transition([duration[, filename[, vague]]])`` — crossfade or rule-bitmap wipe."""
        import ctypes

        # Per RGSS3 spec, Graphics.transition restores brightness to 255 while
        # transitioning from the frozen frame to the new scene (e.g. after
        # Scene_Gameover#fadeout_all -> Scene_Title).
        Graphics._props["brightness"] = 255

        d = int(duration) if duration is not None else 10
        if d <= 0 or Graphics._frozen_texture is None:
            if Graphics._frozen_texture is not None:
                sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
                Graphics._frozen_texture = None
            Graphics._frozen_pixels = None
            Graphics._frozen_alpha = 0
            Graphics.update()
            return

        fname = str(filename) if filename else ""
        if fname and Graphics._frozen_pixels is not None and _state._renderer is not None:
            from .renderables import Bitmap

            rule_bmp = Bitmap(fname)
            if rule_bmp._sdl_surface is not None and rule_bmp.width() > 1:
                w, h = Graphics._width, Graphics._height
                scaled_rule = sdl2.SDL_CreateRGBSurfaceWithFormat(
                    0, w, h, 32, sdl2.SDL_PIXELFORMAT_ARGB8888
                )
                if scaled_rule:
                    try:
                        sdl2.SDL_BlitScaled(rule_bmp._sdl_surface, None, scaled_rule, None)
                        rs = scaled_rule.contents
                        r_raw = ctypes.string_at(rs.pixels, h * rs.pitch)
                        # Pre-extract 1-byte luminance per pixel
                        lums = bytearray(w * h)
                        idx = 0
                        for y_r in range(h):
                            ro = y_r * rs.pitch
                            for p in range(ro, ro + w * 4, 4):
                                lums[idx] = (r_raw[p + 2] * 77 + r_raw[p + 1] * 150 + r_raw[p] * 29) >> 8
                                idx += 1

                        vg = max(1, int(vague) if vague is not None else 40)
                        work = bytearray(Graphics._frozen_pixels)
                        pitch = len(work) // h
                        Graphics._frozen_alpha = 255
                        for step_i in range(1, d + 1):
                            thresh = int((255 + vg) * step_i / d)
                            p_idx = 0
                            for y_r in range(h):
                                ro = y_r * pitch
                                for p in range(ro + 3, ro + w * 4, 4):
                                    diff = thresh - lums[p_idx]
                                    if diff <= 0:
                                        work[p] = 255
                                    elif diff >= vg:
                                        work[p] = 0
                                    else:
                                        work[p] = 255 - (diff * 255) // vg
                                    p_idx += 1
                            buf_ptr = (ctypes.c_char * len(work)).from_buffer(work)
                            sdl2.SDL_UpdateTexture(Graphics._frozen_texture, None, buf_ptr, pitch)
                            Graphics.update()
                        sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
                        Graphics._frozen_texture = None
                        Graphics._frozen_pixels = None
                        Graphics._frozen_alpha = 0
                        return
                    finally:
                        sdl2.SDL_FreeSurface(scaled_rule)

        for i in range(1, d + 1):
            Graphics._frozen_alpha = max(0, int(255 * (d - i) / d))
            Graphics.update()
        if Graphics._frozen_texture is not None:
            sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
            Graphics._frozen_texture = None
        Graphics._frozen_pixels = None
        Graphics._frozen_alpha = 0

    @staticmethod
    def frame_reset() -> None:
        """Ruby ``Graphics.frame_reset`` — reset frame timing."""
        Graphics._last_time = time.time()

    @staticmethod
    def play_movie(filename: Any = None) -> None:
        """Ruby ``Graphics.play_movie(filename)`` — RGSS3 movie playback stub."""
        return None

    @staticmethod
    def fadeout(duration: int) -> None:
        """Ruby ``Graphics.fadeout(n)`` — fade screen to black over *n* frames."""
        d = max(1, int(duration))
        for _ in range(d):
            Graphics._props["brightness"] = max(
                0, Graphics._props.get("brightness", 255) - 255 // d
            )
            Graphics.update()
        Graphics._props["brightness"] = 0

    @staticmethod
    def fadein(duration: int) -> None:
        """Ruby ``Graphics.fadein(n)`` — fade screen from black over *n* frames."""
        d = max(1, int(duration))
        for _ in range(d):
            Graphics._props["brightness"] = min(
                255, Graphics._props.get("brightness", 255) + 255 // d
            )
            Graphics.update()
        Graphics._props["brightness"] = 255

    @staticmethod
    def save_screenshot(path: str) -> None:
        """Queue *path* to be captured on the next ``Graphics.update()`` frame."""
        Graphics._pending_screenshots.append(str(path))

    @staticmethod
    def request_exit() -> None:
        """Request clean process exit right after the next rendered frame."""
        Graphics._exit_after_present = True

    @staticmethod
    def save_crash_screenshot(path: str = "crash_frame.png") -> str | None:
        """Render current live elements safely and save the crash frame as PNG."""
        if _state._renderer is None:
            return None
        try:
            _state._renderer.clear(sdl2.ext.Color(0, 0, 0))
            sdl2.SDL_SetRenderDrawBlendMode(
                _state._renderer.sdlrenderer, sdl2.SDL_BLENDMODE_BLEND
            )
            from .renderables import Viewport

            active_elements = [
                e for e in _state._elements if not getattr(e, "_rgss_disposed", False)
            ]
            active_elements.sort(key=_element_sort_key)
            for element in active_elements:
                try:
                    vp = getattr(element, "_rgss_viewport", None)
                    if vp is not None and (
                        getattr(vp, "_rgss_disposed", False)
                        or not getattr(vp, "_rgss_visible", True)
                        or getattr(vp, "_flash_hide", False)
                    ):
                        continue
                    if getattr(element, "_rgss_visible", True):
                        element.render(_state._renderer)
                except Exception:
                    pass
            Graphics._write_screenshot(path)
            return path
        except Exception:
            return None

    @staticmethod
    def _write_screenshot(path: str) -> None:
        """Read pixels from the current renderer backbuffer and save as PNG."""
        import os
        import sys
        import sdl2.sdlimage as sdlimage

        if _state._renderer is None:
            return
        w, h = Graphics._width, Graphics._height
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
            print(f"[TAS] Screenshot saved: {path}", file=sys.stderr, flush=True)
        finally:
            sdl2.SDL_FreeSurface(surf_ptr)

    @staticmethod
    def render_offscreen_png(
        width: int, height: int, path: str, quiet: bool = False
    ) -> None:
        """Render all live elements onto an offscreen ``width x height`` target and save PNG."""
        import os
        import sys
        import sdl2.sdlimage as sdlimage
        from .renderables import Viewport

        if _state._renderer is None:
            return
        sdlr = _state._renderer.sdlrenderer
        w, h = max(1, int(width)), max(1, int(height))

        target = sdl2.SDL_CreateTexture(
            sdlr,
            sdl2.SDL_PIXELFORMAT_ARGB8888,
            sdl2.SDL_TEXTUREACCESS_TARGET,
            w,
            h,
        )
        if not target:
            raise RuntimeError(f"Failed to create {w}x{h} offscreen texture")

        old_w, old_h = Graphics._width, Graphics._height
        Graphics._width, Graphics._height = w, h
        saved_vps: list[tuple[Any, int, int, int, int]] = []
        for el in _state._elements:
            if isinstance(el, Viewport) and not el.disposed():
                r = el._rgss_rect
                saved_vps.append((r, int(r._x), int(r._y), int(r._width), int(r._height)))
                r._x, r._y, r._width, r._height = 0, 0, w, h

        prev_target = sdl2.SDL_GetRenderTarget(sdlr)
        try:
            sdl2.SDL_SetRenderTarget(sdlr, target)
            sdl2.SDL_SetRenderDrawColor(sdlr, 0, 0, 0, 255)
            sdl2.SDL_RenderClear(sdlr)
            sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)

            active_elements = [e for e in _state._elements if not e.disposed()]
            active_elements.sort(key=_element_sort_key)
            for element in active_elements:
                vp = getattr(element, "_rgss_viewport", None)
                if vp is not None and (vp.disposed() or not vp._rgss_visible or getattr(vp, "_flash_hide", False)):
                    continue
                if element.visible():
                    element.render(_state._renderer)

            from engine import mods

            if mods.enabled("bloom"):
                from engine.mods.bloom import apply_bloom

                apply_bloom(sdlr, w, h, target_tex=target)

            surf_ptr = sdl2.SDL_CreateRGBSurfaceWithFormat(
                0, w, h, 32, sdl2.SDL_PIXELFORMAT_ABGR8888
            )
            if surf_ptr:
                try:
                    sdl2.SDL_RenderReadPixels(
                        sdlr,
                        None,
                        sdl2.SDL_PIXELFORMAT_ABGR8888,
                        surf_ptr.contents.pixels,
                        surf_ptr.contents.pitch,
                    )
                    parent = os.path.dirname(path)
                    if parent:
                        os.makedirs(parent, exist_ok=True)
                    sdlimage.IMG_SavePNG(surf_ptr, path.encode("utf-8"))
                    if not quiet:
                        print(
                            f"[SnakeOil] Full map ({w}x{h}) saved: {path}",
                            file=sys.stderr,
                            flush=True,
                        )
                finally:
                    sdl2.SDL_FreeSurface(surf_ptr)
        finally:
            sdl2.SDL_SetRenderTarget(sdlr, prev_target)
            sdl2.SDL_DestroyTexture(target)
            Graphics._width, Graphics._height = old_w, old_h
            for r, rx, ry, rw, rh in saved_vps:
                r._x, r._y, r._width, r._height = rx, ry, rw, rh

    @staticmethod
    def snap_to_bitmap() -> Any:
        """Ruby ``Graphics.snap_to_bitmap`` — capture the screen as a bitmap."""
        from .renderables import Bitmap

        w, h = Graphics._width, Graphics._height
        bmp = Bitmap(w, h)
        if _state._renderer is not None:
            sdl2.SDL_RenderReadPixels(
                _state._renderer.sdlrenderer,
                None,
                sdl2.SDL_PIXELFORMAT_ARGB8888,
                bmp._sdl_surface.pixels,
                bmp._sdl_surface.pitch,
            )
        return bmp

    @staticmethod
    @stub_log
    def play_movie(filename: str) -> None:
        """Ruby ``Graphics.play_movie`` — no-op (movies not supported)."""
        pass

    @staticmethod
    def test() -> bool:
        """Ruby ``Graphics.test?`` — True in test play mode. Always False here."""
        return False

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
            cls = type("_C", (base,), {"__call__": lambda self, *a, **k: self})
            _callable_class_cache[base] = cls
        except (TypeError, ValueError):
            return lambda *a, _v=value, **k: value
    try:
        return cls(value)
    except (TypeError, ValueError):
        return lambda *a, _v=value, **k: value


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
            cls._props[name] = value
        else:
            super().__setattr__(name, value)


class Graphics(metaclass=_GraphicsMeta):
    """RGSS Graphics module — static methods, no instances."""

    _width: int = 640
    _height: int = 480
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
        except Exception:
            pass  # Window not yet created — ignore

    @staticmethod
    def init(
        width: int = 640, height: int = 480, title: str = "SnakeOil Engine"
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

        # --- Rendering ---
        _state._renderer.clear(sdl2.ext.Color(0, 0, 0))
        sdl2.SDL_SetRenderDrawBlendMode(
            _state._renderer.sdlrenderer, sdl2.SDL_BLENDMODE_BLEND
        )

        # Sort live elements by (viewport.z, element.z) and render visible ones.
        # Viewports themselves render at the top of their z-layer (after their
        # child sprites) to apply viewport color/tone overlays.
        from .renderables import Viewport

        def _sort_key(e: Any) -> tuple[int, int]:
            if isinstance(e, Viewport):
                return (int(e._z), 10**8)
            vp = getattr(e, "_viewport", None)
            if vp is not None:
                return (int(vp._z), int(e._z))
            # Top-level element (no viewport, e.g. Window): competes at top-level z,
            # drawn after same-z viewports.
            return (int(e._z), 10**8 + 1)

        active_elements = [e for e in _state._elements if not e.disposed()]
        active_elements.sort(key=_sort_key)
        for element in active_elements:
            vp = getattr(element, "_viewport", None)
            if vp is not None and (vp.disposed() or not vp._visible):
                continue
            if element.visible():
                element.render(_state._renderer)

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

        # Save any queued screenshots before SDL_RenderPresent swaps the backbuffer
        if Graphics._pending_screenshots:
            paths = list(Graphics._pending_screenshots)
            Graphics._pending_screenshots.clear()
            for spath in paths:
                Graphics._write_screenshot(spath)

        _state._renderer.present()

        if Graphics._exit_after_present:
            Graphics._exit_after_present = False
            raise SystemExit(0)

        # --- Frame rate control ---
        target_delay = 1.0 / max(1, Graphics._props.get("frame_rate", 60))
        now = time.time()
        elapsed = now - Graphics._last_time
        if elapsed < target_delay:
            time.sleep(target_delay - elapsed)
        Graphics._last_time = time.time()

    _frozen_texture: Any = None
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
        """Ruby ``Graphics.transition([duration[, filename[, vague]]])`` — crossfade from frozen screen."""
        d = int(duration) if duration is not None else 10
        if d <= 0 or Graphics._frozen_texture is None:
            if Graphics._frozen_texture is not None:
                sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
                Graphics._frozen_texture = None
            Graphics._frozen_alpha = 0
            Graphics.update()
            return
        for i in range(1, d + 1):
            Graphics._frozen_alpha = max(0, int(255 * (d - i) / d))
            Graphics.update()
        if Graphics._frozen_texture is not None:
            sdl2.SDL_DestroyTexture(Graphics._frozen_texture)
            Graphics._frozen_texture = None
        Graphics._frozen_alpha = 0

    @staticmethod
    def frame_reset() -> None:
        """Ruby ``Graphics.frame_reset`` — reset frame timing."""
        Graphics._last_time = time.time()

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

            def _sort_key(e: Any) -> tuple[int, int]:
                if isinstance(e, Viewport):
                    return (int(getattr(e, "_z", 0)), 10**8)
                vp = getattr(e, "_viewport", None)
                if vp is not None:
                    return (int(getattr(vp, "_z", 0)), int(getattr(e, "_z", 0)))
                return (int(getattr(e, "_z", 0)), 10**8 + 1)

            active_elements = [
                e for e in _state._elements if not getattr(e, "_disposed", False)
            ]
            active_elements.sort(key=_sort_key)
            for element in active_elements:
                try:
                    vp = getattr(element, "_viewport", None)
                    if vp is not None and (
                        getattr(vp, "_disposed", False) or not getattr(vp, "_visible", True)
                    ):
                        continue
                    if getattr(element, "_visible", True):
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

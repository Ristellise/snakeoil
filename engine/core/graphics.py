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


def _make_callable(value: Any) -> Any:
    """Wrap a non-callable so ``value()`` returns *value*."""
    if callable(value):
        return value
    base = type(value)
    if base is type(None):
        return lambda *a, **k: None
    if base is bool:
        return lambda *a, _v=value, **k: _v
    try:
        return type("_C", (base,), {"__call__": lambda self, *a, **k: value})(value)
    except (TypeError, ValueError):
        return lambda *a, _v=value, **k: value


class _GraphicsMeta(type):
    """Metaclass making ``frame_count``/``frame_rate``/``brightness`` callable+assignable."""

    _props: dict[str, Any] = {"frame_count": 0, "frame_rate": 60, "brightness": 255}

    def __getattr__(cls, name: str) -> Any:
        # Called when normal class attribute lookup fails.
        props = cls._props
        if name in props:
            return _make_callable(props[name])
        raise AttributeError(f"{cls.__name__!r} has no attribute {name!r}")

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

        # Sort live elements by z-order and render visible ones
        active_elements = [e for e in _state._elements if not e.disposed]
        active_elements.sort(key=lambda x: x.z)
        for element in active_elements:
            if element.visible:
                element.render(_state._renderer)

        # Brightness overlay (dim the screen if brightness < 255)
        brightness = Graphics._props.get("brightness", 255)
        if brightness < 255:
            alpha = int(255 - brightness)
            overlay = sdl2.SDL_MapRGBA(
                _state._renderer.sdlrenderer.format  # may not exist; fallback below
                if hasattr(_state._renderer, "sdlrenderer")
                and hasattr(_state._renderer.sdlrenderer, "format")
                else None,
                0,
                0,
                0,
                alpha,
            ) if False else None  # brightness overlay via renderer fill
            # Simpler: draw a black rect with alpha over the whole screen
            _state._renderer.fill(
                (0, 0, Graphics._width, Graphics._height),
                sdl2.ext.Color(0, 0, 0, alpha),
            )

        _state._renderer.present()

        # --- Frame rate control ---
        target_delay = 1.0 / max(1, Graphics._props.get("frame_rate", 60))
        now = time.time()
        elapsed = now - Graphics._last_time
        if elapsed < target_delay:
            time.sleep(target_delay - elapsed)
        Graphics._last_time = time.time()

    @staticmethod
    def wait(duration: int) -> None:
        """Ruby ``Graphics.wait(n)`` — call update() *n* times."""
        for _ in range(int(duration)):
            Graphics.update()

    @staticmethod
    @stub_log
    def freeze() -> None:
        """Ruby ``Graphics.freeze`` — no-op stub (would snapshot the screen)."""
        pass

    @staticmethod
    @stub_log
    def transition(duration: int = 10) -> None:
        """Ruby ``Graphics.transition(n)`` — naive: just wait *n* frames."""
        Graphics.wait(duration)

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
    def test_is() -> bool:
        """Ruby ``Graphics.test?`` — True in test play mode. Always False here."""
        return False

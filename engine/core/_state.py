"""Shared engine global state and SDL2 initialization.

These module-level globals are mutated by Graphics (init/update) and read by
the render loop. Kept in their own module so Graphics/Renderable can reach them
without circular imports.

Access via ``_state._window`` etc. — attribute access on the module reflects
current values, unlike ``from _state import _window`` which captures a stale
reference at import time."""

from typing import Any

import sdl2
import sdl2.ext

# Initialize SDL2 immediately on import (runs once per process).
sdl2.ext.init()

# --- Global Engine State ---
# Mutated by Graphics.init / Graphics.update; read by renderables.

_window: Any = None  # sdl2.ext.Window | None
_renderer: Any = None  # sdl2.ext.Renderer | None
_elements: list[Any] = []  # All live renderable elements (Sprites, Planes, Windows)
_input_state: dict[str, Any] = {}
_frame_count: int = 0

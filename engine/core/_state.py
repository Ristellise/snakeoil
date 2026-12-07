"""Shared engine global state and lazy SDL2 initialization.

These module-level globals are mutated by Graphics (init/update) and read by
the render loop. Kept in their own module so Graphics/Renderable can reach them
without circular imports.

Access via ``_state._window`` etc. — attribute access on the module reflects
current values, unlike ``from _state import _window`` which captures a stale
reference at import time.
"""

from __future__ import annotations

import os
import sys
from typing import Any

# Prefer native Wayland on Linux with automatic fallback to X11, unless the
# user explicitly set SDL_VIDEODRIVER.
if sys.platform.startswith("linux"):
    os.environ.setdefault("SDL_VIDEODRIVER", "wayland,x11")

import sdl2.ext

_sdl_initialized: bool = False


def ensure_sdl_init() -> None:
    """Initialize SDL2 once on demand (no import-time side effects)."""
    global _sdl_initialized
    if not _sdl_initialized:
        sdl2.ext.init()
        _sdl_initialized = True


# Mutated by Graphics.init / Graphics.update; read by renderables.
_window: Any = None
_renderer: Any = None
_elements: list[Any] = []
_frame_count: int = 0
_shared_ns: dict[str, Any] | None = None

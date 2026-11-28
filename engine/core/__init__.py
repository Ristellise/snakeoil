"""SnakeOil RGSS core engine.

Re-exports all engine classes so ``engine.core`` behaves as a single module.
``main.py`` accesses names via ``core.<name>``; the transpiler routes
Sprite/Bitmap/Graphics/Input/Viewport/Window/Plane/Color/Tone/Rect/Table
through ``_RGSS.<name>``.

Import side effects (matching the original core.py): initializes SDL2 (in
``_state``) and creates the game window (``Graphics.init()``)."""

from ..builtin import Color, Rect, Tone
from .base_classes import Scene_Base, Sprite_Base, Table, Window_Base
from .block_iter import (
    BreakFromBlock,
    NextFromBlock,
    ReturnFromBlock,
    downto,
    each,
    times,
    upto,
)
from .font import Font
from .graphics import Graphics
from .input import Input
from .renderables import Bitmap, Plane, Renderable, Sprite, Tilemap, Viewport, Window

# Initialize the window immediately on import. (_state's sdl2.ext.init() runs
# when graphics/renderables are imported above; this creates the SDL window.)
Graphics.init()

__all__ = [
    "Graphics",
    "Input",
    "Font",
    "Viewport",
    "Bitmap",
    "Renderable",
    "Sprite",
    "Plane",
    "Tilemap",
    "Window",
    "Scene_Base",
    "Sprite_Base",
    "Window_Base",
    "Table",
    "Rect",
    "Color",
    "Tone",
    "BreakFromBlock",
    "NextFromBlock",
    "ReturnFromBlock",
    "each",
    "times",
    "upto",
    "downto",
]

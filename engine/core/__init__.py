"""SnakeOil RGSS core engine.

Re-exports all engine classes so ``engine.core`` behaves as a single module.
``main.py`` accesses names via ``core.<name>``; the transpiler routes
Sprite/Bitmap/Graphics/Input/Viewport/Window/Plane/Color/Tone/Rect/Table
through ``_RGSS.<name>``.

Importing ``engine.core`` has **zero** window/SDL side effects; call
``Graphics.init()`` (or ``Graphics.ensure_init()``) when launching a game."""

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

__all__ = [
    "Bitmap",
    "BreakFromBlock",
    "Color",
    "Font",
    "Graphics",
    "Input",
    "NextFromBlock",
    "Plane",
    "Rect",
    "Renderable",
    "ReturnFromBlock",
    "Scene_Base",
    "Sprite",
    "Sprite_Base",
    "Table",
    "Tilemap",
    "Tone",
    "Viewport",
    "Window",
    "Window_Base",
    "downto",
    "each",
    "times",
    "upto",
]

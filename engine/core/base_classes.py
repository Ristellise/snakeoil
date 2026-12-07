"""RGSS base classes that scripts often inherit from.

Scene_Base, Sprite_Base, Window_Base provide the standard RPG Maker VX Ace
class hierarchy. Scripts subclass these to build game scenes and UI."""

from __future__ import annotations

from typing import Any

from ..ruby.metaprogramming import RubyObject
from .graphics import Graphics
from .input import Input
from .renderables import Bitmap, Sprite, Window


class Scene_Base(RubyObject):
    """Base class for all scenes.

    A scene manages its own main loop: start → post_start → update (loop) →
    pre_terminate → terminate. Subclasses override ``start``/``update``/etc.
    """

    def start(self) -> None:
        """Called once when the scene begins. Override in subclasses."""
        pass

    def post_start(self) -> None:
        """Called after start. Override in subclasses."""
        pass

    def update(self) -> None:
        """Called every frame. Override in subclasses."""
        pass

    def pre_terminate(self) -> None:
        """Called before termination. Override in subclasses."""
        pass

    def terminate(self) -> None:
        """Called once when the scene ends. Override in subclasses."""
        pass

    def update_basic(self) -> None:
        """Per-frame essentials: Graphics + Input update."""
        Graphics.update()
        Input.update()

    def main(self) -> None:
        """Run the scene's main loop to completion."""
        self.start()
        self.post_start()
        while not self.scene_changing():
            self.update()
        self.pre_terminate()
        self.terminate()

    def scene_changing(self) -> bool:
        """Return True to exit the main loop. Override in subclasses."""
        return False


class Sprite_Base(Sprite):
    """A Sprite with animation support."""

    animation: Any  # Animation | None

    def __init__(self, viewport: Any = None) -> None:
        super().__init__(viewport)
        self._animation = None

    def start_animation(self, animation: Any) -> None:
        """Begin playing *animation* on this sprite."""
        self._animation = animation

    def end_animation(self) -> None:
        """Stop the current animation."""
        self._animation = None

    def update(self) -> None:
        """Per-frame update — advance animation if active."""
        super().update()


class Window_Base(Window):
    """Base window class with standard padding, openness, and contents."""

    padding: int
    openness: int
    back_opacity: int
    contents_opacity: int

    def __init__(self, x: int = 0, y: int = 0, width: int = 0, height: int = 0) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.padding = 12
        self.openness = 255
        self.back_opacity = 192
        self.contents_opacity = 255
        # Contents bitmap fits inside the padding
        self.contents = Bitmap(
            max(1, width - self.padding * 2), max(1, height - self.padding * 2)
        )

    def update(self) -> None:
        """Per-frame update — no-op for base windows."""
        pass

    def dispose(self) -> None:
        """Dispose the window and its contents."""
        super().dispose()

    def open(self) -> None:
        """Set openness to fully open (255)."""
        self.openness = 255

    def close(self) -> None:
        """Set openness to fully closed (0)."""
        self.openness = 0

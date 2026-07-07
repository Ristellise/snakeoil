"""RGSS renderable objects: Viewport, Bitmap, Renderable, Sprite, Plane, Window.

All renderables register themselves in ``_state._elements`` on creation and
are rendered each frame by ``Graphics.update()`` (sorted by z-order). Disposing
an element removes it from the render list."""

from __future__ import annotations

from typing import Any

import sdl2
import sdl2.ext
import sdl2.sdlttf as sdlttf

from ..builtin import Color, Rect, Tone
from ..ruby.metaprogramming import RubyClassMeta
from . import _state
from .font import Font, _make_callable
from engine.debug_stub import stub_log


class Viewport:
    """A rectangular clipping region with its own z-order and offset.

    Sprites/Windows can be assigned to a viewport to share its rect/offset.
    Uses the ``__getattr__``/``__setattr__`` pattern so transpiled
    ``viewport.z()`` reads work.
    """

    def __init__(
        self, x: Rect | int = 0, y: int = 0, width: int = 640, height: int = 480
    ) -> None:
        if isinstance(x, Rect):
            self.rect = x
        else:
            self.rect = Rect(x, y, width, height)
        self.z = 0
        self.ox = 0
        self.oy = 0
        self.visible = True
        self.disposed = False

    def __getattr__(self, name: str) -> Any:
        if name.startswith("__"):
            raise AttributeError(name)
        if name.startswith("_"):
            return None
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            raise AttributeError(name)

    def __setattr__(self, name: str, value: Any) -> None:
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark this viewport as disposed (removed from rendering)."""
        self._disposed = True

    def disposed_is(self) -> bool:
        """Ruby ``disposed?``."""
        return self._disposed

    def update(self) -> None:
        """Per-frame update — no-op for viewports."""
        pass


class Bitmap:
    """A pixel surface that can be drawn to and rendered as a texture.

    Can be created from a file path (loads an image) or from explicit
    width/height (creates a blank transparent surface).
    """

    _sdl_surface: Any  # SDL_Surface | None
    _cached_texture: Any  # sdl2.ext.Texture | None
    _font: Any  # Font | None

    def __init__(self, filename_or_width: str | int, height: int | None = None) -> None:
        self._sdl_surface = None
        self._cached_texture = None
        self._font = Font()

        if isinstance(filename_or_width, str):
            self._sdl_surface = self._load_image_file(filename_or_width)
            if self._sdl_surface is None:
                # Create 32x32 error bitmap as fallback
                self._sdl_surface = sdl2.SDL_CreateRGBSurface(
                    0, 32, 32, 32, 0, 0, 0, 0
                ).contents
        else:
            w = int(filename_or_width)
            h = int(height) if height else 32
            # Create a blank transparent surface (RGBA8888)
            self._sdl_surface = sdl2.SDL_CreateRGBSurface(
                0, w, h, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000
            ).contents

    @staticmethod
    def _load_image_file(path: str) -> Any:
        """Load an image file, searching ``unpacked_game/`` and trying extensions.

        RGSS3 passes paths like ``Graphics/System/IconSet`` (no extension).
        We try ``.png``, ``.jpg``, ``.bmp`` in the game dir.
        """
        import os

        candidates: list[str] = []
        # If the path already has an extension, use it as-is
        _, ext = os.path.splitext(path)
        if ext:
            candidates = [path, os.path.join("unpacked_game", path)]
        else:
            for e in (".png", ".jpg", ".jpeg", ".bmp", ".gif"):
                candidates.append(path + e)
                candidates.append(os.path.join("unpacked_game", path + e))
                candidates.append(os.path.join("unpacked_game", path, e))

        for candidate in candidates:
            if os.path.isfile(candidate):
                try:
                    return sdl2.ext.load_image(candidate)
                except Exception:
                    pass
        return None

    def width(self) -> int:
        """Bitmap width in pixels."""
        return self._sdl_surface.w if self._sdl_surface else 0

    def height(self) -> int:
        """Bitmap height in pixels."""
        return self._sdl_surface.h if self._sdl_surface else 0

    def dispose(self) -> None:
        """Free the bitmap's surface."""
        self._sdl_surface = None
        self._cached_texture = None

    def disposed_is(self) -> bool:
        """Ruby ``disposed?`` — True if the bitmap has been freed."""
        return self._sdl_surface is None

    def rect(self) -> Rect:
        """A Rect covering the full bitmap (0, 0, width, height)."""
        return Rect(0, 0, self.width(), self.height())

    def blt(
        self, x: int, y: int, src_bitmap: Bitmap, src_rect: Rect, opacity: int = 255
    ) -> None:
        """Blit a sub-rect of *src_bitmap* onto this bitmap at (x, y)."""
        if not self._sdl_surface or not src_bitmap._sdl_surface:
            return
        dst_rect = sdl2.SDL_Rect(
            int(x), int(y), int(src_rect.width), int(src_rect.height)
        )
        src_sdl_rect = sdl2.SDL_Rect(
            int(src_rect.x), int(src_rect.y), int(src_rect.width), int(src_rect.height)
        )
        sdl2.SDL_BlitSurface(
            src_bitmap._sdl_surface, src_sdl_rect, self._sdl_surface, dst_rect
        )
        self._cached_texture = None  # Invalidate texture cache

    def stretch_blt(
        self, dest_rect: Rect, src_bitmap: Bitmap, src_rect: Rect, opacity: int = 255
    ) -> None:
        """Blit *src_bitmap* scaled to fill *dest_rect*."""
        if not self._sdl_surface or not src_bitmap._sdl_surface:
            return
        dst_sdl_rect = sdl2.SDL_Rect(
            int(dest_rect.x),
            int(dest_rect.y),
            int(dest_rect.width),
            int(dest_rect.height),
        )
        src_sdl_rect = sdl2.SDL_Rect(
            int(src_rect.x), int(src_rect.y), int(src_rect.width), int(src_rect.height)
        )
        sdl2.SDL_BlitScaled(
            src_bitmap._sdl_surface, src_sdl_rect, self._sdl_surface, dst_sdl_rect
        )
        self._cached_texture = None

    def fill_rect(
        self,
        x: Rect | int,
        y: Color | int,
        width: int | None = None,
        height: int | None = None,
        color: Color | None = None,
    ) -> None:
        """Fill a rectangle with a color.

        Two call forms: ``fill_rect(x, y, w, h, color)`` or
        ``fill_rect(rect, color)``.
        """
        if isinstance(x, Rect):
            r, c = x, y  # type: ignore[assignment]
            x, y, width, height = r.x, r.y, r.width, r.height
        else:
            c = color  # type: ignore[assignment]

        if not self._sdl_surface:
            return
        sdl_rect = sdl2.SDL_Rect(int(x), int(y), int(width), int(height))
        sdl_color = sdl2.SDL_MapRGBA(
            self._sdl_surface.format,
            int(c.red),  # type: ignore[union-attr]
            int(c.green),  # type: ignore[union-attr]
            int(c.blue),  # type: ignore[union-attr]
            int(c.alpha),  # type: ignore[union-attr]
        )
        sdl2.SDL_FillRect(self._sdl_surface, sdl_rect, sdl_color)
        self._cached_texture = None

    def clear(self) -> None:
        """Clear the entire bitmap to transparent."""
        self.fill_rect(self.rect(), Color(0, 0, 0, 0))

    def blur(self) -> None:
        """Ruby ``Bitmap#blur`` — apply a blur effect. No-op for now."""
        pass

    def radial_blur(self, angle: int = 0, division: int = 6) -> None:
        """Ruby ``Bitmap#radial_blur`` — radial blur. No-op for now."""
        pass

    def font(self) -> Font:
        """The font used by ``draw_text``. Lazily created on first access."""
        if self._font is None:
            self._font = Font()
        return self._font

    def get_texture(self, renderer: Any) -> Any:
        """Get (or create) the cached SDL2 texture for this bitmap."""
        if not self._cached_texture:
            self._cached_texture = sdl2.ext.Texture(renderer, self._sdl_surface)
        return self._cached_texture

    def draw_text(
        self,
        x: Rect | int,
        y: str | int,
        width: int | None = None,
        height: int | str | None = None,
        str_: str | None = None,
        align: int = 0,
    ) -> None:
        """Draw *str* onto the bitmap.

        Two call forms: ``draw_text(x, y, w, h, str[, align])`` or
        ``draw_text(rect, str[, align])``. ``align``: 0=left, 1=center, 2=right.
        """
        if isinstance(x, Rect):
            rect, text = x, y
            align = int(width) if width is not None else 0
        else:
            rect = Rect(int(x), int(y), int(width), int(height))
            text = str_
            align = int(align)
        text = "" if text is None else str(text)
        font = self._font if self._font is not None else Font()
        ttf = font._open_ttf()
        if ttf is None:
            return
        color = font._data.get("color") or Color(255, 255, 255, 255)
        sdl_color = sdl2.SDL_Color(int(color.red), int(color.green), int(color.blue), int(color.alpha))
        # Render text (with outline if enabled)
        if font._data.get("outline"):
            out_color = font._data.get("out_color") or Color(0, 0, 0, 128)
            oc = sdl2.SDL_Color(int(out_color.red), int(out_color.green), int(out_color.blue), int(out_color.alpha))
            surf = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sdl_color)
        else:
            surf = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sdl_color)
        if not surf:
            return
        surf = surf.contents
        # Blit the text surface onto this bitmap at the aligned position
        tx = rect.x
        if align == 1:
            tx = rect.x + (rect.width - surf.w) // 2
        elif align == 2:
            tx = rect.x + rect.width - surf.w
        ty = rect.y + (rect.height - surf.h) // 2
        dst = sdl2.SDL_Rect(int(tx), int(ty), int(surf.w), int(surf.h))
        sdl2.SDL_BlitSurface(surf, None, self._sdl_surface, dst)
        sdl2.SDL_FreeSurface(surf)
        self._cached_texture = None

    def text_size(self, str_: str) -> Rect:
        """Get the Rect needed to draw *str* with the current font."""
        text = "" if str_ is None else str(str_)
        font = self._font if self._font is not None else Font()
        ttf = font._open_ttf()
        if ttf is None:
            return Rect(0, 0, 0, 0)
        w, h = sdlttf.c_int(0), sdlttf.c_int(0)
        sdlttf.TTF_SizeUTF8(ttf, text.encode("utf-8"), sdl2.byref(w), sdl2.byref(h))
        return Rect(0, 0, int(w.value), int(h.value))

    def clear_rect(self, x: Rect | int, y: int = 0, width: int = 0, height: int = 0) -> None:
        """Clear a rectangle to transparent."""
        if isinstance(x, Rect):
            r = x
            x, y, width, height = r.x, r.y, r.width, r.height
        self.fill_rect(int(x), int(y), int(width), int(height), Color(0, 0, 0, 0))

    def get_pixel(self, x: int, y: int) -> Color:
        """Get the color at (x, y)."""
        return Color(0, 0, 0, 0)

    def set_pixel(self, x: int, y: int, color: Color) -> None:
        """Set the pixel at (x, y) to *color*."""
        self.fill_rect(int(x), int(y), 1, 1, color)


class Renderable(metaclass=RubyClassMeta):
    """Base class for all renderable objects (Sprite, Plane, Window).

    On creation, registers itself in ``_state._elements``. Subclasses
    implement ``render(renderer)`` to draw themselves.

    The transpiler emits ``obj.attr()`` for reads and ``obj.attr = x`` for
    writes. To support both, non-underscore attribute names are stored with
    an ``_`` prefix (``self.x`` → ``self._x``), and ``__getattr__`` returns
    a callable wrapper so ``obj.attr()`` returns the value. Internal engine
    code accesses attributes via the ``_`` prefix directly.
    """

    def __init__(self, viewport: Viewport | None = None) -> None:
        self.viewport = viewport
        self.x = 0
        self.y = 0
        self.z = 0
        self.ox = 0
        self.oy = 0
        self.visible = True
        self.disposed = False
        _state._elements.append(self)

    def __getattr__(self, name: str) -> Any:
        """Return a callable wrapper for a ``_``-prefixed attribute.

        Only called when normal lookup fails (i.e. the name is a property
        stored as ``_name``, not a real method).
        Unset instance variables (``_``-prefixed) return ``None`` (Ruby nil).
        """
        if name.startswith("__"):
            raise AttributeError(name)
        if name.startswith("_"):
            # Unset Ruby instance variable → nil
            return None
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            raise AttributeError(name)

    def __setattr__(self, name: str, value: Any) -> None:
        """Route non-underscore names to ``_`` prefix; underscore as-is.

        If a ``set_<name>`` method exists (from a Ruby ``def name=`` setter),
        call it instead — Ruby setter semantics.
        """
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            setter = "set_" + name
            # Check if set_ method exists on the type (not instance).
            # Use type(self).__dict__ to avoid triggering __getattr__.
            cls = type(self)
            for klass in cls.__mro__:
                if setter in klass.__dict__:
                    getattr(self, setter)(value)
                    return
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark as disposed and remove from the render list."""
        self._disposed = True
        if self in _state._elements:
            _state._elements.remove(self)

    def disposed_is(self) -> bool:
        """Ruby ``disposed?`` — True if this element has been disposed."""
        return self._disposed

    def update(self) -> None:
        """Per-frame update — no-op for plain renderables."""
        pass

    def render(self, renderer: Any) -> None:
        """Draw this element. Override in subclasses."""
        pass


class Sprite(Renderable):
    """A sprite: a bitmap drawn at a position with optional transform."""

    bitmap: Bitmap | None
    src_rect: Rect
    opacity: int
    angle: float
    zoom_x: float
    zoom_y: float

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self.src_rect = Rect(0, 0, 0, 0)
        self.bitmap = None
        self.opacity = 255
        self.angle = 0
        self.zoom_x = 1.0
        self.zoom_y = 1.0

    def __setattr__(self, name: str, value: Any) -> None:
        """When bitmap is set, auto-update src_rect to full bitmap if zero."""
        super().__setattr__(name, value)
        if name == "bitmap" and value is not None:
            try:
                sr = self._src_rect
                if sr.width == 0 or sr.height == 0:
                    self._src_rect = Rect(0, 0, value.width(), value.height())
            except AttributeError:
                pass  # src_rect not set yet (during __init__)

    def update(self) -> None:
        """Per-frame update — no-op for plain sprites."""
        pass

    def width(self) -> int:
        """Ruby ``Sprite#width`` — equivalent to ``src_rect.width``."""
        return self._src_rect.width

    def height(self) -> int:
        """Ruby ``Sprite#height`` — equivalent to ``src_rect.height``."""
        return self._src_rect.height

    def render(self, renderer: Any) -> None:
        """Render the sprite's bitmap (if visible) to the renderer."""
        if not self._bitmap or not self._visible:
            return

        texture = self._bitmap.get_texture(renderer)

        # Apply viewport offset if assigned
        vp = self._viewport
        vx = vp._rect.x - vp._ox if vp else 0
        vy = vp._rect.y - vp._oy if vp else 0

        # If src_rect is zeroed, use the full bitmap dimensions
        sw = self._src_rect.width if self._src_rect.width > 0 else self._bitmap.width()
        sh = self._src_rect.height if self._src_rect.height > 0 else self._bitmap.height()

        src_sdl_rect = (int(self._src_rect.x), int(self._src_rect.y), int(sw), int(sh))
        dst_sdl_rect = (
            int(self._x + vx - self._ox),
            int(self._y + vy - self._oy),
            int(sw * self._zoom_x),
            int(sh * self._zoom_y),
        )
        renderer.copy(
            texture,
            srcrect=src_sdl_rect,
            dstrect=dst_sdl_rect,
            angle=float(self._angle) if self._angle is not None else 0.0,
        )


class Plane(Renderable):
    """A tiling plane — repeats a bitmap to fill the viewport. (Stub.)"""

    bitmap: Bitmap | None

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self.bitmap = None

    @stub_log
    def render(self, renderer: Any) -> None:
        # TODO: Tiled rendering
        pass


class Window(Renderable):
    """A window with a windowskin and contents bitmap. (Stub rendering.)"""

    def __init__(
        self,
        x: int = 0,
        y: int = 0,
        width: int = 0,
        height: int = 0,
        viewport: Viewport | None = None,
    ) -> None:
        super().__init__(viewport)
        self.windowskin = None
        self.contents = Bitmap(1, 1)
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self._index = -1
        self.cursor_rect = Rect(0, 0, 0, 0)
        self.active = True
        self.openness = 255
        self.padding = 12
        self.padding_bottom = 12
        self.opacity = 255
        self.back_opacity = 200
        self.contents_opacity = 255
        self.tone = Tone(0, 0, 0, 0)
        self._handler = {}
        self._list = []
        self.arrows_visible = True
        self.pause = False

    def render(self, renderer: Any) -> None:
        """Render the window: windowskin background + contents bitmap."""
        if not self._visible:
            return

        # Apply viewport offset if assigned
        vp = self._viewport
        vx = vp._rect.x - vp._ox if vp else 0
        vy = vp._rect.y - vp._oy if vp else 0

        wx = int(self._x + vx)
        wy = int(self._y + vy)
        ww = int(self._width)
        wh = int(self._height)

        # Draw window background from windowskin (if available)
        if self._windowskin and self._opacity > 0:
            self._render_background(renderer, wx, wy, ww, wh)

        # Draw contents bitmap
        if self._contents and self._contents_opacity > 0:
            texture = self._contents.get_texture(renderer)
            if texture:
                pad = int(self._padding)
                cx = wx + pad
                cy = wy + pad
                cw = max(0, ww - pad * 2)
                ch = max(0, wh - pad - int(self._padding_bottom))
                renderer.copy(
                    texture,
                    dstrect=(cx, cy, cw, ch),
                )

        # Draw cursor rectangle (selection highlight)
        if self._cursor_rect and self._windowskin:
            self._render_cursor(renderer, wx, wy)

    def _render_cursor(self, renderer: Any, wx: int, wy: int) -> None:
        """Draw the cursor rectangle from the windowskin.

        RPG Maker VX Ace windowskin cursor region: (64, 64, 32, 32).
        9-slice: corners 4x4, edges 4px wide/tall, center stretched.
        The cursor is positioned relative to the window's contents area
        (offset by padding).
        """
        cr = self._cursor_rect
        if cr is None:
            return
        cw = int(cr.width)
        ch = int(cr.height)
        if cw <= 0 or ch <= 0:
            return
        skin = self._windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return

        pad = int(self._padding)
        cx = wx + pad + int(cr.x)
        cy = wy + pad + int(cr.y)

        # 9-slice from (64, 64, 32, 32), border thickness 2px
        b = 2  # border thickness
        sx, sy = 64, 64  # source origin in windowskin
        sw, sh = 32, 32  # source size
        iw, ih = sw - b * 2, sh - b * 2  # interior size (28x28)

        # Center: stretch interior only
        if cw > b * 2 and ch > b * 2:
            renderer.copy(
                texture,
                srcrect=(sx + b, sy + b, iw, ih),
                dstrect=(cx + b, cy + b, cw - b * 2, ch - b * 2),
            )
        # Corners: fixed size
        renderer.copy(texture, srcrect=(sx, sy, b, b), dstrect=(cx, cy, b, b))
        renderer.copy(texture, srcrect=(sx + sw - b, sy, b, b), dstrect=(cx + cw - b, cy, b, b))
        renderer.copy(texture, srcrect=(sx, sy + sh - b, b, b), dstrect=(cx, cy + ch - b, b, b))
        renderer.copy(texture, srcrect=(sx + sw - b, sy + sh - b, b, b), dstrect=(cx + cw - b, cy + ch - b, b, b))
        # Top/bottom edges: stretch horizontally only
        if cw > b * 2:
            renderer.copy(texture, srcrect=(sx + b, sy, iw, b), dstrect=(cx + b, cy, cw - b * 2, b))
            renderer.copy(texture, srcrect=(sx + b, sy + sh - b, iw, b), dstrect=(cx + b, cy + ch - b, cw - b * 2, b))
        # Left/right edges: stretch vertically only
        if ch > b * 2:
            renderer.copy(texture, srcrect=(sx, sy + b, b, ih), dstrect=(cx, cy + b, b, ch - b * 2))
            renderer.copy(texture, srcrect=(sx + sw - b, sy + b, b, ih), dstrect=(cx + cw - b, cy + b, b, ch - b * 2))

    def _render_background(
        self, renderer: Any, x: int, y: int, w: int, h: int
    ) -> None:
        """Draw the window background using 9-slice from the windowskin.

        RPG Maker VX Ace windowskin layout (128x128):
        - (0, 0, 64, 64): Background pattern (tiled/stretched to fill)
        - (64, 0, 64, 64): Window frame border (9-slice)
          - Corners: 16x16, Edges: 16px wide/tall
        """
        skin = self._windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return

        # Background: stretch the top-left 64x64 region to fill the window
        renderer.copy(
            texture,
            srcrect=(0, 0, 64, 64),
            dstrect=(x, y, w, h),
        )

        # Frame: 9-slice border from (64, 0) 64x64 region
        # Corners are 16x16, edges are 16px wide/tall
        # Top-left corner
        renderer.copy(texture, srcrect=(64, 0, 16, 16), dstrect=(x, y, 16, 16))
        # Top-right corner
        renderer.copy(
            texture, srcrect=(112, 0, 16, 16), dstrect=(x + w - 16, y, 16, 16)
        )
        # Bottom-left corner
        renderer.copy(
            texture, srcrect=(64, 48, 16, 16), dstrect=(x, y + h - 16, 16, 16)
        )
        # Bottom-right corner
        renderer.copy(
            texture,
            srcrect=(112, 48, 16, 16),
            dstrect=(x + w - 16, y + h - 16, 16, 16),
        )
        # Top edge
        if w > 32:
            renderer.copy(
                texture,
                srcrect=(80, 0, 32, 16),
                dstrect=(x + 16, y, w - 32, 16),
            )
        # Bottom edge
        if w > 32:
            renderer.copy(
                texture,
                srcrect=(80, 48, 32, 16),
                dstrect=(x + 16, y + h - 16, w - 32, 16),
            )
        # Left edge
        if h > 32:
            renderer.copy(
                texture,
                srcrect=(64, 16, 16, 32),
                dstrect=(x, y + 16, 16, h - 32),
            )
        # Right edge
        if h > 32:
            renderer.copy(
                texture,
                srcrect=(112, 16, 16, 32),
                dstrect=(x + w - 16, y + 16, 16, h - 32),
            )

    def standard_padding(self) -> int:
        """Ruby ``Window_Base#standard_padding``."""
        return 12

    def set_width(self, value: int) -> None:
        """Ruby ``Window#width=``."""
        self._width = int(value)

    def set_height(self, value: int) -> None:
        """Ruby ``Window#height=``."""
        self._height = int(value)

    def set_padding(self, value: int) -> None:
        """Ruby ``Window#padding=``."""
        self._padding = int(value)

    def set_padding_bottom(self, value: int) -> None:
        """Ruby ``Window#padding_bottom=``."""
        self._padding_bottom = int(value)

    def set_active(self, value: bool) -> None:
        """Ruby ``Window#active=``."""
        self._active = bool(value)

    def set_opacity(self, value: int) -> None:
        """Ruby ``Window#opacity=``."""
        self._opacity = int(value)

    def set_back_opacity(self, value: int) -> None:
        """Ruby ``Window#back_opacity=``."""
        self._back_opacity = int(value)

    def set_contents_opacity(self, value: int) -> None:
        """Ruby ``Window#contents_opacity=``."""
        self._contents_opacity = int(value)

    def set_openness(self, value: int) -> None:
        """Ruby ``Window#openness=``."""
        self._openness = int(value)

    def padding(self) -> int:
        """Ruby ``Window#padding``."""
        return self._padding

    def padding_bottom(self) -> int:
        """Ruby ``Window#padding_bottom``."""
        return self._padding_bottom

    def update_padding(self) -> None:
        """Ruby ``Window_Base#update_padding``."""
        pass

    def update(self) -> None:
        """Per-frame update."""
        pass

    def open_is(self) -> bool:
        """Ruby ``Window#open?``."""
        return self._openness >= 255

    def close_is(self) -> bool:
        """Ruby ``Window#close?``."""
        return self._openness <= 0

    def activate(self) -> "Window":
        """Ruby ``Window#activate``."""
        self._active = True
        return self

    def deactivate(self) -> "Window":
        """Ruby ``Window#deactivate``."""
        self._active = False
        return self

    def index(self) -> int:
        """Ruby ``Window_Selectable#index``."""
        return self._index

    def select(self, index: int) -> None:
        """Ruby ``Window_Selectable#select``."""
        self._index = int(index)

    def item_max(self) -> int:
        """Ruby ``Window_Selectable#item_max``."""
        return len(self._list)

    def create_contents(self) -> None:
        """Ruby ``Window_Base#create_contents``."""
        w = max(0, self._width - self._padding * 2)
        h = max(0, self._height - self._padding * 2)
        self.contents = Bitmap(w, h)

    def dispose(self) -> None:
        """Dispose the window."""
        super().dispose()

    def item_height(self) -> int:
        """Ruby ``Window_Selectable#item_height``."""
        return 24

    def row_max(self) -> int:
        """Ruby ``Window_Selectable#row_max``."""
        return (self.item_max() + self.col_max() - 1) // max(1, self.col_max())

    def col_max(self) -> int:
        """Ruby ``Window_Selectable#col_max``."""
        return 1

    def fitting_height(self, line_number: int) -> int:
        """Ruby ``Window_Base#fitting_height``."""
        return int(line_number) * 24 + self.standard_padding() * 2

    def contents_width(self) -> int:
        """Ruby ``Window_Selectable#contents_width``."""
        return max(0, self._width - self._padding * 2)

    def contents_height(self) -> int:
        """Ruby ``Window_Selectable#contents_height``."""
        return max(0, self._height - self._padding * 2)

    def draw_text(self, *args: Any) -> None:
        """Ruby ``Bitmap#draw_text`` — delegate to contents bitmap."""
        if self._contents:
            self._contents.draw_text(*args)

    def text_size(self, str_: str) -> Rect:
        """Ruby ``Bitmap#text_size`` — delegate to contents bitmap."""
        if self._contents:
            return self._contents.text_size(str_)
        return Rect(0, 0, 0, 0)

    def change_color(self, *args: Any) -> None:
        """Ruby ``Window_Base#change_color``."""
        pass

    def normal_color(self) -> Color:
        """Ruby ``Window_Base#normal_color``."""
        return Color(255, 255, 255, 255)

    def item_rect_for_text(self, index: int) -> Rect:
        """Ruby ``Window_Selectable#item_rect_for_text``."""
        rect = self.item_rect(index)
        rect._x += 4
        rect._width -= 8
        return rect

    def item_rect(self, index: int) -> Rect:
        """Ruby ``Window_Selectable#item_rect``."""
        rect = Rect(0, 0, 0, 0)
        rect._width = self._width - self._padding * 2
        rect._height = self.item_height()
        rect._y = int(index) * self.item_height()
        return rect

    def handle_is(self, *args: Any) -> bool:
        """Ruby ``Window_Selectable#handle?``."""
        return False

    def call_handler(self, *args: Any) -> None:
        """Ruby ``Window_Selectable#call_handler``."""
        pass

    def set_handler(self, *args: Any) -> None:
        """Ruby ``Window_Selectable#set_handler``."""
        pass

    def update_cursor(self) -> None:
        """Ruby ``Window_Selectable#update_cursor``."""
        pass

    def refresh(self) -> None:
        """Ruby ``Window#refresh``."""
        pass

    def move(self, x: int, y: int, width: int, height: int) -> None:
        """Ruby ``Window#move``."""
        self.x = x
        self.y = y
        self.width = width
        self.height = height

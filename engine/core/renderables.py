"""RGSS renderable objects: Viewport, Bitmap, Renderable, Sprite, Plane, Window.

All renderables register themselves in ``_state._elements`` on creation and
are rendered each frame by ``Graphics.update()`` (sorted by z-order). Disposing
an element removes it from the render list."""

from __future__ import annotations

from collections import UserString
from typing import Any

import sdl2
import sdl2.ext
import sdl2.sdlttf as sdlttf
from ctypes import byref as _byref

from ..builtin import Color, Rect, Tone
from ..ruby.metaprogramming import RubyClassMeta, RubyObject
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
        self.color = Color(0, 0, 0, 0)
        self.tone = Tone(0, 0, 0, 0)
        self.disposed = False
        _state._elements.append(self)

    def __getattr__(self, name: str) -> Any:
        if name.startswith("__"):
            raise AttributeError(name)
        if name.startswith("_"):
            return None
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            pass
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __setattr__(self, name: str, value: Any) -> None:
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark this viewport as disposed (removed from rendering)."""
        self._disposed = True
        if self in _state._elements:
            _state._elements.remove(self)

    def disposed(self) -> bool:
        """Ruby ``disposed?``."""
        return self._disposed

    def visible(self) -> bool:
        """Ruby ``visible``."""
        return self._visible

    def render(self, renderer: Any) -> None:
        """Render viewport color/tone overlays over the viewport rect."""
        if not self._visible or self._disposed:
            return
        r = self._rect
        rx, ry, rw, rh = int(r._x), int(r._y), int(r._width), int(r._height)
        if rw <= 0 or rh <= 0:
            return
        sdl2.SDL_SetRenderDrawBlendMode(
            renderer.sdlrenderer, sdl2.SDL_BLENDMODE_BLEND
        )
        # Tone overlay (darken for negative tone, brighten for positive)
        t = self._tone
        if t is not None:
            tr, tg, tb = float(t._red), float(t._green), float(t._blue)
            avg = (tr + tg + tb) / 3.0
            if avg < -1.0:
                alpha = max(0, min(255, int(-avg)))
                renderer.fill((rx, ry, rw, rh), sdl2.ext.Color(0, 0, 0, alpha))
            elif avg > 1.0:
                alpha = max(0, min(255, int(avg)))
                cr = max(0, min(255, int(max(0.0, tr))))
                cg = max(0, min(255, int(max(0.0, tg))))
                cb = max(0, min(255, int(max(0.0, tb))))
                renderer.fill((rx, ry, rw, rh), sdl2.ext.Color(cr, cg, cb, alpha))
        # Color overlay (flash / brightness fade via viewport3.color)
        c = self._color
        if c is not None and c._alpha > 0:
            alpha = max(0, min(255, int(c._alpha)))
            cr = max(0, min(255, int(c._red)))
            cg = max(0, min(255, int(c._green)))
            cb = max(0, min(255, int(c._blue)))
            renderer.fill((rx, ry, rw, rh), sdl2.ext.Color(cr, cg, cb, alpha))

    def update(self) -> None:
        """Per-frame update — no-op for viewports."""
        pass

    def __call__(self, *a: Any, **k: Any) -> "Viewport":
        """Return self so transpiled ``sprite.viewport()`` works without wrapping."""
        return self


_img_init_done = False


def _load_image_from_bytes(data: bytes) -> Any:
    """Load an SDL surface from raw image bytes (PNG/JPG/etc.)."""
    global _img_init_done
    if not _img_init_done:
        sdl2.sdlimage.IMG_Init(sdl2.sdlimage.IMG_INIT_PNG | sdl2.sdlimage.IMG_INIT_JPG)
        _img_init_done = True
    rwops = sdl2.SDL_RWFromMem(data, len(data))
    surface = sdl2.sdlimage.IMG_Load_RW(rwops, 0)
    sdl2.SDL_FreeRW(rwops)
    if surface:
        return surface.contents
    return None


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

        if isinstance(filename_or_width, (str, UserString)):
            self._sdl_surface = self._load_image_file(str(filename_or_width))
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

    def __getattr__(self, name: str) -> Any:
        """Remap ``foo_is``/``foo_bang`` → ``foo`` (Ruby ``?``/``!`` suffixes)."""
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __call__(self, *a: Any, **k: Any) -> "Bitmap":
        """Return self so transpiled ``sprite.bitmap()`` works without wrapping."""
        return self

    @staticmethod
    def _load_image_file(path: str) -> Any:
        """Load an image file from the RGSS3A archive or game directory.

        RGSS3 passes paths like ``Graphics/System/IconSet`` (no extension).
        We try ``.png``, ``.jpg``, ``.bmp`` etc. in the archive first,
        then as loose files in the game directory.
        """
        import os
        from engine.rgss import archive

        _, ext = os.path.splitext(path)
        if ext:
            names_to_try = [path]
        else:
            names_to_try = [path + e for e in (".png", ".jpg", ".jpeg", ".bmp", ".gif")]

        # Try archive first.
        for name in names_to_try:
            raw = archive.read(name)
            if raw is not None:
                surface = _load_image_from_bytes(raw)
                if surface is not None:
                    return surface

        # Fallback: loose files in game dir, RTP dir, and CWD.
        for name in names_to_try:
            loose = archive.resolve_loose(name)
            if loose is not None:
                try:
                    return sdl2.ext.load_image(loose)
                except Exception:
                    pass
            if os.path.isfile(name):
                try:
                    return sdl2.ext.load_image(name)
                except Exception:
                    pass
        archive.log_missing_asset("image", path)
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

    def disposed(self) -> bool:
        """Ruby ``disposed?`` — True if the bitmap has been freed."""
        return self._sdl_surface is None

    def dup(self) -> "Bitmap":
        """Ruby ``Bitmap#dup`` — return a copy of this bitmap with its own surface."""
        w = max(1, self.width())
        h = max(1, self.height())
        copy_bmp = Bitmap(w, h)
        if self._sdl_surface is not None and copy_bmp._sdl_surface is not None:
            sdl2.SDL_BlitSurface(self._sdl_surface, None, copy_bmp._sdl_surface, None)
        return copy_bmp

    def clone(self) -> "Bitmap":
        """Ruby ``Bitmap#clone`` — alias for ``dup``."""
        return self.dup()

    def hue_change(self, hue: int) -> None:
        """Ruby ``Bitmap#hue_change(hue)`` — shift hue in place (no-op stub)."""
        pass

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

    def gradient_fill_rect(
        self,
        x: Rect | int,
        y: Color | int,
        width: Color | int | None = None,
        height: Color | int | None = None,
        color1: Color | None = None,
        color2: Color | None = None,
        vertical: bool = False,
    ) -> None:
        """Fill a rectangle with a gradient from *color1* to *color2*.

        Two call forms: ``gradient_fill_rect(x, y, w, h, c1, c2, vertical)``
        or ``gradient_fill_rect(rect, c1, c2, vertical)``.
        """
        if isinstance(x, Rect):
            r = x
            c1, c2 = y, width  # type: ignore[assignment]
            vertical = bool(height) if height is not None else False
            x, y, width, height = r.x, r.y, r.width, r.height
        else:
            c1, c2 = color1, color2  # type: ignore[assignment]
            if height is not None and not isinstance(height, bool):
                # 7-arg form: x,y,w,h,c1,c2,vertical — vertical already bound
                pass

        if not self._sdl_surface or not c1 or not c2:
            return
        w, h = int(width), int(height)
        if w <= 0 or h <= 0:
            return
        steps = (h if vertical else w)
        for i in range(steps):
            t = i / max(steps - 1, 1)
            r = int(c1.red + (c2.red - c1.red) * t)  # type: ignore[union-attr]
            g = int(c1.green + (c2.green - c1.green) * t)  # type: ignore[union-attr]
            b = int(c1.blue + (c2.blue - c1.blue) * t)  # type: ignore[union-attr]
            a = int(c1.alpha + (c2.alpha - c1.alpha) * t)  # type: ignore[union-attr]
            if vertical:
                rect = sdl2.SDL_Rect(int(x), int(y) + i, w, 1)
            else:
                rect = sdl2.SDL_Rect(int(x) + i, int(y), 1, h)
            color = sdl2.SDL_MapRGBA(
                self._sdl_surface.format, r, g, b, a
            )
            sdl2.SDL_FillRect(self._sdl_surface, rect, color)
        self._cached_texture = None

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
        surf_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sdl_color)
        if not surf_ptr:
            return
        surf = surf_ptr.contents
        # RGSS3 shrinks text horizontally when wider than rect.width (down to 60%)
        draw_w = int(surf.w)
        draw_h = int(surf.h)
        if rect.width > 0 and draw_w > rect.width:
            draw_w = max(int(surf.w * 0.6), int(rect.width))
        tx = rect.x
        if align == 1:
            tx = rect.x + (rect.width - draw_w) // 2
        elif align == 2:
            tx = rect.x + rect.width - draw_w
        ty = rect.y + (rect.height - draw_h) // 2

        def _blit_text_surf(s_ptr: Any, dx: int, dy: int) -> None:
            s = s_ptr.contents
            dst = sdl2.SDL_Rect(int(dx), int(dy), int(draw_w), int(draw_h))
            if draw_w != s.w:
                sdl2.SDL_BlitScaled(s, None, self._sdl_surface, dst)
            else:
                sdl2.SDL_BlitSurface(s, None, self._sdl_surface, dst)

        # Render outline (4-neighbor 1px offset) if enabled
        if font._data.get("outline"):
            out_color = font._data.get("out_color") or Color(0, 0, 0, 128)
            oc = sdl2.SDL_Color(
                int(out_color.red),
                int(out_color.green),
                int(out_color.blue),
                int(out_color.alpha),
            )
            out_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), oc)
            if out_ptr:
                sdl2.SDL_SetSurfaceAlphaMod(out_ptr.contents, int(out_color.alpha))
                for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    _blit_text_surf(out_ptr, tx + ox, ty + oy)
                sdl2.SDL_FreeSurface(out_ptr.contents)

        # Render drop shadow if enabled
        if font._data.get("shadow"):
            sh_color = sdl2.SDL_Color(0, 0, 0, 128)
            sh_ptr = sdlttf.TTF_RenderUTF8_Blended(ttf, text.encode("utf-8"), sh_color)
            if sh_ptr:
                sdl2.SDL_SetSurfaceAlphaMod(sh_ptr.contents, 128)
                _blit_text_surf(sh_ptr, tx + 1, ty + 1)
                sdl2.SDL_FreeSurface(sh_ptr.contents)

        sdl2.SDL_SetSurfaceAlphaMod(surf, int(color.alpha))
        _blit_text_surf(surf_ptr, tx, ty)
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
        sdlttf.TTF_SizeUTF8(ttf, text.encode("utf-8"), _byref(w), _byref(h))
        return Rect(0, 0, int(w.value), int(h.value))

    def clear_rect(self, x: Rect | int, y: int = 0, width: int = 0, height: int = 0) -> None:
        """Clear a rectangle to transparent."""
        if isinstance(x, Rect):
            r = x
            x, y, width, height = r.x, r.y, r.width, r.height
        self.fill_rect(int(x), int(y), int(width), int(height), Color(0, 0, 0, 0))

    def get_pixel(self, x: int, y: int) -> Color:
        """Get the color at (x, y)."""
        import ctypes

        surf = self._sdl_surface
        if not surf:
            return Color(0, 0, 0, 0)
        ix, iy = int(x), int(y)
        if ix < 0 or iy < 0 or ix >= surf.w or iy >= surf.h:
            return Color(0, 0, 0, 0)
        fmt = surf.format.contents
        bpp = fmt.BytesPerPixel
        addr = surf.pixels + iy * surf.pitch + ix * bpp
        pixel = int.from_bytes(ctypes.string_at(addr, bpp), "little")
        r, g, b, a = (
            ctypes.c_uint8(),
            ctypes.c_uint8(),
            ctypes.c_uint8(),
            ctypes.c_uint8(),
        )
        sdl2.SDL_GetRGBA(
            pixel,
            surf.format,
            _byref(r),
            _byref(g),
            _byref(b),
            _byref(a),
        )
        return Color(r.value, g.value, b.value, a.value)

    def set_pixel(self, x: int, y: int, color: Color) -> None:
        """Set the pixel at (x, y) to *color*."""
        self.fill_rect(int(x), int(y), 1, 1, color)


class Renderable(RubyObject, metaclass=RubyClassMeta):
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
            pass
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __setattr__(self, name: str, value: Any) -> None:
        """Route non-underscore names to ``_`` prefix; underscore as-is.

        If a ``set_<name>`` method exists (from a Ruby ``def name=`` setter or
        ``alias _foo= bar=``), call it instead — Ruby setter semantics.
        """
        if name.startswith("cls_"):
            cls = self if isinstance(self, type) else type(self)
            for klass in cls.__mro__:
                if name in klass.__dict__:
                    setattr(klass, name, value)
                    return
            setattr(cls, name, value)
            return
        if not name.startswith("__"):
            cls = type(self)
            for klass in cls.__mro__:
                setter = "set_" + name
                if setter in klass.__dict__ and not getattr(
                    klass.__dict__[setter], "_is_attr_setter", False
                ):
                    getattr(self, setter)(value)
                    return
                if name in klass.__dict__ and isinstance(klass.__dict__[name], property):
                    object.__setattr__(self, name, value)
                    return
                if setter in klass.__dict__:
                    getattr(self, setter)(value)
                    return
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark as disposed and remove from the render list."""
        self._disposed = True
        if self in _state._elements:
            _state._elements.remove(self)

    # Explicit set_ methods for the standard RGSS attributes. Scripts override
    # ``def x=``/``def y=``/etc. and call ``super``; without these, ``super().set_x(n)``
    # fails because the engine uses __setattr__ (not set_ methods) for assignment.
    def set_x(self, value: Any) -> None:
        object.__setattr__(self, "_x", value)

    def set_y(self, value: Any) -> None:
        object.__setattr__(self, "_y", value)

    def set_z(self, value: Any) -> None:
        object.__setattr__(self, "_z", value)

    def set_ox(self, value: Any) -> None:
        object.__setattr__(self, "_ox", value)

    def set_oy(self, value: Any) -> None:
        object.__setattr__(self, "_oy", value)

    def set_visible(self, value: Any) -> None:
        object.__setattr__(self, "_visible", value)

    def disposed(self) -> bool:
        """Ruby ``disposed?`` — True if this element has been disposed."""
        return self._disposed

    def update(self) -> None:
        """Per-frame update — no-op for plain renderables."""
        pass

    def render(self, renderer: Any) -> None:
        """Draw this element. Override in subclasses."""
        pass

    def __call__(self, *a: Any, **k: Any) -> "Renderable":
        """Return self so transpiled attribute reads returning a Renderable work."""
        return self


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
        # RGSS Sprite attributes (helpfile gc_sprite.html) not yet set above.
        self.color = Color(0, 0, 0, 0)
        self.tone = Tone(0, 0, 0, 0)
        self.blend_type = 0
        self.mirror = False
        self.wave_amp = 0
        self.wave_length = 180
        self.wave_speed = 360
        self.wave_phase = 0.0
        self.bush_depth = 0
        self.bush_opacity = 128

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

    # Explicit set_ methods for Sprite attributes so subclass ``super`` calls
    # (``def angle=; super; end``) resolve. Sprite.__setattr__ handles the
    # bitmap auto-src_rect side effect, so set_bitmap routes through it.
    def set_opacity(self, value: Any) -> None:
        object.__setattr__(self, "_opacity", value)

    def set_angle(self, value: Any) -> None:
        object.__setattr__(self, "_angle", value)

    def set_zoom_x(self, value: Any) -> None:
        object.__setattr__(self, "_zoom_x", value)

    def set_zoom_y(self, value: Any) -> None:
        object.__setattr__(self, "_zoom_y", value)

    def set_color(self, value: Any) -> None:
        object.__setattr__(self, "_color", value)

    def set_tone(self, value: Any) -> None:
        object.__setattr__(self, "_tone", value)

    def set_blend_type(self, value: Any) -> None:
        object.__setattr__(self, "_blend_type", value)

    def set_mirror(self, value: Any) -> None:
        object.__setattr__(self, "_mirror", value)

    def set_bitmap(self, value: Any) -> None:
        object.__setattr__(self, "_bitmap", value)
        # Auto-update src_rect to full bitmap if zero (matches __setattr__).
        if value is not None:
            try:
                sr = self._src_rect
                if sr.width == 0 or sr.height == 0:
                    self._src_rect = Rect(0, 0, value.width(), value.height())
            except AttributeError:
                pass

    def set_src_rect(self, value: Any) -> None:
        object.__setattr__(self, "_src_rect", value)

    def width(self) -> int:
        """Ruby ``Sprite#width`` — equivalent to ``src_rect.width``."""
        return self._src_rect.width

    def height(self) -> int:
        """Ruby ``Sprite#height`` — equivalent to ``src_rect.height``."""
        return self._src_rect.height

    def render(self, renderer: Any) -> None:
        """Render the sprite's bitmap (if visible) to the renderer."""
        if not self._bitmap or not self._visible or self._bitmap.disposed():
            return
        op = int(self._opacity) if self._opacity is not None else 255
        if op <= 0:
            return

        texture = self._bitmap.get_texture(renderer)
        if not texture:
            return

        sdl2.SDL_SetTextureAlphaMod(texture.tx, max(0, min(255, op)))
        blend = (
            sdl2.SDL_BLENDMODE_ADD
            if self._blend_type == 1
            else sdl2.SDL_BLENDMODE_BLEND
        )
        sdl2.SDL_SetTextureBlendMode(texture.tx, blend)

        # Apply viewport offset if assigned
        vp = self._viewport
        vx = vp._rect.x - vp._ox if vp else 0
        vy = vp._rect.y - vp._oy if vp else 0

        # If src_rect is zeroed, use the full bitmap dimensions
        sw = self._src_rect.width if self._src_rect.width > 0 else self._bitmap.width()
        sh = self._src_rect.height if self._src_rect.height > 0 else self._bitmap.height()
        if sw <= 0 or sh <= 0:
            return

        src_sdl_rect = (int(self._src_rect.x), int(self._src_rect.y), int(sw), int(sh))
        dst_sdl_rect = (
            int(self._x + vx - self._ox * self._zoom_x),
            int(self._y + vy - self._oy * self._zoom_y),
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
    """A tiling plane — repeats a bitmap to fill the viewport."""

    bitmap: Bitmap | None

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        self.bitmap = None
        self.zoom_x = 1.0
        self.zoom_y = 1.0
        self.opacity = 255
        self.blend_type = 0
        self.color = Color(0, 0, 0, 0)
        self.tone = Tone(0, 0, 0, 0)

    def render(self, renderer: Any) -> None:
        if not self._bitmap or not self._visible or self._bitmap.disposed():
            return
        op = int(self._opacity) if self._opacity is not None else 255
        if op <= 0:
            return
        bw = self._bitmap.width()
        bh = self._bitmap.height()
        if bw <= 0 or bh <= 0:
            return
        tw = max(1, int(bw * self._zoom_x))
        th = max(1, int(bh * self._zoom_y))
        texture = self._bitmap.get_texture(renderer)
        if not texture:
            return

        sdl2.SDL_SetTextureAlphaMod(texture.tx, max(0, min(255, op)))
        blend = (
            sdl2.SDL_BLENDMODE_ADD
            if self._blend_type == 1
            else sdl2.SDL_BLENDMODE_BLEND
        )
        sdl2.SDL_SetTextureBlendMode(texture.tx, blend)

        vp = self._viewport
        if vp:
            rx, ry, rw, rh = int(vp._rect.x), int(vp._rect.y), int(vp._rect.width), int(vp._rect.height)
        else:
            from .graphics import Graphics
            rx, ry, rw, rh = 0, 0, Graphics.width(), Graphics.height()

        ox = int(self._ox) % tw
        oy = int(self._oy) % th
        start_x = rx - ox
        start_y = ry - oy

        y = start_y
        while y < ry + rh:
            x = start_x
            while x < rx + rw:
                renderer.copy(texture, dstrect=(x, y, tw, th))
                x += tw
            y += th


class Tilemap(Renderable):
    """A tilemap: renders map tiles from a tileset. (Stub — no rendering.)

    RGSS3 ``Tilemap`` (helpfile ``gc_tilemap.html``). Holds the map data,
    tileset bitmaps, and flags, and scrolls via ``ox``/``oy``. Rendering is
    not implemented — the map won't draw, but attribute access and
    ``update``/``dispose`` work so scripts don't crash.
    """

    def __init__(self, viewport: Viewport | None = None) -> None:
        super().__init__(viewport)
        # 9 tileset bitmap slots (A1, A2, A3, A4, A5, B, C, D, E).
        # ``@tilemap.bitmaps[i] = x`` routes through ``_aset``, which needs a
        # real list to auto-extend.
        from ..ruby.array import Array
        self._bitmaps = Array([None] * 9)
        self._map_data = None
        self._flash_data = None
        self._flags = None

    _FLOOR_AUTOTILE = (
        ((2, 4), (1, 4), (2, 3), (1, 3)), ((2, 0), (1, 4), (2, 3), (1, 3)),
        ((2, 4), (3, 0), (2, 3), (1, 3)), ((2, 0), (3, 0), (2, 3), (1, 3)),
        ((2, 4), (1, 4), (2, 3), (3, 1)), ((2, 0), (1, 4), (2, 3), (3, 1)),
        ((2, 4), (3, 0), (2, 3), (3, 1)), ((2, 0), (3, 0), (2, 3), (3, 1)),
        ((2, 4), (1, 4), (2, 1), (1, 3)), ((2, 0), (1, 4), (2, 1), (1, 3)),
        ((2, 4), (3, 0), (2, 1), (1, 3)), ((2, 0), (3, 0), (2, 1), (1, 3)),
        ((2, 4), (1, 4), (2, 1), (3, 1)), ((2, 0), (1, 4), (2, 1), (3, 1)),
        ((2, 4), (3, 0), (2, 1), (3, 1)), ((2, 0), (3, 0), (2, 1), (3, 1)),
        ((0, 4), (1, 4), (0, 3), (1, 3)), ((0, 4), (3, 0), (0, 3), (1, 3)),
        ((0, 4), (1, 4), (0, 3), (3, 1)), ((0, 4), (3, 0), (0, 3), (3, 1)),
        ((2, 2), (1, 2), (2, 3), (1, 3)), ((2, 2), (1, 2), (2, 3), (3, 1)),
        ((2, 2), (1, 2), (2, 1), (1, 3)), ((2, 2), (1, 2), (2, 1), (3, 1)),
        ((2, 4), (3, 4), (2, 3), (3, 3)), ((2, 4), (3, 4), (2, 1), (3, 3)),
        ((2, 0), (3, 4), (2, 3), (3, 3)), ((2, 0), (3, 4), (2, 1), (3, 3)),
        ((2, 4), (1, 4), (2, 5), (1, 5)), ((2, 0), (1, 4), (2, 5), (1, 5)),
        ((2, 4), (3, 0), (2, 5), (1, 5)), ((2, 0), (3, 0), (2, 5), (1, 5)),
        ((0, 4), (3, 4), (0, 3), (3, 3)), ((2, 2), (1, 2), (2, 5), (1, 5)),
        ((0, 2), (1, 2), (0, 3), (1, 3)), ((0, 2), (1, 2), (0, 3), (3, 1)),
        ((2, 2), (3, 2), (2, 3), (3, 3)), ((2, 2), (3, 2), (2, 1), (3, 3)),
        ((2, 4), (3, 4), (2, 5), (3, 5)), ((2, 0), (3, 4), (2, 5), (3, 5)),
        ((0, 4), (1, 4), (0, 5), (1, 5)), ((0, 4), (3, 0), (0, 5), (1, 5)),
        ((0, 2), (3, 2), (0, 3), (3, 3)), ((0, 2), (1, 2), (0, 5), (1, 5)),
        ((0, 4), (3, 4), (0, 5), (3, 5)), ((2, 2), (3, 2), (2, 5), (3, 5)),
        ((0, 2), (3, 2), (0, 5), (3, 5)), ((0, 0), (1, 0), (0, 1), (1, 1)),
    )

    _WALL_AUTOTILE = (
        ((2, 2), (1, 2), (2, 1), (1, 1)), ((0, 2), (1, 2), (0, 1), (1, 1)),
        ((2, 0), (1, 0), (2, 1), (1, 1)), ((0, 0), (1, 0), (0, 1), (1, 1)),
        ((2, 2), (3, 2), (2, 1), (3, 1)), ((0, 2), (3, 2), (0, 1), (3, 1)),
        ((2, 0), (3, 0), (2, 1), (3, 1)), ((0, 0), (3, 0), (0, 1), (3, 1)),
        ((2, 2), (1, 2), (2, 3), (1, 3)), ((0, 2), (1, 2), (0, 3), (1, 3)),
        ((2, 0), (1, 0), (2, 3), (1, 3)), ((0, 0), (1, 0), (0, 3), (1, 3)),
        ((2, 2), (3, 2), (2, 3), (3, 3)), ((0, 2), (3, 2), (0, 3), (3, 3)),
        ((2, 0), (3, 0), (2, 3), (3, 3)), ((0, 0), (3, 0), (0, 3), (3, 3)),
    )

    _WATERFALL_AUTOTILE = (
        ((2, 0), (1, 0), (2, 1), (1, 1)),
        ((0, 0), (1, 0), (0, 1), (1, 1)),
        ((2, 0), (3, 0), (2, 1), (3, 1)),
        ((0, 0), (3, 0), (0, 1), (3, 1)),
    )

    def render(self, renderer: Any) -> None:
        if not self._visible or self._disposed or self._map_data is None:
            return
        md = self._map_data
        mw, mh = md.xsize, md.ysize
        if mw <= 0 or mh <= 0:
            return

        vp = self._viewport
        vx = int(vp._rect.x - vp._ox) if vp else 0
        vy = int(vp._rect.y - vp._oy) if vp else 0
        ox = int(self._ox)
        oy = int(self._oy)

        from .graphics import Graphics

        sw, sh = Graphics.width(), Graphics.height()
        start_tx = max(0, ox // 32)
        end_tx = min(mw, (ox + sw) // 32 + 2)
        start_ty = max(0, oy // 32)
        end_ty = min(mh, (oy + sh) // 32 + 2)
        anim_frame = (int(Graphics._props.get("frame_count", 0)) // 30) % 3

        bitmaps = self._bitmaps
        for z in (0, 1, 2):
            for ty in range(start_ty, end_ty):
                dy = vy + ty * 32 - oy
                for tx in range(start_tx, end_tx):
                    tid = md[tx, ty, z]
                    if tid <= 0:
                        continue
                    dx = vx + tx * 32 - ox
                    if tid < 2048:
                        sheet_idx, sx, sy = self._resolve_normal_tile(tid)
                        if sheet_idx < 0 or sheet_idx >= len(bitmaps):
                            continue
                        bmp = bitmaps[sheet_idx]
                        if bmp is None or bmp.disposed():
                            continue
                        tex = bmp.get_texture(renderer)
                        if not tex:
                            continue
                        sdl2.SDL_SetTextureAlphaMod(tex.tx, 255)
                        sdl2.SDL_SetTextureBlendMode(tex.tx, sdl2.SDL_BLENDMODE_BLEND)
                        renderer.copy(
                            tex,
                            srcrect=(sx, sy, 32, 32),
                            dstrect=(dx, dy, 32, 32),
                        )
                    else:
                        sheet_idx, bx, by, table, pat = self._resolve_autotile(
                            tid, anim_frame
                        )
                        if sheet_idx < 0 or sheet_idx >= len(bitmaps):
                            continue
                        bmp = bitmaps[sheet_idx]
                        if bmp is None or bmp.disposed():
                            continue
                        tex = bmp.get_texture(renderer)
                        if not tex:
                            continue
                        sdl2.SDL_SetTextureAlphaMod(tex.tx, 255)
                        sdl2.SDL_SetTextureBlendMode(tex.tx, sdl2.SDL_BLENDMODE_BLEND)
                        q = table[pat % len(table)]
                        renderer.copy(tex, srcrect=(bx + q[0][0] * 16, by + q[0][1] * 16, 16, 16), dstrect=(dx, dy, 16, 16))
                        renderer.copy(tex, srcrect=(bx + q[1][0] * 16, by + q[1][1] * 16, 16, 16), dstrect=(dx + 16, dy, 16, 16))
                        renderer.copy(tex, srcrect=(bx + q[2][0] * 16, by + q[2][1] * 16, 16, 16), dstrect=(dx, dy + 16, 16, 16))
                        renderer.copy(tex, srcrect=(bx + q[3][0] * 16, by + q[3][1] * 16, 16, 16), dstrect=(dx + 16, dy + 16, 16, 16))

    @staticmethod
    def _resolve_normal_tile(tid: int) -> tuple[int, int, int]:
        """Map a non-autotile RGSS3 tile ID (`B`..`E` or `A5`) to ``(sheet, sx, sy)``."""
        if 1 <= tid < 1024:
            sheet = 5 + tid // 256
            sx = (tid // 128 % 2 * 8 + tid % 8) * 32
            sy = (tid % 256 // 8 % 16) * 32
            return (sheet, sx, sy)
        if 1536 <= tid < 1664:
            sub = tid - 1536
            return (4, (sub % 8) * 32, (sub // 8) * 32)
        return (-1, 0, 0)

    @classmethod
    def _resolve_autotile(
        cls, tid: int, anim_frame: int = 0
    ) -> tuple[int, int, int, tuple, int]:
        """Map an RGSS3 autotile ID (`>= 2048`) to ``(sheet, bx, by, table, pattern)``."""
        kind, pat = divmod(tid - 2048, 48)
        if kind < 16:
            # A1 sheet (index 0): water, animated water, waterfalls
            if kind in (0, 1, 2, 3):
                # Animated water / deep water / lotus
                if kind == 0:
                    bx, by = anim_frame * 64, 0
                elif kind == 1:
                    bx, by = anim_frame * 64, 96
                elif kind == 2:
                    bx, by = 192, 0
                else:
                    bx, by = 192, 96
                return (0, bx, by, cls._FLOOR_AUTOTILE, pat)
            pair = (kind - 4) // 2
            is_waterfall = (kind % 2) == 1
            group_x = 256 if pair in (2, 3, 5) else 0
            band_y = (1 + (pair // 2)) * 96 if pair < 4 else (2 + pair - 4) * 96
            # Standard A1 layout for kinds 4..15:
            # (4,5)->(0,192)/(192,192), (6,7)->(0,288)/(192,288),
            # (8,9)->(256,0)/(448,0), (10,11)->(256,96)/(448,96),
            # (12,13)->(256,192)/(448,192), (14,15)->(256,288)/(448,288)
            a1_pos = (
                (0, 192), (192, 192),
                (0, 288), (192, 288),
                (256, 0), (448, 0),
                (256, 96), (448, 96),
                (256, 192), (448, 192),
                (256, 288), (448, 288),
            )
            bx, by = a1_pos[kind - 4]
            if is_waterfall:
                return (0, bx, by + (anim_frame % 3) * 32, cls._WATERFALL_AUTOTILE, pat)
            return (0, bx + anim_frame * 64, by, cls._FLOOR_AUTOTILE, pat)
        if kind < 48:
            # A2 sheet (index 1): 8x4 blocks of 64x96
            k = kind - 16
            return (1, (k % 8) * 64, (k // 8) * 96, cls._FLOOR_AUTOTILE, pat)
        if kind < 80:
            # A3 sheet (index 2): 8x4 blocks of 64x64 walls/roofs
            k = kind - 48
            return (2, (k % 8) * 64, (k // 8) * 64, cls._WALL_AUTOTILE, pat)
        if kind < 128:
            # A4 sheet (index 3): 8x6 blocks (even rows 64x96 ceiling, odd rows 64x64 wall)
            k = kind - 80
            col = k % 8
            row = k // 8
            bx = col * 64
            by = (row // 2) * 160 + (96 if row % 2 else 0)
            tbl = cls._WALL_AUTOTILE if (row % 2) else cls._FLOOR_AUTOTILE
            return (3, bx, by, tbl, pat)
        return (-1, 0, 0, cls._FLOOR_AUTOTILE, 0)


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
        self.z = 100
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
        from ..ruby.array import Array
        from ..ruby.hash import Hash

        if "_handler" not in self.__dict__:
            self._handler = Hash()
        if "_list" not in self.__dict__:
            self._list = Array()
        self.arrows_visible = True
        self.pause = False

    def render(self, renderer: Any) -> None:
        """Render the window: windowskin background + contents bitmap."""
        if not self._visible:
            return
        openness = max(0, min(255, int(self._openness)))
        if openness <= 0:
            return

        # Apply viewport offset if assigned
        vp = self._viewport
        vx = vp._rect.x - vp._ox if vp else 0
        vy = vp._rect.y - vp._oy if vp else 0

        wx = int(self._x + vx)
        wy = int(self._y + vy)
        ww = int(self._width)
        wh = int(self._height)
        if ww <= 0 or wh <= 0:
            return

        open_h = (wh * openness) // 255
        open_y = wy + (wh - open_h) // 2

        # Draw window background from windowskin (if available)
        if self._windowskin and self._opacity > 0 and open_h > 0:
            self._render_background(renderer, wx, open_y, ww, open_h)

        if openness < 255:
            return

        # Draw contents bitmap (only when completely open)
        if self._contents and self._contents_opacity > 0:
            texture = self._contents.get_texture(renderer)
            if texture:
                sdl2.SDL_SetTextureAlphaMod(
                    texture.tx, max(0, min(255, int(self._contents_opacity)))
                )
                pad = int(self._padding)
                cx = wx + pad
                cy = wy + pad
                cw = max(0, ww - pad * 2)
                ch = max(0, wh - pad - int(self._padding_bottom))
                renderer.copy(
                    texture,
                    srcrect=(int(self._ox), int(self._oy), cw, ch),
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

    def handle(self, *args: Any) -> bool:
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

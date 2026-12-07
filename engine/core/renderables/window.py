"""RGSS3 ``Window``: 9-slice windowskin, contents bitmap, cursor, pause & scroll arrows."""

from __future__ import annotations

from typing import Any

import sdl2

from engine.builtin import Color, Rect, Tone

from .base import Renderable
from .bitmap import Bitmap
from .viewport import Viewport


class Window(Renderable):
    """A window with a windowskin and contents bitmap."""

    _RGSS_PROPS: frozenset[str] = Renderable._RGSS_PROPS | frozenset({
        "windowskin", "contents", "cursor_rect", "active", "arrows_visible",
        "pause", "width", "height", "padding", "padding_bottom",
        "opacity", "back_opacity", "contents_opacity", "openness", "tone",
    })

    def __init__(
        self,
        x: int = 0,
        y: int = 0,
        width: int = 0,
        height: int = 0,
        viewport: Viewport | None = None,
    ) -> None:
        super().__init__(viewport)
        self._rgss_windowskin = None
        self._rgss_contents = Bitmap(1, 1)
        self._rgss_x = x
        self._rgss_y = y
        self._rgss_width = width
        self._rgss_height = height
        self._rgss_z = 100
        self._index = -1
        self._rgss_cursor_rect = Rect(0, 0, 0, 0)
        self._rgss_active = True
        self._rgss_openness = 255
        self._rgss_padding = 12
        self._rgss_padding_bottom = 12
        self._rgss_opacity = 255
        self._rgss_back_opacity = 200
        self._rgss_contents_opacity = 255
        self._rgss_tone = Tone(0, 0, 0, 0)
        from engine.ruby.array import Array
        from engine.ruby.hash import Hash

        if "_handler" not in self.__dict__:
            self._handler = Hash()
        if "_list" not in self.__dict__:
            self._list = Array()
        self._rgss_arrows_visible = True
        self._rgss_pause = False

    def render(self, renderer: Any) -> None:
        """Render the window: windowskin background + contents bitmap."""
        if not self._rgss_visible:
            return
        openness = max(0, min(255, int(self._rgss_openness)))
        if openness <= 0:
            return

        # Apply viewport offset if assigned
        vp = self._rgss_viewport
        vx = vp._rgss_rect.x - vp._rgss_ox if vp else 0
        vy = vp._rgss_rect.y - vp._rgss_oy if vp else 0

        wx = int(self._rgss_x + vx)
        wy = int(self._rgss_y + vy)
        ww = int(self._rgss_width)
        wh = int(self._rgss_height)
        if ww <= 0 or wh <= 0:
            return

        open_h = (wh * openness) // 255
        open_y = wy + (wh - open_h) // 2

        # Draw window background from windowskin (if available)
        if self._rgss_windowskin and self._rgss_opacity > 0 and open_h > 0:
            self._render_background(renderer, wx, open_y, ww, open_h)

        if openness < 255:
            return

        # Draw contents bitmap (only when completely open)
        if self._rgss_contents and self._rgss_contents_opacity > 0:
            texture = self._rgss_contents.get_texture(renderer)
            if texture:
                sdl2.SDL_SetTextureAlphaMod(
                    texture.tx, max(0, min(255, int(self._rgss_contents_opacity)))
                )
                pad = int(self._rgss_padding)
                cx = wx + pad
                cy = wy + pad
                cw = max(0, ww - pad * 2)
                ch = max(0, wh - pad - int(self._rgss_padding_bottom))
                renderer.copy(
                    texture,
                    srcrect=(int(self._rgss_ox), int(self._rgss_oy), cw, ch),
                    dstrect=(cx, cy, cw, ch),
                )

        # Draw cursor rectangle (selection highlight)
        if self._rgss_cursor_rect and self._rgss_windowskin:
            self._render_cursor(renderer, wx, wy)

        # Draw scroll arrows and message pause indicator
        if self._rgss_windowskin:
            self._render_arrows_and_pause(renderer, wx, wy, ww, wh)

    def _render_arrows_and_pause(
        self, renderer: Any, wx: int, wy: int, ww: int, wh: int
    ) -> None:
        """Render scroll arrows (`arrows_visible`) and message `pause` indicator."""
        skin = self._rgss_windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return
        from ..graphics import Graphics

        fc = int(Graphics._props.get("frame_count", 0))
        sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(texture.tx, 255)

        if self._rgss_arrows_visible and self._rgss_contents and self._rgss_opacity > 0:
            pad = int(self._rgss_padding)
            cw = max(0, ww - pad * 2)
            ch = max(0, wh - pad - int(self._rgss_padding_bottom))
            ox = int(self._rgss_ox)
            oy = int(self._rgss_oy)
            if self._rgss_contents.height() - oy > ch:
                renderer.copy(
                    texture,
                    srcrect=(88, 40, 16, 8),
                    dstrect=(wx + ww // 2 - 8, wy + wh - 12, 16, 8),
                )
            if oy > 0:
                renderer.copy(
                    texture,
                    srcrect=(88, 16, 16, 8),
                    dstrect=(wx + ww // 2 - 8, wy + 4, 16, 8),
                )
            if self._rgss_contents.width() - ox > cw:
                renderer.copy(
                    texture,
                    srcrect=(104, 24, 8, 16),
                    dstrect=(wx + ww - 12, wy + wh // 2 - 8, 8, 16),
                )
            if ox > 0:
                renderer.copy(
                    texture,
                    srcrect=(80, 24, 8, 16),
                    dstrect=(wx + 4, wy + wh // 2 - 8, 8, 16),
                )

        if self._rgss_pause:
            p_frame = (fc // 8) % 4
            psx = 96 + (p_frame % 2) * 16
            psy = 64 + (p_frame // 2) * 16
            renderer.copy(
                texture,
                srcrect=(psx, psy, 16, 16),
                dstrect=(wx + ww // 2 - 8, wy + wh - 16, 16, 16),
            )

    def _render_cursor(self, renderer: Any, wx: int, wy: int) -> None:
        """Draw the cursor rectangle from the windowskin (with RGSS3 active pulse)."""
        cr = self._rgss_cursor_rect
        if cr is None:
            return
        cw = int(cr.width)
        ch = int(cr.height)
        if cw <= 0 or ch <= 0:
            return
        skin = self._rgss_windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return

        from ..graphics import Graphics

        fc = int(Graphics._props.get("frame_count", 0))
        if self._rgss_active:
            step = (fc % 40)
            tri = step if step < 20 else (40 - step)
            c_alpha = max(128, 255 - tri * 4)
        else:
            c_alpha = 128
        sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(texture.tx, c_alpha)

        pad = int(self._rgss_padding)
        cx = wx + pad + int(cr.x)
        cy = wy + pad + int(cr.y)

        # 9-slice from (64, 64, 32, 32), border thickness 2px
        b = 2
        sx, sy = 64, 64
        sw, sh = 32, 32
        iw, ih = sw - b * 2, sh - b * 2

        if cw > b * 2 and ch > b * 2:
            renderer.copy(
                texture,
                srcrect=(sx + b, sy + b, iw, ih),
                dstrect=(cx + b, cy + b, cw - b * 2, ch - b * 2),
            )
        renderer.copy(texture, srcrect=(sx, sy, b, b), dstrect=(cx, cy, b, b))
        renderer.copy(texture, srcrect=(sx + sw - b, sy, b, b), dstrect=(cx + cw - b, cy, b, b))
        renderer.copy(texture, srcrect=(sx, sy + sh - b, b, b), dstrect=(cx, cy + ch - b, b, b))
        renderer.copy(texture, srcrect=(sx + sw - b, sy + sh - b, b, b), dstrect=(cx + cw - b, cy + ch - b, b, b))
        if cw > b * 2:
            renderer.copy(texture, srcrect=(sx + b, sy, iw, b), dstrect=(cx + b, cy, cw - b * 2, b))
            renderer.copy(texture, srcrect=(sx + b, sy + sh - b, iw, b), dstrect=(cx + b, cy + ch - b, cw - b * 2, b))
        if ch > b * 2:
            renderer.copy(texture, srcrect=(sx, sy + b, b, ih), dstrect=(cx, cy + b, b, ch - b * 2))
            renderer.copy(texture, srcrect=(sx + sw - b, sy + b, b, ih), dstrect=(cx + cw - b, cy + b, b, ch - b * 2))
        sdl2.SDL_SetTextureAlphaMod(texture.tx, 255)

    def _render_background(
        self, renderer: Any, x: int, y: int, w: int, h: int
    ) -> None:
        """Draw the window background (gradient + tone + tiled pattern) and 9-slice border."""
        skin = self._rgss_windowskin
        if skin is None or skin._sdl_surface is None:
            return
        texture = skin.get_texture(renderer)
        if texture is None:
            return

        win_op = max(0, min(255, int(self._rgss_opacity)))
        back_op = max(0, min(255, int(self._rgss_back_opacity)))
        bg_alpha = (win_op * back_op) // 255

        bx, by, bw, bh = x + 2, y + 2, max(0, w - 4), max(0, h - 4)
        if bg_alpha > 0 and bw > 0 and bh > 0:
            tone = self._rgss_tone
            tr = int(tone._red) if tone is not None else 0
            tg = int(tone._green) if tone is not None else 0
            tb = int(tone._blue) if tone is not None else 0
            sdl2.SDL_SetTextureColorMod(
                texture.tx,
                max(0, min(255, 255 + min(0, tr))),
                max(0, min(255, 255 + min(0, tg))),
                max(0, min(255, 255 + min(0, tb))),
            )
            sdl2.SDL_SetTextureAlphaMod(texture.tx, bg_alpha)
            renderer.copy(
                texture,
                srcrect=(0, 0, 64, 64),
                dstrect=(bx, by, bw, bh),
            )
            # Positive window tone highlight
            if tr > 0 or tg > 0 or tb > 0:
                sdlr = renderer.sdlrenderer
                sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_ADD)
                sdl2.SDL_SetRenderDrawColor(
                    sdlr,
                    min(255, max(0, tr) * bg_alpha // 255),
                    min(255, max(0, tg) * bg_alpha // 255),
                    min(255, max(0, tb) * bg_alpha // 255),
                    255,
                )
                sdl2.SDL_RenderFillRect(sdlr, sdl2.SDL_Rect(bx, by, bw, bh))
                sdl2.SDL_SetRenderDrawBlendMode(sdlr, sdl2.SDL_BLENDMODE_BLEND)

            # Tiled pattern overlay from (0, 64, 64, 64)
            if skin.height() >= 128:
                sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
                sdl2.SDL_SetTextureAlphaMod(texture.tx, bg_alpha)
                for ty_off in range(0, bh, 64):
                    th_p = min(64, bh - ty_off)
                    for tx_off in range(0, bw, 64):
                        tw_p = min(64, bw - tx_off)
                        renderer.copy(
                            texture,
                            srcrect=(0, 64, tw_p, th_p),
                            dstrect=(bx + tx_off, by + ty_off, tw_p, th_p),
                        )

        # Frame: 9-slice border from (64, 0) 64x64 region at window opacity
        sdl2.SDL_SetTextureColorMod(texture.tx, 255, 255, 255)
        sdl2.SDL_SetTextureAlphaMod(texture.tx, win_op)
        renderer.copy(texture, srcrect=(64, 0, 16, 16), dstrect=(x, y, 16, 16))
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
        sdl2.SDL_SetTextureAlphaMod(texture.tx, 255)

    def standard_padding(self) -> int:
        """Ruby ``Window_Base#standard_padding``."""
        return 12

    def set_width(self, value: int) -> None:
        """Ruby ``Window#width=``."""
        self._rgss_width = int(value)

    def set_height(self, value: int) -> None:
        """Ruby ``Window#height=``."""
        self._rgss_height = int(value)

    def set_padding(self, value: int) -> None:
        """Ruby ``Window#padding=``."""
        self._rgss_padding = int(value)

    def set_padding_bottom(self, value: int) -> None:
        """Ruby ``Window#padding_bottom=``."""
        self._rgss_padding_bottom = int(value)

    def set_active(self, value: bool) -> None:
        """Ruby ``Window#active=``."""
        self._rgss_active = bool(value)

    def set_opacity(self, value: int) -> None:
        """Ruby ``Window#opacity=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_opacity = max(0, min(255, int(value)))

    def set_back_opacity(self, value: int) -> None:
        """Ruby ``Window#back_opacity=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_back_opacity = max(0, min(255, int(value)))

    def set_contents_opacity(self, value: int) -> None:
        """Ruby ``Window#contents_opacity=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_contents_opacity = max(0, min(255, int(value)))

    def set_openness(self, value: int) -> None:
        """Ruby ``Window#openness=`` (clamped to 0..255 per RGSS3)."""
        self._rgss_openness = max(0, min(255, int(value)))

    def set_windowskin(self, value: Any) -> None:
        """Ruby ``Window#windowskin=``."""
        object.__setattr__(self, "_rgss_windowskin", value)

    def set_contents(self, value: Any) -> None:
        """Ruby ``Window#contents=``."""
        object.__setattr__(self, "_rgss_contents", value)

    def set_cursor_rect(self, value: Any) -> None:
        """Ruby ``Window#cursor_rect=``."""
        object.__setattr__(self, "_rgss_cursor_rect", value)

    def set_tone(self, value: Any) -> None:
        """Ruby ``Window#tone=``."""
        object.__setattr__(self, "_rgss_tone", value)

    def set_arrows_visible(self, value: Any) -> None:
        """Ruby ``Window#arrows_visible=``."""
        object.__setattr__(self, "_rgss_arrows_visible", bool(value))

    def set_pause(self, value: Any) -> None:
        """Ruby ``Window#pause=``."""
        object.__setattr__(self, "_rgss_pause", bool(value))

    def padding(self) -> int:
        """Ruby ``Window#padding``."""
        return self._rgss_padding

    def padding_bottom(self) -> int:
        """Ruby ``Window#padding_bottom``."""
        return self._rgss_padding_bottom

    def update_padding(self) -> None:
        """Ruby ``Window_Base#update_padding``."""
        pass

    def update(self) -> None:
        """Per-frame update."""
        pass

    def open_is(self) -> bool:
        """Ruby ``Window#open?``."""
        return self._rgss_openness >= 255

    def close_is(self) -> bool:
        """Ruby ``Window#close?``."""
        return self._rgss_openness <= 0

    def activate(self) -> Window:
        """Ruby ``Window#activate``."""
        self._rgss_active = True
        return self

    def deactivate(self) -> Window:
        """Ruby ``Window#deactivate``."""
        self._rgss_active = False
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
        w = max(0, self._rgss_width - self._rgss_padding * 2)
        h = max(0, self._rgss_height - self._rgss_padding * 2)
        self.contents = Bitmap(w, h)

    def dispose(self) -> None:
        """Dispose the window."""
        if "_fiber" in self.__dict__:
            self._fiber = None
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
        return max(0, self._rgss_width - self._rgss_padding * 2)

    def contents_height(self) -> int:
        """Ruby ``Window_Selectable#contents_height``."""
        return max(0, self._rgss_height - self._rgss_padding * 2)

    def draw_text(self, *args: Any) -> None:
        """Ruby ``Bitmap#draw_text`` — delegate to contents bitmap."""
        if self._rgss_contents:
            self._rgss_contents.draw_text(*args)

    def text_size(self, str_: str) -> Rect:
        """Ruby ``Bitmap#text_size`` — delegate to contents bitmap."""
        if self._rgss_contents:
            return self._rgss_contents.text_size(str_)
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
        rect._width = self._rgss_width - self._rgss_padding * 2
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

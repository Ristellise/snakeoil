# Transpiled by SnakeOil
_base_Window_MapName = globals().get('Window_MapName', Window_Base)

class Window_MapName(_base_Window_MapName):

    def __init__(self):
        super().__init__(0, 0, self.window_width(), self.fitting_height(1))
        self.opacity = 0
        self.contents_opacity = 0
        self._show_count = 0
        self.refresh()

    def window_width(self):
        return 240

    def update(self):
        super().update()
        if _ruby_truthy(self._show_count > 0 and g.game_map.name_display()):
            self.update_fadein()
            self._show_count -= 1
        else:
            return self.update_fadeout()

    def update_fadein(self):
        self.contents_opacity += 16

    def update_fadeout(self):
        self.contents_opacity -= 16

    def open(self):
        self.refresh()
        self._show_count = 150
        self.contents_opacity = 0
        return self

    def close(self):
        self._show_count = 0
        return self

    def refresh(self):
        self.contents().clear()
        if not _ruby_truthy(g.game_map.display_name().empty_is()):
            self.draw_background(self.contents().rect())
            return self.draw_text(self.contents().rect(), g.game_map.display_name(), 1)

    def draw_background(self, rect):
        temp_rect = rect.clone()
        temp_rect.width /= 2
        self.contents().gradient_fill_rect(temp_rect, self.back_color2(), self.back_color1())
        temp_rect.x = temp_rect.width()
        return self.contents().gradient_fill_rect(temp_rect, self.back_color1(), self.back_color2())

    def back_color1(self):
        return Color(0, 0, 0, 192)

    def back_color2(self):
        return Color(0, 0, 0, 0)
Window_MapName = _reopen_class(Window_MapName, _base_Window_MapName)
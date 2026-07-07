# Transpiled by SnakeOil
_base_Window_ScrollText = globals().get('Window_ScrollText', Window_Base)

class Window_ScrollText(_base_Window_ScrollText):

    def __init__(self):
        super().__init__(0, 0, Graphics.width(), Graphics.height())
        self.opacity = 0
        self.arrows_visible = False
        self.hide()

    def update(self):
        super().update()
        if _ruby_truthy(g.game_message.scroll_mode()):
            if _ruby_truthy(self._text):
                self.update_message()
            if _ruby_truthy(not self._text and g.game_message.has_text_is()):
                return self.start_message()

    def start_message(self):
        self._text = g.game_message.all_text()
        self.refresh()
        return self.show()

    def refresh(self):
        self.reset_font_settings()
        self.update_all_text_height()
        self.create_contents()
        self.draw_text_ex(4, 0, self._text)
        self.oy = self._scroll_pos = -self.height()

    def update_all_text_height(self):
        self._all_text_height = 1

        def _block_1054(line):
            self._all_text_height += self.calc_line_height(line, False)
        self.convert_escape_characters(self._text).each_line(_block_1054)
        return self.reset_font_settings()

    def contents_height(self):
        self._all_text_height
        self._all_text_height
        return super().contents_height()

    def update_message(self):
        self._scroll_pos += self.scroll_speed()
        self.oy = self._scroll_pos
        if _ruby_truthy(self._scroll_pos >= self.contents().height()):
            return self.terminate_message()

    def scroll_speed(self):
        return g.game_message.scroll_speed() * (1.0 if _ruby_truthy(self.show_fast_is()) else 0.5)

    def show_fast_is(self):
        return not g.game_message.scroll_no_fast() and (Input.press_is('A') or Input.press_is('C'))

    def terminate_message(self):
        self._text = None
        g.game_message.clear()
        return self.hide()
Window_ScrollText = _reopen_class(Window_ScrollText, _base_Window_ScrollText)
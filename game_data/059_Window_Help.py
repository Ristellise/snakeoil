# Transpiled by SnakeOil
_base_Window_Help = globals().get('Window_Help', Window_Base)

class Window_Help(_base_Window_Help):

    def __init__(self, line_number=2):
        super().__init__(0, 0, Graphics.width(), self.fitting_height(line_number))

    def set_text(self, text):
        if _ruby_truthy(text != self._text):
            self._text = text
            return self.refresh()

    def clear(self):
        return self.set_text(RubyString(''))

    def set_item(self, item):
        return self.set_text(item.description() if _ruby_truthy(item) else RubyString(''))

    def refresh(self):
        self.contents().clear()
        return self.draw_text_ex(4, 0, self._text)
Window_Help = _reopen_class(Window_Help, _base_Window_Help)
# Transpiled by SnakeOil
_base_Window_SaveFile = globals().get('Window_SaveFile', Window_Base)

class Window_SaveFile(_base_Window_SaveFile):
    attr_reader('selected')

    def __init__(self, height, index):
        super().__init__(0, index * height, Graphics.width(), height)
        self._file_index = index
        self.refresh()
        self._selected = False

    def refresh(self):
        self.contents().clear()
        self.change_color(self.normal_color())
        name = Vocab.File + RubyString(f' {self._file_index + 1}')
        self.draw_text(4, 0, 200, self.line_height(), name)
        self._name_width = self.text_size(name).width()
        self.draw_party_characters(152, 58)
        return self.draw_playtime(0, self.contents().height() - self.line_height(), self.contents().width() - 4, 2)

    def draw_party_characters(self, x, y):
        header = DataManager.load_header(self._file_index)
        if not _ruby_truthy(header):
            return

        def _block_1042(data, i):
            return self.draw_character(data[0], data[1], x + i * 48, y)
        return header['characters'].each_with_index(_block_1042)

    def draw_playtime(self, x, y, width, align):
        header = DataManager.load_header(self._file_index)
        if not _ruby_truthy(header):
            return
        return self.draw_text(x, y, width, self.line_height(), header['playtime_s'], 2)

    def set_selected(self, selected):
        self._selected = selected
        return self.update_cursor()

    def update_cursor(self):
        if _ruby_truthy(self._selected):
            return self.cursor_rect().set(0, 0, self._name_width + 8, self.line_height())
        else:
            return self.cursor_rect().empty()
Window_SaveFile = _reopen_class(Window_SaveFile, _base_Window_SaveFile)
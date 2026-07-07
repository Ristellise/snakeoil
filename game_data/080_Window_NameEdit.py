# Transpiled by SnakeOil
_base_Window_NameEdit = globals().get('Window_NameEdit', Window_Base)

class Window_NameEdit(_base_Window_NameEdit):
    attr_reader('name')
    attr_reader('index')
    attr_reader('max_char')

    def __init__(self, actor, max_char):
        x = (Graphics.width() - 360) / 2
        y = (Graphics.height() - (self.fitting_height(4) + self.fitting_height(9) + 8)) / 2
        super().__init__(x, y, 360, self.fitting_height(4))
        self._actor = actor
        self._max_char = max_char
        self._default_name = self._name = actor.name()[0, self._max_char]
        self._index = len(self._name)
        self.deactivate()
        self.refresh()

    def restore_default(self):
        self._name = self._default_name
        self._index = len(self._name)
        self.refresh()
        return not self._name.empty_is()

    def add(self, ch):
        if _ruby_truthy(self._index >= self._max_char):
            return False
        self._name += ch
        self._index += 1
        self.refresh()
        return True

    def back(self):
        if _ruby_truthy(self._index == 0):
            return False
        self._index -= 1
        self._name = self._name[0, self._index]
        self.refresh()
        return True

    def face_width(self):
        return 96

    def char_width(self):
        return self.text_size(RubyString('あ') if _ruby_truthy(g.game_system.japanese_is()) else RubyString('A')).width()

    def left(self):
        name_center = (self.contents_width() + self.face_width()) / 2
        name_width = (self._max_char + 1) * self.char_width()
        return Array([name_center - name_width / 2, self.contents_width() - name_width]).min()

    def item_rect(self, index):
        return Rect(self.left() + index * self.char_width(), 36, self.char_width(), self.line_height())

    def underline_rect(self, index):
        rect = self.item_rect(index)
        rect.x += 1
        rect.y += rect.height() - 4
        rect.width -= 2
        rect.height = 2
        return rect

    def underline_color(self):
        color = self.normal_color()
        color.alpha = 48
        return color

    def draw_underline(self, index):
        return self.contents().fill_rect(self.underline_rect(index), self.underline_color())

    def draw_char(self, index):
        rect = self.item_rect(index)
        rect.x -= 1
        rect.width += 4
        self.change_color(self.normal_color())
        return self.draw_text(rect, self._name[index] or RubyString(''))

    def refresh(self):
        self.contents().clear()
        self.draw_actor_face(self._actor, 0, 0)

        def _block_1047(i):
            return self.draw_underline(i)
        _RGSS.times(self._max_char, _block_1047)

        def _block_1048(i):
            return self.draw_char(i)
        _RGSS.times(len(self._name), _block_1048)
        return self.cursor_rect().set(self.item_rect(self._index))
Window_NameEdit = _reopen_class(Window_NameEdit, _base_Window_NameEdit)
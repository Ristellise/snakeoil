# Transpiled by SnakeOil
_base_Window_DebugLeft = globals().get('Window_DebugLeft', Window_Selectable)

class Window_DebugLeft(_base_Window_DebugLeft):
    cls_last_top_row = 0
    cls_last_index = 0
    attr_reader('right_window')

    def __init__(self, x, y):
        super().__init__(x, y, self.window_width(), self.window_height())
        self.refresh()
        self.top_row = self.cls_last_top_row
        self.select(self.cls_last_index)
        self.activate()

    def window_width(self):
        return 164

    def window_height(self):
        return Graphics.height()

    def item_max(self):
        return self._item_max or 0

    def update(self):
        super().update()
        if not _ruby_truthy(self._right_window):
            return
        self._right_window.mode = self.mode()
        self._right_window.top_id = self.top_id()

    def mode(self):
        return self.index() < self._switch_max

    def top_id(self):
        return (self.index() - (0 if _ruby_truthy(self.index() < self._switch_max) else self._switch_max)) * 10 + 1

    def refresh(self):
        self._switch_max = (len(g.data_system.switches()) - 1 + 9) / 10
        self._variable_max = (len(g.data_system.variables()) - 1 + 9) / 10
        self._item_max = self._switch_max + self._variable_max
        self.create_contents()
        return self.draw_all_items()

    def draw_item(self, index):
        if _ruby_truthy(index < self._switch_max):
            n = index * 10
            text = sprintf(RubyString('S [%04d-%04d]'), n + 1, n + 10)
        else:
            n = (index - self._switch_max) * 10
            text = sprintf(RubyString('V [%04d-%04d]'), n + 1, n + 10)
        return self.draw_text(self.item_rect_for_text(index), text)

    def process_cancel(self):
        super().process_cancel()
        self.cls_last_top_row = self.top_row()
        self.cls_last_index = self.index()

    def set_right_window(self, right_window):
        self._right_window = right_window
        return self.update()
Window_DebugLeft = _reopen_class(Window_DebugLeft, _base_Window_DebugLeft)
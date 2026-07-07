# Transpiled by SnakeOil
_base_Window_Selectable = globals().get('Window_Selectable', Window_Base)

class Window_Selectable(_base_Window_Selectable):
    attr_reader('index')
    attr_reader('help_window')
    attr_accessor('cursor_fix')
    attr_accessor('cursor_all')

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._index = -1
        self._handler = Hash({})
        self._cursor_fix = False
        self._cursor_all = False
        self.update_padding()
        self.deactivate()

    def col_max(self):
        return 1

    def spacing(self):
        return 32

    def item_max(self):
        return 0

    def item_width(self):
        return (self.width() - self.standard_padding() * 2 + self.spacing()) / self.col_max() - self.spacing()

    def item_height(self):
        return self.line_height()

    def row_max(self):
        return Array([(self.item_max() + self.col_max() - 1) / self.col_max(), 1]).max()

    def contents_height(self):
        return Array([super().contents_height() - super().contents_height() % self.item_height(), self.row_max() * self.item_height()]).max()

    def update_padding(self):
        super().update_padding()
        return self.update_padding_bottom()

    def update_padding_bottom(self):
        surplus = (self.height() - self.standard_padding() * 2) % self.item_height()
        self.padding_bottom = self.padding() + surplus

    def set_height(self, height):
        super().set_height(height)
        return self.update_padding()

    def set_active(self, active):
        super().set_active(active)
        self.update_cursor()
        return self.call_update_help()

    def set_index(self, index):
        self._index = index
        self.update_cursor()
        return self.call_update_help()

    def select(self, index):
        if _ruby_truthy(index):
            self.index = index

    def unselect(self):
        self.index = -1

    def row(self):
        return self.index() / self.col_max()

    def top_row(self):
        return self.oy() / self.item_height()

    def set_top_row(self, row):
        if _ruby_truthy(row < 0):
            row = 0
        if _ruby_truthy(row > self.row_max() - 1):
            row = self.row_max() - 1
        self.oy = row * self.item_height()

    def page_row_max(self):
        return (self.height() - self.padding() - self.padding_bottom()) / self.item_height()

    def page_item_max(self):
        return self.page_row_max() * self.col_max()

    def horizontal_is(self):
        return self.page_row_max() == 1

    def bottom_row(self):
        return self.top_row() + self.page_row_max() - 1

    def set_bottom_row(self, row):
        self.top_row = row - (self.page_row_max() - 1)

    def item_rect(self, index):
        rect = Rect()
        rect.width = self.item_width()
        rect.height = self.item_height()
        rect.x = index % self.col_max() * (self.item_width() + self.spacing())
        rect.y = index / self.col_max() * self.item_height()
        return rect

    def item_rect_for_text(self, index):
        rect = self.item_rect(index)
        rect.x += 4
        rect.width -= 8
        return rect

    def set_help_window(self, help_window):
        self._help_window = help_window
        return self.call_update_help()

    def set_handler(self, symbol, method):
        return _aset(self._handler, symbol, method)

    def handle_is(self, symbol):
        return self._handler.include_is(symbol)

    def call_handler(self, symbol):
        if _ruby_truthy(self.handle_is(symbol)):
            return self._handler[symbol].call()

    def cursor_movable_is(self):
        return (((self.active() and self.open_is()) and (not self._cursor_fix)) and (not self._cursor_all)) and self.item_max() > 0

    def cursor_down(self, wrap=False):
        if _ruby_truthy(self.index() < self.item_max() - self.col_max() or (wrap and self.col_max() == 1)):
            return self.select((self.index() + self.col_max()) % self.item_max())

    def cursor_up(self, wrap=False):
        if _ruby_truthy(self.index() >= self.col_max() or (wrap and self.col_max() == 1)):
            return self.select((self.index() - self.col_max() + self.item_max()) % self.item_max())

    def cursor_right(self, wrap=False):
        if _ruby_truthy(self.col_max() >= 2 and (self.index() < self.item_max() - 1 or (wrap and self.horizontal_is()))):
            return self.select((self.index() + 1) % self.item_max())

    def cursor_left(self, wrap=False):
        if _ruby_truthy(self.col_max() >= 2 and (self.index() > 0 or (wrap and self.horizontal_is()))):
            return self.select((self.index() - 1 + self.item_max()) % self.item_max())

    def cursor_pagedown(self):
        if _ruby_truthy(self.top_row() + self.page_row_max() < self.row_max()):
            self.top_row += self.page_row_max()
            return self.select(Array([self._index + self.page_item_max(), self.item_max() - 1]).min())

    def cursor_pageup(self):
        if _ruby_truthy(self.top_row() > 0):
            self.top_row -= self.page_row_max()
            return self.select(Array([self._index - self.page_item_max(), 0]).max())

    def update(self):
        super().update()
        self.process_cursor_move()
        return self.process_handling()

    def process_cursor_move(self):
        if not _ruby_truthy(self.cursor_movable_is()):
            return
        last_index = self._index
        if _ruby_truthy(Input.repeat_is('DOWN')):
            self.cursor_down(Input.trigger_is('DOWN'))
        if _ruby_truthy(Input.repeat_is('UP')):
            self.cursor_up(Input.trigger_is('UP'))
        if _ruby_truthy(Input.repeat_is('RIGHT')):
            self.cursor_right(Input.trigger_is('RIGHT'))
        if _ruby_truthy(Input.repeat_is('LEFT')):
            self.cursor_left(Input.trigger_is('LEFT'))
        if _ruby_truthy(not self.handle_is('pagedown') and Input.trigger_is('R')):
            self.cursor_pagedown()
        if _ruby_truthy(not self.handle_is('pageup') and Input.trigger_is('L')):
            self.cursor_pageup()
        if _ruby_truthy(self._index != last_index):
            return Sound.play_cursor()

    def process_handling(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(self.ok_enabled_is() and Input.trigger_is('C')):
            return self.process_ok()
        if _ruby_truthy(self.cancel_enabled_is() and Input.trigger_is('B')):
            return self.process_cancel()
        if _ruby_truthy(self.handle_is('pagedown') and Input.trigger_is('R')):
            return self.process_pagedown()
        if _ruby_truthy(self.handle_is('pageup') and Input.trigger_is('L')):
            return self.process_pageup()

    def ok_enabled_is(self):
        return self.handle_is('ok')

    def cancel_enabled_is(self):
        return self.handle_is('cancel')

    def process_ok(self):
        if _ruby_truthy(self.current_item_enabled_is()):
            Sound.play_ok()
            Input.update()
            self.deactivate()
            return self.call_ok_handler()
        else:
            return Sound.play_buzzer()

    def call_ok_handler(self):
        return self.call_handler('ok')

    def process_cancel(self):
        Sound.play_cancel()
        Input.update()
        self.deactivate()
        return self.call_cancel_handler()

    def call_cancel_handler(self):
        return self.call_handler('cancel')

    def process_pageup(self):
        Sound.play_cursor()
        Input.update()
        self.deactivate()
        return self.call_handler('pageup')

    def process_pagedown(self):
        Sound.play_cursor()
        Input.update()
        self.deactivate()
        return self.call_handler('pagedown')

    def update_cursor(self):
        if _ruby_truthy(self._cursor_all):
            self.cursor_rect().set(0, 0, self.contents().width(), self.row_max() * self.item_height())
            self.top_row = 0
        elif _ruby_truthy(self._index < 0):
            return self.cursor_rect().empty()
        else:
            self.ensure_cursor_visible()
            return self.cursor_rect().set(self.item_rect(self._index))

    def ensure_cursor_visible(self):
        if _ruby_truthy(self.row() < self.top_row()):
            self.top_row = self.row()
        if _ruby_truthy(self.row() > self.bottom_row()):
            self.bottom_row = self.row()

    def call_update_help(self):
        if _ruby_truthy(self.active() and self._help_window):
            return self.update_help()

    def update_help(self):
        return self._help_window.clear()

    def current_item_enabled_is(self):
        return True

    def draw_all_items(self):

        def _block_1035(i):
            return self.draw_item(i)
        return _RGSS.times(self.item_max(), _block_1035)

    def draw_item(self, index):
        pass

    def clear_item(self, index):
        return self.contents().clear_rect(self.item_rect(index))

    def redraw_item(self, index):
        if _ruby_truthy(index >= 0):
            self.clear_item(index)
        if _ruby_truthy(index >= 0):
            return self.draw_item(index)

    def redraw_current_item(self):
        return self.redraw_item(self._index)

    def refresh(self):
        self.contents().clear()
        return self.draw_all_items()
Window_Selectable = _reopen_class(Window_Selectable, _base_Window_Selectable)
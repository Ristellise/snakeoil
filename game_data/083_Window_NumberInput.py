# Transpiled by SnakeOil
_base_Window_NumberInput = globals().get('Window_NumberInput', Window_Base)

class Window_NumberInput(_base_Window_NumberInput):

    def __init__(self, message_window):
        self._message_window = message_window
        super().__init__(0, 0, 0, 0)
        self._number = 0
        self._digits_max = 1
        self._index = 0
        self.openness = 0
        self.deactivate()

    def start(self):
        self._digits_max = g.game_message.num_input_digits_max()
        self._number = g.game_variables[g.game_message.num_input_variable_id()]
        self._number = Array([Array([self._number, 0]).max(), 10 ** self._digits_max - 1]).min()
        self._index = 0
        self.update_placement()
        self.create_contents()
        self.refresh()
        self.open()
        return self.activate()

    def update_placement(self):
        self.width = self._digits_max * 20 + self.padding() * 2
        self.height = self.fitting_height(1)
        self.x = (Graphics.width() - self.width()) / 2
        if _ruby_truthy(self._message_window.y() >= Graphics.height() / 2):
            self.y = self._message_window.y() - self.height() - 8
        else:
            self.y = self._message_window.y() + self._message_window.height() + 8

    def cursor_right(self, wrap):
        if _ruby_truthy(self._index < self._digits_max - 1 or wrap):
            self._index = (self._index + 1) % self._digits_max

    def cursor_left(self, wrap):
        if _ruby_truthy(self._index > 0 or wrap):
            self._index = (self._index + self._digits_max - 1) % self._digits_max

    def update(self):
        super().update()
        self.process_cursor_move()
        self.process_digit_change()
        self.process_handling()
        return self.update_cursor()

    def process_cursor_move(self):
        if not _ruby_truthy(self.active()):
            return
        last_index = self._index
        if _ruby_truthy(Input.repeat_is('RIGHT')):
            self.cursor_right(Input.trigger_is('RIGHT'))
        if _ruby_truthy(Input.repeat_is('LEFT')):
            self.cursor_left(Input.trigger_is('LEFT'))
        if _ruby_truthy(self._index != last_index):
            return Sound.play_cursor()

    def process_digit_change(self):
        if not _ruby_truthy(self.active()):
            return
        if _ruby_truthy(Input.repeat_is('UP') or Input.repeat_is('DOWN')):
            Sound.play_cursor()
            place = 10 ** (self._digits_max - 1 - self._index)
            n = self._number / place % 10
            self._number -= n * place
            if _ruby_truthy(Input.repeat_is('UP')):
                n = (n + 1) % 10
            if _ruby_truthy(Input.repeat_is('DOWN')):
                n = (n + 9) % 10
            self._number += n * place
            return self.refresh()

    def process_handling(self):
        if not _ruby_truthy(self.active()):
            return
        if _ruby_truthy(Input.trigger_is('C')):
            return self.process_ok()
        if _ruby_truthy(Input.trigger_is('B')):
            return self.process_cancel()

    def process_ok(self):
        Sound.play_ok()
        _aset(g.game_variables, g.game_message.num_input_variable_id(), self._number)
        self.deactivate()
        return self.close()

    def process_cancel(self):
        pass

    def item_rect(self, index):
        return Rect(index * 20, 0, 20, self.line_height())

    def refresh(self):
        self.contents().clear()
        self.change_color(self.normal_color())
        s = sprintf(RubyString('%0*d'), self._digits_max, self._number)

        def _block_1051(i):
            rect = self.item_rect(i)
            rect.x += 1
            return self.draw_text(rect, s[i, 1], 1)
        return _RGSS.times(self._digits_max, _block_1051)

    def update_cursor(self):
        return self.cursor_rect().set(self.item_rect(self._index))
Window_NumberInput = _reopen_class(Window_NumberInput, _base_Window_NumberInput)
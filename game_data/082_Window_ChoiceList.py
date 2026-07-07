# Transpiled by SnakeOil
_base_Window_ChoiceList = globals().get('Window_ChoiceList', Window_Command)

class Window_ChoiceList(_base_Window_ChoiceList):

    def __init__(self, message_window):
        self._message_window = message_window
        super().__init__(0, 0)
        self.openness = 0
        self.deactivate()

    def start(self):
        self.update_placement()
        self.refresh()
        self.select(0)
        self.open()
        return self.activate()

    def update_placement(self):
        self.width = Array([self.max_choice_width() + 12, 96]).max() + self.padding() * 2
        self.width = Array([self.width(), Graphics.width()]).min()
        self.height = self.fitting_height(len(g.game_message.choices()))
        self.x = Graphics.width() - self.width()
        if _ruby_truthy(self._message_window.y() >= Graphics.height() / 2):
            self.y = self._message_window.y() - self.height()
        else:
            self.y = self._message_window.y() + self._message_window.height()

    def max_choice_width(self):
        return g.game_message.choices().collect().max()

    def contents_height(self):
        return self.item_max() * self.item_height()

    def make_command_list(self):

        def _block_1050(choice):
            return self.add_command(choice, 'choice')
        return _RGSS.each(g.game_message.choices(), _block_1050)

    def draw_item(self, index):
        rect = self.item_rect_for_text(index)
        return self.draw_text_ex(rect.x(), rect.y(), self.command_name(index))

    def cancel_enabled_is(self):
        return g.game_message.choice_cancel_type() > 0

    def call_ok_handler(self):
        g.game_message.choice_proc().call(self.index())
        return self.close()

    def call_cancel_handler(self):
        g.game_message.choice_proc().call(g.game_message.choice_cancel_type() - 1)
        return self.close()
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)
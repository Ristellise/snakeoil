# Transpiled by SnakeOil
_base_Window_KeyItem = globals().get('Window_KeyItem', Window_ItemList)

class Window_KeyItem(_base_Window_KeyItem):

    def __init__(self, message_window):
        self._message_window = message_window
        super().__init__(0, 0, Graphics.width(), self.fitting_height(4))
        self.openness = 0
        self.deactivate()
        self.set_handler('ok', self.method('on_ok'))
        self.set_handler('cancel', self.method('on_cancel'))

    def start(self):
        self.category = 'key_item'
        self.update_placement()
        self.refresh()
        self.select(0)
        self.open()
        return self.activate()

    def update_placement(self):
        if _ruby_truthy(self._message_window.y() >= Graphics.height() / 2):
            self.y = 0
        else:
            self.y = Graphics.height() - self.height()

    def on_ok(self):
        result = self.item().id() if _ruby_truthy(self.item()) else 0
        _aset(g.game_variables, g.game_message.item_choice_variable_id(), result)
        return self.close()

    def on_cancel(self):
        _aset(g.game_variables, g.game_message.item_choice_variable_id(), 0)
        return self.close()
Window_KeyItem = _reopen_class(Window_KeyItem, _base_Window_KeyItem)
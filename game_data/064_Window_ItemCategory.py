# Transpiled by SnakeOil
_base_Window_ItemCategory = globals().get('Window_ItemCategory', Window_HorzCommand)

class Window_ItemCategory(_base_Window_ItemCategory):
    attr_reader('item_window')

    def __init__(self):
        super().__init__(0, 0)

    def window_width(self):
        return Graphics.width()

    def col_max(self):
        return 4

    def update(self):
        super().update()
        if _ruby_truthy(self._item_window):
            self._item_window.category = self.current_symbol()

    def make_command_list(self):
        self.add_command(Vocab.item(), 'item')
        self.add_command(Vocab.weapon(), 'weapon')
        self.add_command(Vocab.armor(), 'armor')
        return self.add_command(Vocab.key_item(), 'key_item')

    def set_item_window(self, item_window):
        self._item_window = item_window
        return self.update()
Window_ItemCategory = _reopen_class(Window_ItemCategory, _base_Window_ItemCategory)
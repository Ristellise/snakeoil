# Transpiled by SnakeOil
_base_Window_ShopCommand = globals().get('Window_ShopCommand', Window_HorzCommand)

class Window_ShopCommand(_base_Window_ShopCommand):

    def __init__(self, window_width, purchase_only):
        self._window_width = window_width
        self._purchase_only = purchase_only
        super().__init__(0, 0)

    def window_width(self):
        return self._window_width

    def col_max(self):
        return 3

    def make_command_list(self):
        self.add_command(Vocab.ShopBuy, 'buy')
        self.add_command(Vocab.ShopSell, 'sell', not self._purchase_only)
        return self.add_command(Vocab.ShopCancel, 'cancel')
Window_ShopCommand = _reopen_class(Window_ShopCommand, _base_Window_ShopCommand)
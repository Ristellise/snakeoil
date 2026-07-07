# Transpiled by SnakeOil
_base_Window_Gold = globals().get('Window_Gold', Window_Base)

class Window_Gold(_base_Window_Gold):

    def __init__(self):
        super().__init__(0, 0, self.window_width(), self.fitting_height(1))
        self.refresh()

    def window_width(self):
        return 160

    def refresh(self):
        self.contents().clear()
        return self.draw_currency_value(self.value(), self.currency_unit(), 4, 0, self.contents().width() - 8)

    def value(self):
        return g.game_party.gold()

    def currency_unit(self):
        return Vocab.currency_unit()

    def open(self):
        self.refresh()
        return super().open()
Window_Gold = _reopen_class(Window_Gold, _base_Window_Gold)
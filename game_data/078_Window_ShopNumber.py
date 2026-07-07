# Transpiled by SnakeOil
_base_Window_ShopNumber = globals().get('Window_ShopNumber', Window_Selectable)

class Window_ShopNumber(_base_Window_ShopNumber):
    attr_reader('number')

    def __init__(self, x, y, height):
        super().__init__(x, y, self.window_width(), height)
        self._item = None
        self._max = 1
        self._price = 0
        self._number = 1
        self._currency_unit = Vocab.currency_unit()

    def window_width(self):
        return 304

    def set(self, item, max, price, currency_unit=None):
        self._item = item
        self._max = max
        self._price = price
        if _ruby_truthy(currency_unit):
            self._currency_unit = currency_unit
        self._number = 1
        return self.refresh()

    def set_currency_unit(self, currency_unit):
        self._currency_unit = currency_unit
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        self.draw_item_name(self._item, 0, self.item_y())
        self.draw_number()
        return self.draw_total_price()

    def draw_number(self):
        self.change_color(self.normal_color())
        self.draw_text(self.cursor_x() - 28, self.item_y(), 22, self.line_height(), RubyString('×'))
        return self.draw_text(self.cursor_x(), self.item_y(), self.cursor_width() - 4, self.line_height(), self._number, 2)

    def draw_total_price(self):
        width = self.contents_width() - 8
        return self.draw_currency_value(self._price * self._number, self._currency_unit, 4, self.price_y(), width)

    def item_y(self):
        return self.contents_height() / 2 - self.line_height() * 3 / 2

    def price_y(self):
        return self.contents_height() / 2 + self.line_height() / 2

    def cursor_width(self):
        return self.figures() * 10 + 12

    def cursor_x(self):
        return self.contents_width() - self.cursor_width() - 4

    def figures(self):
        return 2

    def update(self):
        super().update()
        if _ruby_truthy(self.active()):
            last_number = self._number
            self.update_number()
            if _ruby_truthy(self._number != last_number):
                Sound.play_cursor()
                return self.refresh()

    def update_number(self):
        if _ruby_truthy(Input.repeat_is('RIGHT')):
            self.change_number(1)
        if _ruby_truthy(Input.repeat_is('LEFT')):
            self.change_number(-1)
        if _ruby_truthy(Input.repeat_is('UP')):
            self.change_number(10)
        if _ruby_truthy(Input.repeat_is('DOWN')):
            return self.change_number(-10)

    def change_number(self, amount):
        self._number = Array([Array([self._number + amount, self._max]).min(), 1]).max()

    def update_cursor(self):
        return self.cursor_rect().set(self.cursor_x(), self.item_y(), self.cursor_width(), self.line_height())
Window_ShopNumber = _reopen_class(Window_ShopNumber, _base_Window_ShopNumber)
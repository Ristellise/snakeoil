# Transpiled by SnakeOil
_base_Window_ShopBuy = globals().get('Window_ShopBuy', Window_Selectable)

class Window_ShopBuy(_base_Window_ShopBuy):
    attr_reader('status_window')

    def __init__(self, x, y, height, shop_goods):
        super().__init__(x, y, self.window_width(), height)
        self._shop_goods = shop_goods
        self._money = 0
        self.refresh()
        self.select(0)

    def window_width(self):
        return 304

    def item_max(self):
        self._data
        return len(self._data)

    def item(self):
        return self._data[self.index()]

    def set_money(self, money):
        self._money = money
        return self.refresh()

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def price(self, item):
        return self._price[item]

    def enable_is(self, item):
        return (item and self.price(item) <= self._money) and (not g.game_party.item_max_is(item))

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()

    def make_item_list(self):
        self._data = Array([])
        self._price = Hash({})

        def _block_1043(goods):
            if goods[0] == 0:
                item = g.data_items[goods[1]]
            elif goods[0] == 1:
                item = g.data_weapons[goods[1]]
            elif goods[0] == 2:
                item = g.data_armors[goods[1]]
            if _ruby_truthy(item):
                self._data.push(item)
                return _aset(self._price, item, item.price() if _ruby_truthy(goods[2] == 0) else goods[3])
        return _RGSS.each(self._shop_goods, _block_1043)

    def draw_item(self, index):
        item = self._data[index]
        rect = self.item_rect(index)
        self.draw_item_name(item, rect.x(), rect.y(), self.enable_is(item))
        rect.width -= 4
        return self.draw_text(rect, self.price(item), 2)

    def set_status_window(self, status_window):
        self._status_window = status_window
        return self.call_update_help()

    def update_help(self):
        if _ruby_truthy(self._help_window):
            self._help_window.set_item(self.item())
        if _ruby_truthy(self._status_window):
            self._status_window.item = self.item()
Window_ShopBuy = _reopen_class(Window_ShopBuy, _base_Window_ShopBuy)
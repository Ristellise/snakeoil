# Transpiled by SnakeOil
_base_Window_ShopSell = globals().get('Window_ShopSell', Window_ItemList)

class Window_ShopSell(_base_Window_ShopSell):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def enable_is(self, item):
        return item and item.price() > 0
Window_ShopSell = _reopen_class(Window_ShopSell, _base_Window_ShopSell)
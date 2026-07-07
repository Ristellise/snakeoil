# Transpiled by SnakeOil
_base_Scene_Shop = globals().get('Scene_Shop', Scene_MenuBase)

class Scene_Shop(_base_Scene_Shop):

    def prepare(self, goods, purchase_only):
        self._goods = goods
        self._purchase_only = purchase_only

    def start(self):
        super().start()
        self.create_help_window()
        self.create_gold_window()
        self.create_command_window()
        self.create_dummy_window()
        self.create_number_window()
        self.create_status_window()
        self.create_buy_window()
        self.create_category_window()
        return self.create_sell_window()

    def create_gold_window(self):
        self._gold_window = Window_Gold()
        self._gold_window.viewport = self._viewport
        self._gold_window.x = Graphics.width() - self._gold_window.width()
        self._gold_window.y = self._help_window.height()

    def create_command_window(self):
        self._command_window = Window_ShopCommand(self._gold_window.x(), self._purchase_only)
        self._command_window.viewport = self._viewport
        self._command_window.y = self._help_window.height()
        self._command_window.set_handler('buy', self.method('command_buy'))
        self._command_window.set_handler('sell', self.method('command_sell'))
        return self._command_window.set_handler('cancel', self.method('return_scene'))

    def create_dummy_window(self):
        wy = self._command_window.y() + self._command_window.height()
        wh = Graphics.height() - wy
        self._dummy_window = Window_Base(0, wy, Graphics.width(), wh)
        self._dummy_window.viewport = self._viewport

    def create_number_window(self):
        wy = self._dummy_window.y()
        wh = self._dummy_window.height()
        self._number_window = Window_ShopNumber(0, wy, wh)
        self._number_window.viewport = self._viewport
        self._number_window.hide()
        self._number_window.set_handler('ok', self.method('on_number_ok'))
        return self._number_window.set_handler('cancel', self.method('on_number_cancel'))

    def create_status_window(self):
        wx = self._number_window.width()
        wy = self._dummy_window.y()
        ww = Graphics.width() - wx
        wh = self._dummy_window.height()
        self._status_window = Window_ShopStatus(wx, wy, ww, wh)
        self._status_window.viewport = self._viewport
        return self._status_window.hide()

    def create_buy_window(self):
        wy = self._dummy_window.y()
        wh = self._dummy_window.height()
        self._buy_window = Window_ShopBuy(0, wy, wh, self._goods)
        self._buy_window.viewport = self._viewport
        self._buy_window.help_window = self._help_window
        self._buy_window.status_window = self._status_window
        self._buy_window.hide()
        self._buy_window.set_handler('ok', self.method('on_buy_ok'))
        return self._buy_window.set_handler('cancel', self.method('on_buy_cancel'))

    def create_category_window(self):
        self._category_window = Window_ItemCategory()
        self._category_window.viewport = self._viewport
        self._category_window.help_window = self._help_window
        self._category_window.y = self._dummy_window.y()
        self._category_window.hide().deactivate()
        self._category_window.set_handler('ok', self.method('on_category_ok'))
        return self._category_window.set_handler('cancel', self.method('on_category_cancel'))

    def create_sell_window(self):
        wy = self._category_window.y() + self._category_window.height()
        wh = Graphics.height() - wy
        self._sell_window = Window_ShopSell(0, wy, Graphics.width(), wh)
        self._sell_window.viewport = self._viewport
        self._sell_window.help_window = self._help_window
        self._sell_window.hide()
        self._sell_window.set_handler('ok', self.method('on_sell_ok'))
        self._sell_window.set_handler('cancel', self.method('on_sell_cancel'))
        self._category_window.item_window = self._sell_window

    def activate_buy_window(self):
        self._buy_window.money = self.money()
        self._buy_window.show().activate()
        return self._status_window.show()

    def activate_sell_window(self):
        self._category_window.show()
        self._sell_window.refresh()
        self._sell_window.show().activate()
        return self._status_window.hide()

    def command_buy(self):
        self._dummy_window.hide()
        return self.activate_buy_window()

    def command_sell(self):
        self._dummy_window.hide()
        self._category_window.show().activate()
        self._sell_window.show()
        self._sell_window.unselect()
        return self._sell_window.refresh()

    def on_buy_ok(self):
        self._item = self._buy_window.item()
        self._buy_window.hide()
        self._number_window.set(self._item, self.max_buy(), self.buying_price(), self.currency_unit())
        return self._number_window.show().activate()

    def on_buy_cancel(self):
        self._command_window.activate()
        self._dummy_window.show()
        self._buy_window.hide()
        self._status_window.hide()
        self._status_window.item = None
        return self._help_window.clear()

    def on_category_ok(self):
        self.activate_sell_window()
        return self._sell_window.select(0)

    def on_category_cancel(self):
        self._command_window.activate()
        self._dummy_window.show()
        self._category_window.hide()
        return self._sell_window.hide()

    def on_sell_ok(self):
        self._item = self._sell_window.item()
        self._status_window.item = self._item
        self._category_window.hide()
        self._sell_window.hide()
        self._number_window.set(self._item, self.max_sell(), self.selling_price(), self.currency_unit())
        self._number_window.show().activate()
        return self._status_window.show()

    def on_sell_cancel(self):
        self._sell_window.unselect()
        self._category_window.activate()
        self._status_window.item = None
        return self._help_window.clear()

    def on_number_ok(self):
        Sound.play_shop()
        if self._command_window.current_symbol() == 'buy':
            self.do_buy(self._number_window.number())
        elif self._command_window.current_symbol() == 'sell':
            self.do_sell(self._number_window.number())
        self.end_number_input()
        self._gold_window.refresh()
        return self._status_window.refresh()

    def on_number_cancel(self):
        Sound.play_cancel()
        return self.end_number_input()

    def do_buy(self, number):
        g.game_party.lose_gold(number * self.buying_price())
        return g.game_party.gain_item(self._item, number)

    def do_sell(self, number):
        g.game_party.gain_gold(number * self.selling_price())
        return g.game_party.lose_item(self._item, number)

    def end_number_input(self):
        self._number_window.hide()
        if self._command_window.current_symbol() == 'buy':
            return self.activate_buy_window()
        elif self._command_window.current_symbol() == 'sell':
            return self.activate_sell_window()

    def max_buy(self):
        max = g.game_party.max_item_number(self._item) - g.game_party.item_number(self._item)
        self.buying_price() == 0
        max
        return Array([max, self.money() / self.buying_price()]).min()

    def max_sell(self):
        return g.game_party.item_number(self._item)

    def money(self):
        return self._gold_window.value()

    def currency_unit(self):
        return self._gold_window.currency_unit()

    def buying_price(self):
        return self._buy_window.price(self._item)

    def selling_price(self):
        return self._item.price() / 2
Scene_Shop = _reopen_class(Scene_Shop, _base_Scene_Shop)
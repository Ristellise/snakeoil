# Transpiled by SnakeOil
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def only_sell_shop(self, sell_rate=50):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        SceneManager.call(Scene_Sell_Shop)
        SceneManager.scene().prepare(sell_rate)
        return Fiber.yield_()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_Sell_ShopCommand = globals().get('Window_Sell_ShopCommand', Window_HorzCommand)

class Window_Sell_ShopCommand(_base_Window_Sell_ShopCommand):

    def __init__(self, window_width):
        self._window_width = window_width
        super().__init__(0, 0)

    def window_width(self):
        return self._window_width

    def col_max(self):
        return 2

    def make_command_list(self):
        self.add_command(Vocab.ShopSell, 'sell')
        return self.add_command(Vocab.ShopCancel, 'cancel')
Window_Sell_ShopCommand = _reopen_class(Window_Sell_ShopCommand, _base_Window_Sell_ShopCommand)
_base_Scene_Sell_Shop = globals().get('Scene_Sell_Shop', Scene_MenuBase)

class Scene_Sell_Shop(_base_Scene_Sell_Shop):

    def prepare(self, sell_rate):
        self._sell_rate = sell_rate

    def start(self):
        super().start()
        self.create_help_window()
        self.create_gold_window()
        self.create_command_window()
        self.create_dummy_window()
        self.create_number_window()
        self.create_status_window()
        self.create_category_window()
        return self.create_sell_window()

    def create_gold_window(self):
        self._gold_window = Window_Gold()
        self._gold_window.viewport = self._viewport
        self._gold_window.x = Graphics.width() - self._gold_window.width()
        self._gold_window.y = self._help_window.height()

    def create_command_window(self):
        self._command_window = Window_Sell_ShopCommand(self._gold_window.x())
        self._command_window.viewport = self._viewport
        self._command_window.y = self._help_window.height()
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

    def activate_sell_window(self):
        self._category_window.show()
        self._sell_window.refresh()
        self._sell_window.show().activate()
        return self._status_window.hide()

    def command_sell(self):
        self._dummy_window.hide()
        self._category_window.show().activate()
        self._sell_window.show()
        self._sell_window.unselect()
        return self._sell_window.refresh()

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
        self.do_sell(self._number_window.number())
        self.end_number_input()
        self._gold_window.refresh()
        return self._status_window.refresh()

    def on_number_cancel(self):
        Sound.play_cancel()
        return self.end_number_input()

    def do_sell(self, number):
        g.game_party.gain_gold(number * self.selling_price())
        return g.game_party.lose_item(self._item, number)

    def end_number_input(self):
        self._number_window.hide()
        return self.activate_sell_window()

    def max_sell(self):
        return g.game_party.item_number(self._item)

    def money(self):
        return self._gold_window.value()

    def currency_unit(self):
        return self._gold_window.currency_unit()

    def selling_price(self):
        return self._item.price() * self._sell_rate / 100
Scene_Sell_Shop = _reopen_class(Scene_Sell_Shop, _base_Scene_Sell_Shop)
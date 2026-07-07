# Transpiled by SnakeOil
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('shop_goods')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def prepare_shop(self):
        g.game_temp.shop_goods = Array([])

    def open_shop(self, purchase_only=False):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        if not _ruby_truthy(g.game_temp.shop_goods()):
            return
        SceneManager.call(Scene_Shop)
        SceneManager.scene().prepare(g.game_temp.shop_goods(), purchase_only)
        self.close_shop()
        return Fiber.yield_()

    def close_shop(self):
        g.game_temp.shop_goods = None

    def add_shop_goods(self, *params):
        if _ruby_truthy(isinstance(params[0], RPG.BaseItem)):
            if params[0] == RPG.Item:
                kind = 0
            elif params[0] == RPG.Weapon:
                kind = 1
            elif params[0] == RPG.Armor:
                kind = 2
            else:
                self.raise_(TypeError)
            id = params[0].id()
            price = params[1]
        else:
            kind, id, price = params
        if _ruby_truthy(price):
            return g.game_temp.shop_goods().push(Array([kind, id, 1, price]))
        else:
            return g.game_temp.shop_goods().push(Array([kind, id, 0, 0]))

    def sort_shop_goods(self):

        def _block_1269(item):
            return item[0] * 1000 + item[1]
        return g.game_temp.shop_goods().sort_by_bang(_block_1269)

    def unique_shop_goods(self):
        return g.game_temp.shop_goods().replace(g.game_temp.shop_goods().uniq())
    _cao_prepare_shop_command_302 = locals().get('command_302') or getattr(_base_Game_Interpreter, 'command_302', None)

    def command_302(self):
        if _ruby_truthy(g.game_temp.shop_goods()):
            g.game_temp.shop_goods().push(self._params)
            while _ruby_truthy(self.next_event_code() == 605):
                self._index += 1
                g.game_temp.shop_goods().push(self._list[self._index].parameters())
        else:
            return self._cao_prepare_shop_command_302()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
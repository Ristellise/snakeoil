# Transpiled by SnakeOil
_base_V_SHOP = globals().get('V_SHOP', RubyObject)

class V_SHOP(_base_V_SHOP):
    C_UNIT = Array([Array([43, RubyString('チケット'), RubyString('交換する'), RubyString('納品する')]), Array([2, RubyString('SP'), RubyString('受け取る'), RubyString('引き渡す')]), Array([3, RubyString('点'), RubyString('受け取る'), RubyString('引き渡す')])])
    WORD = RubyString('変数ショップ')
    ZERO = False
V_SHOP = _reopen_class(V_SHOP, _base_V_SHOP)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('pointshop')

    def pcu(self):
        if _ruby_truthy(self._pcu != None):
            return self._pcu
        self._pcu = Hash({})

        def _block_1564(array):
            return _aset(self._pcu, str(array[0]).to_sym(), Array([array[1], array[2], array[3]]))
        _RGSS.each(V_SHOP.C_UNIT, _block_1564)
        return self._pcu
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):
    gain_gold_pointshop = locals().get('gain_gold') or getattr(_base_Game_Party, 'gain_gold', None)

    def gain_gold(self, amount):
        if _ruby_truthy(g.game_temp.pointshop() != None):
            return _aset(g.game_variables, g.game_temp.pointshop(), Array([Array([g.game_variables[g.game_temp.pointshop()] + amount, 0]).max(), self.max_gold()]).min())
        else:
            return self.gain_gold_pointshop(amount)
    if _ruby_truthy('expression'):
        gold_pointshop = locals().get('gold') or getattr(_base_Game_Party, 'gold', None)

        def gold(self):
            if _ruby_truthy(g.game_temp.pointshop() != None):
                return g.game_variables[g.game_temp.pointshop()]
            else:
                return self.gold_pointshop()
    else:

        def gold(self):
            if _ruby_truthy(g.game_temp.pointshop() != None):
                return g.game_variables[g.game_temp.pointshop()]
            else:
                return self._gold
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Window_Command = globals().get('Window_Command', Window_Selectable)

class Window_Command(_base_Window_Command):
    add_command_pointshop = locals().get('add_command') or getattr(_base_Window_Command, 'add_command', None)

    def add_command(self, name, symbol, enabled=True, ext=None):
        true_name = name
        if _ruby_truthy(g.game_temp.pointshop() != None):
            if name == Vocab.ShopBuy:
                true_name = g.game_temp.pcu()[str(g.game_temp.pointshop()).to_sym()][1]
            elif name == Vocab.ShopSell:
                true_name = g.game_temp.pcu()[str(g.game_temp.pointshop()).to_sym()][2]
        return self.add_command_pointshop(true_name, symbol, enabled, ext)
Window_Command = _reopen_class(Window_Command, _base_Window_Command)
_base_Window_ItemList = globals().get('Window_ItemList', Window_Selectable)

class Window_ItemList(_base_Window_ItemList):
    make_item_list_pointshop = locals().get('make_item_list') or getattr(_base_Window_ItemList, 'make_item_list', None)

    def make_item_list(self):
        self.make_item_list_pointshop()
        if _ruby_truthy(not g.game_temp.pointshop() or V_SHOP.ZERO):
            return
        if _ruby_truthy(not SceneManager.scene_is_is(Scene_Shop)):
            return
        data = Array([])

        def _block_1565(item):
            if _ruby_truthy(item.price() == 0):
                return data.push(item)
        _RGSS.each(self._data, _block_1565)

        def _block_1566(item):
            return self._data.delete(item)
        return _RGSS.each(data, _block_1566)
Window_ItemList = _reopen_class(Window_ItemList, _base_Window_ItemList)
_base_Window_ShopBuy = globals().get('Window_ShopBuy', Window_Selectable)

class Window_ShopBuy(_base_Window_ShopBuy):
    make_item_list_pointshop = locals().get('make_item_list') or getattr(_base_Window_ShopBuy, 'make_item_list', None)

    def make_item_list(self):
        self.make_item_list_pointshop()
        if _ruby_truthy(not g.game_temp.pointshop() or V_SHOP.ZERO):
            return
        data = Array([])

        def _block_1567(item):
            if _ruby_truthy(item.price() == 0):
                return data.push(item)
        _RGSS.each(self._data, _block_1567)

        def _block_1568(item):
            self._data.delete(item)
            return self._price.delete(item)
        return _RGSS.each(data, _block_1568)
Window_ShopBuy = _reopen_class(Window_ShopBuy, _base_Window_ShopBuy)
_base_Window_ShopSell = globals().get('Window_ShopSell', Window_ItemList)

class Window_ShopSell(_base_Window_ShopSell):
    enable_pointshop_is = locals().get('enable_is') or getattr(_base_Window_ShopSell, 'enable_is', None)

    def enable_is(self, item):
        return self.enable_pointshop_is(item) and self.p_shop_sellable(item)

    def p_shop_sellable(self, item):
        if _ruby_truthy(g.game_temp.pointshop() != None):
            return item.p_price_sell() > 0
Window_ShopSell = _reopen_class(Window_ShopSell, _base_Window_ShopSell)
_base_Scene_MenuBase = globals().get('Scene_MenuBase', RubyObject)

class Scene_MenuBase(_base_Scene_MenuBase):
    terminate_pointshop = locals().get('terminate') or getattr(_base_Scene_MenuBase, 'terminate', None)

    def terminate(self):
        self.terminate_pointshop()
        g.game_temp.pointshop = None
Scene_MenuBase = _reopen_class(Scene_MenuBase, _base_Scene_MenuBase)
_base_Scene_Shop = globals().get('Scene_Shop', Scene_MenuBase)

class Scene_Shop(_base_Scene_Shop):
    selling_price_pointshop = locals().get('selling_price') or getattr(_base_Scene_Shop, 'selling_price', None)

    def selling_price(self):
        if _ruby_truthy(g.game_temp.pointshop() != None):
            return self._item.p_price_sell()
        else:
            return self.selling_price_pointshop()
Scene_Shop = _reopen_class(Scene_Shop, _base_Scene_Shop)
_base_Vocab = globals().get('Vocab', object)

class Vocab(_base_Vocab):
    currency_unit_pointshop = locals().get('currency_unit') or getattr(_base_Vocab, 'currency_unit', None)

    @_classmethod
    def currency_unit(self):
        if _ruby_truthy(g.game_temp.pointshop() != None):
            return g.game_temp.pcu()[str(g.game_temp.pointshop()).to_sym()][0]
        else:
            return self.currency_unit_pointshop()
Vocab = _reopen_class(Vocab, _base_Vocab)
_base_RPG__EquipItem = globals().get('RPG__EquipItem', RPG__BaseItem)

class RPG__EquipItem(_base_RPG__EquipItem):
    if _ruby_truthy('expression'):
        price_pointshop = locals().get('price') or getattr(_base_RPG__EquipItem, 'price', None)

        def price(self):
            if _ruby_truthy(g.game_temp.pointshop() != None):
                symbol_data = str(g.game_temp.pointshop()).to_sym()
                self.p_price_data()[symbol_data] != None
                return self.p_price_buy()[symbol_data]
            else:
                return self.price_pointshop()
    else:

        def price(self):
            if _ruby_truthy(g.game_temp.pointshop() != None):
                return self.p_price_buy()
            else:
                return self._price

    def p_price_buy(self):
        symbol_data = str(g.game_temp.pointshop()).to_sym()
        self.p_price()[symbol_data] != None
        return self.p_price()[symbol_data][0]

    def p_price_sell(self):
        symbol_data = str(g.game_temp.pointshop()).to_sym()
        self.p_price()[symbol_data] != None
        return self.p_price()[symbol_data][1]

    def p_price(self):
        if _ruby_truthy(self._p_price != None):
            return self._p_price
        self._p_price = Hash({})

        def _block_1569(l):
            data = l.scan('<#{V_SHOP::WORD}[：:](\\\\S+)>').flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                data = str(data[0])
                data = data.split('\\\\s*,\\\\s*')
                if len(data) == 2:
                    return _aset(self._p_price, data[0].to_sym(), Array([int(data[1]), 0]))
                elif len(data) == 3:
                    return _aset(self._p_price, data[0].to_sym(), Array([int(data[1]), int(data[2])]))
        self.note().each_line(_block_1569)
        return self._p_price
RPG__EquipItem = _reopen_class(RPG__EquipItem, _base_RPG__EquipItem)
_register_scoped(['RPG', 'EquipItem'], RPG__EquipItem)
_base_RPG__Item = globals().get('RPG__Item', RPG__UsableItem)

class RPG__Item(_base_RPG__Item):
    if _ruby_truthy('expression'):
        price_pointshop = locals().get('price') or getattr(_base_RPG__Item, 'price', None)

        def price(self):
            if _ruby_truthy(g.game_temp.pointshop() != None):
                symbol_data = str(g.game_temp.pointshop()).to_sym()
                self.p_price_data()[symbol_data] != None
                return self.p_price_buy()[symbol_data]
            else:
                return self.price_pointshop()
    else:

        def price(self):
            if _ruby_truthy(g.game_temp.pointshop() != None):
                return self.p_price_buy()
            else:
                return self._price

    def p_price_buy(self):
        symbol_data = str(g.game_temp.pointshop()).to_sym()
        self.p_price()[symbol_data] != None
        return self.p_price()[symbol_data][0]

    def p_price_sell(self):
        symbol_data = str(g.game_temp.pointshop()).to_sym()
        self.p_price()[symbol_data] != None
        return self.p_price()[symbol_data][1]

    def p_price(self):
        if _ruby_truthy(self._p_price != None):
            return self._p_price
        self._p_price = Hash({})

        def _block_1570(l):
            data = l.scan('<#{V_SHOP::WORD}[：:](\\\\S+)>').flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                data = str(data[0])
                data = data.split('\\\\s*,\\\\s*')
                if len(data) == 2:
                    return _aset(self._p_price, data[0].to_sym(), Array([int(data[1]), 0]))
                elif len(data) == 3:
                    return _aset(self._p_price, data[0].to_sym(), Array([int(data[1]), int(data[2])]))
        self.note().each_line(_block_1570)
        return self._p_price
RPG__Item = _reopen_class(RPG__Item, _base_RPG__Item)
_register_scoped(['RPG', 'Item'], RPG__Item)
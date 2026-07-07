# Transpiled by SnakeOil
_base_Window_EquipItem = globals().get('Window_EquipItem', Window_ItemList)

class Window_EquipItem(_base_Window_EquipItem):
    ex_seal_include_is = locals().get('include_is') or getattr(_base_Window_EquipItem, 'include_is', None)

    def include_is(self, item):
        data = self.ex_seal_include_is(item)
        if _ruby_truthy(item == None or not self._actor.dual_wield_is()):
            return data
        if _ruby_truthy(data == False):
            return False
        if _ruby_truthy(self._slot_id == 0 and self._actor.equips()[1] != None or (self._slot_id == 1 and self._actor.equips()[0] != None)):
            if _ruby_truthy(self._actor.equip_type_sealed_is(1)):
                return False

            def _block_1106(f):
                if _ruby_truthy(f.code() != 54):
                    raise NextFromBlock()
                if _ruby_truthy(f.data_id() != 1):
                    raise NextFromBlock()
                return False
            _RGSS.each(item.features(), _block_1106)
        return True
Window_EquipItem = _reopen_class(Window_EquipItem, _base_Window_EquipItem)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    ex_seal_equippable_is = locals().get('equippable_is') or getattr(_base_Game_BattlerBase, 'equippable_is', None)

    def equippable_is(self, item):
        if _ruby_truthy(self._two_hand_seal != None and item != None):

            def _block_1107(f):
                if _ruby_truthy(f.code() != 54):
                    raise NextFromBlock()
                if _ruby_truthy(f.data_id() != 1):
                    raise NextFromBlock()
                return False
            _RGSS.each(item.features(), _block_1107)
        return self.ex_seal_equippable_is(item)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    ex_seal_optimize_equipments = locals().get('optimize_equipments') or getattr(_base_Game_Actor, 'optimize_equipments', None)

    def optimize_equipments(self):
        self.ex_seal_optimize_equipments()
        if _ruby_truthy(not self.dual_wield_is()):
            return
        if _ruby_truthy((self._equips[0] != None and self._equips[1] != None) and self.equip_type_sealed_is(1)):
            self.change_equip(1, None)
        data1 = 0

        def _block_1108(e):
            if _ruby_truthy(e == None):
                raise NextFromBlock()
            if _ruby_truthy(e.object() == None):
                raise NextFromBlock()
            data1 += e.object().performance()
        _RGSS.each(self._equips, _block_1108)
        self._two_hand_seal = True
        self.ex_seal_optimize_equipments()
        self._two_hand_seal = None
        data2 = 0

        def _block_1109(e):
            if _ruby_truthy(e == None):
                raise NextFromBlock()
            if _ruby_truthy(e.object() == None):
                raise NextFromBlock()
            data2 += e.object().performance()
        _RGSS.each(self._equips, _block_1109)
        if _ruby_truthy(data1 > data2):
            self.ex_seal_optimize_equipments()
            if _ruby_truthy((self._equips[0] != None and self._equips[1] != None) and self.equip_type_sealed_is(1)):
                return self.change_equip(1, None)
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
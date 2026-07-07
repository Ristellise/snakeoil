# Transpiled by SnakeOil
_base_ATTACK_USE_EFFECT = globals().get('ATTACK_USE_EFFECT', RubyObject)

class ATTACK_USE_EFFECT(_base_ATTACK_USE_EFFECT):
    WORD = RubyString('使用効果追加')
ATTACK_USE_EFFECT = _reopen_class(ATTACK_USE_EFFECT, _base_ATTACK_USE_EFFECT)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_effect_add_state_attack_attack_change = locals().get('item_effect_add_state_attack') or getattr(_base_Game_Battler, 'item_effect_add_state_attack', None)

    def item_effect_add_state_attack(self, user, item, effect):
        self.item_effect_add_state_attack_attack_change(user, item, effect)

        def _block_1599(f):
            if _ruby_truthy(f.atch_ex_effect().empty_is()):
                raise NextFromBlock()

            def _block_1600(neo_effect):
                return self.item_effect_apply(user, item, neo_effect)
            return _RGSS.each(f.atch_ex_effect(), _block_1600)
        return _RGSS.each(user.feature_objects(), _block_1599)
    use_item_attack_change = locals().get('use_item') or getattr(_base_Game_Battler, 'use_item', None)

    def use_item(self, item):
        self.use_item_attack_change(item)
        flag = False

        def _block_1601(e):
            if _ruby_truthy(e.code() == 44):
                flag = True
                raise BreakFromBlock()
        _RGSS.each(item.effects(), _block_1601)
        if not _ruby_truthy(flag):
            return

        def _block_1602(f):
            if _ruby_truthy(f.atch_ex_effect().empty_is()):
                raise NextFromBlock()

            def _block_1603(neo_effect):
                return self.item_global_effect_apply(neo_effect)
            return _RGSS.each(f.atch_ex_effect(), _block_1603)
        return _RGSS.each(self.feature_objects(), _block_1602)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def atch_ex_effect(self):
        if _ruby_truthy(self._atch_ex_effect != None):
            return self._atch_ex_effect
        self._atch_ex_effect = Array([])

        def _block_1604(l):
            memo = l.scan('<#{ATTACK_USE_EFFECT::WORD}[：:](\\\\S+)>').flatten()
            if _ruby_truthy(memo != None and (not memo.empty_is())):
                data = str(memo[0])
                data = data.split('\\\\s*,\\\\s*')
                effect_data = Array([])

                def _block_1605(i):
                    return effect_data.push(int(i))
                _RGSS.each(data, _block_1605)
                type = 0
                if int(effect_data[0]) == 11:
                    type = 1
                elif int(effect_data[0]) == 12:
                    type = 1
                elif int(effect_data[0]) == 13:
                    type = 2
                elif int(effect_data[0]) == 21:
                    type = 3
                elif int(effect_data[0]) == 22:
                    type = 3
                elif int(effect_data[0]) == 31:
                    type = 4
                elif int(effect_data[0]) == 32:
                    type = 4
                elif int(effect_data[0]) == 33:
                    type = 5
                elif int(effect_data[0]) == 34:
                    type = 5
                elif int(effect_data[0]) == 41:
                    type = 5
                elif int(effect_data[0]) == 42:
                    type = 4
                elif int(effect_data[0]) == 43:
                    type = 5
                elif int(effect_data[0]) == 44:
                    type = 5
                if type == 1:
                    if _ruby_truthy(len(effect_data) != 3):
                        raise NextFromBlock()
                    return self._atch_ex_effect.push(RPG.BaseItem.ATCH_EFFECT(effect_data[0], 0, effect_data[1] * 0.01, float(effect_data[2])))
                elif type == 2:
                    if _ruby_truthy(len(effect_data) != 2):
                        raise NextFromBlock()
                    return self._atch_ex_effect.push(RPG.BaseItem.ATCH_EFFECT(effect_data[0], 0, float(effect_data[1]), 0.0))
                elif type == 3:
                    if _ruby_truthy(len(effect_data) != 3):
                        raise NextFromBlock()
                    if _ruby_truthy(effect_data[0] == 21 and effect_data[1] == 0):
                        raise NextFromBlock()
                    return self._atch_ex_effect.push(RPG.BaseItem.ATCH_EFFECT(effect_data[0], effect_data[1], effect_data[2] * 0.01, 0.0))
                elif type == 4:
                    if _ruby_truthy(len(effect_data) != 3):
                        raise NextFromBlock()
                    return self._atch_ex_effect.push(RPG.BaseItem.ATCH_EFFECT(effect_data[0], effect_data[1], float(effect_data[2]), 0.0))
                elif type == 5:
                    if _ruby_truthy(len(effect_data) != 2):
                        raise NextFromBlock()
                    return self._atch_ex_effect.push(RPG.BaseItem.ATCH_EFFECT(effect_data[0], effect_data[1], 0.0, 0.0))
        self.note().each_line(_block_1604)
        return self._atch_ex_effect
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__BaseItem__ATCH_EFFECT = globals().get('RPG__BaseItem__ATCH_EFFECT', RubyObject)

class RPG__BaseItem__ATCH_EFFECT(_base_RPG__BaseItem__ATCH_EFFECT):

    def __init__(self, code=0, data_id=0, value1=0, value2=0):
        self._code = code
        self._data_id = data_id
        self._value1 = value1
        self._value2 = value2
    attr_accessor('code')
    attr_accessor('data_id')
    attr_accessor('value1')
    attr_accessor('value2')
RPG__BaseItem__ATCH_EFFECT = _reopen_class(RPG__BaseItem__ATCH_EFFECT, _base_RPG__BaseItem__ATCH_EFFECT)
_register_scoped(['RPG', 'BaseItem', 'ATCH_EFFECT'], RPG__BaseItem__ATCH_EFFECT)
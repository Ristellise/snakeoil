# Transpiled by SnakeOil
_base_Attenuation = globals().get('Attenuation', RubyObject)

class Attenuation(_base_Attenuation):
    WORD1 = RubyString('通常攻撃減衰')
    WORD2 = RubyString('ダメージ減衰')
    WORD3 = RubyString('<通常攻撃減衰参照>')
Attenuation = _reopen_class(Attenuation, _base_Attenuation)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    attr_accessor('attenuation_data')

    def a_attenuation(self):
        data = 0
        for f in self.feature_objects():
            if _ruby_truthy(f == None):
                continue
            data += f.a_attenuation()
        return data

    def ui_attenuation(self):
        data = 0
        for f in self.feature_objects():
            if _ruby_truthy(f == None):
                continue
            data += f.ui_attenuation()
        return data

    def attenuation_data(self):
        if _ruby_truthy(self._attenuation_data == None):
            self._attenuation_data = 100
        return self._attenuation_data
    make_damage_value_attenuation = locals().get('make_damage_value') or getattr(_base_Game_Battler, 'make_damage_value', None)

    def make_damage_value(self, user, item):
        self.make_damage_value_attenuation(user, item)
        if _ruby_truthy(not g.game_party.in_battle()):
            return
        if _ruby_truthy(self._result.hp_damage() != 0):
            self._result.hp_damage *= user.attenuation_data()
            self._result.hp_damage /= 100
        if _ruby_truthy(self._result.mp_damage() != 0):
            self._result.mp_damage *= user.attenuation_data()
            self._result.mp_damage /= 100
        if _ruby_truthy(item.ui_attenuation() != 0):
            attenuation_rate = 100 - item.ui_attenuation()
            user.attenuation_data *= attenuation_rate
            user.attenuation_data /= 100
        if _ruby_truthy(item.attack_type() == 0 and user.a_attenuation() != 0):
            attenuation_rate = 100 - user.a_attenuation()
            user.attenuation_data *= attenuation_rate
            user.attenuation_data /= 100
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    use_item_attenuation = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        self._attenuation_last_battler = self._subject
        self.attenuation_restore()
        self.use_item_attenuation()
        return self.attenuation_restore()

    def attenuation_restore(self):
        self._attenuation_last_battler.attenuation_data = 100
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):
    attr_accessor('a_attenuation')

    def a_attenuation(self):
        if _ruby_truthy(self._a_attenuation != None):
            return self._a_attenuation
        memo = self._note.scan('<#{Attenuation::WORD1}[：:](\\\\S+)>')
        memo = memo.flatten()
        if _ruby_truthy(memo != None and (not memo.empty_is())):
            self._a_attenuation = int(memo[0])
        else:
            self._a_attenuation = 0
        return self._a_attenuation
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):
    attr_accessor('ui_attenuation')
    attr_accessor('attack_type')

    def ui_attenuation(self):
        if _ruby_truthy(self._ui_attenuation != None):
            return self._ui_attenuation
        memo = self._note.scan('<#{Attenuation::WORD2}[：:](\\\\S+)>')
        memo = memo.flatten()
        if _ruby_truthy(memo != None and (not memo.empty_is())):
            self._ui_attenuation = int(memo[0])
        else:
            self._ui_attenuation = 0
        return self._ui_attenuation

    def attack_type(self):
        if _ruby_truthy(self._attack_type != None):
            return self._attack_type
        self._attack_type = 0 if _ruby_truthy(self._note.include_is(Attenuation.WORD3)) else 1
        return self._attack_type
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
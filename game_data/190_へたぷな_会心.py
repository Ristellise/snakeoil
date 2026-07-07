# Transpiled by SnakeOil
if not _ruby_truthy(_rescue(lambda: NanaSeven.MDV_RIPPER, False)):
    _base_NanaSeven = globals().get('NanaSeven', RubyObject)

    class NanaSeven(_base_NanaSeven):
        MDV_RIPPER = True
    NanaSeven = _reopen_class(NanaSeven, _base_NanaSeven)
    _base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

    class Game_Battler(_base_Game_Battler):

        def make_damage_value(self, user, item):
            value = self.make_damage_value_1(user, item)
            value = self.make_damage_value_2(user, item, value)
            value = self.make_damage_value_3(user, item, value)
            value = self.make_damage_value_4(user, item, value)
            value = self.make_damage_value_5(user, item, value)
            value = self.make_damage_value_6(user, item, value)
            value = self.make_damage_value_7(user, item, value)
            value = self.make_damage_value_8(user, item, value)
            value = self.make_damage_value_new(user, item, value)
            return self._result.make_damage(int(value), item)

        def make_damage_value_1(self, user, item):
            value = item.damage().eval(user, self, g.game_variables)
            return value

        def make_damage_value_2(self, user, item, value):
            value *= self.item_element_rate(user, item)
            return value

        def make_damage_value_3(self, user, item, value):
            if _ruby_truthy(item.physical_is()):
                value *= self.pdr()
            return value

        def make_damage_value_4(self, user, item, value):
            if _ruby_truthy(item.magical_is()):
                value *= self.mdr()
            return value

        def make_damage_value_5(self, user, item, value):
            if _ruby_truthy(item.damage().recover_is()):
                value *= self.rec()
            return value

        def make_damage_value_6(self, user, item, value):
            if _ruby_truthy(self._result.critical()):
                value = self.apply_critical(value)
            return value

        def make_damage_value_7(self, user, item, value):
            value = self.apply_variance(value, item.damage().variance())
            return value

        def make_damage_value_8(self, user, item, value):
            value = self.apply_guard(value)
            return value

        def make_damage_value_new(self, user, item, value):
            return value
    Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def item_cri(self, user, item):
        item.damage().critical()
        return (user.cri() + item.cri_fix()) * (1 - self.cev())

    def apply_critical(self, damage, item):
        item.cri_damage()
        damage * item.cri_damage().truncate()
        return damage * 3

    def make_damage_value_6(self, user, item, value):
        if _ruby_truthy(self._result.critical()):
            value = self.apply_critical(value, item)
        return value
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def cri_fix(self):
        self._note.scan('<会心率(プラス|マイナス)\\\\s?(\\\\d*)>')
        if _ruby_truthy(g.group_2 and g.group_1 == RubyString('プラス')):
            return int(g.group_2) * 0.01
        if _ruby_truthy(g.group_2 and g.group_1 == RubyString('マイナス')):
            return -(int(g.group_2) * 0.01)
        return 0

    def cri_damage(self):
        self._note.scan('<会心威力\\\\s?(\\\\d*)>')
        if _ruby_truthy(g.group_1):
            return int(g.group_1)
        return 3
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
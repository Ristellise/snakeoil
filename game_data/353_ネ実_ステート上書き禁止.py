# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def item_effect_add_state_attack(self, user, item, effect):

        def _block_1608(state_id):
            chance = effect.value1()
            chance *= self.state_rate(state_id)
            chance *= user.atk_states_rate(state_id)
            chance *= self.luk_effect_rate(user)
            if _ruby_truthy(rand < chance and (not self.state_is(state_id))):
                self.add_state(state_id)
                self._result.success = True
        return _RGSS.each(user.atk_states(), _block_1608)

    def item_effect_add_state_normal(self, user, item, effect):
        chance = effect.value1()
        if _ruby_truthy(self.opposite_is(user)):
            chance *= self.state_rate(effect.data_id())
        if _ruby_truthy(self.opposite_is(user)):
            chance *= self.luk_effect_rate(user)
        if _ruby_truthy(rand < chance and (not self.state_is(effect.data_id()))):
            self.add_state(effect.data_id())
            self._result.success = True
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    add_new_state_restrict = locals().get('add_new_state') or getattr(_base_Game_Battler, 'add_new_state', None)

    def add_new_state(self, state_id):
        if _ruby_truthy(self.restriction() == 0 or state_id == self.death_state_id()):
            return self.add_new_state_restrict(state_id)
        else:
            pre_restriciton = self.restriction()
            self._states.push(state_id)
            if _ruby_truthy(self.restriction() != pre_restriciton):
                self.on_restrict()
            self.sort_states()
            return self.refresh()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
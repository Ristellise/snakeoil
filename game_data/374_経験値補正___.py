# Transpiled by SnakeOil
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def gain_exp(self, exp):
        return self.change_exp(self.exp() + int(exp * self.last_exp_rate()), True)

    def last_exp_rate(self):
        if _ruby_truthy(g.game_variables[32] < 0):
            _aset(g.game_variables, 32, 1)
        if _ruby_truthy(self._level < g.game_variables[32]):
            if _ruby_truthy(g.game_variables[32]):
                lv = g.game_variables[32] - self._level
            return self.exr() * (1 if _ruby_truthy(self.battle_member_is()) else self.reserve_members_exp_rate()) * 1.2 ** lv
        else:
            return self.exr() * (1 if _ruby_truthy(self.battle_member_is()) else self.reserve_members_exp_rate())
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
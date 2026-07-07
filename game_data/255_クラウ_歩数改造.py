# Transpiled by SnakeOil
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):

    def increase_steps(self):
        self._steps += 1
        if _ruby_truthy((g.game_switches[30] == True and g.game_actors[30].hp() > 0) and g.game_switches[31] == False):
            if _ruby_truthy(g.game_actors[30].tp() < 100):
                if _ruby_truthy(g.game_party.encounter_half_is() or g.game_variables[86] > 0):
                    g.game_actors[30].tp += rand(10)
                    if _ruby_truthy(g.game_variables[86] > 0):
                        g.game_variables[86] -= 1
                elif _ruby_truthy(g.game_party.encounter_none_is() or g.game_variables[87] > 0):
                    g.game_actors[30].tp += 0
                    if _ruby_truthy(g.game_variables[87] > 0):
                        g.game_variables[87] -= 1
                else:
                    g.game_actors[30].tp += rand(5)
            else:
                return _aset(g.game_switches, 31, True)
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
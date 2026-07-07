# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def metal_body(self):

        def _block_1225(object):
            if _ruby_truthy(RE_MATCH('<メタルボディ\\\\s*(\\\\d+)\\\\s*>', object.note())):
                return int(g.group_1)
        return _RGSS.each(self.feature_objects(), _block_1225)
    tmmetalbody_game_battler_apply_guard = locals().get('apply_guard') or getattr(_base_Game_Battler, 'apply_guard', None)

    def apply_guard(self, damage):
        result = self.tmmetalbody_game_battler_apply_guard(damage)
        return Array([result, self.metal_body()]).min() if _ruby_truthy(result > 0 and self.metal_body()) else result
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
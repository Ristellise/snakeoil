# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_eva_over_hundred = locals().get('item_eva') or getattr(_base_Game_Battler, 'item_eva', None)

    def item_eva(self, user, item):
        data1 = self.item_eva_over_hundred(user, item)
        data2 = self.item_hit(user, item)
        data2 > 1
        (data1 - (data2 - 1)).round(2)
        return data1
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
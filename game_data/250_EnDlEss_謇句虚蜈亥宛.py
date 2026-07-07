# Transpiled by SnakeOil
if _ruby_truthy(g.ed_rgss3 == None):
    g.ed_rgss3 = Hash({})
_aset(g.ed_rgss3, RubyString('ed_pree_surp'), True)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):
    ed_pree_surp_battle_end = locals().get('battle_end') or getattr(_base_BattleManager, 'battle_end', None)

    @_classmethod
    def battle_end(self, result):
        g.game_party.manual_pree_surp = 0
        return self.ed_pree_surp_battle_end(result)
    ed_pree_surp_battle_start = locals().get('battle_start') or getattr(_base_BattleManager, 'battle_start', None)

    @_classmethod
    def battle_start(self):
        if g.game_party.manual_pree_surp() == 1:
            self._preemptive = True
        elif g.game_party.manual_pree_surp() == 2:
            self._surprise = True
        return self.ed_pree_surp_battle_start()
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):

    def set_manual_pree_surp(self, value):
        if _ruby_truthy(self._manual_pree_surp == None):
            self._manual_pree_surp = 0
        self._manual_pree_surp = value

    def manual_pree_surp(self):
        if _ruby_truthy(self._manual_pree_surp == None):
            self._manual_pree_surp = 0
        return self._manual_pree_surp
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
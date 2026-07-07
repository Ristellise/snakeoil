# Transpiled by SnakeOil
_base_RENNE = globals().get('RENNE', RubyObject)

class RENNE(_base_RENNE):
    _base_Escape = globals().get('Escape', RubyObject)

    class Escape(_base_Escape):
        MIN = 0.2
        MAX = 1.0
        CO = 0.2
        SW = 999
        VAR = 999
    Escape = _reopen_class(Escape, _base_Escape)
RENNE = _reopen_class(RENNE, _base_RENNE)
if _ruby_truthy(g.renne_rgss3 is None):
    g.renne_rgss3 = Hash({})
_aset(g.renne_rgss3, 'escape_setting', True)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    escape_setting_init_members = locals().get('init_members') or getattr(_base_BattleManager, 'init_members', None)

    @_classmethod
    def init_members(self):
        self.escape_setting_init_members()
        self._escape_rate_correction_count = 0

    @_classmethod
    def make_escape_ratio(self):
        if _ruby_truthy(g.game_switches[RENNE.Escape.SW]):
            self._escape_ratio = g.game_variables[RENNE.Escape.VAR] / 100.0
        else:
            num = 1.5 - 1.0 * g.game_troop.esc_luk() / g.game_party.esc_luk()
            num = Array([RENNE.Escape.MIN, num]).max()
            num += self._escape_rate_correction_count * RENNE.Escape.CO
            self._escape_ratio = Array([num, RENNE.Escape.MAX]).min()
    escape_setting_process_escape = locals().get('process_escape') or getattr(_base_BattleManager, 'process_escape', None)

    @_classmethod
    def process_escape(self):
        self.make_escape_ratio()
        self._escape_rate_correction_count += 1
        return self.escape_setting_process_escape()
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Unit = globals().get('Game_Unit', RubyObject)

class Game_Unit(_base_Game_Unit):

    def esc_luk(self):
        arr = self.alive_members()
        if _ruby_truthy(arr.empty_is()):
            return 1
        return arr.inject(0) / len(arr)
Game_Unit = _reopen_class(Game_Unit, _base_Game_Unit)
# Transpiled by SnakeOil
_base_TMCRISE = globals().get('TMCRISE', RubyObject)

class TMCRISE(_base_TMCRISE):
    ACTOR_SE = RPG.SE(RubyString('Battle3'), 100, 120)
    ENEMY_SE = RPG.SE(RubyString('Battle3'), 100, 110)
TMCRISE = _reopen_class(TMCRISE, _base_TMCRISE)
_base_Window_BattleLog = globals().get('Window_BattleLog', RubyObject)

class Window_BattleLog(_base_Window_BattleLog):
    tmcrise_window_battlelog_display_critical = locals().get('display_critical') or getattr(_base_Window_BattleLog, 'display_critical', None)

    def display_critical(self, target, item):
        if _ruby_truthy(target.result().critical()):
            target.actor_is()
            TMCRISE.ACTOR_SE.play()
            TMCRISE.ENEMY_SE.play()
            _aset(g.game_variables, 124, 2)
        return self.tmcrise_window_battlelog_display_critical(target, item)
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
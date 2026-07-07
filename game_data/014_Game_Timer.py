# Transpiled by SnakeOil
_base_Game_Timer = globals().get('Game_Timer', RubyObject)

class Game_Timer(_base_Game_Timer):

    def __init__(self):
        self._count = 0
        self._working = False

    def update(self):
        if _ruby_truthy(self._working and self._count > 0):
            self._count -= 1
            if _ruby_truthy(self._count == 0):
                return self.on_expire()

    def start(self, count):
        self._count = count
        self._working = True

    def stop(self):
        self._working = False

    def working_is(self):
        return self._working

    def sec(self):
        return self._count / Graphics.frame_rate()

    def on_expire(self):
        return BattleManager.abort()
Game_Timer = _reopen_class(Game_Timer, _base_Game_Timer)
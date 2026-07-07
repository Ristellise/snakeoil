# Transpiled by SnakeOil
_base_Game_CommonEvent = globals().get('Game_CommonEvent', RubyObject)

class Game_CommonEvent(_base_Game_CommonEvent):

    def __init__(self, common_event_id):
        self._event = g.data_common_events[common_event_id]
        self.refresh()

    def refresh(self):
        if _ruby_truthy(self.active_is()):
            try:
                self._interpreter = self._interpreter or Game_Interpreter()
            except Exception:
                self._interpreter = Game_Interpreter()
        else:
            self._interpreter = None

    def active_is(self):
        return self._event.parallel_is() and g.game_switches[self._event.switch_id()]

    def update(self):
        if _ruby_truthy(self._interpreter):
            if not _ruby_truthy(self._interpreter.running_is()):
                self._interpreter.setup(self._event.list())
            return self._interpreter.update()
Game_CommonEvent = _reopen_class(Game_CommonEvent, _base_Game_CommonEvent)
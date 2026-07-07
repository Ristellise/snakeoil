# Transpiled by SnakeOil
_base_WdTk = globals().get('WdTk', RubyObject)

class WdTk(_base_WdTk):
    _base_EvEX = globals().get('EvEX', RubyObject)

    class EvEX(_base_EvEX):
        Static_Switches = Array([])
        Static_Variables = Array([])
    EvEX = _reopen_class(EvEX, _base_EvEX)
    try:
        _material = _material or Array([])
    except Exception:
        _material = Array([])
    _material << 'EvEX'

    @_classmethod
    def include_is(self, sym):
        return self._material.include_is(sym)
WdTk = _reopen_class(WdTk, _base_WdTk)
_base_Game_Switches = globals().get('Game_Switches', RubyObject)

class Game_Switches(_base_Game_Switches):

    def __setitem__(self, switch_id, value):
        _aset(self._data, switch_id, value)
        if not _ruby_truthy(WdTk.EvEX.Static_Switches.include_is(switch_id)):
            return self.on_change()
Game_Switches = _reopen_class(Game_Switches, _base_Game_Switches)
_base_Game_Variables = globals().get('Game_Variables', RubyObject)

class Game_Variables(_base_Game_Variables):

    def __setitem__(self, variable_id, value):
        _aset(self._data, variable_id, value)
        if not _ruby_truthy(WdTk.EvEX.Static_Variables.include_is(variable_id)):
            return self.on_change()
Game_Variables = _reopen_class(Game_Variables, _base_Game_Variables)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):

    def get_page(self, index):
        index >= 0
        return self._event.pages()[index]
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    _wdtk_event_create_fiber = locals().get('create_fiber') or getattr(_base_Game_Interpreter, 'create_fiber', None)

    def create_fiber(self):
        if _ruby_truthy(self._depth == 0):
            return self._wdtk_event_create_fiber()

    def call_page(self, index):
        event = self.get_character(0)
        page = event.get_page(index - 1) if _ruby_truthy(event) else None
        if _ruby_truthy(page):
            self._child = Game_Interpreter(self._depth + 1)
            self._child.setup(page.list(), self._event_id if _ruby_truthy(self.same_map_is()) else 0)
            self._child.run()
            self._child = None
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
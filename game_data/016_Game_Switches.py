# Transpiled by SnakeOil
_base_Game_Switches = globals().get('Game_Switches', RubyObject)

class Game_Switches(_base_Game_Switches):

    def __init__(self):
        self._data = Array([])

    def __getitem__(self, switch_id):
        return self._data[switch_id] or False

    def __setitem__(self, switch_id, value):
        _aset(self._data, switch_id, value)
        return self.on_change()

    def on_change(self):
        g.game_map.need_refresh = True
Game_Switches = _reopen_class(Game_Switches, _base_Game_Switches)
# Transpiled by SnakeOil
_base_Game_Variables = globals().get('Game_Variables', RubyObject)

class Game_Variables(_base_Game_Variables):

    def __init__(self):
        self._data = Array([])

    def __getitem__(self, variable_id):
        return self._data[variable_id] or 0

    def __setitem__(self, variable_id, value):
        _aset(self._data, variable_id, value)
        return self.on_change()

    def on_change(self):
        g.game_map.need_refresh = True
Game_Variables = _reopen_class(Game_Variables, _base_Game_Variables)
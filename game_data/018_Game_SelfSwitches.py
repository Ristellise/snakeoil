# Transpiled by SnakeOil
_base_Game_SelfSwitches = globals().get('Game_SelfSwitches', RubyObject)

class Game_SelfSwitches(_base_Game_SelfSwitches):

    def __init__(self):
        self._data = Hash({})

    def __getitem__(self, key):
        return self._data[key] == True

    def __setitem__(self, key, value):
        _aset(self._data, key, value)
        return self.on_change()

    def on_change(self):
        g.game_map.need_refresh = True
Game_SelfSwitches = _reopen_class(Game_SelfSwitches, _base_Game_SelfSwitches)
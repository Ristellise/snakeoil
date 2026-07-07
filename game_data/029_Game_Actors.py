# Transpiled by SnakeOil
_base_Game_Actors = globals().get('Game_Actors', RubyObject)

class Game_Actors(_base_Game_Actors):

    def __init__(self):
        self._data = Array([])

    def __getitem__(self, actor_id):
        if not _ruby_truthy(g.data_actors[actor_id]):
            return None
        try:
            self._data[actor_id] = self._data[actor_id] or Game_Actor(actor_id)
        except Exception:
            self._data[actor_id] = Game_Actor(actor_id)
Game_Actors = _reopen_class(Game_Actors, _base_Game_Actors)
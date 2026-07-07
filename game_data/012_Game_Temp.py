# Transpiled by SnakeOil
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_reader('common_event_id')
    attr_accessor('fade_type')

    def __init__(self):
        self._common_event_id = 0
        self._fade_type = 0

    def reserve_common_event(self, common_event_id):
        self._common_event_id = common_event_id

    def clear_common_event(self):
        self._common_event_id = 0

    def common_event_reserved_is(self):
        return self._common_event_id > 0

    def reserved_common_event(self):
        return g.data_common_events[self._common_event_id]
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
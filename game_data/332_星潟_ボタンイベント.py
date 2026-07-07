# Transpiled by SnakeOil
_base_INSTANT_KEY = globals().get('INSTANT_KEY', RubyObject)

class INSTANT_KEY(_base_INSTANT_KEY):
    KEYS = Array([Array(['R', 336, RubyString('true')]), Array(['SHIFT', 336, RubyString('true')])])
INSTANT_KEY = _reopen_class(INSTANT_KEY, _base_INSTANT_KEY)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    update_f6f7 = locals().get('update') or getattr(_base_Game_Map, 'update', None)

    def update(self, main=False):
        self.update_f6f7(main)
        if _ruby_truthy(g.game_map.interpreter().running_is() or not g.game_player.movable_is()):
            return

        def _block_1561(array):
            if not _ruby_truthy(Input.trigger_is(array[0])):
                raise NextFromBlock()
            if not _ruby_truthy(self.eval(array[2])):
                raise NextFromBlock()
            g.game_temp.reserve_common_event(array[1])
            return
        return _RGSS.each(INSTANT_KEY.KEYS, _block_1561)
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
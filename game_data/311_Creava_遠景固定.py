# Transpiled by SnakeOil
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):

    def update_parallax(self):
        if _ruby_truthy(self._parallax_name != g.game_map.parallax_name()):
            self._parallax_name = g.game_map.parallax_name()
            if _ruby_truthy(self._parallax.bitmap()):
                self._parallax.bitmap().dispose()
            self._parallax.bitmap = Cache.parallax(self._parallax_name)
            Graphics.frame_reset()
        if _ruby_truthy(RE_MATCH('^yuka', self._parallax_name)):
            self._parallax.ox = g.game_map.display_x() * 32
            self._parallax.oy = g.game_map.display_y() * 32
        else:
            self._parallax.ox = g.game_map.parallax_ox(self._parallax.bitmap())
            self._parallax.oy = g.game_map.parallax_oy(self._parallax.bitmap())
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
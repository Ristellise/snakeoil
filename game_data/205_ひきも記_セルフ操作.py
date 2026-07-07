# Transpiled by SnakeOil
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def off_all_self_switches(self):

        def _block_1218(event):

            def _block_1219(letter):
                key = Array([g.game_map.map_id(), event.id(), letter])
                return _aset(g.game_self_switches, key, False)
            return _RGSS.each(Array([RubyString('A'), RubyString('B'), RubyString('C'), RubyString('D')]), _block_1219)
        return _RGSS.each(g.game_map.events().values(), _block_1218)

    def jump_with_followers(self, x_plus, y_plus):
        g.game_player.jump(x_plus, y_plus)

        def _block_1220(follower):
            return follower.jump(x_plus, y_plus)
        return _RGSS.each(g.game_player.followers(), _block_1220)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
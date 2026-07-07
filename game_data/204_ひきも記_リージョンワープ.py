# Transpiled by SnakeOil
_base_TMRWARP = globals().get('TMRWARP', RubyObject)

class TMRWARP(_base_TMRWARP):
    _base_Commands = globals().get('Commands', RubyObject)

    class Commands(_base_Commands):

        def rwarp(self, event_id, region_id):
            target = self.get_character(event_id)
            if not _ruby_truthy(target):
                return
            x, y = g.game_map.rwarp_pos(target, region_id)
            return target.moveto(x, y)

        def rwarp_j(self, event_id, region_id):
            target = self.get_character(event_id)
            if not _ruby_truthy(target):
                return
            x, y = g.game_map.rwarp_pos(target, region_id)
            return target.jump(x - target.x(), y - target.y())
    Commands = _reopen_class(Commands, _base_Commands)
TMRWARP = _reopen_class(TMRWARP, _base_TMRWARP)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    tmrwarp_game_map_setup = locals().get('setup') or getattr(_base_Game_Map, 'setup', None)

    def setup(self, map_id):
        self.tmrwarp_game_map_setup(map_id)
        self._region_warp_table = Hash({})

    def region_table(self, id):
        if not _ruby_truthy(self._region_warp_table[id]):
            _aset(self._region_warp_table, id, Array([]))

            def _block_1215(x):

                def _block_1216(y):
                    if _ruby_truthy(self.region_id(x, y) == id):
                        return self._region_warp_table[id].push(Array([x, y]))
                return _RGSS.each(range(0, self.height()), _block_1216)
            _RGSS.each(range(0, self.width()), _block_1215)
        return self._region_warp_table[id]

    def rwarp_pos(self, target, id):
        a = Array([])

        def _block_1217(pos):
            if _ruby_truthy(self.event_id_xy(pos[0], pos[1]) > 0):
                raise NextFromBlock()
            if _ruby_truthy(g.game_player.pos_is(pos[0], pos[1])):
                raise NextFromBlock()
            return a.push(pos)
        _RGSS.each(self.region_table(id), _block_1217)
        if _ruby_truthy(a.empty_is()):
            return (target.x(), target.y())
        pos = a[rand(len(a))]
        return (pos[0], pos[1])
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Game_Event = globals().get('Game_Event', RubyObject)

class Game_Event(_base_Game_Event):
    include(lambda: TMRWARP.Commands)

    def get_character(self, param):
        if _ruby_truthy(param < 0):
            pass
        else:
            return g.game_map.events()[param if _ruby_truthy(param > 0) else self._id]
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    include(lambda: TMRWARP.Commands)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
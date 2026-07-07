# Transpiled by SnakeOil
_base_MINTO = globals().get('MINTO', RubyObject)

class MINTO(_base_MINTO):
    _aset(_base_MINTO.RGSS, RubyString('BGS自動演奏スクリプトVXA'), True)
MINTO = _reopen_class(MINTO, _base_MINTO)
if _ruby_truthy(MINTO.RGSS[RubyString('BGS自動演奏スクリプトVXA')] == True):
    _base_Auto_BGS_Pass = globals().get('Auto_BGS_Pass', RubyObject)

    class Auto_BGS_Pass(_base_Auto_BGS_Pass):

        @_classmethod
        def set_data(self, name, id):
            if name == RubyString('環境噴水'):
                self._data = Array([id, 32 * 20, RubyString('River')])
            elif name == RubyString('鏡環境噴水'):
                self._data = Array([id, 32 * 20, RubyString('River')])
            elif name == RubyString('環境浜'):
                self._data = Array([id, 32 * 15, RubyString('Sea')])
            elif name == RubyString('環境暖炉'):
                self._data = Array([id, 32 * 15, RubyString('Fire')])
            elif name == RubyString('環境時計'):
                self._data = Array([id, 32 * 10, RubyString('Clock')])

        @_classmethod
        def data(self):
            return self._data

        @_classmethod
        def clear(self):
            self._data = None
            self._x = None
            self._y = None

        @_classmethod
        def last_distance(self):
            return self._last_distance

        @_classmethod
        def set_last_distance(self, n):
            self._last_distance = n

        @_classmethod
        def distance(self, id):
            self._event = g.game_map.events()[id]
            distance_x = abs(self._event.screen_x() - g.game_player.screen_x())
            distance_y = abs(self._event.screen_y() - g.game_player.screen_y())
            return distance_x + distance_y

        @_classmethod
        def get_volume(self, data):
            return (data[1] - self.distance(data[0])).rate(data[1])

        @_classmethod
        def update(self):
            if _ruby_truthy(RPG.BGS.last().name() != RubyString('')):
                return
            if _ruby_truthy(self._data == None):
                return
            if _ruby_truthy(g.game_map.events()[self._data[0]] == None):
                self.clear()
                return
            if _ruby_truthy(g.game_map.events()[self._data[0]].bgs_event_is() == False):
                self.clear()
                Audio.bgs_stop()
                return
            x = g.game_player.x()
            y = g.game_player.y()
            if _ruby_truthy(self._x == x and self._y == y):
                return
            self._x = x
            self._y = y
            volume = self.get_volume(self._data).to_min(0)
            Audio.bgs_play(RubyString(f'Audio/BGS/{self._data[2]}'), volume)
            if _ruby_truthy(self._last_bgs != self._data[2]):
                self._last_bgs = self._data[2].dup()
                return Graphics.frame_reset()
    Auto_BGS_Pass = _reopen_class(Auto_BGS_Pass, _base_Auto_BGS_Pass)
    _base_MINTO_Scene_Map_02 = globals().get('MINTO_Scene_Map_02', RubyObject)

    class MINTO_Scene_Map_02(_base_MINTO_Scene_Map_02):

        def start(self):
            Auto_BGS_Pass.clear()
            return super().start()

        def terminate(self):
            Auto_BGS_Pass.clear()
            if _ruby_truthy(RPG.BGS.last().name() == RubyString('')):
                Audio.bgs_stop()
            return super().terminate()

        def update(self):
            Auto_BGS_Pass.update()
            return super().update()
    MINTO_Scene_Map_02 = _reopen_class(MINTO_Scene_Map_02, _base_MINTO_Scene_Map_02)
    _base_Game_Map = globals().get('Game_Map', RubyObject)

    class Game_Map(_base_Game_Map):
        update_MINTO_Auto_BGS = locals().get('update') or getattr(_base_Game_Map, 'update', None)

        def update(self, main=False):
            Auto_BGS_Pass.last_distance = None
            return self.update_MINTO_Auto_BGS(main)
    Game_Map = _reopen_class(Game_Map, _base_Game_Map)
    _base_Game_Event = globals().get('Game_Event', Game_Character)

    class Game_Event(_base_Game_Event):
        attr_reader('event')
        update_MINTO_Auto_BGS = locals().get('update') or getattr(_base_Game_Event, 'update', None)

        def update(self):
            if _ruby_truthy(self._event.name().include_is(RubyString('環境')) == True):
                distance = Auto_BGS_Pass.distance(self._event.id())
                if _ruby_truthy(Auto_BGS_Pass.last_distance() == None):
                    Auto_BGS_Pass.last_distance = distance
                    Auto_BGS_Pass.set_data(self._event.name(), self._event.id())
                elif _ruby_truthy(distance <= Auto_BGS_Pass.last_distance()):
                    Auto_BGS_Pass.last_distance = distance
                    Auto_BGS_Pass.set_data(self._event.name(), self._event.id())
                elif True:
                    pass
            return self.update_MINTO_Auto_BGS()

        def bgs_event_is(self):
            return ((self.event().name().include_is(RubyString('環境')) and self._page != None) and self._page.list() != None) and self._page.list()[0].code() != 108
    Game_Event = _reopen_class(Game_Event, _base_Game_Event)
    _base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

    class Game_Interpreter(_base_Game_Interpreter):
        command_201_MINTO_Auto_BGS = locals().get('command_201') or getattr(_base_Game_Interpreter, 'command_201', None)

        def command_201(self):
            Auto_BGS_Pass.clear()
            if _ruby_truthy(RPG.BGS.last().name() == RubyString('')):
                Audio.bgs_stop()
            return self.command_201_MINTO_Auto_BGS()
    Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
    _base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

    class Scene_Map(_base_Scene_Map):
        include(lambda: MINTO_Scene_Map_02)
    Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
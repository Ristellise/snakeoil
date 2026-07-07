# Transpiled by SnakeOil
_base_Game_Character = globals().get('Game_Character', RubyObject)

class Game_Character(_base_Game_Character):
    _wdtk_sp_restore_move_route = locals().get('restore_move_route') or getattr(_base_Game_Character, 'restore_move_route', None)

    def restore_move_route(self):
        self._wdtk_sp_restore_move_route()
        self._move_route_index -= 1
Game_Character = _reopen_class(Game_Character, _base_Game_Character)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):

    def parallax_ox(self, bitmap):
        if _ruby_truthy(self._parallax_loop_x):
            return self._parallax_x * 16
        else:
            w1 = Array([bitmap.width() - Graphics.width(), 0]).max()
            w2 = Array([self.width() * 32 - Graphics.width(), 1]).max()
            return self._parallax_x * 32 * w1 / w2

    def parallax_oy(self, bitmap):
        if _ruby_truthy(self._parallax_loop_y):
            return self._parallax_y * 16
        else:
            h1 = Array([bitmap.height() - Graphics.height(), 0]).max()
            h2 = Array([self.height() * 32 - Graphics.height(), 1]).max()
            return self._parallax_y * 32 * h1 / h2
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Game_Player = globals().get('Game_Player', RubyObject)

class Game_Player(_base_Game_Player):

    def update(self):
        last_real_x = self._real_x
        last_real_y = self._real_y
        last_moving = self.moving_is()
        self.move_by_input()
        super().update()
        self._followers.update()
        self.update_scroll(last_real_x, last_real_y)
        self.update_vehicle()
        if not _ruby_truthy(self.moving_is()):
            return self.update_nonmoving(last_moving)
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Sprite_Base = globals().get('Sprite_Base', RubyObject)

class Sprite_Base(_base_Sprite_Base):

    @_classmethod
    def clear_checker(self):
        self.cls_ani_checker.clear()
        return self.cls_ani_spr_checker.clear()

    def update(self):
        super().update()
        return self.update_animation()
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    _wdtk_sp_update = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self._wdtk_sp_update()
        return Sprite_Base.clear_checker()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def run(self):
        self.wait_for_message()
        while _ruby_truthy(self._list[self._index]):
            self.execute_command()
            self._index += 1
        if _ruby_truthy(self._depth == 0):
            Fiber.yield_()
        self._fiber = None
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_CommonEvent = globals().get('Game_CommonEvent', RubyObject)

class Game_CommonEvent(_base_Game_CommonEvent):
    _wdtk_sp_update = locals().get('update') or getattr(_base_Game_CommonEvent, 'update', None)

    def update(self):
        self._wdtk_sp_update()
        if _ruby_truthy(self._interpreter and (not self._interpreter.running_is())):
            self._interpreter.setup(self._event.list())
            return self._interpreter.update()
Game_CommonEvent = _reopen_class(Game_CommonEvent, _base_Game_CommonEvent)
_base_Game_Event = globals().get('Game_Event', RubyObject)

class Game_Event(_base_Game_Event):
    _wdtk_sp_update = locals().get('update') or getattr(_base_Game_Event, 'update', None)

    def update(self):
        self._wdtk_sp_update()
        if _ruby_truthy(self._interpreter and (not self._interpreter.running_is())):
            self._interpreter.setup(self._list, self._event.id())
            return self._interpreter.update()
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    _wdtk_sp_clear = locals().get('clear') or getattr(_base_Game_Interpreter, 'clear', None)

    def clear(self):
        self._wdtk_sp_clear()
        self._child = None
    _wdtk_sp_marshal_dump = locals().get('marshal_dump') or getattr(_base_Game_Interpreter, 'marshal_dump', None)

    def marshal_dump(self):
        obj = self._wdtk_sp_marshal_dump() << self._child
        if _ruby_truthy(self._child):
            obj[4] -= 1
        return obj
    _wdtk_sp_marshal_load = locals().get('marshal_load') or getattr(_base_Game_Interpreter, 'marshal_load', None)

    def marshal_load(self, obj):
        self._child = obj.pop()
        return self._wdtk_sp_marshal_load(obj)

    def command_117(self):
        common_event = g.data_common_events[self._params[0]]
        if _ruby_truthy(common_event):
            self._child = Game_Interpreter(self._depth + 1)
            self._child.setup(common_event.list(), self._event_id if _ruby_truthy(self.same_map_is()) else 0)
            self._child.run()
            self._child = None
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Scene_Battle = globals().get('Scene_Battle', RubyObject)

class Scene_Battle(_base_Scene_Battle):

    def wait_for_message(self):
        self._message_window.update()
        while _ruby_truthy(g.game_message.visible()):
            self.update_for_wait()
            g.game_troop.interpreter().update()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    _wdtk_sp_autoplay = locals().get('autoplay') or getattr(_base_Game_Map, 'autoplay', None)

    def autoplay(self):
        if _ruby_truthy(g.game_player.vehicle()):
            if _ruby_truthy(self._map.autoplay_bgm()):
                g.game_player.vehicle().walking_bgm = self._map.bgm()
            if _ruby_truthy(self._map.autoplay_bgs()):
                return self._map.bgs().play()
        else:
            return self._wdtk_sp_autoplay()
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Game_Vehicle = globals().get('Game_Vehicle', RubyObject)

class Game_Vehicle(_base_Game_Vehicle):

    def set_walking_bgm(self, bgm):
        self._walking_bgm = bgm
Game_Vehicle = _reopen_class(Game_Vehicle, _base_Game_Vehicle)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):

    def update_tilemap(self):
        self._tilemap.map_data = g.game_map.data()
        self._tilemap.ox = (g.game_map.display_x() * 32).ceil()
        self._tilemap.oy = (g.game_map.display_y() * 32).ceil()
        return self._tilemap.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
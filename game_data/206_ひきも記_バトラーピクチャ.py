# Transpiled by SnakeOil
_base_Game_Picture = globals().get('Game_Picture', RubyObject)

class Game_Picture(_base_Game_Picture):
    attr_accessor('battler_hue')
    attr_accessor('breath')
    tmbtlpict_game_picture_show = locals().get('show') or getattr(_base_Game_Picture, 'show', None)

    def show(self, name, origin, x, y, zoom_x, zoom_y, opacity, blend_type):
        self.tmbtlpict_game_picture_show(name, origin, x, y, zoom_x, zoom_y, opacity, blend_type)
        self._battler_hue = None
        self._breath = False
Game_Picture = _reopen_class(Game_Picture, _base_Game_Picture)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def show_bp(self, id, name, x, y, origin=0, zoom_x=100, zoom_y=100, opacity=255, hue=0, blend_type=0):
        g.game_map.screen().pictures()[id].show(name, origin, x, y, zoom_x, zoom_y, opacity, blend_type)
        g.game_map.screen().pictures()[id].battler_hue = hue

    def show_bp_b(self, id, name, x, y, origin=2, zoom_x=100, zoom_y=100, opacity=255, hue=0, blend_type=0):
        g.game_map.screen().pictures()[id].show(name, 2, x, y, zoom_x, zoom_y, opacity, blend_type)
        g.game_map.screen().pictures()[id].battler_hue = hue
        g.game_map.screen().pictures()[id].breath = True
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Sprite_Picture = globals().get('Sprite_Picture', RubyObject)

class Sprite_Picture(_base_Sprite_Picture):
    tmbtlpict_sprite_picture_update_bitmap = locals().get('update_bitmap') or getattr(_base_Sprite_Picture, 'update_bitmap', None)

    def update_bitmap(self):
        if _ruby_truthy(self._picture.name().empty_is()):
            self.bitmap = None
        elif _ruby_truthy(self._picture.battler_hue()):
            self.bitmap = Cache.battler(self._picture.name(), self._picture.battler_hue())
        else:
            return self.tmbtlpict_sprite_picture_update_bitmap()
    tmbtlpict_sprite_picture_update_origin = locals().get('update_origin') or getattr(_base_Sprite_Picture, 'update_origin', None)

    def update_origin(self):
        if _ruby_truthy(self._picture.origin() == 2):
            self.ox = self.bitmap().width() / 2
            self.oy = self.bitmap().height()
        else:
            return self.tmbtlpict_sprite_picture_update_origin()
    tmbtlpict_sprite_picture_update_zoom = locals().get('update_zoom') or getattr(_base_Sprite_Picture, 'update_zoom', None)

    def update_zoom(self):
        self.tmbtlpict_sprite_picture_update_zoom()
        if _ruby_truthy(self._picture.breath()):
            if not _ruby_truthy(self._zoom_max):
                self._zoom_max = rand(30) + 150
                self._zoom_count = rand(self._zoom_max)
            if _ruby_truthy(_augassign_attr(self, 'zoom_count', '+', 1) == self._zoom_max):
                self._zoom_count = 0
            f = Math.sin(Math.PI * self._zoom_count / (self._zoom_max / 2))
            self.zoom_y += f * 0.015 + 0.015
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)
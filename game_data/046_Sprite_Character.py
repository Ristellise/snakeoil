# Transpiled by SnakeOil
_base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Character(_base_Sprite_Character):
    attr_accessor('character')

    def __init__(self, viewport, character=None):
        super().__init__(viewport)
        self._character = character
        self._balloon_duration = 0
        self.update()

    def dispose(self):
        self.end_animation()
        self.end_balloon()
        return super().dispose()

    def update(self):
        super().update()
        self.update_bitmap()
        self.update_src_rect()
        self.update_position()
        self.update_other()
        self.update_balloon()
        return self.setup_new_effect()

    def tileset_bitmap(self, tile_id):
        return Cache.tileset(g.game_map.tileset().tileset_names()[5 + tile_id / 256])

    def update_bitmap(self):
        if _ruby_truthy(self.graphic_changed_is()):
            self._tile_id = self._character.tile_id()
            self._character_name = self._character.character_name()
            self._character_index = self._character.character_index()
            if _ruby_truthy(self._tile_id > 0):
                return self.set_tile_bitmap()
            else:
                return self.set_character_bitmap()

    def graphic_changed_is(self):
        return (self._tile_id != self._character.tile_id() or self._character_name != self._character.character_name()) or self._character_index != self._character.character_index()

    def set_tile_bitmap(self):
        sx = (self._tile_id / 128 % 2 * 8 + self._tile_id % 8) * 32
        sy = self._tile_id % 256 / 8 % 16 * 32
        self.bitmap = self.tileset_bitmap(self._tile_id)
        self.src_rect().set(sx, sy, 32, 32)
        self.ox = 16
        self.oy = 32

    def set_character_bitmap(self):
        self.bitmap = Cache.character(self._character_name)
        sign = self._character_name['^[\\\\!\\\\$].']
        if _ruby_truthy(sign and sign.include_is(RubyString('$'))):
            self._cw = self.bitmap().width() / 3
            self._ch = self.bitmap().height() / 4
        else:
            self._cw = self.bitmap().width() / 12
            self._ch = self.bitmap().height() / 8
        self.ox = self._cw / 2
        self.oy = self._ch

    def update_src_rect(self):
        if _ruby_truthy(self._tile_id == 0):
            index = self._character.character_index()
            pattern = self._character.pattern() if _ruby_truthy(self._character.pattern() < 3) else 1
            sx = (index % 4 * 3 + pattern) * self._cw
            sy = (index / 4 * 4 + (self._character.direction() - 2) / 2) * self._ch
            return self.src_rect().set(sx, sy, self._cw, self._ch)

    def update_position(self):
        self.x = self._character.screen_x()
        self.y = self._character.screen_y()
        self.z = self._character.screen_z()

    def update_other(self):
        self.opacity = self._character.opacity()
        self.blend_type = self._character.blend_type()
        self.bush_depth = self._character.bush_depth()
        self.visible = not self._character.transparent()

    def setup_new_effect(self):
        if _ruby_truthy(not self.animation_is() and self._character.animation_id() > 0):
            animation = g.data_animations[self._character.animation_id()]
            self.start_animation(animation)
        if _ruby_truthy(not self._balloon_sprite and self._character.balloon_id() > 0):
            self._balloon_id = self._character.balloon_id()
            return self.start_balloon()

    def end_animation(self):
        super().end_animation()
        self._character.animation_id = 0

    def start_balloon(self):
        self.dispose_balloon()
        self._balloon_duration = 8 * self.balloon_speed() + self.balloon_wait()
        self._balloon_sprite = Sprite(self.viewport())
        self._balloon_sprite.bitmap = Cache.system(RubyString('Balloon'))
        self._balloon_sprite.ox = 16
        self._balloon_sprite.oy = 32
        return self.update_balloon()

    def dispose_balloon(self):
        if _ruby_truthy(self._balloon_sprite):
            self._balloon_sprite.dispose()
            self._balloon_sprite = None

    def update_balloon(self):
        if _ruby_truthy(self._balloon_duration > 0):
            self._balloon_duration -= 1
            if _ruby_truthy(self._balloon_duration > 0):
                self._balloon_sprite.x = self.x()
                self._balloon_sprite.y = self.y() - self.height()
                self._balloon_sprite.z = self.z() + 200
                sx = self.balloon_frame_index() * 32
                sy = (self._balloon_id - 1) * 32
                return self._balloon_sprite.src_rect().set(sx, sy, 32, 32)
            else:
                return self.end_balloon()

    def end_balloon(self):
        self.dispose_balloon()
        self._character.balloon_id = 0

    def balloon_speed(self):
        return 6

    def balloon_wait(self):
        return 10

    def balloon_frame_index(self):
        return 7 - Array([(self._balloon_duration - self.balloon_wait()) / self.balloon_speed(), 0]).max()
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
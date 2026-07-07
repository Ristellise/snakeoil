# Transpiled by SnakeOil
_base_MINTO = globals().get('MINTO', RubyObject)

class MINTO(_base_MINTO):
    _aset(_base_MINTO.RGSS, RubyString('鏡床スクリプトVX'), True)
    Mirror_Tile_ID = 2
    Not_Mirror_Tile_ID = None
    Not_Mirror_Switch = 76
MINTO = _reopen_class(MINTO, _base_MINTO)
if _ruby_truthy(MINTO.RGSS[RubyString('鏡床スクリプトVX')] == True):
    _base_Game_Map = globals().get('Game_Map', RubyObject)

    class Game_Map(_base_Game_Map):
        attr_reader('map')

        def terrain_tag_include_is(self, x, y, tag):
            if not _ruby_truthy(self.valid_is(x, y)):
                return False
            for tile_id in self.layered_tiles(x, y):
                t = self.tileset().flags()[tile_id] >> 12
                if _ruby_truthy(tag == t):
                    return True
            return False
    Game_Map = _reopen_class(Game_Map, _base_Game_Map)
    _base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

    class Sprite_Character(_base_Sprite_Character):
        dispose_MINTO_Mirror_Tile = locals().get('dispose') or getattr(_base_Sprite_Character, 'dispose', None)

        def dispose(self):
            if _ruby_truthy(self._mirror_tile_sprite != None):
                self._mirror_tile_sprite.bitmap().dispose()
                self._mirror_tile_sprite.dispose()
            return self.dispose_MINTO_Mirror_Tile()

        def mirror_tile_include_is(self, x, y):
            if _ruby_truthy(g.game_map.terrain_tag_include_is(x, y, MINTO.Mirror_Tile_ID)):
                if not _ruby_truthy(MINTO.Not_Mirror_Tile_ID is None):
                    if not _ruby_truthy(g.game_map.terrain_tag_include_is(x, y, MINTO.Not_Mirror_Tile_ID)):
                        return True
            return False

        def mirror_tile_set(self):
            if _ruby_truthy(self._mirror_tile_sprite != None):
                self._mirror_tile_sprite.bitmap().dispose()
                self._mirror_tile_sprite.bitmap = None
                self._mirror_tile_sprite.dispose()
                self._mirror_tile_sprite = None
            self._last_tile_id = self._character.tile_id()
            self._last_character_name = self._character.character_name().dup()
            self._mirror_tile_sprite = self.dup()
            self._mirror_tile_sprite.y = self.y() - self.oy() / 6
            self._mirror_tile_sprite.z = self.z()
            self._mirror_tile_sprite.tone().red = 64
            self._mirror_tile_sprite.tone().green = 64
            self._mirror_tile_sprite.tone().blue = 64
            self._mirror_tile_sprite.opacity = self.opacity() * 62 / 100
            self._mirror_tile_sprite.angle = 180
            self._mirror_tile_sprite.mirror = not self.mirror() == True

        def update_mirror_tile(self):
            x = self._character.x()
            y = self._character.y()
            if _ruby_truthy(self._mirror_tile_sprite == None):
                return
            if _ruby_truthy(g.game_switches[MINTO.Not_Mirror_Switch] == True):
                self._mirror_tile_sprite.visible = False
                return
            if not _ruby_truthy(isinstance(self._character, Game_Event)):
                if _ruby_truthy(g.game_map.airship().driving() == True):
                    self._mirror_tile_sprite.visible = False
                    return
            if _ruby_truthy(self.mirror_tile_include_is(x, y + 1) == False):
                self._mirror_tile_sprite.visible = False
                return
            else:
                self._y_plus = 6
            self._mirror_tile_sprite.src_rect = self.src_rect().dup()
            self._mirror_tile_sprite.x = self.x()
            self._mirror_tile_sprite.y = self.y() - self.oy() / 6 + self._y_plus
            self._mirror_tile_sprite.opacity = self.opacity() * 62 / 100
            self._mirror_tile_sprite.z = self.z() - 1
            self._mirror_tile_sprite.visible = self.visible()
            return self._mirror_tile_sprite.update()
        update_MINTO_Mirror_Tile = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

        def update(self):
            if _ruby_truthy(self._last_tile_id != self._character.tile_id() or self._last_character_name != self._character.character_name()):
                if _ruby_truthy(self._mirror_tile_sprite != None):
                    self.update_MINTO_Mirror_Tile()
                    self.mirror_tile_set()
                    self.update_mirror_tile()
                    return
            self.update_MINTO_Mirror_Tile()
            if _ruby_truthy(self._mirror_tile == None):
                if _ruby_truthy(isinstance(self._character, Game_Event) == True):
                    if _ruby_truthy(self._character.list() != None):
                        if _ruby_truthy(self._character.list()[0].code() == 108):
                            if _ruby_truthy(self._character.list()[0].parameters() == Array([RubyString('鏡床描写')])):
                                self.mirror_tile_set()
                                self._mirror_tile = True
                else:
                    self.mirror_tile_set()
                    self._mirror_tile = True
            return self.update_mirror_tile()
    Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
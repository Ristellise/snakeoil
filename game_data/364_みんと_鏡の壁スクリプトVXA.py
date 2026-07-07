# Transpiled by SnakeOil
_base_MINTO = globals().get('MINTO', RubyObject)

class MINTO(_base_MINTO):
    _aset(_base_MINTO.RGSS, RubyString('鏡の壁スクリプトVXA'), True)
    Mirror_Wall_ID = 7
    Not_Mirror_Wall_ID = None
    Not_MirrorWall_Switch = 77
MINTO = _reopen_class(MINTO, _base_MINTO)
if _ruby_truthy(MINTO.RGSS[RubyString('鏡の壁スクリプトVXA')] == True):
    _base_Game_Character = globals().get('Game_Character', RubyObject)

    class Game_Character(_base_Game_Character):
        attr_reader('move_type')
    Game_Character = _reopen_class(Game_Character, _base_Game_Character)
    _base_Game_Event = globals().get('Game_Event', Game_Character)

    class Game_Event(_base_Game_Event):
        attr_reader('event')
    Game_Event = _reopen_class(Game_Event, _base_Game_Event)
    _base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

    class Spriteset_Map(_base_Spriteset_Map):
        attr_accessor('mirror_wall')
        initialize_Mirror_Wall = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

        def __init__(self):
            self._mirror_wall = Table(g.game_map.map().width(), g.game_map.map().height())
            self.initialize_Mirror_Wall()
            for character in self._character_sprites:
                if _ruby_truthy(character.character().class_() == Game_Event):
                    if _ruby_truthy(character.character().move_type() == 0):
                        if _ruby_truthy(character.character().event().name().include_is(RubyString('鏡')) == True):
                            x = character.character().x()
                            y = character.character().y()
                            _aset(self._mirror_wall, (x, y), 1)
    Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
    _base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

    class Sprite_Character(_base_Sprite_Character):
        dispose_Mirror_Wall = locals().get('dispose') or getattr(_base_Sprite_Character, 'dispose', None)

        def dispose(self):
            if _ruby_truthy(self._mirror_sprite != None):
                self._mirror_sprite.bitmap().dispose()
                self._mirror_sprite.dispose()
            return self.dispose_Mirror_Wall()
        mirror_tile_set_Mirror_Wall = locals().get('mirror_tile_set') or getattr(_base_Sprite_Character, 'mirror_tile_set', None)

        def mirror_tile_set(self):
            self.mirror_tile_set_Mirror_Wall()
            return self.mirror_set()

        def mirror_set(self):
            self._mirror_sprite = self.dup()
            self._mirror_sprite.y = self.y() + self.oy() / 6
            self._mirror_sprite.z = self.z()
            self._mirror_sprite.tone().red = 64
            self._mirror_sprite.tone().green = 64
            self._mirror_sprite.tone().blue = 64
            self._mirror_sprite.opacity = 0
            self._mirror_sprite.mirror = self.mirror() == False
            if _ruby_truthy(self._tile_id >= 1):
                return
            if self._character.direction() == 2:
                direction = 8
            elif self._character.direction() == 4:
                direction = 6
            elif self._character.direction() == 6:
                direction = 4
            elif self._character.direction() == 8:
                direction = 2
            index = self._character.character_index()
            pattern = self._character.pattern() if _ruby_truthy(self._character.pattern() < 3) else 1
            sx = (index % 4 * 3 + pattern) * self._cw
            sy = (index / 4 * 4 + (direction - 2) / 2) * self._ch
            return self._mirror_sprite.src_rect().set(sx, sy, self._cw, self._ch)

        def mirror_wall_include_is(self, x, y):
            if _ruby_truthy(g.game_map.terrain_tag_include_is(x, y, MINTO.Mirror_Wall_ID)):
                if not _ruby_truthy(MINTO.Not_Mirror_Wall_ID is None):
                    if not _ruby_truthy(g.game_map.terrain_tag_include_is(x, y, MINTO.Not_Mirror_Wall_ID)):
                        return True
            return False
        update_mirror_tile_Mirror_Wall = locals().get('update_mirror_tile') or getattr(_base_Sprite_Character, 'update_mirror_tile', None)

        def update_mirror_tile(self):
            self.update_mirror_tile_Mirror_Wall()
            return self.update_mirror()

        def update_mirror(self):
            x = self._character.x()
            y = self._character.y()
            self._z_plus = -1
            if _ruby_truthy(self._mirror_sprite == None):
                return
            if _ruby_truthy(g.game_switches[MINTO.Not_MirrorWall_Switch] == True):
                self._mirror_sprite.visible = False
                return
            if not _ruby_truthy(isinstance(SceneManager.scene(), Scene_Map)):
                return
            effective = SceneManager.scene().spriteset() != None
            if _ruby_truthy(effective and SceneManager.scene().spriteset().mirror_wall()[x, y - 1] == 1):
                self._y_plus = -48
                self._mirror_sprite.opacity = (self._mirror_sprite.opacity() + 6).to_m(160)
                self._z_plus = 999
            elif _ruby_truthy(self.mirror_wall_include_is(x, y - 1) == False):
                self._mirror_sprite.opacity = 0
                self._mirror_sprite.visible = False
                return
            else:
                self._y_plus = -32
                self._mirror_sprite.opacity = (self._mirror_sprite.opacity() + 6).to_m(160)
            if _ruby_truthy(self._tile_id >= 1):
                self._mirror_sprite.src_rect = self.src_rect()
                self._mirror_sprite.x = self.x()
                self._mirror_sprite.y = self.y() + self.oy() / 6 + self._y_plus
                self._mirror_sprite.z = self.z() - 1
                self._mirror_sprite.visible = self.visible()
                return
            if self._character.direction() == 2:
                direction = 8
            elif self._character.direction() == 4:
                direction = 6
            elif self._character.direction() == 6:
                direction = 4
            elif self._character.direction() == 8:
                direction = 2
            index = self._character.character_index()
            pattern = self._character.pattern() if _ruby_truthy(self._character.pattern() < 3) else 1
            sx = (index % 4 * 3 + pattern) * self._cw
            sy = (index / 4 * 4 + (direction - 2) / 2) * self._ch
            self._mirror_sprite.src_rect().set(sx, sy, self._cw, self._ch)
            self._mirror_sprite.x = self.x()
            self._mirror_sprite.y = self.y() + self.oy() / 6 + self._y_plus
            self._mirror_sprite.z = self.z() + self._z_plus
            self._mirror_sprite.visible = self.visible()
            return self._mirror_sprite.update()
    Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
    _base_Scene_Map = globals().get('Scene_Map', RubyObject)

    class Scene_Map(_base_Scene_Map):
        attr_accessor('spriteset')
    Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
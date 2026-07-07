# Transpiled by SnakeOil
_base_MINTO = globals().get('MINTO', RubyObject)

class MINTO(_base_MINTO):
    _aset(_base_MINTO.RGSS, RubyString('影描写スクリプトVXA'), True)
MINTO = _reopen_class(MINTO, _base_MINTO)
if _ruby_truthy(MINTO.RGSS[RubyString('影描写スクリプトVXA')] == True):
    _base_Sprite_Shadow_Module = globals().get('Sprite_Shadow_Module', RubyObject)

    class Sprite_Shadow_Module(_base_Sprite_Shadow_Module):

        def dispose(self):
            if not _ruby_truthy(self._character_shadow is None):
                self._character_shadow.bitmap().dispose()
                self._character_shadow.dispose()
            return super().dispose()

        def character_shadow_set(self):
            self._character_shadow = Sprite(self.viewport())
            self._character_shadow.bitmap = Cache.picture(RubyString('Shadow'))
            self._character_shadow.opacity = self.character().opacity() / 2
            self._shadow_size = self._character_shadow.bitmap().width()
            self._character_shadow.zoom_x = self._cw * 100 / self._shadow_size / 90.0
            self._character_shadow.zoom_y = self._character_shadow.zoom_x()
            ox_rate = 32 * 100 / self._cw / 100.0
            oy_rate = 48 * 100 / self._ch / 100.0
            self._character_shadow.ox = self.ox() * ox_rate
            self._character_shadow.oy = self.oy() * oy_rate / 2 - 4
            self._last_character_name = self._character_name.dup()
            return self.update_character_shadow()

        def update_character_shadow(self):
            if _ruby_truthy(self._character_shadow == None):
                return
            if not _ruby_truthy(self._character_shadow.bitmap() is None):
                if _ruby_truthy(self._character_shadow.bitmap().disposed_is()):
                    return
            if _ruby_truthy(self._character.jumping_is()):
                self._character_shadow.visible = False
                return
            if _ruby_truthy(self._last_character_name_shadow != self._character_name):
                self._last_character_name_shadow = self._character_name
                self._shadow_size = self._character_shadow.bitmap().width()
                self._character_shadow.zoom_x = self._cw * 100 / self._shadow_size / 90.0
                self._character_shadow.zoom_y = self._character_shadow.zoom_x()
                self._zoom_ox = self._character_shadow.zoom_x()
                self._zoom_oy = self._character_shadow.zoom_y()
                ox_rate = 32 * 100 / self._cw / 100.0
                oy_rate = 48 * 100 / self._ch / 100.0
                self._character_shadow.ox = self.ox() * ox_rate
                self._character_shadow.oy = self.oy() * oy_rate / 2 - 4
            self._character_shadow.x = self.x()
            self._character_shadow.y = self.y()
            self._character_shadow.zoom_x = self._zoom_ox * self.zoom_x()
            self._character_shadow.zoom_y = self._zoom_oy * self.zoom_y()
            self._character_shadow.visible = self.visible() and self._character_name != RubyString('')
            self._character_shadow.opacity = self.character().opacity() / 2
    Sprite_Shadow_Module = _reopen_class(Sprite_Shadow_Module, _base_Sprite_Shadow_Module)
    _base_Game_Event = globals().get('Game_Event', Game_Character)

    class Game_Event(_base_Game_Event):
        attr_reader('event')
    Game_Event = _reopen_class(Game_Event, _base_Game_Event)
    _base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

    class Sprite_Character(_base_Sprite_Character):
        include(lambda: Sprite_Shadow_Module)
        MINTO_Character_Shadow_initialize = locals().get('__init__') or getattr(_base_Sprite_Character, '__init__', None)

        def __init__(self, viewport, character=None):
            MINTO_Character_Shadow_initialize(viewport, character)
            if isinstance(self._character, Game_Player):
                self.character_shadow_set()
            elif isinstance(self._character, Game_Follower):
                self.character_shadow_set()
            elif isinstance(self._character, Game_Event):
                if _ruby_truthy(self._character.event().name().include_is(RubyString('影')) == True):
                    self.character_shadow_set()
        update_MINTO_Character_Shadow = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

        def update(self):
            self.update_MINTO_Character_Shadow()
            return self.update_character_shadow()
    Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
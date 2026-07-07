# Transpiled by SnakeOil
_base_Character_Tone = globals().get('Character_Tone', RubyObject)

class Character_Tone(_base_Character_Tone):
    Player = 37
Character_Tone = _reopen_class(Character_Tone, _base_Character_Tone)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    charanter_tone_create_viewports = locals().get('create_viewports') or getattr(_base_Spriteset_Map, 'create_viewports', None)

    def create_viewports(self):
        self.charanter_tone_create_viewports()
        self._viewport1_2 = Viewport()
        self._viewport1_2.z = 49

    def create_characters(self):
        self._character_sprites = Array([])

        def _block_1305(event):
            viewport = self._viewport1_2 if _ruby_truthy(RE_MATCH(event.event().name(), '<tone>')) else self._viewport1
            return self._character_sprites.push(Sprite_Character(viewport, event))
        _RGSS.each(g.game_map.events().values(), _block_1305)

        def _block_1306(vehicle):
            return self._character_sprites.push(Sprite_Character(self._viewport1, vehicle))
        _RGSS.each(g.game_map.vehicles(), _block_1306)
        viewport = self._viewport1_2 if _ruby_truthy(g.game_switches[Character_Tone.Player]) else self._viewport1

        def _block_1307(follower):
            return self._character_sprites.push(Sprite_Character(viewport, follower))
        g.game_player.followers().reverse_each(_block_1307)
        self._character_sprites.push(Sprite_Character(viewport, g.game_player))
        self._map_id = g.game_map.map_id()

    def update_viewports(self):
        self._viewport1.tone().set(g.game_map.screen().tone())
        self._viewport1.ox = g.game_map.screen().shake()
        self._viewport2.color().set(g.game_map.screen().flash_color())
        self._viewport3.color().set(0, 0, 0, 255 - g.game_map.screen().brightness())
        self._viewport1.update()
        self._viewport2.update()
        return self._viewport3.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    attr_reader('event')
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def create_spriteset(self):
        if not _ruby_truthy(SceneManager.scene_is_is(Scene_Map)):
            return
        SceneManager.scene().dispose_spriteset()
        return SceneManager.scene().create_spriteset()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
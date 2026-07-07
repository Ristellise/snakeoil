# Transpiled by SnakeOil
_base_MOG_ANTI_LAG = globals().get('MOG_ANTI_LAG', RubyObject)

class MOG_ANTI_LAG(_base_MOG_ANTI_LAG):
    UPDATE_OUT_SCREEN_RANGE = 10
MOG_ANTI_LAG = _reopen_class(MOG_ANTI_LAG, _base_MOG_ANTI_LAG)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_anti_lag', True)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('anti_lag')
    mog_antilag_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._anti_lag = True
        self.mog_antilag_initialize()
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

class Game_CharacterBase(_base_Game_CharacterBase):
    attr_accessor('force_update')
    attr_accessor('can_update')
    mog_antilag_init_public_members = locals().get('init_public_members') or getattr(_base_Game_CharacterBase, 'init_public_members', None)

    def init_public_members(self):
        self.mog_antilag_init_public_members()
        self._force_update = False
        self._can_update = True
Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    mog_anti_lag_initialize = locals().get('__init__') or getattr(_base_Game_Event, '__init__', None)

    def __init__(self, map_id, event):
        self.mog_anti_lag_initialize(map_id, event)
        self.anti_lag_initial_setup()
    mog_antilag_setup_page_settings = locals().get('setup_page_settings') or getattr(_base_Game_Event, 'setup_page_settings', None)

    def setup_page_settings(self):
        self.mog_antilag_setup_page_settings()
        return self.set_force_update()

    def set_force_update(self):
        if _ruby_truthy(self._list == None):
            return
        for command in self._list:
            if _ruby_truthy(command.code() == 108):
                if _ruby_truthy(RE_MATCH(command.parameters()[0], '<Force Update>')):
                    self._force_update = True

    def anti_lag_initial_setup(self):
        self._can_update = (True, (rg := Array([Graphics.width() / 32 - 1, Graphics.height() / 32 - 1])))
        self._loop_map = True if _ruby_truthy(g.game_map.loop_horizontal_is() or g.game_map.loop_vertical_is()) else False
        out_screen = MOG_ANTI_LAG.UPDATE_OUT_SCREEN_RANGE
        self._antilag_range = Array([-out_screen, rg[0] + out_screen, rg[1] + out_screen])

    def antilag_force_update_is(self):
        if _ruby_truthy(not g.game_system.anti_lag()):
            return True
        if _ruby_truthy(self._loop_map):
            return True
        if _ruby_truthy(self._force_update):
            return True
        if _ruby_truthy(self._trigger != None and self._trigger >= 3):
            return True
        if _ruby_truthy(self.anti_lag_event_on_screen_is()):
            return True
        return False

    def anti_lag_event_on_screen_is(self):
        distance_x = self._x - g.game_map.display_x().truncate()
        distance_y = self._y - g.game_map.display_y().truncate()
        if _ruby_truthy(distance_x.between_is(self._antilag_range[0], self._antilag_range[1]) and distance_y.between_is(self._antilag_range[0], self._antilag_range[2])):
            return True
        return False
    mog_anti_lag_update = locals().get('update') or getattr(_base_Game_Event, 'update', None)

    def update(self):
        self._can_update = self.antilag_force_update_is()
        if _ruby_truthy(not self._can_update):
            return
        return self.mog_anti_lag_update()
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Character(_base_Sprite_Character):

    def check_can_update_sprite(self):
        if _ruby_truthy(self.visible() and (not self._character.can_update())):
            self.reset_sprite_effects()
        self.visible = self._character.can_update()
        if _ruby_truthy(self._balloon_sprite != None):
            self._balloon_sprite.visible = self.visible()

    def reset_sprite_effects(self):
        self.dispose_animation()
        return self.dispose_balloon()
    mog_anti_lag_update = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

    def update(self):
        if _ruby_truthy(isinstance(self._character, Game_Event)):
            self.check_can_update_sprite()
            if _ruby_truthy(not self.visible()):
                return
        return self.mog_anti_lag_update()
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
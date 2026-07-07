# Transpiled by SnakeOil
_base_TMICPOP = globals().get('TMICPOP', RubyObject)

class TMICPOP(_base_TMICPOP):
    GRAVITY = 24
    SPEED = -320
    VN_TARGET = 65
TMICPOP = _reopen_class(TMICPOP, _base_TMICPOP)
_base_TMICPOP = globals().get('TMICPOP', RubyObject)

class TMICPOP(_base_TMICPOP):
    _base_Commands = globals().get('Commands', RubyObject)

    class Commands(_base_Commands):

        def pop_icon(self, event_id, icon_id, duration=120):
            target = self.get_character(event_id)
            if not _ruby_truthy(target):
                return
            target.icpop_id = icon_id
            target.icpop_duration = duration

        def delete_icon(self, event_id):
            target = self.get_character(event_id)
            if not _ruby_truthy(target):
                return
            target.icpop_delete_flag = True
    Commands = _reopen_class(Commands, _base_Commands)
TMICPOP = _reopen_class(TMICPOP, _base_TMICPOP)
_base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

class Game_CharacterBase(_base_Game_CharacterBase):
    attr_accessor('icpop_id')
    attr_accessor('icpop_duration')
    attr_accessor('icpop_delete_flag')
    tmicpop_game_characterbase_init_public_members = locals().get('init_public_members') or getattr(_base_Game_CharacterBase, 'init_public_members', None)

    def init_public_members(self):
        self.tmicpop_game_characterbase_init_public_members()
        self._icpop_id = 0
        self._icpop_duration = 0
        self._icpop_delete_flag = False
Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
_base_Sprite_Character = globals().get('Sprite_Character', RubyObject)

class Sprite_Character(_base_Sprite_Character):
    tmicpop_sprite_character_initialize = locals().get('__init__') or getattr(_base_Sprite_Character, '__init__', None)

    def __init__(self, viewport, character=None):
        self._icpop_duration = 0
        self.tmicpop_sprite_character_initialize(viewport, character)
    tmicpop_sprite_character_dispose = locals().get('dispose') or getattr(_base_Sprite_Character, 'dispose', None)

    def dispose(self):
        self.dispose_icpop()
        return self.tmicpop_sprite_character_dispose()
    tmicpop_sprite_character_update = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

    def update(self):
        self.update_icpop()
        return self.tmicpop_sprite_character_update()
    tmicpop_sprite_character_setup_new_effect = locals().get('setup_new_effect') or getattr(_base_Sprite_Character, 'setup_new_effect', None)

    def setup_new_effect(self):
        self.tmicpop_sprite_character_setup_new_effect()
        if _ruby_truthy(not self._icpop_sprite and self._character.icpop_id() > 0):
            self._icpop_id = self._character.icpop_id()
            self._character.icpop_id = 0
            return self.start_icpop()

    def start_icpop(self):
        self.dispose_icpop()
        self._icpop_duration = self._icpop_duration_max = self._character.icpop_duration()
        self._icpop_sprite = Sprite(self.viewport())
        self._icpop_sprite.bitmap = Cache.system(RubyString('IconSet'))
        self._icpop_sprite.src_rect().set(self._icpop_id % 16 * 24, self._icpop_id / 16 * 24, 24, 24)
        self._icpop_sprite.ox = 12
        self._icpop_sprite.oy = 24
        self._icpop_y_plus = 0
        self._icpop_y_speed = TMICPOP.SPEED
        return self.update_icpop()

    def dispose_icpop(self):
        self._character.icpop_delete_flag = False
        if _ruby_truthy(self._icpop_sprite):
            self._icpop_sprite.dispose()
            self._icpop_sprite = None

    def update_icpop(self):
        if _ruby_truthy(self._icpop_duration > 0):
            self._icpop_duration -= 1
            if _ruby_truthy(self._character.icpop_delete_flag()):
                self._icpop_duration = 0
                return self.dispose_icpop()
            elif _ruby_truthy(self._icpop_duration > 0):
                self._icpop_sprite.x = self.x()
                self._icpop_y_plus += self._icpop_y_speed
                self._icpop_y_speed += TMICPOP.GRAVITY
                if _ruby_truthy(self._icpop_y_plus > 0):
                    self._icpop_y_plus = 0 - self._icpop_y_plus
                    self._icpop_y_speed = 0 - self._icpop_y_speed / 2
                self._icpop_sprite.y = self.y() - self.height() + self._icpop_y_plus / 256
                self._icpop_sprite.z = self.z() + 200
                self._icpop_sprite.opacity = self._icpop_duration * 16 if _ruby_truthy(self._icpop_duration < 16) else (self._icpop_duration_max - self._icpop_duration) * 32
            else:
                self.dispose_icpop()
                self._character.icpop_id = 0
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
_base_Game_Event = globals().get('Game_Event', RubyObject)

class Game_Event(_base_Game_Event):
    include(lambda: TMICPOP.Commands)

    def get_character(self, param):
        if _ruby_truthy(param < 0):
            pass
        else:
            return g.game_map.events()[param if _ruby_truthy(param > 0) else self._id]
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    include(lambda: TMICPOP.Commands)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
# Transpiled by SnakeOil
_base_ENDLESS_BALLOON = globals().get('ENDLESS_BALLOON', RubyObject)

class ENDLESS_BALLOON(_base_ENDLESS_BALLOON):
    SWITCH_ID_1 = 79
    SW1_A_FALSE = True
    SWITCH_ID_2 = 80
    SW2_A_FALSE = True
ENDLESS_BALLOON = _reopen_class(ENDLESS_BALLOON, _base_ENDLESS_BALLOON)
_base_Game_Character = globals().get('Game_Character', RubyObject)

class Game_Character(_base_Game_Character):
    attr_accessor('balloon_id_2')
    initialize_blex = locals().get('__init__') or getattr(_base_Game_Character, '__init__', None)

    def __init__(self):
        self.initialize_blex()
        self._balloon_id_2 = 0
Game_Character = _reopen_class(Game_Character, _base_Game_Character)
_base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Character(_base_Sprite_Character):
    update_blex = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

    def update(self):
        self.update_blex()
        if _ruby_truthy(self._character.balloon_id_2() == None):
            self._character.balloon_id_2 = 0
        if _ruby_truthy(self._balloon_sprite == None and self._character.balloon_id_2() != 0):
            self._balloon_id = self._character.balloon_id_2()
            return self.start_balloon()
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    command_213_blex = locals().get('command_213') or getattr(_base_Game_Interpreter, 'command_213', None)

    def command_213(self):
        if _ruby_truthy(g.game_switches[ENDLESS_BALLOON.SWITCH_ID_1]):
            if _ruby_truthy(ENDLESS_BALLOON.SW1_A_FALSE):
                _aset(g.game_switches, ENDLESS_BALLOON.SWITCH_ID_1, False)
            character = self.get_character(self._params[0])
            if _ruby_truthy(character != None):
                character.balloon_id = self._params[1]
                character.balloon_id_2 = self._params[1]
                return True
        elif _ruby_truthy(g.game_switches[ENDLESS_BALLOON.SWITCH_ID_2]):
            if _ruby_truthy(ENDLESS_BALLOON.SW2_A_FALSE):
                _aset(g.game_switches, ENDLESS_BALLOON.SWITCH_ID_2, False)
            character = self.get_character(self._params[0])
            if _ruby_truthy(character != None):
                character.balloon_id_2 = 0
                return True
        else:
            return self.command_213_blex()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
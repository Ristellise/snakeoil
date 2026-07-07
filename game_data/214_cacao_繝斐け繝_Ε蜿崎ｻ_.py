# Transpiled by SnakeOil
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    cao_picmir_command_118 = locals().get('command_118') or getattr(_base_Game_Interpreter, 'command_118', None)

    def command_118(self):
        if self._params[0] == 'ピクチャの反転：(\\\\d+)(?:,\\\\s*([ox]))?':
            if _ruby_truthy(g.group_2):
                self.screen().pictures()[int(g.group_1)].mirror = g.group_2.upcase() == RubyString('O')
            else:
                self.screen().pictures()[int(g.group_1)].mirror ^= True
        elif self._params[0] == 'Ｐ反転：\\\\s*(\\\\d+)':
            self.screen().pictures()[int(g.group_1)].mirror ^= True
        elif self._params[0] == 'Ｐ正向：\\\\s*(\\\\d+)':
            self.screen().pictures()[int(g.group_1)].mirror = False
        elif self._params[0] == 'Ｐ逆向：\\\\s*(\\\\d+)':
            self.screen().pictures()[int(g.group_1)].mirror = True
        else:
            return self.cao_picmir_command_118()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Picture = globals().get('Game_Picture', RubyObject)

class Game_Picture(_base_Game_Picture):
    attr_accessor('mirror')
    cao_picmir_init_basic = locals().get('init_basic') or getattr(_base_Game_Picture, 'init_basic', None)

    def init_basic(self):
        self.cao_picmir_init_basic()
        self._mirror = False
Game_Picture = _reopen_class(Game_Picture, _base_Game_Picture)
_base_Sprite_Picture = globals().get('Sprite_Picture', RubyObject)

class Sprite_Picture(_base_Sprite_Picture):
    cao_picmir_update_other = locals().get('update_other') or getattr(_base_Sprite_Picture, 'update_other', None)

    def update_other(self):
        self.cao_picmir_update_other()
        self.mirror = self._picture.mirror()
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)
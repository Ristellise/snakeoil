# Transpiled by SnakeOil
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('event_state_changing')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    command_313_event_state_changing = locals().get('command_313') or getattr(_base_Game_Interpreter, 'command_313', None)

    def command_313(self):
        g.game_temp.event_state_changing = True
        self.command_313_event_state_changing()
        g.game_temp.event_state_changing = None
    command_333_event_state_changing = locals().get('command_333') or getattr(_base_Game_Interpreter, 'command_333', None)

    def command_333(self):
        g.game_temp.event_state_changing = True
        self.command_333_event_state_changing()
        g.game_temp.event_state_changing = None
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    add_state_event_state_changing = locals().get('add_state') or getattr(_base_Game_Battler, 'add_state', None)

    def add_state(self, state_id):
        self.add_state_event_state_changing(state_id)
        if _ruby_truthy(g.game_temp.event_state_changing()):
            return self._result.clear_status_effects()
    remove_state_event_state_changing = locals().get('remove_state') or getattr(_base_Game_Battler, 'remove_state', None)

    def remove_state(self, state_id):
        self.remove_state_event_state_changing(state_id)
        if _ruby_truthy(g.game_temp.event_state_changing()):
            return self._result.clear_status_effects()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
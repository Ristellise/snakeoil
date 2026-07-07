# Transpiled by SnakeOil
_base_UnclearableState = globals().get('UnclearableState', RubyObject)

class UnclearableState(_base_UnclearableState):
    WORD = RubyString('<戦闘不能時残留>')
UnclearableState = _reopen_class(UnclearableState, _base_UnclearableState)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    initialize_un_s = locals().get('__init__') or getattr(_base_Game_BattlerBase, '__init__', None)

    def __init__(self):
        self.initialize_un_s()
        self.clear_states2()
    recover_all_un_s = locals().get('recover_all') or getattr(_base_Game_BattlerBase, 'recover_all', None)

    def recover_all(self):
        self.recover_all_un_s()
        return self.clear_states2()

    def clear_states(self):
        if _ruby_truthy(self._states == None):
            self._states = Array([])
        stc = 0
        stcl = Array([])
        stcl_turns = Hash({})
        stcl_steps = Hash({})
        for state in self._states:
            if _ruby_truthy(state != None and g.data_states[state].note().include_is(UnclearableState.WORD)):
                stcl.push(self._states[stc])
                _aset(stcl_turns, state, self._state_turns[state])
                _aset(stcl_steps, state, self._state_steps[state])
            stc += 1
        self._states = stcl
        self._state_turns = stcl_turns
        self._state_steps = stcl_steps

    def clear_states2(self):
        self._states = Array([])
        self._state_turns = Hash({})
        self._state_steps = Hash({})
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    escape_un_s = locals().get('escape') or getattr(_base_Game_Battler, 'escape', None)

    def escape(self):
        self.escape_un_s()
        return self.clear_states2()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
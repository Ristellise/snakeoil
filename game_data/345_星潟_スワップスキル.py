# Transpiled by SnakeOil
_base_STATE_SWAP = globals().get('STATE_SWAP', RubyObject)

class STATE_SWAP(_base_STATE_SWAP):
    WORD1 = RubyString('ステートスワップ')
    WORD2 = RubyString('ステートインポーズ')
    WORD3 = RubyString('<スワップ禁止>')
    BUFF_MAX = 2
    BUFF_MIN = 2
    MESSAGE1 = RubyString('とステートが入れ替わった！')
    MESSAGE2 = RubyString('と強化・弱体が入れ替わった！')
    MESSAGE3 = RubyString('とステート・強化・弱体が入れ替わった！')
    MESSAGE4 = RubyString('にステートを移した！')
    MESSAGE5 = RubyString('に強化・弱体を移した！')
    MESSAGE6 = RubyString('にステート・強化・弱体を移した！')
STATE_SWAP = _reopen_class(STATE_SWAP, _base_STATE_SWAP)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def state_turns(self):
        return self._state_turns

    def state_steps(self):
        return self._state_steps

    def buffs(self):
        return self._buffs

    def buff_turns(self):
        return self._buff_turns

    def buff_swap(self, swap1, swap2):
        for i in range(0, 7 + 1):
            if _ruby_truthy(int(swap1[i]) < 0 and self.debuff_rate(i) <= 0):
                continue
            _aset(self._buffs, i, int(swap1[i]))
            _aset(self._buff_turns, i, int(swap2[i]))
    item_has_any_valid_effects_state_swap_is = locals().get('item_has_any_valid_effects_is') or getattr(_base_Game_Battler, 'item_has_any_valid_effects_is', None)

    def item_has_any_valid_effects_is(self, user, item):
        if _ruby_truthy(item.note().include_is(STATE_SWAP.WORD1)):
            return True
        if _ruby_truthy(item.note().include_is(STATE_SWAP.WORD2)):
            return True
        return self.item_has_any_valid_effects_state_swap_is(user, item)
    item_apply_state_swap = locals().get('item_apply') or getattr(_base_Game_Battler, 'item_apply', None)

    def item_apply(self, user, item):
        self.item_apply_state_swap(user, item)
        if _ruby_truthy((self._result.used() == True and self._result.missed() == False) and self._result.evaded() == False):
            data = item.note().scan('<#{STATE_SWAP::WORD1}[：:](\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                return self.state_swap_execute(user, int(data[0]))
            data = item.note().scan('<#{STATE_SWAP::WORD2}[：:](\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                return self.state_push_execute(user, int(data[0]))

    def add_state_swap(self, state_id):
        return self._states.push(state_id)

    def remove_state_swap(self, state_id):
        return self._states.delete(state_id)

    def state_swap_execute(self, user, type):
        self._result.success = True
        user_state = user.states().clone()
        user_state_turn = user.state_turns().clone()
        user_state_step = user.state_steps().clone()
        user_buff = user.buffs().clone()
        user_buff_turn = user.buff_turns().clone()
        self_state = self._states.clone()
        self_state_turn = self._state_turns.clone()
        self_state_step = self._state_steps.clone()
        self_buff = self._buffs.clone()
        self_buff_turn = self._buff_turns.clone()
        neo_user_state = Array([])
        neo_self_state = Array([])
        neo_user_state_turn = Hash({})
        neo_user_state_step = Hash({})
        neo_self_state_turn = Hash({})
        neo_self_state_step = Hash({})
        if _ruby_truthy(type != 1):
            for state in user_state:
                if _ruby_truthy(state.note().include_is(STATE_SWAP.WORD3)):
                    continue
                if not _ruby_truthy(self.state_resist_set().include_is(state.id()) and self.state_rate(state.id()) <= 0):
                    neo_self_state.push(state.id())
                    _aset(neo_self_state_turn, state.id(), user_state_turn[state.id()])
                    _aset(neo_self_state_step, state.id(), user_state_step[state.id()])
                user.remove_state_swap(state.id())
            for state in self_state:
                if _ruby_truthy(g.data_states[state].note().include_is(STATE_SWAP.WORD3)):
                    continue
                if not _ruby_truthy(user.state_resist_set().include_is(state) and user.state_rate(state) <= 0):
                    neo_user_state.push(state)
                    _aset(neo_user_state_turn, state, self_state_turn[state])
                    _aset(neo_user_state_step, state, self_state_step[state])
                self.remove_state_swap(state)
            if _ruby_truthy(not neo_self_state.empty_is()):
                for state_id in neo_self_state:
                    if _ruby_truthy(not self._states.include_is(state_id)):
                        self.add_state_swap(state_id)
                    _aset(self._state_turns, state_id, neo_self_state_turn[state_id])
                    _aset(self._state_steps, state_id, neo_self_state_step[state_id])
            if _ruby_truthy(not neo_user_state.empty_is()):
                for state_id in neo_user_state:
                    if _ruby_truthy(not user.states().include_is(g.data_states[state_id])):
                        user.add_state_swap(state_id)
                    _aset(user.state_turns(), state_id, neo_user_state_turn[state_id])
                    _aset(user.state_steps(), state_id, neo_user_state_step[state_id])
        if _ruby_truthy(type != 0):
            self.buff_swap(user_buff, user_buff_turn)
            return user.buff_swap(self_buff, self_buff_turn)

    def state_push_execute(self, user, type):
        self._result.success = True
        if _ruby_truthy(type != 1):
            user_state = user.states().clone()
            user_state_turn = user.state_turns().clone()
            user_state_step = user.state_steps().clone()
            for state in user_state:
                if _ruby_truthy(state.note().include_is(STATE_SWAP.WORD3)):
                    continue
                if not _ruby_truthy(self.state_resist_set().include_is(state.id()) and self.state_rate(state.id()) <= 0):
                    if _ruby_truthy(not self._states.include_is(state.id())):
                        self.add_state_swap(state.id())
                    _aset(self._state_turns, state.id(), user_state_turn[state.id()])
                    _aset(self._state_steps, state.id(), user_state_step[state.id()])
                user.remove_state_swap(state.id())
        if _ruby_truthy(type != 0):
            for i in range(0, 7 + 1):
                if _ruby_truthy(user.buffs()[i] == 0):
                    continue
                if not _ruby_truthy(int(self._buffs[i]) < 0 and self.debuff_rate(i) <= 0):
                    self._buffs[i] += int(user.buffs()[i])
                    _aset(self._buff_turns, i, int(self._buff_turns[i]) + int(user.buff_turns()[i]))
                    _aset(self._buffs, i, Array([Array([self._buffs[i], STATE_SWAP.BUFF_MAX]).min(), -STATE_SWAP.BUFF_MIN]).max())
                user.erase_buff(i)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):
    display_affected_status_state_swap = locals().get('display_affected_status') or getattr(_base_Window_BattleLog, 'display_affected_status', None)

    def display_affected_status(self, target, item):
        self.display_affected_status_state_swap(target, item)
        if _ruby_truthy(target.result().success() == True and (item.note().include_is(STATE_SWAP.WORD1) or item.note().include_is(STATE_SWAP.WORD2))):
            return self.display_state_swap(target, item)

    def display_state_swap(self, target, item):
        data = item.note().scan('<#{STATE_SWAP::WORD1}[：:](\\\\S+)>')
        data = data.flatten()
        if _ruby_truthy(data != None and (not data.empty_is())):
            type = int(data[0])
        if _ruby_truthy(type == None):
            data = item.note().scan('<#{STATE_SWAP::WORD2}[：:](\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                type = int(data[0]) + 3
        if _ruby_truthy(type == None):
            return
        if type == 0:
            return self.add_text(target.name() + STATE_SWAP.MESSAGE1)
        elif type == 1:
            return self.add_text(target.name() + STATE_SWAP.MESSAGE2)
        elif type == 2:
            return self.add_text(target.name() + STATE_SWAP.MESSAGE3)
        elif type == 3:
            return self.add_text(target.name() + STATE_SWAP.MESSAGE4)
        elif type == 4:
            return self.add_text(target.name() + STATE_SWAP.MESSAGE5)
        elif type == 5:
            return self.add_text(target.name() + STATE_SWAP.MESSAGE6)
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
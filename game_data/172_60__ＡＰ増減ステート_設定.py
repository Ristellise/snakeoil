# Transpiled by SnakeOil
ATB.ver('ap_control_state', 1.6)
_base_ATB = globals().get('ATB', RubyObject)

class ATB(_base_ATB):
    CONTROL_RESIST_STATE = Array([])
    _aset(CONTROL_RESIST_STATE, 0, Array([31, 32, 33, 34, 39]))
    _aset(CONTROL_RESIST_STATE, 1, Array([31, 33, 34]))
    _aset(CONTROL_RESIST_STATE, 2, Array([33]))
    CHANT_CANCEL_REMOVE_STATE = Array([44])
ATB = _reopen_class(ATB, _base_ATB)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def add_state(self, state_id):
        if _ruby_truthy(self.state_addable_is(state_id)):
            if not _ruby_truthy(self.state_is(state_id)):
                self.add_new_state(state_id)
            self.add_state_ap_control(state_id)
            self.reset_state_counts(state_id)
            return self._result.added_states().push(state_id).uniq_bang()

    def add_state_ap_control(self, state_id):
        state = g.data_states[state_id]
        if _ruby_truthy((self.chanting_is() and state.chant_cancel()) and state.chant_control_type().include_is(self._chant_type)):
            self.state_chant_cancel(state_id)
        if _ruby_truthy((self.chanting_is() and state.chant_control()) and state.chant_control_type().include_is(self._chant_type)):
            self.state_chant_control(state_id)
        if _ruby_truthy(not self.chanting_is() and state.ap_control()):
            return self.state_ap_control(state_id)

    def state_chant_cancel(self, state_id):
        state = g.data_states[state_id]

        def _block_1162(obj):
            resist = obj.state_chant_cancel_resist()
            if _ruby_truthy(self.ap_control_no_resist_is(resist, state_id)):
                raise NextFromBlock()
            if _ruby_truthy(resist[1] > rand(100)):
                return
        _RGSS.each(self.feature_objects(), _block_1162)
        self.clear_chant()
        message = state.chant_cancel_message()
        if _ruby_truthy(message):
            self._result.chant_cancel_state_messages().push(message).uniq_bang()

        def _block_1163(state_id):
            return self.remove_state(state_id)
        return _RGSS.each(ATB.CHANT_CANCEL_REMOVE_STATE, _block_1163)

    def state_chant_control(self, state_id):
        state = g.data_states[state_id]
        control = state.chant_control()
        resist_rate = self.ap_control_resist_rate(state_id, control)
        if _ruby_truthy(resist_rate == 0):
            return
        rate = control[1] + rand(control[2] + 1)
        result = self._max_chant_count * (rate * 0.01) * resist_rate
        result = int(result)
        self._chant_count = result if _ruby_truthy(control[0] == RubyString('0')) else self._chant_count + result
        self._chant_count = Array([Array([0, self._chant_count]).max(), self._max_chant_count]).min()
        message = state.chant_control_message()
        if _ruby_truthy(message):
            return self._result.chant_control_state_messages().push(message).uniq_bang()

    def state_ap_control(self, state_id):
        state = g.data_states[state_id]
        control = state.ap_control()
        resist_rate = self.ap_control_resist_rate(state_id, control)
        if _ruby_truthy(resist_rate == 0):
            return
        rate = control[1] + rand(control[2] + 1)
        result = ATB.MAX_AP * (rate * 0.01) * resist_rate
        result = int(result)
        self._ap = result if _ruby_truthy(control[0] == RubyString('0')) else self._ap + result
        self._ap = Array([Array([0, self._ap]).max(), ATB.MAX_AP]).min()
        message = state.ap_control_message()
        if _ruby_truthy(message):
            return self._result.ap_control_state_messages().push(message).uniq_bang()

    def ap_control_resist_rate(self, state_id, control):
        resist_rate = 1.0

        def _block_1164(obj):
            resist = obj.obj_state_ap_control_resist(control[0] == RubyString('0'), self.chanting_is())
            if _ruby_truthy(self.ap_control_no_resist_is(resist, state_id)):
                raise NextFromBlock()
            if _ruby_truthy(control[0] == RubyString('0')):
                if _ruby_truthy(resist[1] > rand(100)):
                    return 0.0
            else:
                resist_rate *= resist[1]
        _RGSS.each(self.feature_objects(), _block_1164)
        return resist_rate

    def ap_control_no_resist_is(self, resist, state_id):
        if _ruby_truthy(resist == None):
            return True
        if _ruby_truthy(not ATB.CONTROL_RESIST_STATE[resist[0]].include_is(state_id)):
            return True
        if _ruby_truthy(self.chanting_is() and (not resist[2].include_is(self._chant_type))):
            return True
        return False
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):

    def display_affected_status(self, target, item):
        if _ruby_truthy(target.result().status_affected_is()):
            if _ruby_truthy(self.line_number() < self.max_line_number()):
                self.add_text(RubyString(''))
            self.display_changed_states(target)
            self.display_changed_buffs(target)
            return self.display_added_ap_control_states(target)

    def display_added_ap_control_states(self, target):
        messages = target.result().chant_cancel_state_messages()
        messages += target.result().chant_control_state_messages()
        messages += target.result().ap_control_state_messages()
        if _ruby_truthy(messages[0] == None):
            if _ruby_truthy(self.last_text() == None or self.last_text().empty_is()):
                self.back_one()
            return
        if _ruby_truthy(self.last_text() != None and (not self.last_text().empty_is())):
            self.wait()
        self.back_one()
        last_number = self.line_number()

        def _block_1165(message):
            if _ruby_truthy(self.line_number() == self.max_line_number()):
                self.back_to(last_number)
            self.add_text(target.name() + message)
            return self.wait()
        _RGSS.each(messages, _block_1165)
        return self.wait()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    attr_accessor('chant_cancel_state_messages')
    attr_accessor('chant_control_state_messages')
    attr_accessor('ap_control_state_messages')
    atb_clear_status_effects = locals().get('clear_status_effects') or getattr(_base_Game_ActionResult, 'clear_status_effects', None)

    def clear_status_effects(self):
        self.atb_clear_status_effects()
        return self.clear_ap_control_state_messages()

    def clear_ap_control_state_messages(self):
        self._chant_cancel_state_messages = Array([])
        self._chant_control_state_messages = Array([])
        self._ap_control_state_messages = Array([])
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
_base_RPG__State = globals().get('RPG__State', RubyObject)

class RPG__State(_base_RPG__State):

    def ap_control(self):
        return Array([g.group_1, int(g.group_2), int(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<ＡＰ増減=(\\\\d+),\\\\[(\\\\-*\\\\d+),(\\\\d+)\\\\]>')) else None

    def chant_control(self):
        return Array([g.group_1, int(g.group_2), int(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<詠唱増減=(\\\\d+),\\\\[(\\\\-*\\\\d+),(\\\\d+)\\\\]>')) else None

    def chant_cancel(self):
        return True if _ruby_truthy(RE_MATCH(self._note, '<詠唱キャンセル>')) else None

    def chant_control_type(self):
        return self.eval(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<詠唱増減タイプ=(\\\\[[-\\\\d,]+\\\\])>')) else Array([])

    def ap_control_message(self):
        return g.group_1 if _ruby_truthy(RE_MATCH(self._note, '<ＡＰ増減文=(\\\\S+)>')) else None

    def chant_control_message(self):
        return g.group_1 if _ruby_truthy(RE_MATCH(self._note, '<詠唱増減文=(\\\\S+)>')) else None

    def chant_cancel_message(self):
        return g.group_1 if _ruby_truthy(RE_MATCH(self._note, '<詠唱中止文=(\\\\S+)>')) else None
RPG__State = _reopen_class(RPG__State, _base_RPG__State)
_register_scoped(['RPG', 'State'], RPG__State)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def state_ap_control_resist_0(self):
        return Array([int(g.group_1), int(g.group_2)]) if _ruby_truthy(RE_MATCH(self._note, '<ＡＰ増減0対抗=(\\\\d+),(\\\\d+)>')) else None

    def state_ap_control_resist_1(self):
        return Array([int(g.group_1), int(g.group_2) * 0.01]) if _ruby_truthy(RE_MATCH(self._note, '<ＡＰ増減1対抗=(\\\\d+),(\\\\-*\\\\d+)>')) else None

    def state_chant_control_resist_0(self):
        return Array([int(g.group_1), int(g.group_2), self.eval(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<詠唱増減0対抗=(\\\\d+),(\\\\d+),(\\\\[[-\\\\d,]+\\\\])>')) else None

    def state_chant_control_resist_1(self):
        return Array([int(g.group_1), int(g.group_2) * 0.01, self.eval(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<詠唱増減1対抗=(\\\\d+),(\\\\-*\\\\d+),(\\\\[[-\\\\d,]+\\\\])>')) else None

    def state_chant_cancel_resist(self):
        return Array([int(g.group_1), int(g.group_2), self.eval(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<詠唱中止対抗=(\\\\d+),(\\\\d+),(\\\\[[-\\\\d,]+\\\\])>')) else None

    def obj_state_ap_control_resist(self, control_0, chanting):
        if _ruby_truthy(control_0):
            return self.state_chant_control_resist_0() if _ruby_truthy(chanting) else self.state_ap_control_resist_0()
        else:
            return self.state_chant_control_resist_1() if _ruby_truthy(chanting) else self.state_ap_control_resist_1()
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
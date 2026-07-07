# Transpiled by SnakeOil
ATB.ver('state_turn_frame', 1.62)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    atb_clear_states = locals().get('clear_states') or getattr(_base_Game_Battler, 'clear_states', None)

    def clear_states(self):
        self.atb_clear_states()
        self._state_frames = Hash({})
    atb_erase_state = locals().get('erase_state') or getattr(_base_Game_Battler, 'erase_state', None)

    def erase_state(self, state_id):
        self.atb_erase_state(state_id)
        return self._state_frames.delete(state_id)
    atb_reset_state_counts = locals().get('reset_state_counts') or getattr(_base_Game_Battler, 'reset_state_counts', None)

    def reset_state_counts(self, state_id):
        self.atb_reset_state_counts(state_id)
        return _aset(self._state_frames, state_id, g.data_states[state_id].turn_frame())

    def update_state_turns(self, timing):

        def _block_1146(state):
            if _ruby_truthy(state.auto_removal_timing() != timing):
                raise NextFromBlock()
            if _ruby_truthy(self._state_turns[state.id()] > 0):
                self._state_turns[state.id()] -= 1
        return _RGSS.each(self.states(), _block_1146)

    def atb_state_on_action_end(self):
        self._result.clear()
        if _ruby_truthy(ATB.CHANT_STATE_TURN_COUNT or not (self.chanting_is() and (not self._act_chant))):
            self.update_state_turns(1)
            self.remove_states_auto(1)
        if _ruby_truthy(ATB.BUFF_TURN_COUNT == 1):
            self.update_buff_turns()
            return self.remove_buffs_auto()

    def on_turn_end(self):
        self._result.clear()
        self.update_state_turns(2)
        self.remove_states_auto(2)
        if _ruby_truthy(ATB.BUFF_TURN_COUNT == 2):
            self.update_buff_turns()
            return self.remove_buffs_auto()

    def remove_states_before_action(self):
        flag = False

        def _block_1147(state):
            if not _ruby_truthy(Array([1, 2]).include_is(state.auto_removal_timing())):
                raise NextFromBlock()
            if _ruby_truthy(self._state_turns[state.id()] == 1 and RE_MATCH(state.note(), '<次の行動前に解除>')):
                self.remove_state(state.id())
                flag = True
        _RGSS.each(self.states(), _block_1147)
        return flag

    def regenerate_all(self):
        if _ruby_truthy(self.alive_is()):
            a = Array([self.hp(), self.mp(), self.tp()])
            self.regenerate_hp()
            self.regenerate_mp()
            self.regenerate_tp()
            hp_damage = int(self.hp() - a[0])
            mp_damage = int(self.mp() - a[1])
            tp_damage = int(self.tp() - a[2])
            if _ruby_truthy(((hp_damage != 0 or mp_damage != 0) or tp_damage != 0) and SceneManager.scene_is_is(Scene_Battle)):
                SceneManager.scene().refresh_status()
                print(Array([RubyString('行動ごとの再生'), self.name(), RubyString('HP再生'), hp_damage, RubyString('MP再生'), mp_damage, RubyString('TP再生'), tp_damage]))
                self.display_state_regenerate(hp_damage, mp_damage, tp_damage, 0)
                return SceneManager.scene().log_wait_and_clear()

    def update_turnframe_state_turns(self, state, flag):
        if _ruby_truthy(state.auto_remove_is() and self._state_turns[state.id()] > 0):
            self._state_turns[state.id()] -= 1
        if _ruby_truthy(flag):
            self._state_frames[state.id()] += state.turn_frame()
        else:
            return _aset(self._state_frames, state.id(), state.turn_frame())

    def remove_turnframe_state_by_turn(self, state):
        if _ruby_truthy(self._state_turns[state.id()] <= 0):
            if _ruby_truthy(state.auto_remove_is()):
                return self.remove_state(state.id())

    def frame_state_regenerate(self, state):
        if _ruby_truthy(self._state_turns[state.id()] == None or self._state_turns[state.id()] <= 0):
            return
        regene = state.frame_regenerate()
        if _ruby_truthy(regene == False):
            return
        hp_damage = -(self.mhp() * regene[0] / 100)
        hp_damage = Array([hp_damage, self.max_slip_damage()]).min()
        mp_damage = -(self.mmp() * regene[1] / 100)
        tp_damage = -(self.max_tp() * regene[2] / 100)
        self.hp -= hp_damage
        self.mp -= mp_damage
        self.tp -= tp_damage

    def state_frame_update(self):
        self._result.clear_status_effects()
        a = Array([self.hp(), self.mp(), self.tp()])
        flag = False

        def _block_1148(state):
            if _ruby_truthy(state.auto_removal_timing() != 3):
                raise NextFromBlock()
            try:
                self._state_frames[state.id()] = self._state_frames[state.id()] or state.turn_frame()
            except Exception:
                self._state_frames[state.id()] = state.turn_frame()
            self._state_frames[state.id()] -= ATB.REFRESH_FRAME
            if _ruby_truthy(self._state_frames[state.id()] <= 0 and self._state_turns[state.id()] > 0):
                self.update_turnframe_state_turns(state, True)
                self.remove_turnframe_state_by_turn(state)
                self.frame_state_regenerate(state)
                flag = True
        _RGSS.each(self.states(), _block_1148)
        if _ruby_truthy(flag == True):
            SceneManager.scene().refresh_status()
            hp_change = int(self.hp() - a[0])
            mp_change = int(self.mp() - a[1])
            tp_change = int(self.tp() - a[2])
            print(Array([RubyString('ターンフレーム再生'), self.name(), RubyString('HP再生'), hp_change, RubyString('MP再生'), mp_change, RubyString('TP再生'), tp_change]))
            self.display_state_regenerate(hp_change, mp_change, tp_change, 1)
            SceneManager.scene().log_window().display_affected_status(self, None)
            SceneManager.scene().log_wait_and_clear()
            self._result.clear_status_effects()
            return BattleManager.judge_win_loss()

    def display_state_regenerate(self, hp_change, mp_change, tp_change, mode):
        if _ruby_truthy(self.enemy_is() and (not ATB.ENEMY_REGENERATE_SHOW)):
            return
        flag = self.display_state_regenerate_sv_pop(hp_change, mp_change, tp_change, mode)
        if _ruby_truthy(flag):
            return
        return self.display_state_regenerate_message(hp_change, mp_change, tp_change, mode)

    def display_state_regenerate_sv_pop(self, hp_change, mp_change, tp_change, mode):
        return False

    def display_state_regenerate_message(self, hp_change, mp_change, tp_change, mode):
        if mode == 0:
            show_setting = ATB.REGENERATE_SHOW_NORMAL
        elif mode == 1:
            show_setting = ATB.REGENERATE_SHOW_FRAME
        flag = False
        if _ruby_truthy(hp_change > 0 and show_setting[0]):
            text = sprintf(self.state_regenerate_message_set(0), self.name(), hp_change)
            SceneManager.scene().log_window().add_text(text)
            SceneManager.scene().log_wait()
            flag = True
        elif _ruby_truthy(hp_change < 0 and show_setting[1]):
            text = sprintf(self.state_regenerate_message_set(1), self.name(), -hp_change)
            SceneManager.scene().log_window().add_text(text)
            SceneManager.scene().log_wait()
            flag = True
        elif True:
            pass
        if _ruby_truthy(mp_change > 0 and show_setting[2]):
            text = sprintf(self.state_regenerate_message_set(2), self.name(), mp_change)
            SceneManager.scene().log_window().add_text(text)
            SceneManager.scene().log_wait()
            flag = True
        elif _ruby_truthy(mp_change < 0 and show_setting[3]):
            text = sprintf(self.state_regenerate_message_set(3), self.name(), -mp_change)
            SceneManager.scene().log_window().add_text(text)
            SceneManager.scene().log_wait()
            flag = True
        elif True:
            pass
        if _ruby_truthy(tp_change > 0 and show_setting[4]):
            text = sprintf(self.state_regenerate_message_set(4), self.name(), tp_change)
            SceneManager.scene().log_window().add_text(text)
            SceneManager.scene().log_wait()
            flag = True
        elif _ruby_truthy(tp_change < 0 and show_setting[5]):
            text = sprintf(self.state_regenerate_message_set(5), self.name(), -tp_change)
            SceneManager.scene().log_window().add_text(text)
            SceneManager.scene().log_wait()
            flag = True
        elif True:
            pass
        if _ruby_truthy(flag):
            return SceneManager.scene().log_wait()

    def state_regenerate_message_set(self, id):
        if id == 0:
            return RubyString('%sはＨＰが %s 回復した！')
        elif id == 1:
            return RubyString('%sは %s のＨＰダメージを受けた！')
        elif id == 2:
            return RubyString('%sはＭＰが %s 回復した！')
        elif id == 3:
            return RubyString('%sは %s のＭＰダメージを受けた！')
        elif id == 4:
            return RubyString('%sはＴＰが %s 回復した！')
        elif id == 5:
            return RubyString('%sは %s のＴＰダメージを受けた！')
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def turn_end_on_map(self):
        if _ruby_truthy(g.game_party.steps() % self.steps_for_turn() == 0):
            self._result.clear()
            self.regenerate_all()
            self.update_state_turns(1)
            self.update_state_turns(2)
            flag = self.state_frame_update_on_map()
            if _ruby_truthy(self._result.hp_damage() > 0 or flag):
                self.perform_map_damage_effect()
            self.remove_states_auto(1)
            self.remove_states_auto(2)
            return self.remove_states_auto(3)

    def state_frame_update_on_map(self):
        a = self.hp()

        def _block_1149(state):
            if _ruby_truthy(state.auto_removal_timing() == 3):
                self.update_turnframe_state_turns(state, False)
                self.remove_turnframe_state_by_turn(state)
                return self.frame_state_regenerate(state)
        _RGSS.each(self.states(), _block_1149)
        return self.hp() < a
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_RPG__State = globals().get('RPG__State', RubyObject)

class RPG__State(_base_RPG__State):

    def regenerate_timing_before(self):
        if _ruby_truthy(RE_MATCH(self._note, '<行動前に再生>')):
            return True

    def regenerate_timing_after(self):
        if _ruby_truthy(RE_MATCH(self._note, '<行動後に再生>')):
            return True

    def auto_removal_timing(self):
        if not _ruby_truthy(self._atb_auto_removal_timing):
            if _ruby_truthy(RE_MATCH(self._note, '<ターンフレーム=(\\\\d+)>')):
                self._atb_auto_removal_timing = 3
            else:
                self._atb_auto_removal_timing = self._auto_removal_timing
        return self._atb_auto_removal_timing

    def auto_remove_is(self):
        if _ruby_truthy(self._auto_removal_timing == 0):
            return False
        return True

    def turn_frame(self):
        return int(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<ターンフレーム=(\\\\d+)>')) else 360000

    def frame_regenerate(self):
        return Array([int(g.group_1), int(g.group_2), int(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<フレーム再生=(\\\\-*\\\\d+),(\\\\-*\\\\d+),(\\\\-*\\\\d+)>')) else False
RPG__State = _reopen_class(RPG__State, _base_RPG__State)
_register_scoped(['RPG', 'State'], RPG__State)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    attr_accessor('log_window')
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def reset_variable_state_frames(self):
        if _ruby_truthy(self._state_frames == None):
            if _ruby_truthy(self._state_flames):
                self._state_frames = self._state_flames
                self._state_flames = None
            else:
                self._state_frames = Hash({})
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Actors = globals().get('Game_Actors', RubyObject)

class Game_Actors(_base_Game_Actors):

    def reset_variable_state_frames(self):

        def _block_1150(actor):
            if _ruby_truthy(actor == None):
                raise NextFromBlock()
            return actor.reset_variable_state_frames()
        return _RGSS.each(self._data, _block_1150)
Game_Actors = _reopen_class(Game_Actors, _base_Game_Actors)
_base_Scene_Load = globals().get('Scene_Load', Scene_File)

class Scene_Load(_base_Scene_Load):
    atb_on_load_success = locals().get('on_load_success') or getattr(_base_Scene_Load, 'on_load_success', None)

    def on_load_success(self):
        g.game_actors.reset_variable_state_frames()
        return self.atb_on_load_success()
Scene_Load = _reopen_class(Scene_Load, _base_Scene_Load)
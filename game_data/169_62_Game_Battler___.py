# Transpiled by SnakeOil
ATB.ver('Game_Battler1', 1.62)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    attr_accessor('ap')
    atb_initialize = locals().get('__init__') or getattr(_base_Game_Battler, '__init__', None)

    def __init__(self):
        self.atb_initialize()
        self._ap = 0
        self.clear_chant()
        self._last_choice_target_index = 0
        self._next_ap = 0
    atb_on_battle_end = locals().get('on_battle_end') or getattr(_base_Game_Battler, 'on_battle_end', None)

    def on_battle_end(self):
        self.clear_chant()
        return self.atb_on_battle_end()

    def make_start_ap(self, mode):
        if mode == 1:
            rate = Marshal.load(Marshal.dump(ATB.START_AP_RATE_PREEMPTIVE))
        elif mode == -1:
            rate = Marshal.load(Marshal.dump(ATB.START_AP_RATE_SURPRISE))
        elif mode == 0:
            rate = Marshal.load(Marshal.dump(ATB.START_AP_RATE_NORMAL))
        rate = self.start_ap_plus_rate(mode, rate)
        rate = rate[0] + rand(rate[1] + 1)
        self._ap = ATB.MAX_AP * rate / 100

    def start_ap_plus_rate(self, mode, rate):

        def _block_1151(obj):
            plus = obj.start_ap_plus_rate(mode)
            rate[0] += plus[0]
            rate[1] += plus[1]
        _RGSS.each(self.feature_objects(), _block_1151)

        def _block_1152(time):
            if _ruby_truthy(rate[time] < 0):
                _aset(rate, time, 0)
            if _ruby_truthy(rate[time] > 100):
                return _aset(rate, time, 100)
        _RGSS.times(2, _block_1152)
        return rate
    atb_inputable_is = locals().get('inputable_is') or getattr(_base_Game_Battler, 'inputable_is', None)

    def inputable_is(self):
        return self.atb_inputable_is() and self == BattleManager.input_battler()
    atb_use_item = locals().get('use_item') or getattr(_base_Game_Battler, 'use_item', None)

    def use_item(self, item):
        next_ap = item.next_ap()
        self._next_ap = next_ap[0] + rand(next_ap[1] + 1)
        self._next_ap = Array([Array([0, self._next_ap]).max(), ATB.MAX_AP]).min()
        self.atb_use_item(item)
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return g.game_temp.reserve_common_event(10)

    def regenerate_all_after_action(self):
        if _ruby_truthy(ATB.REGENERATE_TIMING_AFTER):
            if _ruby_truthy(ATB.CHANT_REGENERATE or not (self.chanting_is() and (not self._act_chant))):
                self.regenerate_all()
                SceneManager.scene().log_window().display_auto_affected_status(self)
                return SceneManager.scene().log_window().wait_and_clear()

    def regenerate_all_before_action(self):
        if _ruby_truthy(not ATB.REGENERATE_TIMING_AFTER):
            if _ruby_truthy(ATB.CHANT_REGENERATE or not (self.chanting_is() and self._chant_count >= self._max_chant_count)):
                self.regenerate_all()
                SceneManager.scene().log_window().display_auto_affected_status(self)
                return SceneManager.scene().log_window().wait_and_clear()

    def on_action_end(self):
        self.atb_state_on_action_end()
        if _ruby_truthy(not (self.chanting_is() and (not self._act_chant))):
            if _ruby_truthy(isinstance(self, Game_Enemy)):
                self._turn_count += 1
        self.regenerate_all_after_action()
        if _ruby_truthy(self._act_chant):
            self.chant_not_usable()
            self.clear_chant()
        self._ap = ATB.MAX_AP * self._next_ap / 100
        self._next_ap = 0

    def chant_not_usable(self):
        if _ruby_truthy(isinstance(self._act_chant, String)):
            if not _ruby_truthy(self._act_chant.empty_is()):
                SceneManager.scene().log_window().add_text(self.name() + self._act_chant)
            return SceneManager.scene().log_wait()

    def escape_failed_reset_ap(self):
        rate = Marshal.load(Marshal.dump(ATB.ESCAPE_FAILED_AP_RATE))

        def _block_1153(obj):
            plus = obj.escape_ap_plus_rate()
            rate[0] += plus[0]
            rate[1] += plus[1]
        _RGSS.each(self.feature_objects(), _block_1153)

        def _block_1154(time):
            _aset(rate, time, Array([rate[time], 0]).max())
            return _aset(rate, time, Array([rate[time], 100]).min())
        _RGSS.times(2, _block_1154)
        rate = rate[0] + rand(rate[1] + 1)
        self._ap = ATB.MAX_AP * rate / 100

    def escape_failed_state_turn_count(self):
        if _ruby_truthy(ATB.ESCAPE_FAILED_STATE_COUNT_1):
            self.update_state_turns(1)
            self.remove_states_auto(1)
            if _ruby_truthy(ATB.BUFF_TURN_COUNT == 1):
                self.update_buff_turns()
                self.remove_buffs_auto()
        if _ruby_truthy(ATB.ESCAPE_FAILED_STATE_COUNT_2):
            self.update_state_turns(2)
            self.remove_states_auto(2)
            if _ruby_truthy(ATB.BUFF_TURN_COUNT == 2):
                self.update_buff_turns()
                self.remove_buffs_auto()
        if _ruby_truthy(ATB.ESCAPE_FAILED_STATE_COUNT_3):

            def _block_1155(state):
                if _ruby_truthy(state.auto_removal_timing() == 3):
                    self.update_turnframe_state_turns(state, False)
                    return self.remove_turnframe_state_by_turn(state)
            _RGSS.each(self.states(), _block_1155)
        SceneManager.scene().refresh_status()
        SceneManager.scene().log_window().display_affected_status(self, None)
        SceneManager.scene().original_log_wait_and_clear()
        return self._result.clear_status_effects()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RubyObject)

class RPG__UsableItem(_base_RPG__UsableItem):

    def next_ap(self):
        return Array([int(g.group_1), int(g.group_2)]) if _ruby_truthy(RE_MATCH(self._note, '<行動後ＡＰ=\\\\[(\\\\d+),(\\\\d+)\\\\]>')) else Array([0, 0])
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def start_ap_plus_rate(self, mode):
        if mode == 1:
            return Array([int(g.group_1), int(g.group_2)]) if _ruby_truthy(RE_MATCH(self._note, '<開始ＡＰ=1,\\\\[(\\\\-*\\\\d+),(\\\\-*\\\\d+)\\\\]>')) else Array([0, 0])
        elif mode == -1:
            return Array([int(g.group_1), int(g.group_2)]) if _ruby_truthy(RE_MATCH(self._note, '<開始ＡＰ=-1,\\\\[(\\\\-*\\\\d+),(\\\\-*\\\\d+)\\\\]>')) else Array([0, 0])
        elif mode == 0:
            return Array([int(g.group_1), int(g.group_2)]) if _ruby_truthy(RE_MATCH(self._note, '<開始ＡＰ=0,\\\\[(\\\\-*\\\\d+),(\\\\-*\\\\d+)\\\\]>')) else Array([0, 0])

    def escape_ap_plus_rate(self):
        return Array([int(g.group_1), int(g.group_2)]) if _ruby_truthy(RE_MATCH(self._note, '<逃走ＡＰ=\\\\[(\\\\-*\\\\d+),(\\\\-*\\\\d+)\\\\]>')) else Array([0, 0])
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def command_339(self):

        def _block_1156(battler):
            if _ruby_truthy(battler.death_state_is()):
                raise NextFromBlock()
            battler.force_action(self._params[2], self._params[3])
            return BattleManager.force_action(battler)
        return self.iterate_battler(self._params[0], self._params[1], _block_1156)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def process_forced_action(self):
        if _ruby_truthy(BattleManager.act_forced_battler()):
            BattleManager.clear_action_force()
            self.turn_start()
            return True
        return False
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Unit = globals().get('Game_Unit', RubyObject)

class Game_Unit(_base_Game_Unit):

    def make_actions(self):

        def _block_1157(member):
            if _ruby_truthy(member.current_action() and member.current_action().forcing()):
                raise NextFromBlock()
            return member.make_actions()
        return _RGSS.each(self.members(), _block_1157)
Game_Unit = _reopen_class(Game_Unit, _base_Game_Unit)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    attr_accessor('turn_count')
    atb_on_battle_start = locals().get('on_battle_start') or getattr(_base_Game_Battler, 'on_battle_start', None)

    def on_battle_start(self):
        self.atb_on_battle_start()
        self._turn_count = 1
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):

    def conditions_met_turns_is(self, param1, param2):
        n = self._turn_count
        if _ruby_truthy(param2 == 0):
            return n == param1
        else:
            return (n > 0 and n >= param1) and n % param2 == param1 % param2
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
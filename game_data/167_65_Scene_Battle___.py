# Transpiled by SnakeOil
ATB.ver('Scene_Battle', 1.65)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    atb_initialize = locals().get('__init__') or getattr(_base_Scene_Battle, '__init__', None)

    def __init__(self):
        self.atb_initialize()
        self._atb_wait_flag = False
        g.game_temp.last_battler_identifier = None

    def log_wait(self):
        return self._log_window.wait()

    def log_wait_and_clear(self):
        return self._log_window.wait_and_clear()

    def original_log_wait_and_clear(self, time=None):
        if time is None:
            time = self._log_window.message_speed()
        if _ruby_truthy(self._log_window.line_number() > 0):
            self.wait(time * 2)
        return self._log_window.clear()

    def prior_command(self):
        BattleManager.actor().prior_command()
        return self.start_actor_command_selection()

    def start_party_command_selection(self):
        if not _ruby_truthy(self.scene_changing_is()):
            self.refresh_status()
            self._status_window.unselect()
            self._status_window.open()
            self.wait(ATB.GAUGE_START_WAIT if _ruby_truthy(self._atb_wait_flag) else ATB.BATTLE_START_WAIT)
            self._atb_wait_flag = True
            self.battlers_ap_cancel_reduce()
            while _ruby_truthy(BattleManager.make_action_orders() == Array([])):
                self.refresh_ap()
                self.wait(ATB.REFRESH_FRAME - 1)
                self.battlers_frame_update()
                self.update_for_wait()
            self.battlers_ap_reduce()
            self.refresh_ap()
            self.process_before_action()
            if _ruby_truthy(self.process_forced_action()):
                return
            if _ruby_truthy(BattleManager.input_start()):
                BattleManager.next_command()
                return self.start_actor_command_selection()
            else:
                return self.turn_start()

    def process_before_action(self):
        battler = BattleManager.make_action_orders()[0]
        if _ruby_truthy(g.game_temp.last_battler_identifier() == battler.atb_identifier(0)):
            return
        g.game_temp.last_battler_identifier = battler.atb_identifier(0)
        battler.regenerate_all_before_action()
        if _ruby_truthy(not battler.chanting_is()):
            if _ruby_truthy(battler.remove_states_before_action()):
                self._log_window.display_affected_status(BattleManager.input_battler(), None)
                self.refresh_status()
                self.log_wait_and_clear()
                return BattleManager.input_battler().result().clear_status_effects()

    def turn_start(self):
        self._party_command_window.close()
        self._actor_command_window.close()
        self._status_window.unselect()
        self._subject = None
        self._chant_battler = BattleManager.input_battler()
        if _ruby_truthy(((self._chant_battler and self._chant_battler.current_action()) and self._chant_battler.current_action().item()) and self._chant_battler.current_action().item().chant()):
            object = self._chant_battler.current_action().item()
            self._chant_battler.set_chant(object)
            if not _ruby_truthy(self._chant_battler.enemy_is()):
                self.abs_wait_short()
            self._chant_battler.sprite_effect_type = 'whiten'
            self.display_chant_message(object)
            animation_id = self._chant_battler.chant_object().chant_animation()
            if _ruby_truthy(animation_id == None):
                animation_id = ATB.CHANT_START_ANIMATION_DEFAULT[self._chant_battler.chant_type()]
            if _ruby_truthy(animation_id != None):
                SceneManager.scene().show_animation(Array([self._chant_battler]), animation_id)
            self._log_window.display_affected_status(self._chant_battler, None)
            if _ruby_truthy(self._chant_battler.result().status_affected_is()):
                self.log_wait()
            self._chant_battler.actions().clear()
            self.chant_display_end_item()
        self._chant_battler = None
        return BattleManager.turn_start()

    def all_movable_members(self):
        return g.game_party.movable_members() + g.game_troop.movable_members()

    def all_alive_members(self):
        return g.game_party.alive_members() + g.game_troop.alive_members()

    def battlers_frame_update(self):

        def _block_1137(member):
            return member.frame_update()
        return _RGSS.each(self.all_alive_members(), _block_1137)

    def command_escape(self):
        self._battle_picture_window.hide()
        if _ruby_truthy(ATB.xp_style_is()):
            self._party_command_window.close()
            if _ruby_truthy(LNX11.MESSAGE_TYPE == 2):
                self._party_command_window.openness = 0
            self._status_window.unselect()
        if _ruby_truthy(BattleManager.process_escape()):
            return
        self._escaped = True
        self.turn_start()

        def _block_1138(member):
            return member.escape_failed_state_turn_count()
        _RGSS.each(g.game_party.members(), _block_1138)

        def _block_1139(member):
            return member.escape_failed_reset_ap()
        _RGSS.each(g.game_party.members(), _block_1139)
        return self.refresh_status()
    atb_process_action_end = locals().get('process_action_end') or getattr(_base_Scene_Battle, 'process_action_end', None)

    def process_action_end(self):
        if _ruby_truthy(self._escaped):
            self._escaped = None
            return
        if _ruby_truthy(g.game_temp.last_battler_identifier() == self._subject.atb_identifier(1)):
            return
        g.game_temp.last_battler_identifier = self._subject.atb_identifier(1)
        return self.atb_process_action_end()

    def battlers_ap_reduce(self):

        def _block_1140(battler):
            if _ruby_truthy(battler != BattleManager.action_battler()):
                return battler.ap_reduce()
        return _RGSS.each(self.all_alive_members(), _block_1140)

    def battlers_ap_cancel_reduce(self):

        def _block_1141(battler):
            return battler.ap_cancel_reduce()
        return _RGSS.each(self.all_alive_members(), _block_1141)
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def ap_reduce(self):
        if _ruby_truthy(self.chanting_is()):
            if _ruby_truthy(self._chant_count >= self._max_chant_count):
                self._chant_count = self._max_chant_count - 1
        elif _ruby_truthy(self._ap >= ATB.MAX_AP):
            self._ap = ATB.MAX_AP - 1

    def ap_cancel_reduce(self):
        if _ruby_truthy(self.chanting_is()):
            if _ruby_truthy(self._chant_count == self._max_chant_count - 1):
                self._chant_count = self._max_chant_count
        elif _ruby_truthy(self._ap == ATB.MAX_AP - 1):
            self._ap = ATB.MAX_AP

    def atb_identifier(self, n):
        if _ruby_truthy(self.enemy_is()):
            n
            return self._index
        else:
            n
            return self._actor_id
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):
    atb_battle_start = locals().get('battle_start') or getattr(_base_BattleManager, 'battle_start', None)

    @_classmethod
    def battle_start(self):
        self.make_battlers_ap()
        self.atb_battle_start()
        self._preemptive = False
        self._surprise = False

    @_classmethod
    def make_battlers_ap(self):
        if _ruby_truthy(self._preemptive):
            mode = 1
        elif _ruby_truthy(self._surprise):
            mode = -1
        else:
            mode = 0

        def _block_1142(member):
            return member.make_start_ap(mode)
        _RGSS.each(g.game_party.members(), _block_1142)

        def _block_1143(member):
            return member.make_start_ap(mode * -1)
        return _RGSS.each(g.game_troop.members(), _block_1143)

    @_classmethod
    def input_battler(self):
        battlers = Array([])
        battlers += g.game_party.alive_members()
        battlers += g.game_troop.alive_members()

        def _block_1144(a):
            if _ruby_truthy(a.ap() >= ATB.MAX_AP):
                return a
        _RGSS.each(battlers, _block_1144)
        return None

    @_classmethod
    def act_chant_battler(self):
        battlers = Array([])
        battlers += g.game_party.alive_members()
        battlers += g.game_troop.alive_members()

        def _block_1145(a):
            if _ruby_truthy(a.act_chant_is()):
                return a
        _RGSS.each(battlers, _block_1145)
        return None

    @_classmethod
    def act_forced_battler(self):
        if _ruby_truthy(self._action_forced and self._action_forced.ap() >= ATB.MAX_AP):
            return self._action_forced
        return None

    @_classmethod
    def action_battler(self):
        result = Array([])
        result += Array([self.act_forced_battler()])
        result += Array([self.act_chant_battler()])
        result += Array([self.input_battler()])
        return result.compact()[0]

    @_classmethod
    def make_action_orders(self):
        self._action_battlers = Array([self.action_battler()]).compact()
        return self._action_battlers
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('last_battler_identifier')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
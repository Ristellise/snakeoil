# Transpiled by SnakeOil
ATB.ver('ATB_SV', 1.61)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    attr_accessor('effect_sprites')
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    attr_accessor('spriteset')

    def log_wait(self, time=None):
        if time is None:
            time = self._log_window.message_speed()
        if _ruby_truthy(not N03.BATTLE_LOG):
            return
        return self.wait(time)

    def log_wait_and_clear(self, time=None):
        if time is None:
            time = self._log_window.message_speed()
        if _ruby_truthy(not N03.BATTLE_LOG):
            return
        self.wait(time)
        return self._log_window.clear()

    def original_log_wait_and_clear(self, time=None):
        if time is None:
            time = self._log_window.message_speed()
        if _ruby_truthy(not N03.BATTLE_LOG):
            return
        if _ruby_truthy(self._log_window.line_number() > 0):
            self.wait(time * 2)
        return self._log_window.clear()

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
            N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始後')].dup())
            self._chant_battler.sprite_effect_type = 'whiten'
            self.display_chant_message(object)
            self.play_chant_sideview()
            N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始前')].dup())
            self._log_window.display_affected_status(self._chant_battler, None)
            if _ruby_truthy(self._chant_battler.result().status_affected_is()):
                self.log_wait()
            self.chant_display_end_item()
            self._chant_battler.actions().clear()
            self._chant_battler = None
            BattleManager.turn_start()
            return
        self._chant_battler = None
        BattleManager.turn_start()
        if not _ruby_truthy(self._escaped):
            return N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始後')].dup())

    def turn_end(self):

        def _block_1180(battler):
            battler.on_turn_end()
            self.refresh_status()
            self._log_window.display_auto_affected_status(battler)
            return self._log_window.wait_and_clear()
        _RGSS.each(self.all_battle_members(), _block_1180)
        BattleManager.turn_end()
        self.process_event()
        for member in g.game_troop.members() + g.game_party.members():
            N03.set_damage(member, member.sv().result_damage()[0], member.sv().result_damage()[1])
            member.sv().result_damage = Array([0, 0])
            if _ruby_truthy(member.result().hp_damage() != 0 or member.result().mp_damage() != 0):
                self._spriteset.set_damage_pop(member)
        self.set_camera_wait(N03.TURN_END_WAIT)
        N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始前')].dup())
        self._log_window.clear()
        return self.start_party_command_selection()

    def play_chant_sideview(self):
        targets = Array([self._chant_battler])
        self._chant_battler.sv().set_target(targets)
        item = self._chant_battler.chant_object()
        if _ruby_truthy(item.chant_action() == None):
            return
        self._chant_battler.sv().start_action(item.chant_action())
        if _ruby_truthy(self._chant_battler.flash_flg()):
            self._chant_battler.sv().unshift_action(self._subject.sv().flash_action())
        self._chant_battler.sv().active = True
        self._chant_battler.sv().command_action = False

        def _block_1181():
            self.update_basic()
            data = self._chant_battler.sv().play_data()
            if _ruby_truthy(data[0] == RubyString('second_targets_set')):
                self._targets = N03.s_targets(self._chant_battler)
            if _ruby_truthy(data[0] == RubyString('targets_set')):
                N03.targets_set(self._chant_battler)
            if _ruby_truthy(data[0] == RubyString('no_collapse') and (not N03.dead_attack_is(self._chant_battler, item))):
                self._immortal = N03.immortaling()
            if _ruby_truthy(data[0] == RubyString('collapse')):
                self._immortal = N03.unimmortaling()
            if _ruby_truthy(self._chant_battler.sv().m_a_data() != Array([])):
                raise NextFromBlock()
            if _ruby_truthy(self._chant_battler.sv().derivation_skill_id() != 0):
                raise BreakFromBlock()
            if _ruby_truthy(self._chant_battler.sv().action_end() or self._chant_battler.hidden_is()):
                raise BreakFromBlock()
        loop(_block_1181)
        if _ruby_truthy(self._immortal):
            self._immortal = N03.unimmortaling()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    atb_on_turn_end_game_battler_n03 = locals().get('on_turn_end') or getattr(_base_Game_Battler, 'on_turn_end', None)

    def on_turn_end(self):
        self.atb_on_turn_end_game_battler_n03()
        self._sv.add_state = Array([])
        self._sv.result_damage = Array([self._result.hp_damage(), self._result.mp_damage()])

    def display_state_regenerate_sv_pop(self, hp_change, mp_change, tp_change, mode):
        if mode == 0:
            show_setting = ATB.REGENERATE_SHOW_NORMAL
        elif mode == 1:
            show_setting = ATB.REGENERATE_SHOW_FRAME
        flag = False
        self._result.clear_damage_values()
        for i in Array([3, 2, 1]):
            if i == 1:
                if _ruby_truthy(N03.DAMAGE_POP and (hp_change > 0 and show_setting[0] or (hp_change < 0 and show_setting[1]))):
                    self._result.hp_damage = -hp_change
                    SceneManager.scene().spriteset().effect_sprites().set_damage_pop(self)
                    flag = True
            elif i == 2:
                if _ruby_truthy(N03.DAMAGE_POP and (mp_change > 0 and show_setting[2] or (mp_change < 0 and show_setting[3]))):
                    self._result.mp_damage = -mp_change
                    SceneManager.scene().spriteset().effect_sprites().set_damage_pop(self)
                    flag = True
            elif i == 3:
                if _ruby_truthy(N03.DAMAGE_POP and (tp_change > 0 and show_setting[4] or (tp_change < 0 and show_setting[5]))):
                    self._result.tp_damage = -tp_change
                    SceneManager.scene().spriteset().effect_sprites().set_damage_pop(self)
                    flag = True
            self._result.clear_damage_values()
        if _ruby_truthy(flag and (not N03.BATTLE_LOG)):
            SceneManager.scene().wait(ATB_SV.REGENERATE_POP_WAIT[mode])
            return True
        return False
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
# Transpiled by SnakeOil
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def start(self):
        super().start()
        self.create_spriteset()
        self.create_all_windows()

        def _block_1074(actor):
            actor.last_actor_command = 0
        _RGSS.each(g.game_party.all_members(), _block_1074)
        BattleManager.method_wait_for_message = self.method('wait_for_message')

    def post_start(self):
        super().post_start()
        return self.battle_start()

    def pre_terminate(self):
        super().pre_terminate()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Map)):
            Graphics.fadeout(30)
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Title)):
            return Graphics.fadeout(60)

    def terminate(self):
        super().terminate()
        self.dispose_spriteset()
        self._info_viewport.dispose()
        return RPG.ME.stop()

    def update(self):
        super().update()
        if _ruby_truthy(BattleManager.in_turn_is()):
            self.process_event()
            self.process_action()
        return BattleManager.judge_win_loss()

    def update_basic(self):
        super().update_basic()
        g.game_timer.update()
        g.game_troop.update()
        self._spriteset.update()
        self.update_info_viewport()
        return self.update_message_open()

    def update_for_wait(self):
        return self.update_basic()

    def wait(self, duration):

        def _block_1075(i):
            if _ruby_truthy(i < duration / 2 or not self.show_fast_is()):
                return self.update_for_wait()
        return _RGSS.times(duration, _block_1075)

    def show_fast_is(self):
        return Input.press_is('A') or Input.press_is('C')

    def abs_wait(self, duration):

        def _block_1076(i):
            return self.update_for_wait()
        return _RGSS.times(duration, _block_1076)

    def abs_wait_short(self):
        return self.abs_wait(15)

    def wait_for_message(self):
        self._message_window.update()
        while _ruby_truthy(g.game_message.visible()):
            self.update_for_wait()

    def wait_for_animation(self):
        self.update_for_wait()
        while _ruby_truthy(self._spriteset.animation_is()):
            self.update_for_wait()

    def wait_for_effect(self):
        self.update_for_wait()
        while _ruby_truthy(self._spriteset.effect_is()):
            self.update_for_wait()

    def update_info_viewport(self):
        if _ruby_truthy(self._party_command_window.active()):
            self.move_info_viewport(0)
        if _ruby_truthy(self._actor_command_window.active()):
            self.move_info_viewport(128)
        if _ruby_truthy(BattleManager.in_turn_is()):
            return self.move_info_viewport(64)

    def move_info_viewport(self, ox):
        current_ox = self._info_viewport.ox()
        if _ruby_truthy(current_ox < ox):
            self._info_viewport.ox = Array([ox, current_ox + 16]).min()
        if _ruby_truthy(current_ox > ox):
            self._info_viewport.ox = Array([ox, current_ox - 16]).max()

    def update_message_open(self):
        if _ruby_truthy(g.game_message.busy_is() and (not self._status_window.close_is())):
            self._message_window.openness = 0
            self._status_window.close()
            self._party_command_window.close()
            return self._actor_command_window.close()

    def create_spriteset(self):
        self._spriteset = Spriteset_Battle()

    def dispose_spriteset(self):
        return self._spriteset.dispose()

    def create_all_windows(self):
        self.create_message_window()
        self.create_scroll_text_window()
        self.create_log_window()
        self.create_status_window()
        self.create_info_viewport()
        self.create_party_command_window()
        self.create_actor_command_window()
        self.create_help_window()
        self.create_skill_window()
        self.create_item_window()
        self.create_actor_window()
        return self.create_enemy_window()

    def create_message_window(self):
        self._message_window = Window_Message()

    def create_scroll_text_window(self):
        self._scroll_text_window = Window_ScrollText()

    def create_log_window(self):
        self._log_window = Window_BattleLog()
        self._log_window.method_wait = self.method('wait')
        self._log_window.method_wait_for_effect = self.method('wait_for_effect')

    def create_status_window(self):
        self._status_window = Window_BattleStatus()
        self._status_window.x = 128

    def create_info_viewport(self):
        self._info_viewport = Viewport()
        self._info_viewport.rect().y = Graphics.height() - self._status_window.height()
        self._info_viewport.rect().height = self._status_window.height()
        self._info_viewport.z = 100
        self._info_viewport.ox = 64
        self._status_window.viewport = self._info_viewport

    def create_party_command_window(self):
        self._party_command_window = Window_PartyCommand()
        self._party_command_window.viewport = self._info_viewport
        self._party_command_window.set_handler('fight', self.method('command_fight'))
        self._party_command_window.set_handler('escape', self.method('command_escape'))
        return self._party_command_window.unselect()

    def create_actor_command_window(self):
        self._actor_command_window = Window_ActorCommand()
        self._actor_command_window.viewport = self._info_viewport
        self._actor_command_window.set_handler('attack', self.method('command_attack'))
        self._actor_command_window.set_handler('skill', self.method('command_skill'))
        self._actor_command_window.set_handler('guard', self.method('command_guard'))
        self._actor_command_window.set_handler('item', self.method('command_item'))
        self._actor_command_window.set_handler('cancel', self.method('prior_command'))
        self._actor_command_window.x = Graphics.width()

    def create_help_window(self):
        self._help_window = Window_Help()
        self._help_window.visible = False

    def create_skill_window(self):
        self._skill_window = Window_BattleSkill(self._help_window, self._info_viewport)
        self._skill_window.set_handler('ok', self.method('on_skill_ok'))
        return self._skill_window.set_handler('cancel', self.method('on_skill_cancel'))

    def create_item_window(self):
        self._item_window = Window_BattleItem(self._help_window, self._info_viewport)
        self._item_window.set_handler('ok', self.method('on_item_ok'))
        return self._item_window.set_handler('cancel', self.method('on_item_cancel'))

    def create_actor_window(self):
        self._actor_window = Window_BattleActor(self._info_viewport)
        self._actor_window.set_handler('ok', self.method('on_actor_ok'))
        return self._actor_window.set_handler('cancel', self.method('on_actor_cancel'))

    def create_enemy_window(self):
        self._enemy_window = Window_BattleEnemy(self._info_viewport)
        self._enemy_window.set_handler('ok', self.method('on_enemy_ok'))
        return self._enemy_window.set_handler('cancel', self.method('on_enemy_cancel'))

    def refresh_status(self):
        return self._status_window.refresh()

    def next_command(self):
        if _ruby_truthy(BattleManager.next_command()):
            return self.start_actor_command_selection()
        else:
            return self.turn_start()

    def prior_command(self):
        if _ruby_truthy(BattleManager.prior_command()):
            return self.start_actor_command_selection()
        else:
            return self.start_party_command_selection()

    def start_party_command_selection(self):
        if not _ruby_truthy(self.scene_changing_is()):
            self.refresh_status()
            self._status_window.unselect()
            self._status_window.open()
            if _ruby_truthy(BattleManager.input_start()):
                self._actor_command_window.close()
                return self._party_command_window.setup()
            else:
                self._party_command_window.deactivate()
                return self.turn_start()

    def command_fight(self):
        return self.next_command()

    def command_escape(self):
        if not _ruby_truthy(BattleManager.process_escape()):
            return self.turn_start()

    def start_actor_command_selection(self):
        self._status_window.select(BattleManager.actor().index())
        self._party_command_window.close()
        return self._actor_command_window.setup(BattleManager.actor())

    def command_attack(self):
        BattleManager.actor().input().set_attack()
        return self.select_enemy_selection()

    def command_skill(self):
        self._skill_window.actor = BattleManager.actor()
        self._skill_window.stype_id = self._actor_command_window.current_ext()
        self._skill_window.refresh()
        return self._skill_window.show().activate()

    def command_guard(self):
        BattleManager.actor().input().set_guard()
        return self.next_command()

    def command_item(self):
        self._item_window.refresh()
        return self._item_window.show().activate()

    def select_actor_selection(self):
        self._actor_window.refresh()
        return self._actor_window.show().activate()

    def on_actor_ok(self):
        BattleManager.actor().input().target_index = self._actor_window.index()
        self._actor_window.hide()
        self._skill_window.hide()
        self._item_window.hide()
        return self.next_command()

    def on_actor_cancel(self):
        self._actor_window.hide()
        if self._actor_command_window.current_symbol() == 'skill':
            return self._skill_window.activate()
        elif self._actor_command_window.current_symbol() == 'item':
            return self._item_window.activate()

    def select_enemy_selection(self):
        self._enemy_window.refresh()
        return self._enemy_window.show().activate()

    def on_enemy_ok(self):
        BattleManager.actor().input().target_index = self._enemy_window.enemy().index()
        self._enemy_window.hide()
        self._skill_window.hide()
        self._item_window.hide()
        return self.next_command()

    def on_enemy_cancel(self):
        self._enemy_window.hide()
        if self._actor_command_window.current_symbol() == 'attack':
            return self._actor_command_window.activate()
        elif self._actor_command_window.current_symbol() == 'skill':
            return self._skill_window.activate()
        elif self._actor_command_window.current_symbol() == 'item':
            return self._item_window.activate()

    def on_skill_ok(self):
        self._skill = self._skill_window.item()
        BattleManager.actor().input().set_skill(self._skill.id())
        BattleManager.actor().last_skill().object = self._skill
        if _ruby_truthy(not self._skill.need_selection_is()):
            self._skill_window.hide()
            return self.next_command()
        elif _ruby_truthy(self._skill.for_opponent_is()):
            return self.select_enemy_selection()
        else:
            return self.select_actor_selection()

    def on_skill_cancel(self):
        self._skill_window.hide()
        return self._actor_command_window.activate()

    def on_item_ok(self):
        self._item = self._item_window.item()
        BattleManager.actor().input().set_item(self._item.id())
        if _ruby_truthy(not self._item.need_selection_is()):
            self._item_window.hide()
            self.next_command()
        elif _ruby_truthy(self._item.for_opponent_is()):
            self.select_enemy_selection()
        else:
            self.select_actor_selection()
        g.game_party.last_item().object = self._item

    def on_item_cancel(self):
        self._item_window.hide()
        return self._actor_command_window.activate()

    def battle_start(self):
        BattleManager.battle_start()
        self.process_event()
        return self.start_party_command_selection()

    def turn_start(self):
        self._party_command_window.close()
        self._actor_command_window.close()
        self._status_window.unselect()
        self._subject = None
        BattleManager.turn_start()
        self._log_window.wait()
        return self._log_window.clear()

    def turn_end(self):

        def _block_1077(battler):
            battler.on_turn_end()
            self.refresh_status()
            self._log_window.display_auto_affected_status(battler)
            return self._log_window.wait_and_clear()
        _RGSS.each(self.all_battle_members(), _block_1077)
        BattleManager.turn_end()
        self.process_event()
        return self.start_party_command_selection()

    def all_battle_members(self):
        return g.game_party.members() + g.game_troop.members()

    def process_event(self):
        while _ruby_truthy(not self.scene_changing_is()):
            g.game_troop.interpreter().update()
            g.game_troop.setup_battle_event()
            self.wait_for_message()
            if _ruby_truthy(g.game_troop.all_dead_is()):
                self.wait_for_effect()
            self.process_forced_action()
            BattleManager.judge_win_loss()
            if not _ruby_truthy(g.game_troop.interpreter().running_is()):
                break
            self.update_for_wait()

    def process_forced_action(self):
        if _ruby_truthy(BattleManager.action_forced_is()):
            last_subject = self._subject
            self._subject = BattleManager.action_forced_battler()
            BattleManager.clear_action_force()
            self.process_action()
            self._subject = last_subject

    def process_action(self):
        if _ruby_truthy(self.scene_changing_is()):
            return
        if _ruby_truthy(not self._subject or not self._subject.current_action()):
            self._subject = BattleManager.next_subject()
        if not _ruby_truthy(self._subject):
            return self.turn_end()
        if _ruby_truthy(self._subject.current_action()):
            self._subject.current_action().prepare()
            if _ruby_truthy(self._subject.current_action().valid_is()):
                self._status_window.open()
                self.execute_action()
            self._subject.remove_current_action()
        if not _ruby_truthy(self._subject.current_action()):
            return self.process_action_end()

    def process_action_end(self):
        self._subject.on_action_end()
        self.refresh_status()
        self._log_window.display_auto_affected_status(self._subject)
        self._log_window.wait_and_clear()
        self._log_window.display_current_state(self._subject)
        self._log_window.wait_and_clear()
        return BattleManager.judge_win_loss()

    def execute_action(self):
        self._subject.sprite_effect_type = 'whiten'
        self.use_item()
        return self._log_window.wait_and_clear()

    def use_item(self):
        item = self._subject.current_action().item()
        self._log_window.display_use_item(self._subject, item)
        self._subject.use_item(item)
        self.refresh_status()
        targets = self._subject.current_action().make_targets().compact()
        self.show_animation(targets, item.animation_id())

        def _block_1078(target):

            def _block_1079():
                return self.invoke_item(target, item)
            return _RGSS.times(item.repeats(), _block_1079)
        return _RGSS.each(targets, _block_1078)

    def invoke_item(self, target, item):
        if _ruby_truthy(rand < target.item_cnt(self._subject, item)):
            self.invoke_counter_attack(target, item)
        elif _ruby_truthy(rand < target.item_mrf(self._subject, item)):
            self.invoke_magic_reflection(target, item)
        else:
            self.apply_item_effects(self.apply_substitute(target, item), item)
        self._subject.last_target_index = target.index()

    def apply_item_effects(self, target, item):
        target.item_apply(self._subject, item)
        self.refresh_status()
        return self._log_window.display_action_results(target, item)

    def invoke_counter_attack(self, target, item):
        self._log_window.display_counter(target, item)
        attack_skill = g.data_skills[target.attack_skill_id()]
        self._subject.item_apply(target, attack_skill)
        self.refresh_status()
        return self._log_window.display_action_results(self._subject, attack_skill)

    def invoke_magic_reflection(self, target, item):
        self._log_window.display_reflection(target, item)
        return self.apply_item_effects(self._subject, item)

    def apply_substitute(self, target, item):
        if _ruby_truthy(self.check_substitute(target, item)):
            substitute = target.friends_unit().substitute_battler()
            if _ruby_truthy(substitute and target != substitute):
                self._log_window.display_substitute(substitute, target)
                return substitute
        return target

    def check_substitute(self, target, item):
        return target.hp() <= target.mhp() and (not item or not item.certain_is())

    def show_animation(self, targets, animation_id):
        if _ruby_truthy(animation_id < 0):
            self.show_attack_animation(targets)
        else:
            self.show_normal_animation(targets, animation_id)
        self._log_window.wait()
        return self.wait_for_animation()

    def show_attack_animation(self, targets):
        if _ruby_truthy(self._subject.actor_is()):
            self.show_normal_animation(targets, self._subject.atk_animation_id1(), False)
            return self.show_normal_animation(targets, self._subject.atk_animation_id2(), True)
        else:
            Sound.play_enemy_attack()
            return self.abs_wait_short()

    def show_normal_animation(self, targets, animation_id, mirror=False):
        animation = g.data_animations[animation_id]
        if _ruby_truthy(animation):

            def _block_1080(target):
                target.animation_id = animation_id
                target.animation_mirror = mirror
                if not _ruby_truthy(animation.to_screen_is()):
                    return self.abs_wait_short()
            _RGSS.each(targets, _block_1080)
            if _ruby_truthy(animation.to_screen_is()):
                return self.abs_wait_short()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
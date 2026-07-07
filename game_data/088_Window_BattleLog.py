# Transpiled by SnakeOil
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):

    def __init__(self):
        super().__init__(0, 0, self.window_width(), self.window_height())
        self.z = 200
        self.opacity = 0
        self._lines = Array([])
        self._num_wait = 0
        self.create_back_bitmap()
        self.create_back_sprite()
        self.refresh()

    def dispose(self):
        super().dispose()
        self.dispose_back_bitmap()
        return self.dispose_back_sprite()

    def window_width(self):
        return Graphics.width()

    def window_height(self):
        return self.fitting_height(self.max_line_number())

    def max_line_number(self):
        return 6

    def create_back_bitmap(self):
        self._back_bitmap = Bitmap(self.width(), self.height())

    def create_back_sprite(self):
        self._back_sprite = Sprite()
        self._back_sprite.bitmap = self._back_bitmap
        self._back_sprite.y = self.y()
        self._back_sprite.z = self.z() - 1

    def dispose_back_bitmap(self):
        return self._back_bitmap.dispose()

    def dispose_back_sprite(self):
        return self._back_sprite.dispose()

    def clear(self):
        self._num_wait = 0
        self._lines.clear()
        return self.refresh()

    def line_number(self):
        return len(self._lines)

    def back_one(self):
        self._lines.pop()
        return self.refresh()

    def back_to(self, line_number):
        while _ruby_truthy(len(self._lines) > line_number):
            self._lines.pop()
        return self.refresh()

    def add_text(self, text):
        self._lines.push(text)
        return self.refresh()

    def replace_text(self, text):
        self._lines.pop()
        self._lines.push(text)
        return self.refresh()

    def last_text(self):
        return self._lines[-1]

    def refresh(self):
        self.draw_background()
        self.contents().clear()

        def _block_1055(i):
            return self.draw_line(i)
        return _RGSS.times(len(self._lines), _block_1055)

    def draw_background(self):
        self._back_bitmap.clear()
        return self._back_bitmap.fill_rect(self.back_rect(), self.back_color())

    def back_rect(self):
        return Rect(0, self.padding(), self.width(), self.line_number() * self.line_height())

    def back_color(self):
        return Color(0, 0, 0, self.back_opacity())

    def back_opacity(self):
        return 64

    def draw_line(self, line_number):
        rect = self.item_rect_for_text(line_number)
        self.contents().clear_rect(rect)
        return self.draw_text_ex(rect.x(), rect.y(), self._lines[line_number])

    def set_method_wait(self, method):
        self._method_wait = method

    def set_method_wait_for_effect(self, method):
        self._method_wait_for_effect = method

    def wait(self):
        self._num_wait += 1
        if _ruby_truthy(self._method_wait):
            return self._method_wait.call(self.message_speed())

    def wait_for_effect(self):
        if _ruby_truthy(self._method_wait_for_effect):
            return self._method_wait_for_effect.call()

    def message_speed(self):
        return 20

    def wait_and_clear(self):
        if _ruby_truthy(self.line_number() > 0):
            while _ruby_truthy(self._num_wait < 2):
                self.wait()
        return self.clear()

    def display_current_state(self, subject):
        if not _ruby_truthy(subject.most_important_state_text().empty_is()):
            self.add_text(subject.name() + subject.most_important_state_text())
            return self.wait()

    def display_use_item(self, subject, item):
        if _ruby_truthy(isinstance(item, RPG.Skill)):
            self.add_text(subject.name() + item.message1())
            if not _ruby_truthy(item.message2().empty_is()):
                self.wait()
                return self.add_text(item.message2())
        else:
            return self.add_text(sprintf(Vocab.UseItem, subject.name(), item.name()))

    def display_counter(self, target, item):
        Sound.play_evasion()
        self.add_text(sprintf(Vocab.CounterAttack, target.name()))
        self.wait()
        return self.back_one()

    def display_reflection(self, target, item):
        Sound.play_reflection()
        self.add_text(sprintf(Vocab.MagicReflection, target.name()))
        self.wait()
        return self.back_one()

    def display_substitute(self, substitute, target):
        self.add_text(sprintf(Vocab.Substitute, substitute.name(), target.name()))
        self.wait()
        return self.back_one()

    def display_action_results(self, target, item):
        if _ruby_truthy(target.result().used()):
            last_line_number = self.line_number()
            self.display_critical(target, item)
            self.display_damage(target, item)
            self.display_affected_status(target, item)
            self.display_failure(target, item)
            if _ruby_truthy(self.line_number() > last_line_number):
                self.wait()
            return self.back_to(last_line_number)

    def display_failure(self, target, item):
        if _ruby_truthy(target.result().hit_is() and (not target.result().success())):
            self.add_text(sprintf(Vocab.ActionFailure, target.name()))
            return self.wait()

    def display_critical(self, target, item):
        if _ruby_truthy(target.result().critical()):
            text = Vocab.CriticalToActor if _ruby_truthy(target.actor_is()) else Vocab.CriticalToEnemy
            self.add_text(text)
            return self.wait()

    def display_damage(self, target, item):
        if _ruby_truthy(target.result().missed()):
            return self.display_miss(target, item)
        elif _ruby_truthy(target.result().evaded()):
            return self.display_evasion(target, item)
        else:
            self.display_hp_damage(target, item)
            self.display_mp_damage(target, item)
            return self.display_tp_damage(target, item)

    def display_miss(self, target, item):
        if _ruby_truthy(not item or item.physical_is()):
            fmt = Vocab.ActorNoHit if _ruby_truthy(target.actor_is()) else Vocab.EnemyNoHit
            Sound.play_miss()
        else:
            fmt = Vocab.ActionFailure
        self.add_text(sprintf(fmt, target.name()))
        return self.wait()

    def display_evasion(self, target, item):
        if _ruby_truthy(not item or item.physical_is()):
            fmt = Vocab.Evasion
            Sound.play_evasion()
        else:
            fmt = Vocab.MagicEvasion
            Sound.play_magic_evasion()
        self.add_text(sprintf(fmt, target.name()))
        return self.wait()

    def display_hp_damage(self, target, item):
        if _ruby_truthy((target.result().hp_damage() == 0 and item) and (not item.damage().to_hp_is())):
            return
        if _ruby_truthy(target.result().hp_damage() > 0 and target.result().hp_drain() == 0):
            target.perform_damage_effect()
        if _ruby_truthy(target.result().hp_damage() < 0):
            Sound.play_recovery()
        self.add_text(target.result().hp_damage_text())
        return self.wait()

    def display_mp_damage(self, target, item):
        if _ruby_truthy(target.dead_is() or target.result().mp_damage() == 0):
            return
        if _ruby_truthy(target.result().mp_damage() < 0):
            Sound.play_recovery()
        self.add_text(target.result().mp_damage_text())
        return self.wait()

    def display_tp_damage(self, target, item):
        if _ruby_truthy(target.dead_is() or target.result().tp_damage() == 0):
            return
        if _ruby_truthy(target.result().tp_damage() < 0):
            Sound.play_recovery()
        self.add_text(target.result().tp_damage_text())
        return self.wait()

    def display_affected_status(self, target, item):
        if _ruby_truthy(target.result().status_affected_is()):
            if _ruby_truthy(self.line_number() < self.max_line_number()):
                self.add_text(RubyString(''))
            self.display_changed_states(target)
            self.display_changed_buffs(target)
            if _ruby_truthy(self.last_text().empty_is()):
                return self.back_one()

    def display_auto_affected_status(self, target):
        if _ruby_truthy(target.result().status_affected_is()):
            self.display_affected_status(target, None)
            if _ruby_truthy(self.line_number() > 0):
                return self.wait()

    def display_changed_states(self, target):
        self.display_added_states(target)
        return self.display_removed_states(target)

    def display_added_states(self, target):

        def _block_1056(state):
            state_msg = state.message1() if _ruby_truthy(target.actor_is()) else state.message2()
            if _ruby_truthy(state.id() == target.death_state_id()):
                target.perform_collapse_effect()
            if _ruby_truthy(state_msg.empty_is()):
                raise NextFromBlock()
            self.replace_text(target.name() + state_msg)
            self.wait()
            return self.wait_for_effect()
        return _RGSS.each(target.result().added_state_objects(), _block_1056)

    def display_removed_states(self, target):

        def _block_1057(state):
            if _ruby_truthy(state.message4().empty_is()):
                raise NextFromBlock()
            self.replace_text(target.name() + state.message4())
            return self.wait()
        return _RGSS.each(target.result().removed_state_objects(), _block_1057)

    def display_changed_buffs(self, target):
        self.display_buffs(target, target.result().added_buffs(), Vocab.BuffAdd)
        self.display_buffs(target, target.result().added_debuffs(), Vocab.DebuffAdd)
        return self.display_buffs(target, target.result().removed_buffs(), Vocab.BuffRemove)

    def display_buffs(self, target, buffs, fmt):

        def _block_1058(param_id):
            self.replace_text(sprintf(fmt, target.name(), Vocab.param(param_id)))
            return self.wait()
        return _RGSS.each(buffs, _block_1058)
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
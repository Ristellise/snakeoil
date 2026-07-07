# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    EFFECT_RECOVER_HP = 11
    EFFECT_RECOVER_MP = 12
    EFFECT_GAIN_TP = 13
    EFFECT_ADD_STATE = 21
    EFFECT_REMOVE_STATE = 22
    EFFECT_ADD_BUFF = 31
    EFFECT_ADD_DEBUFF = 32
    EFFECT_REMOVE_BUFF = 33
    EFFECT_REMOVE_DEBUFF = 34
    EFFECT_SPECIAL = 41
    EFFECT_GROW = 42
    EFFECT_LEARN_SKILL = 43
    EFFECT_COMMON_EVENT = 44
    SPECIAL_EFFECT_ESCAPE = 0
    attr_reader('battler_name')
    attr_reader('battler_hue')
    attr_reader('action_times')
    attr_reader('actions')
    attr_reader('speed')
    attr_reader('result')
    attr_accessor('last_target_index')
    attr_accessor('animation_id')
    attr_accessor('animation_mirror')
    attr_accessor('sprite_effect_type')

    def __init__(self):
        self._battler_name = RubyString('')
        self._battler_hue = 0
        self._actions = Array([])
        self._speed = 0
        self._result = Game_ActionResult(self)
        self._last_target_index = 0
        self._guarding = False
        self.clear_sprite_effects()
        super().__init__()

    def clear_sprite_effects(self):
        self._animation_id = 0
        self._animation_mirror = False
        self._sprite_effect_type = None

    def clear_actions(self):
        return self._actions.clear()

    def clear_states(self):
        super().clear_states()
        return self._result.clear_status_effects()

    def add_state(self, state_id):
        if _ruby_truthy(self.state_addable_is(state_id)):
            if not _ruby_truthy(self.state_is(state_id)):
                self.add_new_state(state_id)
            self.reset_state_counts(state_id)
            return self._result.added_states().push(state_id).uniq_bang()

    def state_addable_is(self, state_id):
        return (((self.alive_is() and g.data_states[state_id]) and (not self.state_resist_is(state_id))) and (not self.state_removed_is(state_id))) and (not self.state_restrict_is(state_id))

    def state_removed_is(self, state_id):
        return self._result.removed_states().include_is(state_id)

    def state_restrict_is(self, state_id):
        return g.data_states[state_id].remove_by_restriction() and self.restriction() > 0

    def add_new_state(self, state_id):
        if _ruby_truthy(state_id == self.death_state_id()):
            self.die()
        self._states.push(state_id)
        if _ruby_truthy(self.restriction() > 0):
            self.on_restrict()
        self.sort_states()
        return self.refresh()

    def on_restrict(self):
        self.clear_actions()

        def _block_867(state):
            if _ruby_truthy(state.remove_by_restriction()):
                return self.remove_state(state.id())
        return _RGSS.each(self.states(), _block_867)

    def reset_state_counts(self, state_id):
        state = g.data_states[state_id]
        variance = 1 + Array([state.max_turns() - state.min_turns(), 0]).max()
        _aset(self._state_turns, state_id, state.min_turns() + rand(variance))
        return _aset(self._state_steps, state_id, state.steps_to_remove())

    def remove_state(self, state_id):
        if _ruby_truthy(self.state_is(state_id)):
            if _ruby_truthy(state_id == self.death_state_id()):
                self.revive()
            self.erase_state(state_id)
            self.refresh()
            return self._result.removed_states().push(state_id).uniq_bang()

    def die(self):
        self._hp = 0
        self.clear_states()
        return self.clear_buffs()

    def revive(self):
        if _ruby_truthy(self._hp == 0):
            self._hp = 1

    def escape(self):
        if _ruby_truthy(g.game_party.in_battle()):
            self.hide()
        self.clear_actions()
        self.clear_states()
        return Sound.play_escape()

    def add_buff(self, param_id, turns):
        if not _ruby_truthy(self.alive_is()):
            return
        if not _ruby_truthy(self.buff_max_is(param_id)):
            self._buffs[param_id] += 1
        if _ruby_truthy(self.debuff_is(param_id)):
            self.erase_buff(param_id)
        self.overwrite_buff_turns(param_id, turns)
        self._result.added_buffs().push(param_id).uniq_bang()
        return self.refresh()

    def add_debuff(self, param_id, turns):
        if not _ruby_truthy(self.alive_is()):
            return
        if not _ruby_truthy(self.debuff_max_is(param_id)):
            self._buffs[param_id] -= 1
        if _ruby_truthy(self.buff_is(param_id)):
            self.erase_buff(param_id)
        self.overwrite_buff_turns(param_id, turns)
        self._result.added_debuffs().push(param_id).uniq_bang()
        return self.refresh()

    def remove_buff(self, param_id):
        if not _ruby_truthy(self.alive_is()):
            return
        if _ruby_truthy(self._buffs[param_id] == 0):
            return
        self.erase_buff(param_id)
        self._buff_turns.delete(param_id)
        self._result.removed_buffs().push(param_id).uniq_bang()
        return self.refresh()

    def erase_buff(self, param_id):
        _aset(self._buffs, param_id, 0)
        return _aset(self._buff_turns, param_id, 0)

    def buff_is(self, param_id):
        return self._buffs[param_id] > 0

    def debuff_is(self, param_id):
        return self._buffs[param_id] < 0

    def buff_max_is(self, param_id):
        return self._buffs[param_id] == 2

    def debuff_max_is(self, param_id):
        return self._buffs[param_id] == -2

    def overwrite_buff_turns(self, param_id, turns):
        if _ruby_truthy(int(self._buff_turns[param_id]) < turns):
            return _aset(self._buff_turns, param_id, turns)

    def update_state_turns(self):

        def _block_868(state):
            if _ruby_truthy(self._state_turns[state.id()] > 0):
                self._state_turns[state.id()] -= 1
        return _RGSS.each(self.states(), _block_868)

    def update_buff_turns(self):

        def _block_869(param_id):
            if _ruby_truthy(self._buff_turns[param_id] > 0):
                self._buff_turns[param_id] -= 1
        return _RGSS.each(self._buff_turns.keys(), _block_869)

    def remove_battle_states(self):

        def _block_870(state):
            if _ruby_truthy(state.remove_at_battle_end()):
                return self.remove_state(state.id())
        return _RGSS.each(self.states(), _block_870)

    def remove_all_buffs(self):

        def _block_871(param_id):
            return self.remove_buff(param_id)
        return _RGSS.times(len(self._buffs), _block_871)

    def remove_states_auto(self, timing):

        def _block_872(state):
            if _ruby_truthy(self._state_turns[state.id()] == 0 and state.auto_removal_timing() == timing):
                return self.remove_state(state.id())
        return _RGSS.each(self.states(), _block_872)

    def remove_buffs_auto(self):

        def _block_873(param_id):
            if _ruby_truthy(self._buffs[param_id] == 0 or self._buff_turns[param_id] > 0):
                raise NextFromBlock()
            return self.remove_buff(param_id)
        return _RGSS.times(len(self._buffs), _block_873)

    def remove_states_by_damage(self):

        def _block_874(state):
            if _ruby_truthy(state.remove_by_damage() and rand(100) < state.chance_by_damage()):
                return self.remove_state(state.id())
        return _RGSS.each(self.states(), _block_874)

    def make_action_times(self):

        def _block_875(r, p):
            rand < p
            r + 1
            return r
        return self.action_plus_set().inject(1, _block_875)

    def make_actions(self):
        self.clear_actions()
        if not _ruby_truthy(self.movable_is()):
            return
        self._actions = Array(self.make_action_times(), lambda: Game_Action(self))

    def make_speed(self):
        self._speed = self._actions.collect().min() or 0

    def current_action(self):
        return self._actions[0]

    def remove_current_action(self):
        return self._actions.shift()

    def force_action(self, skill_id, target_index):
        self.clear_actions()
        action = Game_Action(self, True)
        action.set_skill(skill_id)
        if _ruby_truthy(target_index == -2):
            action.target_index = self.last_target_index()
        elif _ruby_truthy(target_index == -1):
            action.decide_random_target()
        else:
            action.target_index = target_index
        return self._actions.push(action)

    def make_damage_value(self, user, item):
        value = item.damage().eval(user, self, g.game_variables)
        value *= self.item_element_rate(user, item)
        if _ruby_truthy(item.physical_is()):
            value *= self.pdr()
        if _ruby_truthy(item.magical_is()):
            value *= self.mdr()
        if _ruby_truthy(item.damage().recover_is()):
            value *= self.rec()
        if _ruby_truthy(self._result.critical()):
            value = self.apply_critical(value)
        value = self.apply_variance(value, item.damage().variance())
        value = self.apply_guard(value)
        return self._result.make_damage(int(value), item)

    def item_element_rate(self, user, item):
        if _ruby_truthy(item.damage().element_id() < 0):
            user.atk_elements().empty_is()
            return self.elements_max_rate(user.atk_elements())
        else:
            return self.element_rate(item.damage().element_id())

    def elements_max_rate(self, elements):
        return elements.inject(Array([0.0])).max()

    def apply_critical(self, damage):
        return damage * 2

    def apply_variance(self, damage, variance):
        amp = int(Array([abs(damage) * variance / 100, 0]).max())
        var = rand(amp + 1) + rand(amp + 1) - amp
        damage >= 0
        damage + var
        return damage - var

    def apply_guard(self, damage):
        return damage / (2 * self.grd() if _ruby_truthy(damage > 0 and self.guard_is()) else 1)

    def execute_damage(self, user):
        if _ruby_truthy(self._result.hp_damage() > 0):
            self.on_damage(self._result.hp_damage())
        self.hp -= self._result.hp_damage()
        self.mp -= self._result.mp_damage()
        user.hp += self._result.hp_drain()
        user.mp += self._result.mp_drain()

    def use_item(self, item):
        if _ruby_truthy(isinstance(item, RPG.Skill)):
            self.pay_skill_cost(item)
        if _ruby_truthy(isinstance(item, RPG.Item)):
            self.consume_item(item)

        def _block_876(effect):
            return self.item_global_effect_apply(effect)
        return _RGSS.each(item.effects(), _block_876)

    def consume_item(self, item):
        return g.game_party.consume_item(item)

    def item_global_effect_apply(self, effect):
        if _ruby_truthy(effect.code() == self.EFFECT_COMMON_EVENT):
            return g.game_temp.reserve_common_event(effect.data_id())

    def item_test(self, user, item):
        if _ruby_truthy(item.for_dead_friend_is() != self.dead_is()):
            return False
        if _ruby_truthy(g.game_party.in_battle()):
            return True
        if _ruby_truthy(item.for_opponent_is()):
            return True
        if _ruby_truthy((item.damage().recover_is() and item.damage().to_hp_is()) and self.hp() < self.mhp()):
            return True
        if _ruby_truthy((item.damage().recover_is() and item.damage().to_mp_is()) and self.mp() < self.mmp()):
            return True
        if _ruby_truthy(self.item_has_any_valid_effects_is(user, item)):
            return True
        return False

    def item_has_any_valid_effects_is(self, user, item):

        def _block_877(effect):
            return self.item_effect_test(user, item, effect)
        return item.effects().any_is(_block_877)

    def item_cnt(self, user, item):
        if not _ruby_truthy(item.physical_is()):
            return 0
        if not _ruby_truthy(self.opposite_is(user)):
            return 0
        return self.cnt()

    def item_mrf(self, user, item):
        if _ruby_truthy(item.magical_is()):
            return self.mrf()
        return 0

    def item_hit(self, user, item):
        rate = item.success_rate() * 0.01
        if _ruby_truthy(item.physical_is()):
            rate *= user.hit()
        return rate

    def item_eva(self, user, item):
        if _ruby_truthy(item.physical_is()):
            return self.eva()
        if _ruby_truthy(item.magical_is()):
            return self.mev()
        return 0

    def item_cri(self, user, item):
        item.damage().critical()
        return user.cri() * (1 - self.cev())

    def attack_apply(self, attacker):
        return self.item_apply(attacker, g.data_skills[attacker.attack_skill_id()])

    def item_apply(self, user, item):
        self._result.clear()
        self._result.used = self.item_test(user, item)
        self._result.missed = self._result.used() and rand >= self.item_hit(user, item)
        self._result.evaded = not self._result.missed() and rand < self.item_eva(user, item)
        if _ruby_truthy(self._result.hit_is()):
            if not _ruby_truthy(item.damage().none_is()):
                self._result.critical = rand < self.item_cri(user, item)
                self.make_damage_value(user, item)
                self.execute_damage(user)

            def _block_878(effect):
                return self.item_effect_apply(user, item, effect)
            _RGSS.each(item.effects(), _block_878)
            return self.item_user_effect(user, item)

    def item_effect_test(self, user, item, effect):
        if isinstance(effect.code(), self.EFFECT_RECOVER_HP):
            return (self.hp() < self.mhp() or effect.value1() < 0) or effect.value2() < 0
        elif isinstance(effect.code(), self.EFFECT_RECOVER_MP):
            return (self.mp() < self.mmp() or effect.value1() < 0) or effect.value2() < 0
        elif isinstance(effect.code(), self.EFFECT_ADD_STATE):
            return self.state_is(effect.data_id())
        elif isinstance(effect.code(), self.EFFECT_REMOVE_STATE):
            return self.state_is(effect.data_id())
        elif isinstance(effect.code(), self.EFFECT_ADD_BUFF):
            return self.buff_max_is(effect.data_id())
        elif isinstance(effect.code(), self.EFFECT_ADD_DEBUFF):
            return self.debuff_max_is(effect.data_id())
        elif isinstance(effect.code(), self.EFFECT_REMOVE_BUFF):
            return self.buff_is(effect.data_id())
        elif isinstance(effect.code(), self.EFFECT_REMOVE_DEBUFF):
            return self.debuff_is(effect.data_id())
        elif isinstance(effect.code(), self.EFFECT_LEARN_SKILL):
            return self.actor_is() and (not self.skills().include_is(g.data_skills[effect.data_id()]))
        else:
            pass

    def item_effect_apply(self, user, item, effect):
        method_table = Hash({self.EFFECT_RECOVER_HP: 'item_effect_recover_hp', self.EFFECT_RECOVER_MP: 'item_effect_recover_mp', self.EFFECT_GAIN_TP: 'item_effect_gain_tp', self.EFFECT_ADD_STATE: 'item_effect_add_state', self.EFFECT_REMOVE_STATE: 'item_effect_remove_state', self.EFFECT_ADD_BUFF: 'item_effect_add_buff', self.EFFECT_ADD_DEBUFF: 'item_effect_add_debuff', self.EFFECT_REMOVE_BUFF: 'item_effect_remove_buff', self.EFFECT_REMOVE_DEBUFF: 'item_effect_remove_debuff', self.EFFECT_SPECIAL: 'item_effect_special', self.EFFECT_GROW: 'item_effect_grow', self.EFFECT_LEARN_SKILL: 'item_effect_learn_skill', self.EFFECT_COMMON_EVENT: 'item_effect_common_event'})
        method_name = method_table[effect.code()]
        if _ruby_truthy(method_name):
            return self.send(method_name, user, item, effect)

    def item_effect_recover_hp(self, user, item, effect):
        value = (self.mhp() * effect.value1() + effect.value2()) * self.rec()
        if _ruby_truthy(isinstance(item, RPG.Item)):
            value *= user.pha()
        value = int(value)
        self._result.hp_damage -= value
        self._result.success = True
        self.hp += value

    def item_effect_recover_mp(self, user, item, effect):
        value = (self.mmp() * effect.value1() + effect.value2()) * self.rec()
        if _ruby_truthy(isinstance(item, RPG.Item)):
            value *= user.pha()
        value = int(value)
        self._result.mp_damage -= value
        if _ruby_truthy(value != 0):
            self._result.success = True
        self.mp += value

    def item_effect_gain_tp(self, user, item, effect):
        value = int(effect.value1())
        self._result.tp_damage -= value
        if _ruby_truthy(value != 0):
            self._result.success = True
        self.tp += value

    def item_effect_add_state(self, user, item, effect):
        if _ruby_truthy(item.damage().to_hp_is() and self._result.hp_damage() == 0):
            return
        if _ruby_truthy(effect.data_id() == 0):
            return self.item_effect_add_state_attack(user, item, effect)
        else:
            return self.item_effect_add_state_normal(user, item, effect)

    def item_effect_add_state_attack(self, user, item, effect):

        def _block_879(state_id):
            chance = effect.value1()
            chance *= self.state_rate(state_id)
            chance *= user.atk_states_rate(state_id)
            chance *= self.luk_effect_rate(user)
            if _ruby_truthy(rand < chance):
                self.add_state(state_id)
                self._result.success = True
        return _RGSS.each(user.atk_states(), _block_879)

    def item_effect_add_state_normal(self, user, item, effect):
        chance = effect.value1()
        if _ruby_truthy(self.opposite_is(user)):
            chance *= self.state_rate(effect.data_id())
        if _ruby_truthy(self.opposite_is(user)):
            chance *= self.luk_effect_rate(user)
        if _ruby_truthy(rand < chance):
            self.add_state(effect.data_id())
            self._result.success = True

    def item_effect_remove_state(self, user, item, effect):
        chance = effect.value1()
        if _ruby_truthy(rand < chance):
            self.remove_state(effect.data_id())
            self._result.success = True

    def item_effect_add_buff(self, user, item, effect):
        self.add_buff(effect.data_id(), effect.value1())
        self._result.success = True

    def item_effect_add_debuff(self, user, item, effect):
        chance = self.debuff_rate(effect.data_id()) * self.luk_effect_rate(user)
        if _ruby_truthy(rand < chance):
            self.add_debuff(effect.data_id(), effect.value1())
            self._result.success = True

    def item_effect_remove_buff(self, user, item, effect):
        if _ruby_truthy(self._buffs[effect.data_id()] > 0):
            self.remove_buff(effect.data_id())
        self._result.success = True

    def item_effect_remove_debuff(self, user, item, effect):
        if _ruby_truthy(self._buffs[effect.data_id()] < 0):
            self.remove_buff(effect.data_id())
        self._result.success = True

    def item_effect_special(self, user, item, effect):
        if isinstance(effect.data_id(), self.SPECIAL_EFFECT_ESCAPE):
            self.escape()
        self._result.success = True

    def item_effect_grow(self, user, item, effect):
        self.add_param(effect.data_id(), int(effect.value1()))
        self._result.success = True

    def item_effect_learn_skill(self, user, item, effect):
        if _ruby_truthy(self.actor_is()):
            self.learn_skill(effect.data_id())
        self._result.success = True

    def item_effect_common_event(self, user, item, effect):
        pass

    def item_user_effect(self, user, item):
        user.tp += item.tp_gain() * user.tcr()

    def luk_effect_rate(self, user):
        return Array([1.0 + (user.luk() - self.luk()) * 0.001, 0.0]).max()

    def opposite_is(self, battler):
        return self.actor_is() != battler.actor_is()

    def perform_map_damage_effect(self):
        pass

    def init_tp(self):
        self.tp = rand * 25

    def clear_tp(self):
        self.tp = 0

    def charge_tp_by_damage(self, damage_rate):
        self.tp += 50 * damage_rate * self.tcr()

    def regenerate_hp(self):
        damage = -int(self.mhp() * self.hrg())
        if _ruby_truthy(g.game_party.in_battle() and damage > 0):
            self.perform_map_damage_effect()
        self._result.hp_damage = Array([damage, self.max_slip_damage()]).min()
        self.hp -= self._result.hp_damage()

    def max_slip_damage(self):
        g.data_system.opt_slip_death()
        self.hp()
        return Array([self.hp() - 1, 0]).max()

    def regenerate_mp(self):
        self._result.mp_damage = -int(self.mmp() * self.mrg())
        self.mp -= self._result.mp_damage()

    def regenerate_tp(self):
        self.tp += 100 * self.trg()

    def regenerate_all(self):
        if _ruby_truthy(self.alive_is()):
            self.regenerate_hp()
            self.regenerate_mp()
            return self.regenerate_tp()

    def on_battle_start(self):
        if not _ruby_truthy(self.preserve_tp_is()):
            return self.init_tp()

    def on_action_end(self):
        self._result.clear()
        self.remove_states_auto(1)
        return self.remove_buffs_auto()

    def on_turn_end(self):
        self._result.clear()
        self.regenerate_all()
        self.update_state_turns()
        self.update_buff_turns()
        return self.remove_states_auto(2)

    def on_battle_end(self):
        self._result.clear()
        self.remove_battle_states()
        self.remove_all_buffs()
        self.clear_actions()
        if not _ruby_truthy(self.preserve_tp_is()):
            self.clear_tp()
        return self.appear()

    def on_damage(self, value):
        self.remove_states_by_damage()
        return self.charge_tp_by_damage(float(value) / self.mhp())
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
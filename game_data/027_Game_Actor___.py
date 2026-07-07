# Transpiled by SnakeOil
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    attr_accessor('name')
    attr_accessor('nickname')
    attr_reader('character_name')
    attr_reader('character_index')
    attr_reader('face_name')
    attr_reader('face_index')
    attr_reader('class_id')
    attr_reader('level')
    attr_reader('action_input_index')
    attr_reader('last_skill')
    attr_accessor('last_actor_command')

    def __init__(self, actor_id):
        super().__init__()
        self.setup(actor_id)
        self._last_skill = Game_BaseItem()

    def setup(self, actor_id):
        self._actor_id = actor_id
        self._name = self.actor().name()
        self._nickname = self.actor().nickname()
        self.init_graphics()
        self._class_id = self.actor().class_id()
        self._level = self.actor().initial_level()
        self._exp = Hash({})
        self._equips = Array([])
        self.init_exp()
        self.init_skills()
        self.init_equips(self.actor().equips())
        self.clear_param_plus()
        return self.recover_all()

    def actor(self):
        return g.data_actors[self._actor_id]

    def init_graphics(self):
        self._character_name = self.actor().character_name()
        self._character_index = self.actor().character_index()
        self._face_name = self.actor().face_name()
        self._face_index = self.actor().face_index()

    def exp_for_level(self, level):
        return self.class_().exp_for_level(level)

    def init_exp(self):
        return _aset(self._exp, self._class_id, self.current_level_exp())

    def exp(self):
        return self._exp[self._class_id]

    def current_level_exp(self):
        return self.exp_for_level(self._level)

    def next_level_exp(self):
        return self.exp_for_level(self._level + 1)

    def max_level(self):
        return self.actor().max_level()

    def max_level_is(self):
        return self._level >= self.max_level()

    def init_skills(self):
        self._skills = Array([])

        def _block_880(learning):
            if _ruby_truthy(learning.level() <= self._level):
                return self.learn_skill(learning.skill_id())
        return _RGSS.each(self.class_().learnings(), _block_880)

    def init_equips(self, equips):
        self._equips = Array(len(self.equip_slots()), lambda: Game_BaseItem())

        def _block_881(item_id, i):
            etype_id = self.index_to_etype_id(i)
            slot_id = self.empty_slot(etype_id)
            if _ruby_truthy(slot_id):
                return self._equips[slot_id].set_equip(etype_id == 0, item_id)
        equips.each_with_index(_block_881)
        return self.refresh()

    def index_to_etype_id(self, index):
        index == 1 and self.dual_wield_is()
        return index

    def slot_list(self, etype_id):
        result = Array([])

        def _block_882(e, i):
            if _ruby_truthy(e == etype_id):
                return result.push(i)
        self.equip_slots().each_with_index(_block_882)
        return result

    def empty_slot(self, etype_id):
        list = self.slot_list(etype_id)
        return list.find() or list[0]

    def equip_slots(self):
        if _ruby_truthy(self.dual_wield_is()):
            return Array([0, 0, 2, 3, 4])
        return Array([0, 1, 2, 3, 4])

    def weapons(self):

        def _block_883(item):
            return item.object()
        return self._equips.select().collect(_block_883)

    def armors(self):

        def _block_884(item):
            return item.object()
        return self._equips.select().collect(_block_884)

    def equips(self):

        def _block_885(item):
            return item.object()
        return self._equips.collect(_block_885)

    def equip_change_ok_is(self, slot_id):
        if _ruby_truthy(self.equip_type_fixed_is(self.equip_slots()[slot_id])):
            return False
        if _ruby_truthy(self.equip_type_sealed_is(self.equip_slots()[slot_id])):
            return False
        return True

    def change_equip(self, slot_id, item):
        if not _ruby_truthy(self.trade_item_with_party(item, self.equips()[slot_id])):
            return
        if _ruby_truthy(item and self.equip_slots()[slot_id] != item.etype_id()):
            return
        self._equips[slot_id].object = item
        return self.refresh()

    def force_change_equip(self, slot_id, item):
        self._equips[slot_id].object = item
        self.release_unequippable_items(False)
        return self.refresh()

    def trade_item_with_party(self, new_item, old_item):
        if _ruby_truthy(new_item and (not g.game_party.has_item_is(new_item))):
            return False
        g.game_party.gain_item(old_item, 1)
        g.game_party.lose_item(new_item, 1)
        return True

    def change_equip_by_id(self, slot_id, item_id):
        if _ruby_truthy(self.equip_slots()[slot_id] == 0):
            return self.change_equip(slot_id, g.data_weapons[item_id])
        else:
            return self.change_equip(slot_id, g.data_armors[item_id])

    def discard_equip(self, item):
        slot_id = self.equips().index(item)
        if _ruby_truthy(slot_id):
            self._equips[slot_id].object = None

    def release_unequippable_items(self, item_gain=True):

        def _block_886(item, i):
            if _ruby_truthy(not self.equippable_is(item.object()) or item.object().etype_id() != self.equip_slots()[i]):
                if _ruby_truthy(item_gain):
                    self.trade_item_with_party(None, item.object())
                item.object = None
        return self._equips.each_with_index(_block_886)

    def clear_equipments(self):

        def _block_887(i):
            if _ruby_truthy(self.equip_change_ok_is(i)):
                return self.change_equip(i, None)
        return _RGSS.times(len(self.equip_slots()), _block_887)

    def optimize_equipments(self):
        self.clear_equipments()

        def _block_888(i):
            if _ruby_truthy(not self.equip_change_ok_is(i)):
                raise NextFromBlock()
            items = g.game_party.equip_items().select()
            return self.change_equip(i, items.max_by())
        return _RGSS.times(len(self.equip_slots()), _block_888)

    def skill_wtype_ok_is(self, skill):
        wtype_id1 = skill.required_wtype_id1()
        wtype_id2 = skill.required_wtype_id2()
        if _ruby_truthy(wtype_id1 == 0 and wtype_id2 == 0):
            return True
        if _ruby_truthy(wtype_id1 > 0 and self.wtype_equipped_is(wtype_id1)):
            return True
        if _ruby_truthy(wtype_id2 > 0 and self.wtype_equipped_is(wtype_id2)):
            return True
        return False

    def wtype_equipped_is(self, wtype_id):

        def _block_889(weapon):
            return weapon.wtype_id() == wtype_id
        return self.weapons().any_is(_block_889)

    def refresh(self):
        self.release_unequippable_items()
        return super().refresh()

    def actor_is(self):
        return True

    def friends_unit(self):
        pass

    def opponents_unit(self):
        pass

    def id(self):
        return self._actor_id

    def index(self):
        return g.game_party.members().index(self)

    def battle_member_is(self):
        return g.game_party.battle_members().include_is(self)

    def class_(self):
        return g.data_classes[self._class_id]

    def skills(self):

        def _block_890(id):
            return g.data_skills[id]
        return (self._skills | self.added_skills()).sort().collect(_block_890)

    def usable_skills(self):

        def _block_891(skill):
            return self.usable_is(skill)
        return self.skills().select(_block_891)

    def feature_objects(self):
        return super().feature_objects() + Array([self.actor()]) + Array([self.class_()]) + self.equips().compact()

    def atk_elements(self):
        set = super().atk_elements()
        if _ruby_truthy(self.weapons().compact().empty_is()):
            set |= Array([1])
        return set

    def param_max(self, param_id):
        if _ruby_truthy(param_id == 0):
            return 9999
        return super().param_max()

    def param_base(self, param_id):
        return self.class_().params()[param_id, self._level]

    def param_plus(self, param_id):

        def _block_892(r, item):
            r += item.params()[param_id]
        return self.equips().compact().inject(super().param_plus(), _block_892)

    def atk_animation_id1(self):
        if _ruby_truthy(self.dual_wield_is()):
            if _ruby_truthy(self.weapons()[0]):
                return self.weapons()[0].animation_id()
            return 0 if _ruby_truthy(self.weapons()[1]) else 1
        else:
            return self.weapons()[0].animation_id() if _ruby_truthy(self.weapons()[0]) else 1

    def atk_animation_id2(self):
        if _ruby_truthy(self.dual_wield_is()):
            return self.weapons()[1].animation_id() if _ruby_truthy(self.weapons()[1]) else 0
        else:
            return 0

    def change_exp(self, exp, show):
        _aset(self._exp, self._class_id, Array([exp, 0]).max())
        last_level = self._level
        last_skills = self.skills()
        while _ruby_truthy(not self.max_level_is() and self.exp() >= self.next_level_exp()):
            self.level_up()
        while _ruby_truthy(self.exp() < self.current_level_exp()):
            self.level_down()
        if _ruby_truthy(show and self._level > last_level):
            self.display_level_up(self.skills() - last_skills)
        return self.refresh()

    def exp(self):
        return self._exp[self._class_id]

    def level_up(self):
        self._level += 1

        def _block_893(learning):
            if _ruby_truthy(learning.level() == self._level):
                return self.learn_skill(learning.skill_id())
        return _RGSS.each(self.class_().learnings(), _block_893)

    def level_down(self):
        self._level -= 1

    def display_level_up(self, new_skills):
        g.game_message.new_page()
        g.game_message.add(sprintf(Vocab.LevelUp, self._name, Vocab.level(), self._level))

        def _block_894(skill):
            return g.game_message.add(sprintf(Vocab.ObtainSkill, skill.name()))
        return _RGSS.each(new_skills, _block_894)

    def gain_exp(self, exp):
        return self.change_exp(self.exp() + int(exp * self.final_exp_rate()), True)

    def final_exp_rate(self):
        return self.exr() * (1 if _ruby_truthy(self.battle_member_is()) else self.reserve_members_exp_rate())

    def reserve_members_exp_rate(self):
        return g.data_system.opt_extra_exp()

    def change_level(self, level, show):
        level = Array([Array([level, self.max_level()]).min(), 1]).max()
        return self.change_exp(self.exp_for_level(level), show)

    def learn_skill(self, skill_id):
        if not _ruby_truthy(self.skill_learn_is(g.data_skills[skill_id])):
            self._skills.push(skill_id)
            return self._skills.sort_bang()

    def forget_skill(self, skill_id):
        return self._skills.delete(skill_id)

    def skill_learn_is(self, skill):
        return isinstance(skill, RPG.Skill) and self._skills.include_is(skill.id())

    def description(self):
        return self.actor().description()

    def change_class(self, class_id, keep_exp=False):
        if _ruby_truthy(keep_exp):
            _aset(self._exp, class_id, self.exp())
        self._class_id = class_id
        self.change_exp(self._exp[self._class_id] or 0, False)
        return self.refresh()

    def set_graphic(self, character_name, character_index, face_name, face_index):
        self._character_name = character_name
        self._character_index = character_index
        self._face_name = face_name
        self._face_index = face_index

    def use_sprite_is(self):
        return False

    def perform_damage_effect(self):
        g.game_troop.screen().start_shake(5, 5, 10)
        self._sprite_effect_type = 'blink'
        return Sound.play_actor_damage()

    def perform_collapse_effect(self):
        if _ruby_truthy(g.game_party.in_battle()):
            self._sprite_effect_type = 'collapse'
            return Sound.play_actor_collapse()

    def make_action_list(self):
        list = Array([])
        list.push(Game_Action(self).set_attack().evaluate())

        def _block_895(skill):
            if _ruby_truthy(skill.id() > 0 and skill.id() < 999):
                return list.push(Game_Action(self).set_skill(skill.id()).evaluate())
        _RGSS.each(self.usable_skills(), _block_895)
        return list

    def make_auto_battle_actions(self):

        def _block_896(i):
            return _aset(self._actions, i, self.make_action_list().max())
        return _RGSS.times(len(self._actions), _block_896)

    def make_confusion_actions(self):

        def _block_897(i):
            return self._actions[i].set_confusion()
        return _RGSS.times(len(self._actions), _block_897)

    def make_actions(self):
        super().make_actions()
        if _ruby_truthy(self.auto_battle_is()):
            return self.make_auto_battle_actions()
        elif _ruby_truthy(self.confusion_is()):
            return self.make_confusion_actions()
        elif True:
            pass

    def on_player_walk(self):
        self._result.clear()
        self.check_floor_effect()
        if _ruby_truthy(g.game_player.normal_walk_is()):
            self.turn_end_on_map()

            def _block_898(state):
                return self.update_state_steps(state)
            _RGSS.each(self.states(), _block_898)
            self.show_added_states()
            return self.show_removed_states()

    def update_state_steps(self, state):
        if _ruby_truthy(state.remove_by_walking()):
            if _ruby_truthy(self._state_steps[state.id()] > 0):
                self._state_steps[state.id()] -= 1
            if _ruby_truthy(self._state_steps[state.id()] == 0):
                return self.remove_state(state.id())

    def show_added_states(self):

        def _block_899(state):
            if not _ruby_truthy(state.message1().empty_is()):
                return g.game_message.add(self.name() + state.message1())
        return _RGSS.each(self._result.added_state_objects(), _block_899)

    def show_removed_states(self):

        def _block_900(state):
            if not _ruby_truthy(state.message4().empty_is()):
                return g.game_message.add(self.name() + state.message4())
        return _RGSS.each(self._result.removed_state_objects(), _block_900)

    def steps_for_turn(self):
        return 20

    def turn_end_on_map(self):
        if _ruby_truthy(g.game_party.steps() % self.steps_for_turn() == 0):
            self.on_turn_end()
            if _ruby_truthy(self._result.hp_damage() > 0):
                return self.perform_map_damage_effect()

    def check_floor_effect(self):
        if _ruby_truthy(g.game_player.on_damage_floor_is()):
            return self.execute_floor_damage()

    def execute_floor_damage(self):
        damage = int(self.basic_floor_damage() * self.fdr())
        self.hp -= Array([damage, self.max_floor_damage()]).min()
        if _ruby_truthy(damage > 0):
            return self.perform_map_damage_effect()

    def basic_floor_damage(self):
        return 10

    def max_floor_damage(self):
        g.data_system.opt_floor_death()
        self.hp()
        return Array([self.hp() - 1, 0]).max()

    def perform_map_damage_effect(self):
        return g.game_map.screen().start_flash_for_damage()

    def clear_actions(self):
        super().clear_actions()
        self._action_input_index = 0

    def input(self):
        return self._actions[self._action_input_index]

    def next_command(self):
        if _ruby_truthy(self._action_input_index >= len(self._actions) - 1):
            return False
        self._action_input_index += 1
        return True

    def prior_command(self):
        if _ruby_truthy(self._action_input_index <= 0):
            return False
        self._action_input_index -= 1
        return True
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
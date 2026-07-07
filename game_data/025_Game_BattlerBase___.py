# Transpiled by SnakeOil
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    FEATURE_ELEMENT_RATE = 11
    FEATURE_DEBUFF_RATE = 12
    FEATURE_STATE_RATE = 13
    FEATURE_STATE_RESIST = 14
    FEATURE_PARAM = 21
    FEATURE_XPARAM = 22
    FEATURE_SPARAM = 23
    FEATURE_ATK_ELEMENT = 31
    FEATURE_ATK_STATE = 32
    FEATURE_ATK_SPEED = 33
    FEATURE_ATK_TIMES = 34
    FEATURE_STYPE_ADD = 41
    FEATURE_STYPE_SEAL = 42
    FEATURE_SKILL_ADD = 43
    FEATURE_SKILL_SEAL = 44
    FEATURE_EQUIP_WTYPE = 51
    FEATURE_EQUIP_ATYPE = 52
    FEATURE_EQUIP_FIX = 53
    FEATURE_EQUIP_SEAL = 54
    FEATURE_SLOT_TYPE = 55
    FEATURE_ACTION_PLUS = 61
    FEATURE_SPECIAL_FLAG = 62
    FEATURE_COLLAPSE_TYPE = 63
    FEATURE_PARTY_ABILITY = 64
    FLAG_ID_AUTO_BATTLE = 0
    FLAG_ID_GUARD = 1
    FLAG_ID_SUBSTITUTE = 2
    FLAG_ID_PRESERVE_TP = 3
    ICON_BUFF_START = 64
    ICON_DEBUFF_START = 80
    attr_reader('hp')
    attr_reader('mp')
    attr_reader('tp')

    def mhp(self):
        return self.param(0)

    def mmp(self):
        return self.param(1)

    def atk(self):
        return self.param(2)

    def def_(self):
        return self.param(3)

    def mat(self):
        return self.param(4)

    def mdf(self):
        return self.param(5)

    def agi(self):
        return self.param(6)

    def luk(self):
        return self.param(7)

    def hit(self):
        return self.xparam(0)

    def eva(self):
        return self.xparam(1)

    def cri(self):
        return self.xparam(2)

    def cev(self):
        return self.xparam(3)

    def mev(self):
        return self.xparam(4)

    def mrf(self):
        return self.xparam(5)

    def cnt(self):
        return self.xparam(6)

    def hrg(self):
        return self.xparam(7)

    def mrg(self):
        return self.xparam(8)

    def trg(self):
        return self.xparam(9)

    def tgr(self):
        return self.sparam(0)

    def grd(self):
        return self.sparam(1)

    def rec(self):
        return self.sparam(2)

    def pha(self):
        return self.sparam(3)

    def mcr(self):
        return self.sparam(4)

    def tcr(self):
        return self.sparam(5)

    def pdr(self):
        return self.sparam(6)

    def mdr(self):
        return self.sparam(7)

    def fdr(self):
        return self.sparam(8)

    def exr(self):
        return self.sparam(9)

    def __init__(self):
        self._hp = self._mp = self._tp = 0
        self._hidden = False
        self.clear_param_plus()
        self.clear_states()
        self.clear_buffs()

    def clear_param_plus(self):
        self._param_plus = Array([0]) * 8

    def clear_states(self):
        self._states = Array([])
        self._state_turns = Hash({})
        self._state_steps = Hash({})

    def erase_state(self, state_id):
        self._states.delete(state_id)
        self._state_turns.delete(state_id)
        return self._state_steps.delete(state_id)

    def clear_buffs(self):
        self._buffs = Array(8, lambda: 0)
        self._buff_turns = Hash({})

    def state_is(self, state_id):
        return self._states.include_is(state_id)

    def death_state_is(self):
        return self.state_is(self.death_state_id())

    def death_state_id(self):
        return 1

    def states(self):

        def _block_853(id):
            return g.data_states[id]
        return self._states.collect(_block_853)

    def state_icons(self):
        icons = self.states().collect()
        icons.delete(0)
        return icons

    def buff_icons(self):
        icons = Array([])

        def _block_854(lv, i):
            return icons.push(self.buff_icon_index(lv, i))
        self._buffs.each_with_index(_block_854)
        icons.delete(0)
        return icons

    def buff_icon_index(self, buff_level, param_id):
        if _ruby_truthy(buff_level > 0):
            return self.ICON_BUFF_START + (buff_level - 1) * 8 + param_id
        elif _ruby_truthy(buff_level < 0):
            return self.ICON_DEBUFF_START + (-buff_level - 1) * 8 + param_id
        else:
            return 0

    def feature_objects(self):
        return self.states()

    def all_features(self):

        def _block_855(r, obj):
            return r + obj.features()
        return self.feature_objects().inject(Array([]), _block_855)

    def features(self, code):

        def _block_856(ft):
            return ft.code() == code
        return self.all_features().select(_block_856)

    def features_with_id(self, code, id):

        def _block_857(ft):
            return ft.code() == code and ft.data_id() == id
        return self.all_features().select(_block_857)

    def features_pi(self, code, id):

        def _block_858(r, ft):
            r *= ft.value()
        return self.features_with_id(code, id).inject(1.0, _block_858)

    def features_sum(self, code, id):

        def _block_859(r, ft):
            r += ft.value()
        return self.features_with_id(code, id).inject(0.0, _block_859)

    def features_sum_all(self, code):

        def _block_860(r, ft):
            r += ft.value()
        return self.features(code).inject(0.0, _block_860)

    def features_set(self, code):

        def _block_861(r, ft):
            r |= Array([ft.data_id()])
        return self.features(code).inject(Array([]), _block_861)

    def param_base(self, param_id):
        return 0

    def param_plus(self, param_id):
        return self._param_plus[param_id]

    def param_min(self, param_id):
        if _ruby_truthy(param_id == 1):
            return 0
        return 1

    def param_max(self, param_id):
        if _ruby_truthy(param_id == 0):
            return 999999
        if _ruby_truthy(param_id == 1):
            return 9999
        return 999

    def param_rate(self, param_id):
        return self.features_pi(self.FEATURE_PARAM, param_id)

    def param_buff_rate(self, param_id):
        return self._buffs[param_id] * 0.2 + 1.0

    def param(self, param_id):
        value = self.param_base(param_id) + self.param_plus(param_id)
        value *= self.param_rate(param_id) * self.param_buff_rate(param_id)
        return int(Array([Array([value, self.param_max(param_id)]).min(), self.param_min(param_id)]).max())

    def xparam(self, xparam_id):
        return self.features_sum(self.FEATURE_XPARAM, xparam_id)

    def sparam(self, sparam_id):
        return self.features_pi(self.FEATURE_SPARAM, sparam_id)

    def element_rate(self, element_id):
        return self.features_pi(self.FEATURE_ELEMENT_RATE, element_id)

    def debuff_rate(self, param_id):
        return self.features_pi(self.FEATURE_DEBUFF_RATE, param_id)

    def state_rate(self, state_id):
        return self.features_pi(self.FEATURE_STATE_RATE, state_id)

    def state_resist_set(self):
        return self.features_set(self.FEATURE_STATE_RESIST)

    def state_resist_is(self, state_id):
        return self.state_resist_set().include_is(state_id)

    def atk_elements(self):
        return self.features_set(self.FEATURE_ATK_ELEMENT)

    def atk_states(self):
        return self.features_set(self.FEATURE_ATK_STATE)

    def atk_states_rate(self, state_id):
        return self.features_sum(self.FEATURE_ATK_STATE, state_id)

    def atk_speed(self):
        return self.features_sum_all(self.FEATURE_ATK_SPEED)

    def atk_times_add(self):
        return Array([self.features_sum_all(self.FEATURE_ATK_TIMES), 0]).max()

    def added_skill_types(self):
        return self.features_set(self.FEATURE_STYPE_ADD)

    def skill_type_sealed_is(self, stype_id):
        return self.features_set(self.FEATURE_STYPE_SEAL).include_is(stype_id)

    def added_skills(self):
        return self.features_set(self.FEATURE_SKILL_ADD)

    def skill_sealed_is(self, skill_id):
        return self.features_set(self.FEATURE_SKILL_SEAL).include_is(skill_id)

    def equip_wtype_ok_is(self, wtype_id):
        return self.features_set(self.FEATURE_EQUIP_WTYPE).include_is(wtype_id)

    def equip_atype_ok_is(self, atype_id):
        return self.features_set(self.FEATURE_EQUIP_ATYPE).include_is(atype_id)

    def equip_type_fixed_is(self, etype_id):
        return self.features_set(self.FEATURE_EQUIP_FIX).include_is(etype_id)

    def equip_type_sealed_is(self, etype_id):
        return self.features_set(self.FEATURE_EQUIP_SEAL).include_is(etype_id)

    def slot_type(self):
        return self.features_set(self.FEATURE_SLOT_TYPE).max() or 0

    def dual_wield_is(self):
        return self.slot_type() == 1

    def action_plus_set(self):

        def _block_862(ft):
            return ft.value()
        return self.features(self.FEATURE_ACTION_PLUS).collect(_block_862)

    def special_flag(self, flag_id):

        def _block_863(ft):
            return ft.data_id() == flag_id
        return self.features(self.FEATURE_SPECIAL_FLAG).any_is(_block_863)

    def collapse_type(self):
        return self.features_set(self.FEATURE_COLLAPSE_TYPE).max() or 0

    def party_ability(self, ability_id):

        def _block_864(ft):
            return ft.data_id() == ability_id
        return self.features(self.FEATURE_PARTY_ABILITY).any_is(_block_864)

    def auto_battle_is(self):
        return self.special_flag(self.FLAG_ID_AUTO_BATTLE)

    def guard_is(self):
        return self.special_flag(self.FLAG_ID_GUARD) and self.movable_is()

    def substitute_is(self):
        return self.special_flag(self.FLAG_ID_SUBSTITUTE) and self.movable_is()

    def preserve_tp_is(self):
        return self.special_flag(self.FLAG_ID_PRESERVE_TP)

    def add_param(self, param_id, value):
        self._param_plus[param_id] += value
        return self.refresh()

    def set_hp(self, hp):
        self._hp = hp
        return self.refresh()

    def set_mp(self, mp):
        self._mp = mp
        return self.refresh()

    def change_hp(self, value, enable_death):
        if _ruby_truthy(not enable_death and self._hp + value <= 0):
            self.hp = 1
        else:
            self.hp += value

    def set_tp(self, tp):
        self._tp = Array([Array([tp, self.max_tp()]).min(), 0]).max()

    def max_tp(self):
        return 100

    def refresh(self):

        def _block_865(state_id):
            return self.erase_state(state_id)
        _RGSS.each(self.state_resist_set(), _block_865)
        self._hp = Array([Array([self._hp, self.mhp()]).min(), 0]).max()
        self._mp = Array([Array([self._mp, self.mmp()]).min(), 0]).max()
        self._hp == 0
        self.add_state(self.death_state_id())
        return self.remove_state(self.death_state_id())

    def recover_all(self):
        self.clear_states()
        self._hp = self.mhp()
        self._mp = self.mmp()

    def hp_rate(self):
        return float(self._hp) / self.mhp()

    def mp_rate(self):
        self.mmp() > 0
        return float(self._mp) / self.mmp()

    def tp_rate(self):
        return float(self._tp) / 100

    def hide(self):
        self._hidden = True

    def appear(self):
        self._hidden = False

    def hidden_is(self):
        return self._hidden

    def exist_is(self):
        return self.hidden_is()

    def dead_is(self):
        return self.exist_is() and self.death_state_is()

    def alive_is(self):
        return self.exist_is() and (not self.death_state_is())

    def normal_is(self):
        return self.exist_is() and self.restriction() == 0

    def inputable_is(self):
        return self.normal_is() and (not self.auto_battle_is())

    def movable_is(self):
        return self.exist_is() and self.restriction() < 4

    def confusion_is(self):
        return (self.exist_is() and self.restriction() >= 1) and self.restriction() <= 3

    def confusion_level(self):
        self.confusion_is()
        return self.restriction()

    def actor_is(self):
        return False

    def enemy_is(self):
        return False

    def sort_states(self):
        self._states = self._states.sort_by()

    def restriction(self):
        return self.states().collect().push(0).max()

    def most_important_state_text(self):

        def _block_866(state):
            if not _ruby_truthy(state.message3().empty_is()):
                return state.message3()
        _RGSS.each(self.states(), _block_866)
        return RubyString('')

    def skill_wtype_ok_is(self, skill):
        return True

    def skill_mp_cost(self, skill):
        return int(skill.mp_cost() * self.mcr())

    def skill_tp_cost(self, skill):
        return skill.tp_cost()

    def skill_cost_payable_is(self, skill):
        return self.tp() >= self.skill_tp_cost(skill) and self.mp() >= self.skill_mp_cost(skill)

    def pay_skill_cost(self, skill):
        self.mp -= self.skill_mp_cost(skill)
        self.tp -= self.skill_tp_cost(skill)

    def occasion_ok_is(self, item):
        g.game_party.in_battle()
        item.battle_ok_is()
        return item.menu_ok_is()

    def usable_item_conditions_met_is(self, item):
        return self.movable_is() and self.occasion_ok_is(item)

    def skill_conditions_met_is(self, skill):
        return (((self.usable_item_conditions_met_is(skill) and self.skill_wtype_ok_is(skill)) and self.skill_cost_payable_is(skill)) and (not self.skill_sealed_is(skill.id()))) and (not self.skill_type_sealed_is(skill.stype_id()))

    def item_conditions_met_is(self, item):
        return self.usable_item_conditions_met_is(item) and g.game_party.has_item_is(item)

    def usable_is(self, item):
        if _ruby_truthy(isinstance(item, RPG.Skill)):
            return self.skill_conditions_met_is(item)
        if _ruby_truthy(isinstance(item, RPG.Item)):
            return self.item_conditions_met_is(item)
        return False

    def equippable_is(self, item):
        if not _ruby_truthy(isinstance(item, RPG.EquipItem)):
            return False
        if _ruby_truthy(self.equip_type_sealed_is(item.etype_id())):
            return False
        if _ruby_truthy(isinstance(item, RPG.Weapon)):
            return self.equip_wtype_ok_is(item.wtype_id())
        if _ruby_truthy(isinstance(item, RPG.Armor)):
            return self.equip_atype_ok_is(item.atype_id())
        return False

    def attack_skill_id(self):
        return 1

    def guard_skill_id(self):
        return 2

    def attack_usable_is(self):
        return self.usable_is(g.data_skills[self.attack_skill_id()])

    def guard_usable_is(self):
        return self.usable_is(g.data_skills[self.guard_skill_id()])
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
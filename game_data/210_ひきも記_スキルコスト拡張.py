# Transpiled by SnakeOil
if not _ruby_truthy(g.tmscripts):
    g.tmscripts = Hash({})
_aset(g.tmscripts, RubyString('skcost'), True)
_base_RPG__Skill = globals().get('RPG__Skill', RubyObject)

class RPG__Skill(_base_RPG__Skill):

    def item_cost(self):
        RE_MATCH('<消費アイテム\\\\s*(\\\\d+)\\\\s*>', self._note)
        return int(g.group_1)

    def hp_cost(self):
        RE_MATCH('<消費(?:ＨＰ|HP)\\\\s*(\\\\d+)\\\\s*>', self._note)
        return int(g.group_1)

    def gold_cost(self):
        RE_MATCH('<消費金額\\\\s*(\\\\d+)\\\\s*>', self._note)
        return int(g.group_1)

    def gold_cost_rate(self):
        RE_MATCH('<消費金額\\\\s*(\\\\d+)\\\\%\\\\s*>', self._note)
        return int(g.group_1)

    def hp_cost_rate(self):
        RE_MATCH('<消費(?:ＨＰ|HP)\\\\s*(\\\\d+)\\\\%\\\\s*>', self._note)
        return int(g.group_1)

    def mhp_cost_rate(self):
        RE_MATCH('<消費最大(?:ＨＰ|HP)\\\\s*(\\\\d+)\\\\%\\\\s*>', self._note)
        return int(g.group_1)

    def mp_cost_rate(self):
        RE_MATCH('<消費(?:ＭＰ|HP)\\\\s*(\\\\d+)\\\\%\\\\s*>', self._note)
        return int(g.group_1)

    def mmp_cost_rate(self):
        RE_MATCH('<消費最大(?:ＭＰ|MP)\\\\s*(\\\\d+)\\\\%\\\\s*>', self._note)
        return int(g.group_1)

    def tp_cost_rate(self):
        RE_MATCH('<消費(?:ＴＰ|TP)\\\\s*(\\\\d+)\\\\%\\\\s*>', self._note)
        return int(g.group_1)
RPG__Skill = _reopen_class(RPG__Skill, _base_RPG__Skill)
_register_scoped(['RPG', 'Skill'], RPG__Skill)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def skill_hp_cost(self, skill):
        if _ruby_truthy(skill.mhp_cost_rate() > 0):
            return Array([self.mhp() * skill.mhp_cost_rate() / 100, 1]).max()
        elif _ruby_truthy(skill.hp_cost_rate() > 0):
            return Array([self.hp() * skill.hp_cost_rate() / 100, 1]).max()
        else:
            return skill.hp_cost()
    tmskcost_game_battlerbase_skill_mp_cost = locals().get('skill_mp_cost') or getattr(_base_Game_BattlerBase, 'skill_mp_cost', None)

    def skill_mp_cost(self, skill):
        if _ruby_truthy(skill.mmp_cost_rate() > 0):
            return Array([self.mmp() * skill.mmp_cost_rate() / 100, 1]).max()
        elif _ruby_truthy(skill.mp_cost_rate() > 0):
            return Array([self.mp() * skill.mp_cost_rate() / 100, 1]).max()
        else:
            return self.tmskcost_game_battlerbase_skill_mp_cost(skill)
    tmskcost_game_battlerbase_skill_tp_cost = locals().get('skill_tp_cost') or getattr(_base_Game_BattlerBase, 'skill_tp_cost', None)

    def skill_tp_cost(self, skill):
        if _ruby_truthy(skill.tp_cost_rate() > 0):
            return Array([self.tp() * skill.tp_cost_rate() / 100, 1]).max()
        else:
            return self.tmskcost_game_battlerbase_skill_tp_cost(skill)

    def skill_gold_cost(self, skill):
        result = skill.gold_cost()
        if _ruby_truthy(skill.gold_cost_rate() > 0):
            result += Array([g.game_party.gold() * skill.gold_cost_rate() / 100, 1]).max()
        return result
    tmskcost_game_battlerbase_skill_cost_payable_is = locals().get('skill_cost_payable_is') or getattr(_base_Game_BattlerBase, 'skill_cost_payable_is', None)

    def skill_cost_payable_is(self, skill):
        return self.tmskcost_game_battlerbase_skill_cost_payable_is(skill) and self._hp > self.skill_hp_cost(skill)
    tmskcost_game_battlerbase_pay_skill_cost = locals().get('pay_skill_cost') or getattr(_base_Game_BattlerBase, 'pay_skill_cost', None)

    def pay_skill_cost(self, skill):
        self.tmskcost_game_battlerbase_pay_skill_cost(skill)
        self.hp -= self.skill_hp_cost(skill)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Actor = globals().get('Game_Actor', RubyObject)

class Game_Actor(_base_Game_Actor):
    tmskcost_game_actor_skill_cost_payable_is = locals().get('skill_cost_payable_is') or getattr(_base_Game_Actor, 'skill_cost_payable_is', None)

    def skill_cost_payable_is(self, skill):
        item = g.data_items[skill.item_cost()]
        return (self.tmskcost_game_actor_skill_cost_payable_is(skill) and (not item or g.game_party.has_item_is(item))) and g.game_party.gold() >= self.skill_gold_cost(skill)
    tmskcost_game_actor_pay_skill_cost = locals().get('pay_skill_cost') or getattr(_base_Game_Actor, 'pay_skill_cost', None)

    def pay_skill_cost(self, skill):
        self.tmskcost_game_actor_pay_skill_cost(skill)
        item = g.data_items[skill.item_cost()]
        if _ruby_truthy(item):
            g.game_party.lose_item(item, 1)
        return g.game_party.lose_gold(self.skill_gold_cost(skill))
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Window_SkillList = globals().get('Window_SkillList', RubyObject)

class Window_SkillList(_base_Window_SkillList):
    tmskcost_window_skilllist_draw_skill_cost = locals().get('draw_skill_cost') or getattr(_base_Window_SkillList, 'draw_skill_cost', None)

    def draw_skill_cost(self, rect, skill):
        if _ruby_truthy(self._actor.skill_tp_cost(skill) > 0 or self._actor.skill_mp_cost(skill) > 0):
            return self.tmskcost_window_skilllist_draw_skill_cost(rect, skill)
        elif _ruby_truthy(self._actor.skill_hp_cost(skill) > 0):
            self.change_color(self.hp_gauge_color2(), self.enable_is(skill))
            return self.draw_text(rect, self._actor.skill_hp_cost(skill), 2)
        elif True:
            pass
Window_SkillList = _reopen_class(Window_SkillList, _base_Window_SkillList)
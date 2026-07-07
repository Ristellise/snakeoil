# Transpiled by SnakeOil
_base_RPG__Skill = globals().get('RPG__Skill', RPG__UsableItem)

class RPG__Skill(_base_RPG__Skill):
    COOL_TIME = '<クールタイム:(\\\\d+)>'

    def cool_time(self):
        if _ruby_truthy(self._cool_time != None):
            return self._cool_time
        self._cool_time = int(g.group_1) + 1 if _ruby_truthy(RE_MATCH(self.note(), self.COOL_TIME)) else False
RPG__Skill = _reopen_class(RPG__Skill, _base_RPG__Skill)
_register_scoped(['RPG', 'Skill'], RPG__Skill)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    cool_time_battle_end = locals().get('battle_end') or getattr(_base_BattleManager, 'battle_end', None)

    @_classmethod
    def battle_end(self, result):
        g.game_temp.cool_time_variables_initialize()
        return self.cool_time_battle_end(result)
    cool_time_turn_end = locals().get('turn_end') or getattr(_base_BattleManager, 'turn_end', None)

    @_classmethod
    def turn_end(self):
        g.game_temp.loss_cool_time()
        return self.cool_time_turn_end()
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('cool_time')
    cool_time_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.cool_time_initialize()
        self.cool_time_variables_initialize()

    def cool_time_variables_initialize(self):
        self._cool_time = Hash.new(block=lambda h, k: _aset(h, k, Hash(0)))

    def loss_cool_time(self, n=1):

        def _block_1428(k, v):

            def _block_1429(key):
                v[key] -= n
            return _RGSS.each(v.keys(), _block_1429)
        return _RGSS.each(self._cool_time, _block_1428)

    def actor_loss_cool_time(self, n=1):

        def _block_1430(k, v):
            if _ruby_truthy(k.actor_is()):

                def _block_1431(key):
                    v[key] -= n
                return _RGSS.each(v.keys(), _block_1431)
        return _RGSS.each(self._cool_time, _block_1430)

    def enemy_loss_cool_time(self, n=1):

        def _block_1432(k, v):
            if _ruby_truthy(k.enemy_is()):

                def _block_1433(key):
                    v[key] -= n
                return _RGSS.each(v.keys(), _block_1433)
        return _RGSS.each(self._cool_time, _block_1432)
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    cool_time_skill_conditions_met_is = locals().get('skill_conditions_met_is') or getattr(_base_Game_BattlerBase, 'skill_conditions_met_is', None)

    def skill_conditions_met_is(self, skill):
        if _ruby_truthy(self.skill_cooling_is(skill)):
            return False
        return self.cool_time_skill_conditions_met_is(skill)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def cool_time(self):
        return g.game_temp.cool_time()[self]

    def skill_cooling_is(self, skill):
        return skill.cool_time() and self.cool_time()[skill.id()] > 0
    cool_time_use_item = locals().get('use_item') or getattr(_base_Game_Battler, 'use_item', None)

    def use_item(self, item):
        self.count_cool_time(item)
        return self.cool_time_use_item(item)

    def count_cool_time(self, skill):
        if _ruby_truthy(not (g.game_party.in_battle() and RPG.Skill == skill)):
            return
        if _ruby_truthy(not skill.cool_time()):
            return
        return _aset(g.game_temp.cool_time()[self], skill.id(), skill.cool_time())
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Window_BattleSkill = globals().get('Window_BattleSkill', Window_SkillList)

class Window_BattleSkill(_base_Window_BattleSkill):
    cool_time_draw_skill_cost = locals().get('draw_skill_cost') or getattr(_base_Window_BattleSkill, 'draw_skill_cost', None)

    def draw_skill_cost(self, rect, skill):
        if _ruby_truthy(self._actor.skill_cooling_is(skill)):
            return self.draw_cool_time(rect, skill)
        return self.cool_time_draw_skill_cost(rect, skill)

    def draw_cool_time(self, rect, skill):
        self.change_color(self.text_color(27), False)
        return self.draw_text(rect, RubyString(f'CT{self._actor.cool_time()[skill.id()]}'), 2)
Window_BattleSkill = _reopen_class(Window_BattleSkill, _base_Window_BattleSkill)
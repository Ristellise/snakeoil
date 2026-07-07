# Transpiled by SnakeOil
GOSS_PASSIVE_ID = 16
GOSS_PASSIVE_FLAG = False
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    goss_feature_objects = locals().get('feature_objects') or getattr(_base_Game_Actor, 'feature_objects', None)

    def feature_objects(self):
        all = self.goss_feature_objects()
        if _ruby_truthy(self._avoid_nest == True):
            return all
        self._avoid_nest = True
        for skill in self.skills():
            if _ruby_truthy(skill.damage().element_id() == GOSS_PASSIVE_ID):
                all += Array([g.data_classes[skill.speed()]])
        self._avoid_nest = False
        return all
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Window_BattleSkill = globals().get('Window_BattleSkill', Window_SkillList)

class Window_BattleSkill(_base_Window_BattleSkill):

    def include_is(self, item):
        if _ruby_truthy(item.damage().element_id() == GOSS_PASSIVE_ID):
            return GOSS_PASSIVE_FLAG
        else:
            return super().include_is(item)
Window_BattleSkill = _reopen_class(Window_BattleSkill, _base_Window_BattleSkill)
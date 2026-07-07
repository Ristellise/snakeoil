# Transpiled by SnakeOil
_base_ATTACK_CHANGE = globals().get('ATTACK_CHANGE', RubyObject)

class ATTACK_CHANGE(_base_ATTACK_CHANGE):
    WORD1 = RubyString('攻撃ID変更')
    WORD2 = RubyString('攻撃ID優先度変更')
ATTACK_CHANGE = _reopen_class(ATTACK_CHANGE, _base_ATTACK_CHANGE)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    command_attack_attack_change = locals().get('command_attack') or getattr(_base_Scene_Battle, 'command_attack', None)

    def command_attack(self):
        if _ruby_truthy(g.data_skills[BattleManager.actor().attack_skill_id()].need_selection_is()):
            return self.command_attack_attack_change()
        BattleManager.actor().input().set_attack()
        return self.next_command()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    attack_skill_id_attack_change = locals().get('attack_skill_id') or getattr(_base_Game_BattlerBase, 'attack_skill_id', None)

    def attack_skill_id(self):
        data = Array([])

        def _block_1538(f):
            if _ruby_truthy(f.new_attack_skill_id() != 0):
                return data.push(f.new_attack_skill_id())
        _RGSS.each(self.feature_objects(), _block_1538)
        if _ruby_truthy(data.empty_is()):
            return self.attack_skill_id_attack_change()
        data.uniq_bang()
        data.sort_bang()
        number = 0

        def _block_1539(d):
            if _ruby_truthy(number <= g.data_skills[d].attack_skill_priority()):
                number = g.data_skills[d].attack_skill_priority()
        _RGSS.each(data, _block_1539)

        def _block_1540(d):
            return g.data_skills[d].attack_skill_priority() != number
        data.reject_bang(_block_1540)
        return data.pop()
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def new_attack_skill_id(self):
        if _ruby_truthy(self._new_attack_skill_id != None):
            return self._new_attack_skill_id
        memo = self.note().scan('<#{ATTACK_CHANGE::WORD1}[：:](\\\\S+)>').flatten()
        self._new_attack_skill_id = int(memo[0]) if _ruby_truthy(memo != None and (not memo.empty_is())) else 0
        return self._new_attack_skill_id
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__Skill = globals().get('RPG__Skill', RPG__UsableItem)

class RPG__Skill(_base_RPG__Skill):

    def attack_skill_priority(self):
        if _ruby_truthy(self._attack_skill_priority != None):
            return self._attack_skill_priority
        memo = self.note().scan('<#{ATTACK_CHANGE::WORD2}[：:](\\\\S+)>').flatten()
        self._attack_skill_priority = int(memo[0]) if _ruby_truthy(memo != None and (not memo.empty_is())) else 0
        return self._attack_skill_priority
RPG__Skill = _reopen_class(RPG__Skill, _base_RPG__Skill)
_register_scoped(['RPG', 'Skill'], RPG__Skill)
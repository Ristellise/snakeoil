# Transpiled by SnakeOil
_base_BLUE_MAGIC = globals().get('BLUE_MAGIC', RubyObject)

class BLUE_MAGIC(_base_BLUE_MAGIC):
    WORD1 = RubyString('ラーニング可能タイプ')
    WORD2 = RubyString('ラーニング基本成功率')
    WORD3 = RubyString('ラーニング形式')
    WORD4 = RubyString('スキルラーニングタイプ')
    WORD5 = RubyString('ラーニング成功率')
    WORD6 = RubyString('ラーニング条件')
    WORD7 = RubyString('味方からもラーニング')
    DEATH = False
    SE_NAME = RubyString('Skill2')
    SE_VOLUME = 80
    SE_PITCH = 100
    TEXT = RubyString('%sは%sをラーニング！')
BLUE_MAGIC = _reopen_class(BLUE_MAGIC, _base_BLUE_MAGIC)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def learning_condition_ok_is(self, item):
        data = item.learning_condition()
        if _ruby_truthy(data.empty_is()):
            return True

        def _block_1591(d):
            if d[0] in range(0, 7 + 1):
                if _ruby_truthy(not self.learning_condition_check(Array([self.param(d[0]), d[1], d[2]]))):
                    return False
            elif d[0] == 8:
                if _ruby_truthy(not self.learning_condition_check(Array([self.hp(), d[1], d[2]]))):
                    return False
            elif d[0] == 9:
                if _ruby_truthy(not self.learning_condition_check(Array([self.mp(), d[1], d[2]]))):
                    return False
            elif d[0] == 10:
                if _ruby_truthy(not self.learning_condition_check(Array([self.tp(), d[1], d[2]]))):
                    return False
            elif d[0] == 11:
                if _ruby_truthy(not self.learning_condition_check(Array([self.level(), d[1], d[2]]))):
                    return False
            elif d[0] == 12:
                if _ruby_truthy(not self.learning_condition_check(Array([self.id(), d[1], d[2]]))):
                    return False
            elif d[0] == 13:
                if _ruby_truthy(not self.learning_condition_check(Array([self.class_id(), d[1], d[2]]))):
                    return False
            elif d[0] == 14:
                if _ruby_truthy(not self.learning_condition_check(Array([g.game_switches[d[1]], d[2]]))):
                    return False
            elif d[0] == 15:
                if _ruby_truthy(not self.learning_condition_check(Array([g.game_variables[d[1]], d[2], d[3]]))):
                    return False
            elif d[0] == 16:
                if _ruby_truthy(not self.learning_condition_check(Array([self.state_is(d[1]), d[2]]))):
                    return False
            elif d[0] == 17:
                if _ruby_truthy(not self.learning_condition_check(Array([self.skill_learn_is(g.data_skills[d[1]]), d[2]]))):
                    return False
            elif d[0] == 18:
                if _ruby_truthy(not self.learning_condition_check(Array([int(self.hp_rate() * 100), d[1], d[2]]))):
                    return False
            elif d[0] == 19:
                if _ruby_truthy(not self.learning_condition_check(Array([int(self.mp_rate() * 100), d[1], d[2]]))):
                    return False
            elif d[0] == 20:
                if _ruby_truthy(not self.learning_condition_check(Array([int(self.tp_rate() * 100), d[1], d[2]]))):
                    return False
        _RGSS.each(data, _block_1591)
        return True

    def learning_condition_check(self, condition_data):
        if _ruby_truthy(len(condition_data) == 2):
            return condition_data[0] == condition_data[1]
        elif _ruby_truthy(len(condition_data) == 3):
            if condition_data[1] == RubyString('=='):
                return condition_data[0] == condition_data[2]
            elif condition_data[1] == RubyString('>='):
                return condition_data[0] >= condition_data[2]
            elif condition_data[1] == RubyString('<='):
                return condition_data[0] <= condition_data[2]
            elif condition_data[1] == RubyString('>'):
                return condition_data[0] > condition_data[2]
            elif condition_data[1] == RubyString('<'):
                return condition_data[0] < condition_data[2]
            elif condition_data[1] == RubyString('!='):
                return condition_data[0] != condition_data[2]
        elif True:
            pass
        return False

    def blue_magic_learn_rate(self, type):
        rate_data = 0

        def _block_1592(f):
            if _ruby_truthy(f.blue_magic_learn_rate()[type] == None):
                raise NextFromBlock()
            rate_data += f.blue_magic_learn_rate()[type]
        _RGSS.each(self.feature_objects(), _block_1592)
        return rate_data

    def blue_magic_learn_check(self, l_case, item):
        if _ruby_truthy(not BLUE_MAGIC.DEATH and self.dead_is()):
            return False
        if not _ruby_truthy(isinstance(item, RPG.Skill)):
            return False
        if not _ruby_truthy(l_case == item.blue_magic_learn_case()):
            return False
        if _ruby_truthy(not self.actor_is()):
            return False
        if _ruby_truthy(self._skills.include_is(item.id())):
            return False
        l_type = item.blue_magic_skill_learn_type()
        flag = False

        def _block_1593(f):
            if _ruby_truthy(f.blue_magic_learn_type().include_is(l_type)):
                flag = True
        _RGSS.each(self.feature_objects(), _block_1593)
        if _ruby_truthy(not flag):
            return False
        rate1 = float(self.blue_magic_learn_rate(l_type))
        rate2 = float(item.blue_magic_skill_learn_rate())
        rate = rate1 * rate2 / 10000
        if _ruby_truthy(rate <= rand):
            return False
        return self.learning_condition_ok_is(item)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):

    def display_learn_blue_magic(self, target, item):
        RPG.SE(BLUE_MAGIC.SE_NAME, BLUE_MAGIC.SE_VOLUME, BLUE_MAGIC.SE_PITCH).play()
        fmt = BLUE_MAGIC.TEXT
        _aset(g.game_variables, 223, item.name())
        self.add_text(sprintf(fmt, target.name(), item.name()))
        self.wait()
        self.wait()
        return self.back_one()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    use_item_blue_magic = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        item = self._subject.current_action().item()
        flag = self._subject.actor_is() and isinstance(item, RPG.Skill)
        self.use_item_blue_magic()
        if _ruby_truthy(flag and (not item.blue_magic_ptm_learn())):
            return
        if _ruby_truthy(len(g.game_party.all_members()) == 0):
            return

        def _block_1594(actor):
            return self.blue_magic_learn_execute(actor, 1, item)
        return _RGSS.each(g.game_party.all_members(), _block_1594)
    invoke_item_blue_magic = locals().get('invoke_item') or getattr(_base_Scene_Battle, 'invoke_item', None)

    def invoke_item(self, target, item):
        flag = self._subject.actor_is() and isinstance(item, RPG.Skill)
        self.invoke_item_blue_magic(target, item)
        if _ruby_truthy(flag and (not item.blue_magic_ptm_learn())):
            return
        return self.blue_magic_learn_execute(target, 2, item)
    apply_item_effects_blue_magic = locals().get('apply_item_effects') or getattr(_base_Scene_Battle, 'apply_item_effects', None)

    def apply_item_effects(self, target, item):
        flag = self._subject.actor_is() and isinstance(item, RPG.Skill)
        self.apply_item_effects_blue_magic(target, item)
        if _ruby_truthy(flag and (not item.blue_magic_ptm_learn())):
            return
        if _ruby_truthy(target.result().success()):
            return self.blue_magic_learn_execute(target, 3, item)

    def blue_magic_learn_execute(self, actor, l_case, item):
        learning_result = actor.blue_magic_learn_check(l_case, item)
        if _ruby_truthy(learning_result):
            _aset(g.game_variables, 225, 6)
            actor.learn_skill(item.id())
            return self._log_window.display_learn_blue_magic(actor, item)
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def blue_magic_learn_type(self):
        if _ruby_truthy(self._blue_magic_learn_type != None):
            return self._blue_magic_learn_type
        self._blue_magic_learn_type = Array([])
        memo = self.note().scan('<#{BLUE_MAGIC::WORD1}[：:](\\\\S+)>').flatten()
        if _ruby_truthy(memo != None and (not memo.empty_is())):
            data = str(memo[0])
            data = data.split('\\\\s*,\\\\s*')

            def _block_1595(i):
                return self._blue_magic_learn_type.push(int(i))
            _RGSS.each(data, _block_1595)
        return self._blue_magic_learn_type

    def blue_magic_learn_rate(self):
        if _ruby_truthy(self._blue_magic_learn_rate != None):
            self._blue_magic_learn_rate
        self._blue_magic_learn_rate = Hash({})

        def _block_1596(l):
            memo = l.scan('<#{BLUE_MAGIC::WORD2}[：:](\\\\S+)>').flatten()
            if _ruby_truthy(memo != None and (not memo.empty_is())):
                data = str(memo[0])
                data = data.split('\\\\s*,\\\\s*')
                if _ruby_truthy(len(data) == 2):
                    if _ruby_truthy(self._blue_magic_learn_rate[int(data[0])] == None):
                        _aset(self._blue_magic_learn_rate, int(data[0]), 0)
                    self._blue_magic_learn_rate[int(data[0])] += int(data[1])
        self.note().each_line(_block_1596)
        return self._blue_magic_learn_rate
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__Skill = globals().get('RPG__Skill', RPG__UsableItem)

class RPG__Skill(_base_RPG__Skill):

    def blue_magic_learn_case(self):
        if _ruby_truthy(self._blue_magic_learn_case != None):
            return self._blue_magic_learn_case
        memo = self.note().scan('<#{BLUE_MAGIC::WORD3}[：:](\\\\S+)>').flatten()
        self._blue_magic_learn_case = int(memo[0]) if _ruby_truthy(memo != None and (not memo.empty_is())) else 0
        return self._blue_magic_learn_case

    def blue_magic_skill_learn_type(self):
        if _ruby_truthy(self._blue_magic_skill_learn_type != None):
            return self._blue_magic_skill_learn_type
        memo = self.note().scan('<#{BLUE_MAGIC::WORD4}[：:](\\\\S+)>').flatten()
        self._blue_magic_skill_learn_type = int(memo[0]) if _ruby_truthy(memo != None and (not memo.empty_is())) else 0
        return self._blue_magic_skill_learn_type

    def blue_magic_skill_learn_rate(self):
        if _ruby_truthy(self._blue_magic_skill_learn_rate != None):
            return self._blue_magic_skill_learn_rate
        memo = self.note().scan('<#{BLUE_MAGIC::WORD5}[：:](\\\\S+)>').flatten()
        self._blue_magic_skill_learn_rate = int(memo[0]) if _ruby_truthy(memo != None and (not memo.empty_is())) else 100
        return self._blue_magic_skill_learn_rate

    def learning_condition(self):
        if _ruby_truthy(self._learning_condition != None):
            return self._learning_condition
        self._learning_condition = Array([])

        def _block_1597(l):
            memo = l.scan('<#{BLUE_MAGIC::WORD6}[：:](\\\\S+)>').flatten()
            if _ruby_truthy(memo != None and (not memo.empty_is())):
                data = str(memo[0])
                data = data.split('\\\\s*,\\\\s*')
                if str(data[0]) == RubyString('MHP'):
                    array = Array([0, data[1], int(data[2])])
                elif str(data[0]) == RubyString('MMP'):
                    array = Array([1, data[1], int(data[2])])
                elif str(data[0]) == RubyString('ATK'):
                    array = Array([2, data[1], int(data[2])])
                elif str(data[0]) == RubyString('DEF'):
                    array = Array([3, data[1], int(data[2])])
                elif str(data[0]) == RubyString('MAT'):
                    array = Array([4, data[1], int(data[2])])
                elif str(data[0]) == RubyString('MDF'):
                    array = Array([5, data[1], int(data[2])])
                elif str(data[0]) == RubyString('AGI'):
                    array = Array([6, data[1], int(data[2])])
                elif str(data[0]) == RubyString('LUK'):
                    array = Array([7, data[1], int(data[2])])
                elif str(data[0]) == RubyString('HP'):
                    array = Array([8, data[1], int(data[2])])
                elif str(data[0]) == RubyString('MP'):
                    array = Array([9, data[1], int(data[2])])
                elif str(data[0]) == RubyString('TP'):
                    array = Array([10, data[1], int(data[2])])
                elif str(data[0]) == RubyString('LV'):
                    array = Array([11, data[1], int(data[2])])
                elif str(data[0]) == RubyString('AID'):
                    array = Array([12, data[1], int(data[2])])
                elif str(data[0]) == RubyString('CID'):
                    array = Array([13, data[1], int(data[2])])
                elif str(data[0]) == RubyString('SWT'):
                    _aset(data, 2, True if _ruby_truthy(data[2] == RubyString('true')) else False)
                    array = Array([14, int(data[1]), data[2]])
                elif str(data[0]) == RubyString('VAR'):
                    array = Array([15, int(data[1]), data[2], int(data[3])])
                elif str(data[0]) == RubyString('STT'):
                    _aset(data, 2, True if _ruby_truthy(data[2] == RubyString('true')) else False)
                    array = Array([16, int(data[1]), data[2]])
                elif str(data[0]) == RubyString('SKL'):
                    _aset(data, 2, True if _ruby_truthy(data[2] == RubyString('true')) else False)
                    array = Array([17, int(data[1]), data[2]])
                elif str(data[0]) == RubyString('HPR'):
                    array = Array([18, data[1], int(data[2])])
                elif str(data[0]) == RubyString('MPR'):
                    array = Array([19, data[1], int(data[2])])
                elif str(data[0]) == RubyString('TPR'):
                    array = Array([20, data[1], int(data[2])])
                return self._learning_condition.push(array)
        self.note().each_line(_block_1597)
        return self._learning_condition

    def blue_magic_ptm_learn(self):
        if _ruby_truthy(self._blue_magic_ptm_learn != None):
            return self._blue_magic_ptm_learn
        memo = self.note().scan('<#{BLUE_MAGIC::WORD7}[：:](\\\\S+)>').flatten()
        self._blue_magic_ptm_learn = self.note().include_is(RubyString('<') + BLUE_MAGIC.WORD7 + RubyString('>'))
        return self._blue_magic_ptm_learn
RPG__Skill = _reopen_class(RPG__Skill, _base_RPG__Skill)
_register_scoped(['RPG', 'Skill'], RPG__Skill)
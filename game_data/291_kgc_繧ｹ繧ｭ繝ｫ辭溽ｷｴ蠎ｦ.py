# Transpiled by SnakeOil
_base_KMS_SkillLevel = globals().get('KMS_SkillLevel', RubyObject)

class KMS_SkillLevel(_base_KMS_SkillLevel):
    EXP_MAX = 999
    ENABLE_FOR_ENEMY = True
    ENABLE_ON_MENU = False
KMS_SkillLevel = _reopen_class(KMS_SkillLevel, _base_KMS_SkillLevel)
if _ruby_truthy(g.kms_imported == None):
    g.kms_imported = Hash({})
_aset(g.kms_imported, RubyString('SkillLevel'), True)
_base_KMS_SkillLevel = globals().get('KMS_SkillLevel', RubyObject)

class KMS_SkillLevel(_base_KMS_SkillLevel):
    DEBUG = False
    REGEX_SXP_GAIN = '<(?:熟練度増加量|SXP_GAIN)\\\\s*(\\\\d+)>'
    REGEX_SXP_GAIN_ID = '<(?:熟練度増加|SXP_GAIN)\\\\s*ID\\\\s*(\\\\d+)>'
    REGEX_REV = '(?:熟練度補正|SXP_REV)\\\\s*'
    REGEX_SPEED_REV = '<#{REGEX_REV}(?:速度|SPEED)\\\\s+(.+)>'
    REGEX_SUCCESS_REV = '<#{REGEX_REV}(?:成功率|SUCCESS)\\\\s+(.+)>'
    REGEX_TEXT_SXP = '\\\\e_?SXP\\\\[(\\\\d+)\\\\s*,\\\\s*(\\\\d+)]'
    REGEX_TEXT_SXP_HELP = '\\\\e_?SXP(?:\\\\[(\\\\d+)\\\\])?'
KMS_SkillLevel = _reopen_class(KMS_SkillLevel, _base_KMS_SkillLevel)
_base_KMS_Commands = globals().get('KMS_Commands', RubyObject)

class KMS_Commands(_base_KMS_Commands):
    module_function

    def gain_actor_skill_exp(self, actor_id, skill_id, n):
        if _ruby_truthy(g.game_actors[actor_id] is None):
            return
        return g.game_actors[actor_id].gain_skill_exp(skill_id, n)

    def clear_actor_skill_exp(self, actor_id):
        if _ruby_truthy(g.game_actors[actor_id] is None):
            return
        return g.game_actors[actor_id].clear_skill_exp()

    def gain_enemy_skill_exp(self, enemy_index, skill_id, n):
        enemy = g.game_troop.members()[enemy_index]
        if _ruby_truthy(enemy is None):
            return
        return enemy.gain_skill_exp(skill_id, n)

    def clear_enemy_skill_exp(self, enemy_index):
        enemy = g.game_troop.members()[enemy_index]
        if _ruby_truthy(enemy is None):
            return
        return enemy.clear_skill_exp()
KMS_Commands = _reopen_class(KMS_Commands, _base_KMS_Commands)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    include(lambda: KMS_Commands)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_RPG__Skill = globals().get('RPG__Skill', RPG__UsableItem)

class RPG__Skill(_base_RPG__Skill):

    def __create_skill_level_cache(self):
        self.___skill_exp_gain = 1
        self.___skill_exp_gain_id = 0
        self.___speed_rev_by_skill_exp_formula = RubyString('0')
        self.___success_rev_by_skill_exp_formula = RubyString('0')

        def _block_1434(line):
            if line == KMS_SkillLevel.REGEX_SXP_GAIN:
                self.___skill_exp_gain = int(g.group_1)
            elif line == KMS_SkillLevel.REGEX_SXP_GAIN_ID:
                self.___skill_exp_gain_id = int(g.group_1)
            elif line == KMS_SkillLevel.REGEX_SPEED_REV:
                self.___speed_rev_by_skill_exp_formula = g.group_1
                if _ruby_truthy(KMS_SkillLevel.DEBUG):
                    return print(RubyString(f'Speed rev[{self.id()}]: {g.group_1}'))
            elif line == KMS_SkillLevel.REGEX_SUCCESS_REV:
                self.___success_rev_by_skill_exp_formula = g.group_1
                if _ruby_truthy(KMS_SkillLevel.DEBUG):
                    return print(RubyString(f'Success rev[{self.id()}]: {g.group_1}'))
        return self.note().each_line(_block_1434)
    protected('__create_skill_level_cache')

    def skill_exp_gain(self):
        if _ruby_truthy(self.___skill_exp_gain is None):
            self.__create_skill_level_cache()
        return self.___skill_exp_gain

    def skill_exp_gain_id(self):
        if _ruby_truthy(self.___skill_exp_gain_id is None):
            self.__create_skill_level_cache()
        return self.___skill_exp_gain_id

    def speed_rev_by_skill_exp_formula(self):
        if _ruby_truthy(self.___speed_rev_by_skill_exp_formula is None):
            self.__create_skill_level_cache()
        return self.___speed_rev_by_skill_exp_formula

    def success_rev_by_skill_exp_formula(self):
        if _ruby_truthy(self.___success_rev_by_skill_exp_formula is None):
            self.__create_skill_level_cache()
        return self.___success_rev_by_skill_exp_formula
RPG__Skill = _reopen_class(RPG__Skill, _base_RPG__Skill)
_register_scoped(['RPG', 'Skill'], RPG__Skill)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    speed_KMS_SkillLevel = locals().get('speed') or getattr(_base_Game_Action, 'speed', None)

    def speed(self):
        n = self.speed_KMS_SkillLevel()
        if _ruby_truthy(self.item()):
            n += self.subject().speed_rev_by_skill_exp(self.item())
        return n
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    initialize_KMS_SkillLevel = locals().get('__init__') or getattr(_base_Game_BattlerBase, '__init__', None)

    def __init__(self):
        self.initialize_KMS_SkillLevel()
        self._skill_exp = Hash({})

    def skill_exp(self, skill_id):
        try:
            self._skill_exp = self._skill_exp or Hash({})
        except Exception:
            self._skill_exp = Hash({})
        if not _ruby_truthy(self._skill_exp.include_is(skill_id)):
            _aset(self._skill_exp, skill_id, 0)
        return self._skill_exp[skill_id]

    def gain_skill_exp(self, skill_id, n=1):
        if _ruby_truthy(skill_id == self.attack_skill_id() or skill_id == self.guard_skill_id()):
            return
        lv = self.skill_exp(skill_id)
        _aset(self._skill_exp, skill_id, Array([Array([lv + n, 0]).max(), KMS_SkillLevel.EXP_MAX]).min())
        if _ruby_truthy(KMS_SkillLevel.DEBUG):
            return print(RubyString(f'{self.name()} 熟練度 [{skill_id}] = {self._skill_exp[skill_id]}'))

    def clear_skill_exp(self):
        self._skill_exp = Hash({})

    def sxp(self, skill_id=0):
        if _ruby_truthy(skill_id > 0):
            return self.skill_exp(skill_id)
        else:
            return self.current_skill_exp()

    def speed_rev_by_skill_exp(self, item):
        if not _ruby_truthy(isinstance(item, RPG.Skill)):
            return 0
        formula = item.speed_rev_by_skill_exp_formula()
        formula = formula.gsub('sxp')
        return self.eval(formula)

    def success_rev_by_skill_exp(self, item):
        if not _ruby_truthy(isinstance(item, RPG.Skill)):
            return 0
        formula = item.success_rev_by_skill_exp_formula()
        formula = formula.gsub('sxp')
        return self.eval(formula)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def current_skill_exp(self):
        if _ruby_truthy(self.current_action().item() and isinstance(self.current_action().item(), RPG.Skill)):
            return self.skill_exp(self.current_action().item().id())
        else:
            return 0

    def gain_skill_exp_effect(self, item):
        if not _ruby_truthy(isinstance(item, RPG.Skill)):
            return
        if _ruby_truthy(g.game_party.in_battle() or KMS_SkillLevel.ENABLE_ON_MENU):
            if _ruby_truthy(item.skill_exp_gain_id() > 0):
                target_id = item.skill_exp_gain_id()
            else:
                target_id = item.id()
            return self.gain_skill_exp(target_id, item.skill_exp_gain())
    use_item_KMS_SkillLevel = locals().get('use_item') or getattr(_base_Game_Battler, 'use_item', None)

    def use_item(self, item):
        self.use_item_KMS_SkillLevel(item)
        return self.gain_skill_exp_effect(item)
    item_hit_KMS_SkillLevel = locals().get('item_hit') or getattr(_base_Game_Battler, 'item_hit', None)

    def item_hit(self, user, item):
        rate_rev = user.success_rev_by_skill_exp(item) * 0.01
        if _ruby_truthy(item.physical_is()):
            rate_rev *= user.hit()
        return self.item_hit_KMS_SkillLevel(user, item) + rate_rev
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
if not _ruby_truthy(KMS_SkillLevel.ENABLE_FOR_ENEMY):
    _base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

    class Game_Enemy(_base_Game_Enemy):

        def gain_skill_exp(self, skill_id, n=1):
            pass
    Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):
    convert_escape_characters_KMS_SkillLevel = locals().get('convert_escape_characters') or getattr(_base_Window_Base, 'convert_escape_characters', None)

    def convert_escape_characters(self, text):
        result = self.convert_escape_characters_KMS_SkillLevel(text).clone()

        def _block_1435():
            actor = g.game_actors[int(g.group_1)]
            if _ruby_truthy(actor):
                return actor.skill_exp(int(g.group_2))
        result.gsub_bang(KMS_SkillLevel.REGEX_TEXT_SXP, _block_1435)
        return result
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_Help = globals().get('Window_Help', Window_Base)

class Window_Help(_base_Window_Help):
    set_item_KMS_SkillLevel = locals().get('set_item') or getattr(_base_Window_Help, 'set_item', None)

    def set_item(self, item):
        self._current_item = item
        return self.set_item_KMS_SkillLevel(item)

    def set_actor(self, actor):
        self._current_actor = actor
    if not _ruby_truthy(hasattr(_base_Window_Help, 'convert_escape_characters_KMS_SkillLevel')):
        convert_escape_characters_KMS_SkillLevel = locals().get('convert_escape_characters') or getattr(_base_Window_Help, 'convert_escape_characters', None)

    def convert_escape_characters(self, text):
        result = self.convert_escape_characters_KMS_SkillLevel(text).clone()

        def _block_1436():
            if _ruby_truthy(self._current_actor):
                if _ruby_truthy(g.group_1 is None and isinstance(self._current_item, RPG.Skill)):
                    return self._current_actor.skill_exp(self._current_item.id())
                else:
                    return self._current_actor.skill_exp(int(g.group_1))
        result.gsub_bang(KMS_SkillLevel.REGEX_TEXT_SXP_HELP, _block_1436)
        return result
Window_Help = _reopen_class(Window_Help, _base_Window_Help)
_base_Window_SkillList = globals().get('Window_SkillList', Window_Selectable)

class Window_SkillList(_base_Window_SkillList):
    update_help_KMS_SkillLevel = locals().get('update_help') or getattr(_base_Window_SkillList, 'update_help', None)

    def update_help(self):
        self._help_window.set_actor(self._actor)
        self.update_help_KMS_SkillLevel()
        return self._help_window.set_actor(None)
Window_SkillList = _reopen_class(Window_SkillList, _base_Window_SkillList)
_base_Scene_Skill = globals().get('Scene_Skill', Scene_ItemBase)

class Scene_Skill(_base_Scene_Skill):
    use_item_KMS_SkillLevel = locals().get('use_item') or getattr(_base_Scene_Skill, 'use_item', None)

    def use_item(self):
        self.use_item_KMS_SkillLevel()
        self._help_window.set_actor(self._actor)
        self._help_window.refresh()
        return self._help_window.set_actor(None)
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    command_skill_KMS_SkillLevel = locals().get('command_skill') or getattr(_base_Scene_Battle, 'command_skill', None)

    def command_skill(self):
        self._help_window.clear()
        return self.command_skill_KMS_SkillLevel()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
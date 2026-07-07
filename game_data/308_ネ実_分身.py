# Transpiled by SnakeOil
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    attr_accessor('genei_evaded')
    attr_accessor('sneaked')
    genei_clear_hit_flags = locals().get('clear_hit_flags') or getattr(_base_Game_ActionResult, 'clear_hit_flags', None)

    def clear_hit_flags(self):
        self._genei_evaded = False
        self._sneaked = False
        return self.genei_clear_hit_flags()
    genei_hit_is = locals().get('hit_is') or getattr(_base_Game_ActionResult, 'hit_is', None)

    def hit_is(self):
        return self._sneaked or (self.genei_hit_is() and (not self._genei_evaded))
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def sneak_attack(self):
        return RE_MATCH('<不意打ち>', self.note())
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    attr_reader('gp')
    attr_reader('gpe')
    genei_initialize = locals().get('__init__') or getattr(_base_Game_BattlerBase, '__init__', None)

    def __init__(self):
        self.genei_initialize()
        self._gp = 0
        self._gpe = 0

    def genei_is(self):
        effect_prob = int(g.group_1) if _ruby_truthy(RE_MATCH('<発動確率\\\\s*(\\\\d+)>', self.genei_state_note())) else 0
        if _ruby_truthy(rand(100) < effect_prob):
            return True
        return False

    def genei_maisu_is(self):
        RE_MATCH('<幻影枚数\\\\s*(\\\\d+)>', self.genei_state_note())
        return int(g.group_1)

    def genei_state_note(self):

        def _block_1510(state):
            if _ruby_truthy(state.name().include_is(RubyString('〓'))):
                return state.note()
        return self.states().find(_block_1510)

    def genei_state_id(self):

        def _block_1511(state):
            if _ruby_truthy(state.name().include_is(RubyString('〓'))):
                return state.id()
        return self.states().find(_block_1511)

    def singan_state_id(self):

        def _block_1512(state):
            if _ruby_truthy(state.name().include_is(RubyString('心眼'))):
                return state.id()
        return self.states().find(_block_1512)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    add_genei_state = locals().get('add_state') or getattr(_base_Game_Battler, 'add_state', None)

    def add_state(self, state_id):
        self.add_genei_state(state_id)
        if _ruby_truthy(state_id == self.genei_state_id()):
            self._gp = self.genei_maisu_is()

    def genei_expend(self, item):
        if _ruby_truthy(item.for_all_is() and (item.magical_is() or (not self._result.missed() and (not self._result.evaded())))):
            self._gp = 0
        elif _ruby_truthy(self._result.genei_evaded()):
            self._gp -= 1
            self._gpe = 1
        elif True:
            pass
        if _ruby_truthy(self.genei_state_id() == self.singan_state_id()):
            self._gp = -1
        if _ruby_truthy(self._gp <= 0):

            def _block_1513(state):
                return self.remove_state(self.genei_state_id())
            return _RGSS.each(self.states(), _block_1513)

    def item_apply(self, user, item):
        self._result.clear()
        self._result.used = self.item_test(user, item)
        self._result.missed = self._result.used() and rand >= self.item_hit(user, item)
        self._result.evaded = not self._result.missed() and rand < self.item_eva(user, item)
        self._result.sneaked = (user.sneak_attack_is() and item.physical_is()) and user != self.opponents_unit().random_target()
        self._gpe = self._gp
        if _ruby_truthy(((self.state_is(self.genei_state_id()) and (not item.for_friend_is())) and (not item.certain_is())) and (not self._result.sneaked())):
            self._result.genei_evaded = ((not self._result.missed() and (not self._result.evaded())) and (not (item.for_all_is() and item.magical_is()))) and self.genei_is()
            self.genei_expend(item)
        if _ruby_truthy(self._result.hit_is()):
            if not _ruby_truthy(item.damage().none_is()):
                self._result.critical = rand < self.item_cri(user, item)
                self.make_damage_value(user, item)
                self.execute_damage(user)

            def _block_1514(effect):
                return self.item_effect_apply(user, item, effect)
            _RGSS.each(item.effects(), _block_1514)
            return self.item_user_effect(user, item)

    def sneak_attack_is(self):

        def _block_1515(i):
            return i.sneak_attack()
        return self.feature_objects().find(_block_1515)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):

    def display_damage(self, target, item):
        if _ruby_truthy(target.result().missed() and (not target.result().sneaked())):
            return self.display_miss(target, item)
        elif _ruby_truthy(target.result().evaded() and (not target.result().sneaked())):
            return self.display_evasion(target, item)
        elif _ruby_truthy(target.result().genei_evaded() and (not target.result().sneaked())):
            return self.display_genei_evasion(target)
        else:
            self.display_hp_damage(target, item)
            self.display_mp_damage(target, item)
            return self.display_tp_damage(target, item)

    def display_genei_evasion(self, target):
        if _ruby_truthy(target.gp() < 0):
            fmt = RubyString('%sは、攻撃を見切った。')
            Sound.play_evasion()
            self.add_text(sprintf(fmt, target.name()))
            return self.wait()
        else:
            fmt = RubyString('幻影%s体が%sの身代わりとなって攻撃を受けて消えた。')
            Sound.play_evasion()
            self.add_text(sprintf(fmt, target.gpe(), target.name()))
            return self.wait()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
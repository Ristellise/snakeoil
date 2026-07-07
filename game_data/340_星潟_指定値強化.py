# Transpiled by SnakeOil
_base_PPEXN = globals().get('PPEXN', RubyObject)

class PPEXN(_base_PPEXN):
    WORD1 = RubyString('一時変化')
    WORD2 = RubyString('一時変化消去')
    WORD3 = RubyString('一時低下消去')
    WORD4 = RubyString('一時上昇消去')
    MAX = Array([9999, 9999, 999, 999, 999, 999, 999, 999])
    MIN = Array([-9999, -9999, -999, -999, -999, -999, -999, -999])
PPEXN = _reopen_class(PPEXN, _base_PPEXN)
_base_Vocab = globals().get('Vocab', RubyObject)

class Vocab(_base_Vocab):
    BuffPPEXN = RubyString('%sの%sが%s上がった！')
    DebuffPPEXN = RubyString('%sの%sが%s下がった！')
    NoPPEXN = RubyString('%sの%sは変化しなかった！')
    DDisPPEXN = RubyString('%sの%s低下効果が元に戻った！')
    UDisPPEXN = RubyString('%sの%s上昇効果が元に戻った！')
    DLIMIT = RubyString('%sの%sはもう下がらない！')
    ULIMIT = RubyString('%sの%sはもう上がらない！')
Vocab = _reopen_class(Vocab, _base_Vocab)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    attr_accessor('pp_ex_number')
    param_plus_exnumber = locals().get('param_plus') or getattr(_base_Game_BattlerBase, 'param_plus', None)

    def param_plus(self, param_id):
        data = self.param_plus_exnumber(param_id)
        data += self.pp_ex_number(param_id)
        return data

    def pp_ex_number(self, param_id):
        if _ruby_truthy(self._pp_ex_number == None):
            self.pp_ex_n_reset()
        return self._pp_ex_number[param_id]

    def pp_ex_number_equal(self, param_id, number):
        if _ruby_truthy(self._pp_ex_number == None):
            self.pp_ex_n_reset()
        return _aset(self._pp_ex_number, param_id, Array([Array([number, PPEXN.MAX[param_id]]).min(), PPEXN.MIN[param_id]]).max())

    def pp_ex_change(self, param_id, number, int_flag=False):
        if _ruby_truthy(self._pp_ex_number == None):
            self.pp_ex_n_reset()
        if _ruby_truthy(not int_flag):
            if _ruby_truthy(self._result.ppexn()[param_id] == None):
                _aset(self._result.ppexn(), param_id, 0)
            if _ruby_truthy(isinstance(self._result.ppexn()[param_id], String)):
                _aset(self._result.ppexn(), param_id, 0)
            if _ruby_truthy(number > 0 and (self._pp_ex_number[param_id] == PPEXN.MAX[param_id] or self.param(param_id) == self.param_max(param_id))):
                _aset(self._result.ppexn(), param_id, RubyString('ulimit'))
                return
            elif _ruby_truthy(number < 0 and (self._pp_ex_number[param_id] == PPEXN.MIN[param_id] or self.param(param_id) == self.param_min(param_id))):
                _aset(self._result.ppexn(), param_id, RubyString('dlimit'))
                return
            elif True:
                pass
        if _ruby_truthy(number + self._pp_ex_number[param_id] > PPEXN.MAX[param_id]):
            data = PPEXN.MAX[param_id] - self._pp_ex_number[param_id]
        elif _ruby_truthy(number + self._pp_ex_number[param_id] < PPEXN.MIN[param_id]):
            data = PPEXN.MIN[param_id] - self._pp_ex_number[param_id]
        else:
            data = number
        if _ruby_truthy(data < 0):
            if _ruby_truthy(self.param(param_id) == self.param_min(param_id)):
                data = 0
            elif _ruby_truthy(data + self.param(param_id) < self.param_min(param_id)):
                data = -self.param(param_id) + self.param_min(param_id)
            elif True:
                pass
        elif _ruby_truthy(data > 0):
            if _ruby_truthy(self.param(param_id) == self.param_max(param_id)):
                data = 0
            elif _ruby_truthy(self.param(param_id) + data > self.param_max(param_id)):
                data = self.param_max(param_id) - self.param(param_id)
            elif True:
                pass
        elif True:
            pass
        if _ruby_truthy(not int_flag):
            self._result.ppexn()[param_id] += data
        self._pp_ex_number[param_id] += data
        if _ruby_truthy(param_id == 0):
            self.hp = Array([self.hp(), self.mhp()]).min()
        elif _ruby_truthy(param_id == 1):
            self.mp = Array([self.mp(), self.mmp()]).min()
        elif True:
            pass

    def pp_ex_dispel(self, param_id, int_flag=False):
        if _ruby_truthy(not int_flag):
            if _ruby_truthy(self._pp_ex_number[param_id] < 0):
                _aset(self._result.ppexn(), param_id, RubyString('ddispel'))
            elif _ruby_truthy(self._pp_ex_number[param_id] > 0):
                _aset(self._result.ppexn(), param_id, RubyString('udispel'))
            elif True:
                pass
        return _aset(self._pp_ex_number, param_id, 0)

    def pp_ex_n_reset(self):
        self._pp_ex_number = Array([0]) * 8
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_effect_apply_ppexn = locals().get('item_effect_apply') or getattr(_base_Game_Battler, 'item_effect_apply', None)

    def item_effect_apply(self, user, item, effect):
        if _ruby_truthy(effect.code() == RubyString('PPEXN')):
            return self.item_effect_ppexn(user, item, effect)
        elif _ruby_truthy(effect.code() == RubyString('PPEXD')):
            return self.item_effect_ppexd(user, item, effect)
        elif _ruby_truthy(effect.code() == RubyString('PPEXR')):
            return self.item_effect_ppexr(user, item, effect)
        elif _ruby_truthy(effect.code() == RubyString('PPEXE')):
            return self.item_effect_ppexe(user, item, effect)
        else:
            return self.item_effect_apply_ppexn(user, item, effect)

    def item_effect_ppexn(self, user, item, effect):
        if _ruby_truthy(rand(100) < self.eval(effect.value1())):
            self.pp_ex_change(effect.data_id(), self.eval(effect.value2()))
            self._result.success = True

    def item_effect_ppexd(self, user, item, effect):
        if _ruby_truthy(rand(100) < self.eval(effect.value1())):
            self.pp_ex_dispel(effect.data_id())
            self._result.success = True

    def item_effect_ppexr(self, user, item, effect):
        if _ruby_truthy(self._pp_ex_number[effect.data_id()] < 0 and rand(100) < self.eval(effect.value1())):
            self.pp_ex_dispel(effect.data_id())
            self._result.success = True

    def item_effect_ppexe(self, user, item, effect):
        if _ruby_truthy(self._pp_ex_number[effect.data_id()] > 0 and rand(100) < self.eval(effect.value1())):
            self.pp_ex_dispel(effect.data_id())
            self._result.success = True
    on_battle_end_ppexn = locals().get('on_battle_end') or getattr(_base_Game_Battler, 'on_battle_end', None)

    def on_battle_end(self):
        self.on_battle_end_ppexn()
        return self.pp_ex_n_reset()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    attr_accessor('ppexn')
    clear_ppexn = locals().get('clear') or getattr(_base_Game_ActionResult, 'clear', None)

    def clear(self):
        self.clear_ppexn()
        self._ppexn = Array([None]) * 8
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):
    display_affected_status_ppexn = locals().get('display_affected_status') or getattr(_base_Window_BattleLog, 'display_affected_status', None)

    def display_affected_status(self, target, item):
        self.display_affected_status_ppexn(target, item)
        return self.display_changed_ppexn(target)

    def display_changed_ppexn(self, target):
        type = 0

        def _block_1584(ppexn):
            if _ruby_truthy(ppexn == None):
                pass
            elif _ruby_truthy(ppexn == RubyString('ddispel')):
                self.display_ppexn2(target, type, Vocab.DDisPPEXN)
            elif _ruby_truthy(ppexn == RubyString('udispel')):
                self.display_ppexn2(target, type, Vocab.UDisPPEXN)
            elif _ruby_truthy(ppexn == RubyString('dlimit')):
                self.display_ppexn2(target, type, Vocab.DLIMIT)
            elif _ruby_truthy(ppexn == RubyString('ulimit')):
                self.display_ppexn2(target, type, Vocab.ULIMIT)
            elif _ruby_truthy(ppexn == RubyString('nothing')):
                self.display_ppexn2(target, type, Vocab.NoPPEXN)
            elif _ruby_truthy(ppexn > 0):
                self.display_ppexn1(target, type, ppexn, Vocab.BuffPPEXN)
            elif _ruby_truthy(ppexn < 0):
                self.display_ppexn1(target, type, -ppexn, Vocab.DebuffPPEXN)
            elif True:
                pass
            type += 1
        return _RGSS.each(target.result().ppexn(), _block_1584)

    def display_ppexn1(self, target, type, ppexn, fmt):
        self.replace_text(sprintf(fmt, target.name(), Vocab.param(type), ppexn))
        return self.wait()

    def display_ppexn2(self, target, type, fmt):
        self.replace_text(sprintf(fmt, target.name(), Vocab.param(type)))
        return self.wait()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):
    effects_ppexn = locals().get('effects') or getattr(_base_RPG__UsableItem, 'effects', None)

    def effects(self):
        data = self.effects_ppexn() + self.ppexn_effects()
        return data

    def ppexn_effects(self):
        if _ruby_truthy(self._ppexn_effects != None):
            return self._ppexn_effects
        self._ppexn_effects = Array([])

        def _block_1585(l):
            data = l.scan('<#{PPEXN::WORD1}[：:](\\\\S+),(\\\\S+),(\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                effect = RPG.UsableItem.Effect(RubyString('PPEXN'), int(data[0]), str(data[1]), str(data[2]))
                self._ppexn_effects.push(effect)
            data = l.scan('<#{PPEXN::WORD2}[：:](\\\\S+),(\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                effect = RPG.UsableItem.Effect(RubyString('PPEXD'), int(data[0]), str(data[1]), 0)
                self._ppexn_effects.push(effect)
            data = l.scan('<#{PPEXN::WORD3}[：:](\\\\S+),(\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                effect = RPG.UsableItem.Effect(RubyString('PPEXR'), int(data[0]), str(data[1]), 0)
                self._ppexn_effects.push(effect)
            data = l.scan('<#{PPEXN::WORD4}[：:](\\\\S+),(\\\\S+)>')
            data = data.flatten()
            if _ruby_truthy(data != None and (not data.empty_is())):
                effect = RPG.UsableItem.Effect(RubyString('PPEXE'), int(data[0]), str(data[1]), 0)
                return self._ppexn_effects.push(effect)
        self._note.each_line(_block_1585)
        return self._ppexn_effects
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def ppexn_p(self, id, p_id, number):
        target = g.game_actors[id] if _ruby_truthy(id > 0) else g.game_troop.members()[id]
        if _ruby_truthy(target == None):
            return
        return target.pp_ex_change(p_id, number, True)

    def ppexn_e(self, id, p_id, number):
        target = g.game_actors[id] if _ruby_truthy(id > 0) else g.game_troop.members()[id]
        if _ruby_truthy(target == None):
            return
        return target.pp_ex_number_equal(p_id, number)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
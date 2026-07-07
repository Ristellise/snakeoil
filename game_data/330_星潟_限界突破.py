# Transpiled by SnakeOil
_base_LB = globals().get('LB', RubyObject)

class LB(_base_LB):
    WORD = RubyString('限界変動')
    A_MHP = 9999999
    A_MMP = 9999999
    A_ATK = 99999
    A_DEF = 99999
    A_MAT = 99999
    A_MDF = 99999
    A_AGI = 99999
    A_LUK = 99999
    E_MHP = 9999999
    E_MMP = 9999999
    E_ATK = 99999
    E_DEF = 99999
    E_MAT = 99999
    E_MDF = 99999
    E_AGI = 99999
    E_LUK = 99999
    PRDRW1 = 10
    PRDRW2 = 10
LB = _reopen_class(LB, _base_LB)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def f_limit_param(self):
        if _ruby_truthy(self._f_limit_param != None):
            return self._f_limit_param
        self._f_limit_param = Array([0]) * 8

        def _block_1559(l):
            memo = l.scan('<#{LB::WORD}[：:](\\\\S+),(\\\\S+)>').flatten()
            if _ruby_truthy(memo != None and len(memo) == 2):
                self._f_limit_param[int(memo[0])] += int(memo[1])
        self.note().each_line(_block_1559)
        return self._f_limit_param
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def limit_param(self, param_id):
        data = 0

        def _block_1560(f):
            data += f.f_limit_param()[param_id]
        _RGSS.each(self.feature_objects(), _block_1560)
        return data
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def param_max(self, param_id):
        if param_id == 0:
            return LB.A_MHP + self.limit_param(param_id)
        elif param_id == 1:
            return LB.A_MMP + self.limit_param(param_id)
        elif param_id == 2:
            return LB.A_ATK + self.limit_param(param_id)
        elif param_id == 3:
            return LB.A_DEF + self.limit_param(param_id)
        elif param_id == 4:
            return LB.A_MAT + self.limit_param(param_id)
        elif param_id == 5:
            return LB.A_MDF + self.limit_param(param_id)
        elif param_id == 6:
            return LB.A_AGI + self.limit_param(param_id)
        elif param_id == 7:
            return LB.A_LUK + self.limit_param(param_id)
        return super().param_max()
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):

    def param_max(self, param_id):
        if param_id == 0:
            return LB.E_MHP + self.limit_param(param_id)
        elif param_id == 1:
            return LB.E_MMP + self.limit_param(param_id)
        elif param_id == 2:
            return LB.E_ATK + self.limit_param(param_id)
        elif param_id == 3:
            return LB.E_DEF + self.limit_param(param_id)
        elif param_id == 4:
            return LB.E_MAT + self.limit_param(param_id)
        elif param_id == 5:
            return LB.E_MDF + self.limit_param(param_id)
        elif param_id == 6:
            return LB.E_AGI + self.limit_param(param_id)
        elif param_id == 7:
            return LB.E_LUK + self.limit_param(param_id)
        return super().param_max()
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
if _ruby_truthy(LB.PRDRW1 > 0):
    _base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

    class Window_Base(_base_Window_Base):

        def draw_actor_param(self, actor, x, y, param_id):
            self.change_color(self.system_color())
            self.draw_text(x, y, 120, self.line_height(), Vocab.param(param_id))
            self.change_color(self.normal_color())
            return self.draw_text(x + 120 - LB.PRDRW1, y, 36 + LB.PRDRW1, self.line_height(), actor.param(param_id), 2)
    Window_Base = _reopen_class(Window_Base, _base_Window_Base)
if _ruby_truthy(LB.PRDRW2 > 0):
    _base_Window_EquipStatus = globals().get('Window_EquipStatus', Window_Base)

    class Window_EquipStatus(_base_Window_EquipStatus):

        def draw_current_param(self, x, y, param_id):
            self.change_color(self.normal_color())
            return self.draw_text(x - LB.PRDRW2, y, 32 + LB.PRDRW2, self.line_height(), self._actor.param(param_id), 2)

        def draw_right_arrow(self, x, y):
            self.change_color(self.system_color())
            return self.draw_text(x - 6, y, 24, self.line_height(), RubyString('→'), 1)

        def draw_new_param(self, x, y, param_id):
            new_value = self._temp_actor.param(param_id)
            self.change_color(self.param_change_color(new_value - self._actor.param(param_id)))
            return self.draw_text(x - LB.PRDRW2, y, 32 + LB.PRDRW2, self.line_height(), new_value, 2)
    Window_EquipStatus = _reopen_class(Window_EquipStatus, _base_Window_EquipStatus)
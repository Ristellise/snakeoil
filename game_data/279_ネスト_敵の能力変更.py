# Transpiled by SnakeOil
_base_MOO_COPYPARAMETER = globals().get('MOO_COPYPARAMETER', RubyObject)

class MOO_COPYPARAMETER(_base_MOO_COPYPARAMETER):
    COPY_AID = RubyString('味方複製')
    PLUS_MHP = RubyString('増減MHP')
    PLUS_MMP = RubyString('増減MMP')
    PLUS_ATK = RubyString('増減ATK')
    PLUS_DEF = RubyString('増減DEF')
    PLUS_MAT = RubyString('増減MAT')
    PLUS_MDF = RubyString('増減MDF')
    PLUS_AGI = RubyString('増減AGI')
    PLUS_LUK = RubyString('増減LUK')
MOO_COPYPARAMETER = _reopen_class(MOO_COPYPARAMETER, _base_MOO_COPYPARAMETER)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def mhp(self):
        return self.param(0) + self.plus_val_memo(0, self.enemy_is(), self._enemy_id)

    def mmp(self):
        return self.param(1) + self.plus_val_memo(1, self.enemy_is(), self._enemy_id)

    def atk(self):
        return self.param(2) + self.plus_val_memo(2, self.enemy_is(), self._enemy_id)

    def def_(self):
        return self.param(3) + self.plus_val_memo(3, self.enemy_is(), self._enemy_id)

    def mat(self):
        return self.param(4) + self.plus_val_memo(4, self.enemy_is(), self._enemy_id)

    def mdf(self):
        return self.param(5) + self.plus_val_memo(5, self.enemy_is(), self._enemy_id)

    def agi(self):
        return self.param(6) + self.plus_val_memo(6, self.enemy_is(), self._enemy_id)

    def luk(self):
        return self.param(7) + self.plus_val_memo(7, self.enemy_is(), self._enemy_id)

    def plus_val_memo(self, para_id, en, en_id):
        plus_val = 0
        if _ruby_truthy((en := True) and en_id != None):
            memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::COPY_AID}[:：](\\\\S+)>')
            memo = memo.flatten()
            para_val = 0
            if _ruby_truthy(memo != None and (not memo.empty_is())):
                actid = int(memo[0])
                if para_id == 0:
                    para_val = g.game_actors[actid].mhp()
                elif para_id == 1:
                    para_val = g.game_actors[actid].mmp()
                elif para_id == 2:
                    para_val = g.game_actors[actid].atk()
                elif para_id == 3:
                    para_val = g.game_actors[actid].def_()
                elif para_id == 4:
                    para_val = g.game_actors[actid].mat()
                elif para_id == 5:
                    para_val = g.game_actors[actid].mdf()
                elif para_id == 6:
                    para_val = g.game_actors[actid].agi()
                elif para_id == 7:
                    para_val = g.game_actors[actid].luk()
            else:
                para_val = 0
            memo = None
            if para_id == 0:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_MHP}[:：](\\\\S+)>')
            elif para_id == 1:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_MMP}[:：](\\\\S+)>')
            elif para_id == 2:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_ATK}[:：](\\\\S+)>')
            elif para_id == 3:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_DEF}[:：](\\\\S+)>')
            elif para_id == 4:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_MAT}[:：](\\\\S+)>')
            elif para_id == 5:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_MDF}[:：](\\\\S+)>')
            elif para_id == 6:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_AGI}[:：](\\\\S+)>')
            elif para_id == 7:
                memo = g.data_enemies[en_id].note().scan('<#{MOO_COPYPARAMETER::PLUS_LUK}[:：](\\\\S+)>')
            memo = memo.flatten()
            if _ruby_truthy(memo != None and (not memo.empty_is())):
                plus_val = int(memo[0]) + para_val
            else:
                plus_val = para_val
            if _ruby_truthy(self.param(para_id) + plus_val < 1):
                plus_val = 1 - self.param(para_id)
        return plus_val
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
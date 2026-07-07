# Transpiled by SnakeOil
if _ruby_truthy(g.rgsslab == None):
    g.rgsslab = Hash({})
_aset(g.rgsslab, RubyString('敵レベル毎パラメータ設定'), True)
if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定')]):
    _base_RGSSLAB = globals().get('RGSSLAB', RubyObject)

    class RGSSLAB(_base_RGSSLAB):
        pass
    RGSSLAB = _reopen_class(RGSSLAB, _base_RGSSLAB)
    _base_RGSSLAB = globals().get('RGSSLAB', RubyObject)

    class RGSSLAB(_base_RGSSLAB):
        _base_Enemy_Level_Parameter_Setting = getattr(_base_RGSSLAB, 'Enemy_Level_Parameter_Setting', RubyObject)

        class Enemy_Level_Parameter_Setting(_base_Enemy_Level_Parameter_Setting):
            MATERIAL_NAME = RubyString('敵レベル毎パラメータ設定')
            VERSION = 1
            RELEASE = 20111222
    _base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

    class Game_Enemy(_base_Game_Enemy):

        def param_base(self, param_id):
            n = 0
            use_level = self._level if _ruby_truthy(g.rgsslab[RubyString('敵レベル実装')]) else 1
            if _ruby_truthy(g.rgsslab[RubyString('パラメータの追加')] and param_id > 7):
                n = self.param_base_parameter_append(param_id, use_level)
            elif _ruby_truthy(use_level < 2):
                n = self.enemy().params()[param_id]
            elif _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：詳細')]):
                n = self.parameter_details(param_id)
            elif _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                n = self.parameter_easiness(param_id)
            else:
                n = 0
            return n

        def parameter_details(self, param_id):
            if _ruby_truthy(RGSSLAB_106_01.LIST[self._enemy_id]):
                if _ruby_truthy(RGSSLAB_106_01.LIST[self._enemy_id][param_id]):
                    if _ruby_truthy(RGSSLAB_106_01.LIST[self._enemy_id][param_id][self._level]):
                        return RGSSLAB_106_01.LIST[self._enemy_id][param_id][self._level]
                    else:
                        pa = len(RGSSLAB_106_01.LIST[self._enemy_id][param_id])
                        if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                            if _ruby_truthy(self.RGSSLAB_106_02.LIST[self._enemy_id]):
                                if _ruby_truthy(self.RGSSLAB_106_02.LIST[self._enemy_id][param_id]):
                                    temp1 = self.RGSSLAB_106_02.LIST[self._enemy_id][param_id]
                                    temp2 = RGSSLAB_106_01.LIST[self._enemy_id][param_id][pa - 1]
                                    return temp2 + temp1 * (self._level - 1 - (pa - 1))
                        return RGSSLAB_106_01.LIST[self._enemy_id][param_id][pa - 1]
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                return self.parameter_easiness(param_id)
            return self.enemy().params()[param_id]

        def parameter_easiness(self, param_id):
            if _ruby_truthy(self.RGSSLAB_106_02.LIST[self._enemy_id]):
                if _ruby_truthy(self.RGSSLAB_106_02.LIST[self._enemy_id][param_id]):
                    temp = self.RGSSLAB_106_02.LIST[self._enemy_id][param_id]
                    return self.enemy().params()[param_id] + temp * (self._level - 1)
            return self.enemy().params()[param_id]

        def exp(self):
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル実装')]):
                return Integer(self.get_enemy_exp())
            return self.enemy().exp()

        def get_enemy_exp(self):
            if _ruby_truthy(self._level < 2):
                return self.enemy().exp()
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：詳細')]):
                return self.exp_details()
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                return self.exp_easiness()
            return self.enemy().exp()

        def exp_details(self):
            if _ruby_truthy(RGSSLAB_106_01.EXP_LIST[self._enemy_id]):
                if _ruby_truthy(RGSSLAB_106_01.EXP_LIST[self._enemy_id][self._level - 2]):
                    return RGSSLAB_106_01.EXP_LIST[self._enemy_id][self._level - 2]
                else:
                    pa = len(RGSSLAB_106_01.EXP_LIST[self._enemy_id])
                    if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                        if _ruby_truthy(self.RGSSLAB_106_02.EXP_LIST[self._enemy_id]):
                            temp1 = self.RGSSLAB_106_02.EXP_LIST[self._enemy_id]
                            temp2 = RGSSLAB_106_01.EXP_LIST[self._enemy_id][pa - 1]
                            return temp2 + temp1 * (self._level - 2 - (pa - 1))
                    return RGSSLAB_106_01.EXP_LIST[self._enemy_id][pa - 1]
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                return self.exp_easiness()
            return self.enemy().exp()

        def exp_easiness(self):
            if _ruby_truthy(self.RGSSLAB_106_02.EXP_LIST[self._enemy_id]):
                temp = self.RGSSLAB_106_02.EXP_LIST[self._enemy_id]
                return self.enemy().exp() + temp * (self._level - 1)
            return self.enemy().exp()

        def gold(self):
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル実装')]):
                return Integer(self.get_enemy_gold())
            return self.enemy().gold()

        def get_enemy_gold(self):
            if _ruby_truthy(self._level < 2):
                return self.enemy().gold()
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：詳細')]):
                return self.gold_details()
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                return self.gold_easiness()
            return self.enemy().gold()

        def gold_details(self):
            if _ruby_truthy(RGSSLAB_106_01.GOLD_LIST[self._enemy_id]):
                if _ruby_truthy(RGSSLAB_106_01.GOLD_LIST[self._enemy_id][self._level - 2]):
                    return RGSSLAB_106_01.GOLD_LIST[self._enemy_id][self._level - 2]
                else:
                    pa = len(RGSSLAB_106_01.GOLD_LIST[self._enemy_id])
                    if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                        if _ruby_truthy(self.RGSSLAB_106_02.GOLD_LIST[self._enemy_id]):
                            temp1 = self.RGSSLAB_106_02.GOLD_LIST[self._enemy_id]
                            temp2 = RGSSLAB_106_01.GOLD_LIST[self._enemy_id][pa - 1]
                            return temp2 + temp1 * (self._level - 2 - (pa - 1))
                    return RGSSLAB_106_01.GOLD_LIST[self._enemy_id][pa - 1]
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル毎パラメータ設定：安易')]):
                return self.gold_easiness()
            return self.enemy().gold()

        def gold_easiness(self):
            if _ruby_truthy(self.RGSSLAB_106_02.GOLD_LIST[self._enemy_id]):
                temp = self.RGSSLAB_106_02.GOLD_LIST[self._enemy_id]
                return self.enemy().gold() + temp * (self._level - 1)
            return self.enemy().gold()
    Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
# Transpiled by SnakeOil
_base_AL_ENH = globals().get('AL_ENH', RubyObject)

class AL_ENH(_base_AL_ENH):
    A_HIT = None
    A_EVA = 1
    A_CRI = None
    A_CEV = 1
    A_MEV = 1
    L_HIT = 1
    L_EVA = None
    L_CRI = 1
    L_CEV = None
    L_MEV = None
    AL_ST = 0.01
AL_ENH = _reopen_class(AL_ENH, _base_AL_ENH)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def al_param(self, type):
        if type == 0:
            ald1 = AL_ENH.A_HIT
            ald2 = AL_ENH.L_HIT
        elif type == 1:
            ald1 = AL_ENH.A_EVA
            ald2 = AL_ENH.L_EVA
        elif type == 2:
            ald1 = AL_ENH.A_CRI
            ald2 = AL_ENH.L_CRI
        elif type == 3:
            ald1 = AL_ENH.A_CEV
            ald2 = AL_ENH.L_CEV
        elif type == 4:
            ald1 = AL_ENH.A_MEV
            ald2 = AL_ENH.L_MEV
        data1 = self.agi() * ald1 * 0.0001 if _ruby_truthy(self.nzd(ald1)) else 0
        data2 = self.luk() * ald2 * 0.0001 if _ruby_truthy(self.nzd(ald2)) else 0
        return data1 + data2

    def nzd(self, data):
        if _ruby_truthy(data == None):
            return False
        if _ruby_truthy(data == 0):
            return False
        return True
    xparam_al_enh = locals().get('xparam') or getattr(_base_Game_BattlerBase, 'xparam', None)

    def xparam(self, xparam_id):
        data = self.xparam_al_enh(xparam_id)
        if xparam_id == 0:
            data += self.al_param(0)
        elif xparam_id == 1:
            data += self.al_param(1)
        elif xparam_id == 2:
            data += self.al_param(2)
        elif xparam_id == 3:
            data += self.al_param(3)
        elif xparam_id == 4:
            data += self.al_param(4)
        return data
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    luk_effect_rate_al_enh = locals().get('luk_effect_rate') or getattr(_base_Game_Battler, 'luk_effect_rate', None)

    def luk_effect_rate(self, user):
        if _ruby_truthy(AL_ENH.AL_ST != None):
            return Array([1.0 + (user.luk() - self.luk()) * AL_ENH.AL_ST, 0.0]).max()
        else:
            return self.luk_effect_rate_al_enh()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
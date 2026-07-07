# Transpiled by SnakeOil
_base_TMTPSYSTEM = globals().get('TMTPSYSTEM', RubyObject)

class TMTPSYSTEM(_base_TMTPSYSTEM):
    TP_CHARGE = -100
TMTPSYSTEM = _reopen_class(TMTPSYSTEM, _base_TMTPSYSTEM)
_base_Game_Battler = globals().get('Game_Battler', RubyObject)

class Game_Battler(_base_Game_Battler):

    def init_tp(self):
        self.tp = 100

    def charge_tp_by_damage(self, damage_rate):
        self.tp += TMTPSYSTEM.TP_CHARGE * damage_rate * self.tcr()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
# Transpiled by SnakeOil
_base_ATB = globals().get('ATB', RubyObject)

class ATB(_base_ATB):
    MAX_AP = 3000
    FRAME_AP_GAIN = 20
    START_AP_RATE_PREEMPTIVE = Array([70, 20])
    START_AP_RATE_NORMAL = Array([40, 20])
    START_AP_RATE_SURPRISE = Array([0, 20])
    ESCAPE_FAILED_AP_RATE = Array([30, 20])
    BUFF_TURN_COUNT = 1
    CHANT_STATE_TURN_COUNT = False
    ESCAPE_FAILED_STATE_COUNT_1 = False
    ESCAPE_FAILED_STATE_COUNT_2 = False
    ESCAPE_FAILED_STATE_COUNT_3 = False
    CHANT_REGENERATE = False
    REGENERATE_TIMING_AFTER = False
    REGENERATE_SHOW_NORMAL = Array([False, False, False, False, False, False])
    REGENERATE_SHOW_FRAME = Array([False, False, False, False, False, False])
    ENEMY_REGENERATE_SHOW = False
    GAUGE_GAIN_MIN = 1
    BATTLE_START_WAIT = 5
    GAUGE_START_WAIT = 0
    CHANT_START_ANIMATION_DEFAULT = Array([0, 81, 44])
ATB = _reopen_class(ATB, _base_ATB)
_base_ATB = globals().get('ATB', RubyObject)

class ATB(_base_ATB):
    g.cwinter_script_atb = True
    g.cwinter_script_atb_version = Hash({})

    @_classmethod
    def xp_style_is(self):
        return g.lnx_include != None and g.lnx_include['lnx11a'] != None

    @_classmethod
    def xp_style_default_is(self):
        return self.xp_style_is() and g.lnx_include['lnx11b'] == None

    @_classmethod
    def xp_style_reform_is(self):
        return self.xp_style_is() and g.lnx_include['lnx11b'] != None

    @_classmethod
    def sideview_is(self):
        try:
            N03.ACTOR_POSITION
            return True
        except Exception:
            return False

    @_classmethod
    def ver(self, symbol, version):
        return _aset(g.cwinter_script_atb_version, symbol, version)
ATB = _reopen_class(ATB, _base_ATB)
# Transpiled by SnakeOil
ATB.ver('atb_window_setting', 1.64)
_base_ATB = globals().get('ATB', RubyObject)

class ATB(_base_ATB):
    REFRESH_FRAME = 3
    AP_GAUGE_NAME = True
    AP_GAUGE_NAME_TEXT_COLOR = Color(132, 170, 255)
    AP_GAUGE_PERCENT = True
    AP_GAUGE_SIGN = True
    AP_GAUGE_MAIN_TEXT_COLOR = Color(255, 255, 255)
    ENEMY_AP_GAUGE_ALPHA = 128
    ENEMY_GAUGE_FRONT = False
    ENEMY_GAUGE_DRAW_DATA = Array([False, False, False, True])
    ENEMY_GAUGE_POS_DATA = Array([-18, -2, 8, -10])
    ENEMY_GAUGE_WIDTH_DATA = Array([100, 100, 80, 100])
    ENEMY_HP_GAUGE_COLOR = Array([Color(32, 32, 64), Color(224, 128, 64), Color(240, 192, 64)])
    ENEMY_MP_GAUGE_COLOR = Array([Color(32, 32, 64), Color(64, 128, 192), Color(64, 192, 240)])
    ENEMY_TP_GAUGE_COLOR = Array([Color(32, 32, 64), Color(0, 160, 64), Color(0, 224, 96)])
    ENEMY_AP_GAUGE_HIDE_SWITCH = 5
    ENEMY_AP_GAUGE_HIDE_IN_TURN = False
    ENEMY_AP_GAUGE_HIDE_ANIMATION = Array([7, 13])
ATB = _reopen_class(ATB, _base_ATB)
_base_ATB_STATUS = globals().get('ATB_STATUS', RubyObject)

class ATB_STATUS(_base_ATB_STATUS):
    ATBS = Hash({'nax': 0, 'naw': 0, 'stx': 0, 'stw': 0, 'hpx': 0, 'hpw': 0, 'mpx': 0, 'mpw': 0, 'tpx': 0, 'tpw': 0, 'apx': 0, 'apw': 0})
ATB_STATUS = _reopen_class(ATB_STATUS, _base_ATB_STATUS)
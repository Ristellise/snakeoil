# Transpiled by SnakeOil
_base_N03 = globals().get('N03', RubyObject)

class N03(_base_N03):
    B_ACTION = Hash({RubyString('ゲージ消去スイッチ/ON'): Array([RubyString('switch'), Array([ATB.ENEMY_AP_GAUGE_HIDE_SWITCH]), Array([])]), RubyString('ゲージ消去スイッチ/OFF'): Array([RubyString('switch'), Array([]), Array([ATB.ENEMY_AP_GAUGE_HIDE_SWITCH])])})

    def _block_1178(key, B_ACTION=locals().get('B_ACTION')):
        return _aset(_base_N03.ACTION, key, B_ACTION[key])
    B_ACTION.each_key(_block_1178)
    B_ACTION = None
N03 = _reopen_class(N03, _base_N03)
# Transpiled by SnakeOil
_base_N03 = globals().get('N03', RubyObject)

class N03(_base_N03):
    B_FULLACTION = Hash({RubyString('汎用詠唱前'): Array([RubyString('一歩前移動'), RubyString('武器掲げ')]), RubyString('汎用詠唱後'): Array([RubyString('武器振りR'), RubyString('ダメージアニメ'), RubyString('座標リセット')]), RubyString('詠唱：タイプ１'): Array([RubyString('汎用詠唱前'), RubyString('自分後ろアニメ81'), RubyString('汎用詠唱後')]), RubyString('詠唱：タイプ２'): Array([RubyString('汎用詠唱前'), RubyString('自分後ろアニメ44'), RubyString('汎用詠唱後')]), RubyString('詠唱：ウィスプ\u3000アイス'): Array([RubyString('汎用詠唱前'), RubyString('自分後ろアニメ109'), RubyString('汎用詠唱後')]), RubyString('詠唱：ファイアの巻物'): Array([RubyString('汎用詠唱前'), RubyString('自分後ろアニメ41'), RubyString('汎用詠唱後')])})

    def _block_1179(key, B_FULLACTION=locals().get('B_FULLACTION')):
        return _aset(_base_N03.FULLACTION, key, B_FULLACTION[key])
    B_FULLACTION.each_key(_block_1179)
    B_FULLACTION = None
N03 = _reopen_class(N03, _base_N03)
# Transpiled by SnakeOil
_base_ATB_SV = globals().get('ATB_SV', RubyObject)

class ATB_SV(_base_ATB_SV):
    REGENERATE_POP_WAIT = Array([40, 80])
ATB_SV = _reopen_class(ATB_SV, _base_ATB_SV)
_base_N03 = globals().get('N03', RubyObject)

class N03(_base_N03):
    for id in range(1, 999 + 1):
        _aset(_base_N03.ACTION, RubyString('自分後ろアニメ') + str(id), Array([RubyString('anime'), id, 0, False, True, False, True, False, False, False]))
N03 = _reopen_class(N03, _base_N03)
_base_RPG__Skill = globals().get('RPG__Skill', RubyObject)

class RPG__Skill(_base_RPG__Skill):

    def chant_action(self):
        if self._id == 142:
            return RubyString('詠唱：ウィスプ\u3000アイス')
        if self.name() == RubyString('ウィスプ\u3000アイス'):
            return RubyString('詠唱：ウィスプ\u3000アイス')
        if self.chant()[0] == 1:
            return RubyString('詠唱：タイプ１')
        elif self.chant()[0] == 2:
            return RubyString('詠唱：タイプ２')
        return RubyString('詠唱：タイプ１')
RPG__Skill = _reopen_class(RPG__Skill, _base_RPG__Skill)
_register_scoped(['RPG', 'Skill'], RPG__Skill)
_base_RPG__Item = globals().get('RPG__Item', RubyObject)

class RPG__Item(_base_RPG__Item):

    def chant_action(self):
        if self._id == 20:
            return RubyString('詠唱：ファイアの巻物')
        if self.name() == RubyString('ファイアの巻物'):
            return RubyString('詠唱：ファイアの巻物')
        if self.chant()[0] == 1:
            return RubyString('詠唱：タイプ１')
        elif self.chant()[0] == 2:
            return RubyString('詠唱：タイプ２')
        return RubyString('詠唱：タイプ１')
RPG__Item = _reopen_class(RPG__Item, _base_RPG__Item)
_register_scoped(['RPG', 'Item'], RPG__Item)
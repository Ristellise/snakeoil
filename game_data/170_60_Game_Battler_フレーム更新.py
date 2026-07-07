# Transpiled by SnakeOil
ATB.ver('Game_Battler2_frame_update', 1.6)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def frame_update(self):
        self.ap_update()
        return self.state_frame_update()

    def ap_update(self):
        if _ruby_truthy(self.chanting_is()):
            self._chant_count += self.chant_gain_point() * ATB.REFRESH_FRAME
        else:
            self._ap += self.ap_gain_point() * ATB.REFRESH_FRAME

    def ap_gain_point(self):
        result = ATB.FRAME_AP_GAIN + self.agi()

        def _block_1158(obj):
            result += obj.ap_gain_plus_agi()
        _RGSS.each(self.feature_objects(), _block_1158)
        if _ruby_truthy(result < ATB.GAUGE_GAIN_MIN):
            result = ATB.GAUGE_GAIN_MIN
        result *= self.frame_rate()
        return result

    def chant_gain_point(self):
        result = ATB.FRAME_AP_GAIN + self.agi()

        def _block_1159(obj):
            result += obj.chant_gain_plus_agi(self._chant_type)
        _RGSS.each(self.feature_objects(), _block_1159)
        if _ruby_truthy(result < ATB.GAUGE_GAIN_MIN):
            result = ATB.GAUGE_GAIN_MIN
        result *= self.frame_rate()
        return result

    def frame_rate(self):
        result = 1.0

        def _block_1160(obj):
            result *= obj.frame_rate()
        _RGSS.each(self.feature_objects(), _block_1160)
        return result
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def frame_rate(self):
        if not _ruby_truthy(self._frame_rate):
            self._frame_rate = int(g.group_1) / 100.0 if _ruby_truthy(RE_MATCH(self._note, '<フレーム速度=(\\\\d+)>')) else 1.0
        return self._frame_rate

    def ap_gain_plus_agi(self):
        if not _ruby_truthy(self._ap_gain_plus_agi):
            self._ap_gain_plus_agi = int(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<ＡＰ敏捷=(\\\\-*\\\\d+)>')) else 0
        return self._ap_gain_plus_agi

    def chant_gain_plus_agi(self, type):
        if not _ruby_truthy(self.chant_gain_plus_agi_type().include_is(type)):
            return 0
        if not _ruby_truthy(self._chant_gain_plus_agi):
            self._chant_gain_plus_agi = int(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<詠唱敏捷=(\\\\-*\\\\d+)>')) else 0
        return self._chant_gain_plus_agi

    def chant_gain_plus_agi_type(self):
        if not _ruby_truthy(self._chant_gain_plus_agi_type):
            self._chant_gain_plus_agi_type = self.eval(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<詠唱敏捷タイプ=(\\\\[[-\\\\d,]+\\\\])>')) else Array([])
        return self._chant_gain_plus_agi_type
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    g.atb_ap_gauge_color_new = True

    def ap_gauge_color_nil(self):
        color = Array([])
        _aset(color, 0, Color(32, 32, 64))
        _aset(color, 1, Color(160, 96, 224))
        _aset(color, 2, Color(192, 128, 255))
        if _ruby_truthy(self.cst(27, 29)):
            _aset(color, 1, Color(240, 192, 64))
            _aset(color, 2, Color(255, 255, 64))
        if _ruby_truthy(self.cst(40)):
            _aset(color, 1, Color(240, 192, 64))
            _aset(color, 2, Color(255, 255, 64))
        elif _ruby_truthy(self.cst(44)):
            _aset(color, 1, Color(226, 266, 0))
            _aset(color, 2, Color(164, 245, 0))
        elif _ruby_truthy(self.cst(37)):
            _aset(color, 1, Color(160, 148, 224))
            _aset(color, 2, Color(192, 180, 255))
        elif True:
            pass
        if _ruby_truthy(self.cst(39)):
            _aset(color, 0, Color(64, 64, 64))
            _aset(color, 1, Color(160, 160, 160))
            _aset(color, 2, Color(160, 160, 160))
        return color

    def ap_gauge_color_1(self):
        color = Array([])
        _aset(color, 0, Color(32, 32, 64))
        _aset(color, 1, Color(255, 156, 64))
        _aset(color, 2, Color(255, 59, 0))
        if _ruby_truthy(self.cst(28, 29)):
            _aset(color, 1, Color(226, 266, 0))
            _aset(color, 2, Color(164, 245, 0))
        if _ruby_truthy(self.cst(37)):
            _aset(color, 1, Color(255, 156, 154))
            _aset(color, 2, Color(255, 59, 90))
        if _ruby_truthy(self.cst(39)):
            _aset(color, 0, Color(64, 64, 64))
            _aset(color, 1, Color(160, 160, 160))
            _aset(color, 2, Color(160, 160, 160))
        return color

    def ap_gauge_color_2(self):
        color = Array([])
        _aset(color, 0, Color(32, 32, 64))
        _aset(color, 1, Color(165, 251, 255))
        _aset(color, 2, Color(100, 251, 255))
        if _ruby_truthy(self.cst(28, 29)):
            _aset(color, 1, Color(226, 266, 0))
            _aset(color, 2, Color(164, 245, 0))
        if _ruby_truthy(self.cst(44)):
            _aset(color, 1, Color(226, 266, 0))
            _aset(color, 2, Color(164, 245, 0))
        elif _ruby_truthy(self.cst(37)):
            _aset(color, 1, Color(45, 255, 58))
            _aset(color, 2, Color(10, 255, 58))
        elif True:
            pass
        if _ruby_truthy(self.cst(39)):
            _aset(color, 0, Color(64, 64, 64))
            _aset(color, 1, Color(160, 160, 160))
            _aset(color, 2, Color(160, 160, 160))
        return color

    def ap_gauge_color_3(self):
        return self.ap_gauge_color_2()

    def ap_gauge_color_4(self):
        color = Array([])
        _aset(color, 0, Color(32, 32, 64))
        _aset(color, 1, Color(160, 96, 224))
        _aset(color, 2, Color(192, 128, 255))
        return color
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
# Transpiled by SnakeOil
_base_LNX09 = globals().get('LNX09', RubyObject)

class LNX09(_base_LNX09):
    DEFAULT_MAP_SPEED_RATE = 4
    DEFAULT_BATTLE_SPEED_RATE = 3
    RE_ANISPEED = '\\\\[(\\\\d+)\\\\]'
LNX09 = _reopen_class(LNX09, _base_LNX09)
if _ruby_truthy(g.lnx_include == None):
    g.lnx_include = Hash({})
_aset(g.lnx_include, 'lnx09', 100)
print(RubyString('OK:LNX09_アニメーション速度変更'))
_base_RPG__Animation = globals().get('RPG__Animation', RubyObject)

class RPG__Animation(_base_RPG__Animation):

    def speed_rate(self):
        if _ruby_truthy(self._speed_rate != None):
            return self._speed_rate
        re = RE_MATCH(LNX09.RE_ANISPEED, self.name())
        self._speed_rate = Array([int(g.group_1), 1]).max() if _ruby_truthy(re) else False
RPG__Animation = _reopen_class(RPG__Animation, _base_RPG__Animation)
_register_scoped(['RPG', 'Animation'], RPG__Animation)
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):

    def set_animation_rate(self):
        default = LNX09.DEFAULT_MAP_SPEED_RATE
        self._ani_rate = self._animation.speed_rate() if _ruby_truthy(self._animation.speed_rate()) else default
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):

    def set_animation_rate(self):
        default = LNX09.DEFAULT_BATTLE_SPEED_RATE
        self._ani_rate = self._animation.speed_rate() if _ruby_truthy(self._animation.speed_rate()) else default
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
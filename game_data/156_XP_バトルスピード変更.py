# Transpiled by SnakeOil
_base_LNX10 = globals().get('LNX10', RubyObject)

class LNX10(_base_LNX10):
    BASE_WAIT = 5
    SHORT_WAIT = 2
    FAST_KEY = Array(['C', 'A'])
    FAST_SPEED = 4.0
    EFFECT_FAST = True
    NO_FAST_TYPE = Array(['boss_collapse', 'target_whiten', 'command_whiten'])
    ANIMATION_OMIT = 4
    EFFECT_OMIT = 2
    ADS_FAST_FAST = True
LNX10 = _reopen_class(LNX10, _base_LNX10)
if _ruby_truthy(g.lnx_include == None):
    g.lnx_include = Hash({})
_aset(g.lnx_include, 'lnx10', 100)
print(RubyString('OK:LNX10_バトルスピード調整'))
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('battle_fastforward')
    lnx10_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.lnx10_initialize()
        self._battle_fastforward = False
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):
    attr_reader('ani_duration')
    attr_reader('effect_duration')

    def update_animation(self):
        super().update_animation()
        if not _ruby_truthy(g.game_temp.battle_fastforward()):
            return
        if not _ruby_truthy(self.animation_is()):
            return
        if _ruby_truthy(self._ani_duration % self._ani_rate > 1 and LNX10.EFFECT_FAST):
            self._ani_duration -= self._ani_duration % self._ani_rate - 1
    lnx10_update_effect = locals().get('update_effect') or getattr(_base_Sprite_Battler, 'update_effect', None)

    def update_effect(self):
        self.lnx10_update_effect()
        if not _ruby_truthy(g.game_temp.battle_fastforward()):
            return
        if _ruby_truthy(LNX10.NO_FAST_TYPE.include_is(self._effect_type)):
            return
        if _ruby_truthy(self._effect_duration > 1 and LNX10.EFFECT_FAST):
            self._effect_duration -= 1

    def update_blink(self):
        self.opacity = 255
        if _ruby_truthy(self._effect_duration % 10 >= 5):
            return self.flash(None, 1)
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):

    def animation_is(self):
        skip = LNX10.ANIMATION_OMIT

        def _block_1126(sprite):
            return sprite.ani_duration() > skip
        return self.battler_sprites().any_is(_block_1126)

    def effect_is(self):
        skip = LNX10.EFFECT_OMIT

        def _block_1127(sprite):
            return sprite.effect_duration() > skip
        return self.battler_sprites().any_is(_block_1127)
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def base_wait(self, duration):
        return Array([duration * LNX10.BASE_WAIT / 100, 0 if _ruby_truthy(duration <= 0) else 1]).max()
    lnx10_update_for_wait = locals().get('update_for_wait') or getattr(_base_Scene_Battle, 'update_for_wait', None)

    def update_for_wait(self):
        self.lnx10_update_for_wait()
        return self.show_fast_is()

    def wait(self, duration):
        duration = self.base_wait(duration)
        skip = duration / LNX10.FAST_SPEED

        def _block_1128(i):
            if _ruby_truthy(i < skip or not self.show_fast_is()):
                return self.update_for_wait()
        _RGSS.times(duration, _block_1128)
        g.game_temp.battle_fastforward = False

    def show_fast_is(self):
        fast = LNX10.FAST_KEY.collect().include_is(True)
        g.game_temp.battle_fastforward = fast

    def abs_wait(self, duration):
        duration = self.base_wait(duration)
        if _ruby_truthy(LNX10.ADS_FAST_FAST):
            skip = duration / LNX10.FAST_SPEED

            def _block_1129(i):
                if _ruby_truthy(i < skip or not self.show_fast_is()):
                    return self.update_for_wait()
            _RGSS.times(duration, _block_1129)
        else:

            def _block_1130(i):
                return self.update_for_wait()
            _RGSS.times(duration, _block_1130)
        g.game_temp.battle_fastforward = False

    def abs_wait_short(self):
        return self.abs_wait(LNX10.SHORT_WAIT)
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
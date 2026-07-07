# Transpiled by SnakeOil
_base_Rokan = globals().get('Rokan', RubyObject)

class Rokan(_base_Rokan):
    _base_Title_in_Reffect = globals().get('Title_in_Reffect', RubyObject)

    class Title_in_Reffect(_base_Title_in_Reffect):
        Reffective = True
        ReffectType = 21
        NoiseEffective = False
    Title_in_Reffect = _reopen_class(Title_in_Reffect, _base_Title_in_Reffect)
Rokan = _reopen_class(Rokan, _base_Rokan)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('特殊エフェクト - タイトル表示プラグイン'), True)
_base_Scene_Title = globals().get('Scene_Title', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Title(_base_Scene_Title):
    include(lambda: Rokan.Title_in_Reffect)
    _reffect_start = locals().get('start') or getattr(_base_Scene_Title, 'start', None)

    def start(self):
        self._reffect_start()
        return self.create_reffect()
    _reffect_terminate = locals().get('terminate') or getattr(_base_Scene_Title, 'terminate', None)

    def terminate(self):
        self._reffect_terminate()
        return self.dispose_reffect()
    if not _ruby_truthy(g._bang):
        _reffect_update = locals().get('update') or getattr(_base_Scene_Title, 'update', None)

    def update(self):
        self._reffect_update()
        return self.update_reffect()

    def create_reffect(self):
        if _ruby_truthy(self.Reffective):
            self._re_add_count = 0
            self._viewport = Viewport()
            self._viewport.z = 70
            g.game_system.r_effect_type = self.ReffectType
        if _ruby_truthy(self.NoiseEffective):
            g.game_temp.r_noise_effect_spriteset = Spriteset_Noise()
            return g.game_system.start_noise()

    def dispose_reffect(self):
        if _ruby_truthy(self.Reffective):
            g.game_system.r_effect_type = 0
            g.game_temp.dispose_r_effect()
            self._viewport.dispose()
        if _ruby_truthy(self.NoiseEffective and g.game_temp.r_noise_effect_spriteset()):
            g.game_system.r_noise_effect = False
            return g.game_temp.r_noise_effect_spriteset().dispose_noise()

    def update_reffect(self):
        if _ruby_truthy(self.Reffective):
            if not _ruby_truthy(g.game_system.r_effect_type() == 0):
                if _ruby_truthy(self._re_add_count == 0):
                    if g.game_system.r_effect_type() in range(1, 10 + 1):
                        sprite = Sprite_Reffect_Diffusion(self._viewport)
                    elif g.game_system.r_effect_type() in range(21, 30 + 1):
                        sprite = Sprite_Reffect_Spiral(self._viewport)
                    g.game_temp.r_effect_sprites() << sprite
                    self._re_add_count = 10
                self._re_add_count -= 1

            def _block_1349(sprite):
                return sprite.update()
            _RGSS.each(g.game_temp.r_effect_sprites(), _block_1349)
        if _ruby_truthy(self.NoiseEffective and g.game_temp.r_noise_effect_spriteset()):
            return g.game_temp.r_noise_effect_spriteset().update()
    _reffect_create_background = locals().get('create_background') or getattr(_base_Scene_Title, 'create_background', None)

    def create_background(self):
        self._reffect_create_background()
        self._sprite2.z = 80
    _reffect_create_command_window = locals().get('create_command_window') or getattr(_base_Scene_Title, 'create_command_window', None)

    def create_command_window(self):
        self._reffect_create_command_window()
        self._command_window.z = 95
Scene_Title = _reopen_class(Scene_Title, _base_Scene_Title)
# Transpiled by SnakeOil
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('スクリーンノイズ'), True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('r_noise_effect_spriteset')

    def start_noiseB(self):
        return self._r_noise_effect_spriteset.start_noiseB()

    def end_noiseB(self):
        return self._r_noise_effect_spriteset.end_noiseB()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('r_noise_effect')
    r_noise_effect_initializeB = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self.r_noise_effect_initializeB()
        self._r_noise_effect = False

    def start_noiseB(self):
        g.game_temp.start_noiseB()
        self._r_noise_effect = True

    def end_noiseB(self):
        g.game_temp.end_noiseB()
        self._r_noise_effect = False
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_noiseB(self):
        return g.game_system.start_noiseB()

    def end_noiseB(self):
        return g.game_system.end_noiseB()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Spriteset_Noise = globals().get('Spriteset_Noise', RubyObject)

class Spriteset_Noise(_base_Spriteset_Noise):

    def __init__(self):
        self.create_noise()
        if _ruby_truthy(g.game_system.r_noise_effect()):
            self.start_noiseB()

    def create_noise(self):
        self._viewport_base = Viewport(0, 0, 640, 480)
        self._viewport_line = Viewport(0, 0, 640, 480)
        self._viewport_dot = Viewport(0, 0, 640, 480)
        self._viewport_base.z = 90
        self._viewport_line.z = self._viewport_base.z() + 1
        self._viewport_dot.z = self._viewport_line.z() + 1
        self._base_sprite = NoiseBase_Sprite(self._viewport_base)
        self._line_sprites = Array([])
        self._line_sprites << NoiseLine_Sprite(self._viewport_line, 50)
        self._line_sprites << NoiseLine_Sprite(self._viewport_line, 350)
        self._line_sprites << NoiseLine_Sprite(self._viewport_line, 400)
        self._line_sprites << NoiseLine_Sprite(self._viewport_line, 500)
        self._dot_sprite = NoiseDot_Sprite(self._viewport_dot)

    def dispose_noise(self):
        self._base_sprite.dispose()

        def _block_1342(sprite):
            return sprite.dispose()
        _RGSS.each(self._line_sprites, _block_1342)
        return self._dot_sprite.dispose()

    def start_noiseB(self):
        self._base_sprite.visible = True

        def _block_1343(sprite):
            sprite.visible = True
        _RGSS.each(self._line_sprites, _block_1343)
        self._dot_sprite.visible = True

    def end_noiseB(self):
        self._base_sprite.visible = False

        def _block_1344(sprite):
            sprite.visible = False
        _RGSS.each(self._line_sprites, _block_1344)
        self._dot_sprite.visible = False

    def update(self):
        if _ruby_truthy(g.game_system.r_noise_effect() and Graphics.frame_count() % 3 == 0):
            self._base_sprite.update()

            def _block_1345(sprite):
                return sprite.update()
            _RGSS.each(self._line_sprites, _block_1345)
            return self._dot_sprite.update()
Spriteset_Noise = _reopen_class(Spriteset_Noise, _base_Spriteset_Noise)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    r_noise_effect_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        self._r_noise_effect_set = Spriteset_Noise()
        g.game_temp.r_noise_effect_spriteset = self._r_noise_effect_set
        self.r_noise_effect_initialize()
    r_noise_effect_dispose = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        self.r_noise_effect_dispose()
        return self._r_noise_effect_set.dispose_noise()
    r_noise_effect_update = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self.r_noise_effect_update()
        return self.update_noise_effect()

    def update_noise_effect(self):
        return self._r_noise_effect_set.update()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
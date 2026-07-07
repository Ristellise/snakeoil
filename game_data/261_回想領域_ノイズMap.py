# Transpiled by SnakeOil
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('スクリーンノイズ'), True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('r_noise_effect_spriteset')

    def start_noise(self):
        return self._r_noise_effect_spriteset.start_noise()

    def end_noise(self):
        return self._r_noise_effect_spriteset.end_noise()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('r_noise_effect')
    r_noise_effect_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self.r_noise_effect_initialize()
        self._r_noise_effect = False

    def start_noise(self):
        g.game_temp.start_noise()
        self._r_noise_effect = True

    def end_noise(self):
        g.game_temp.end_noise()
        self._r_noise_effect = False
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_noise(self):
        return g.game_system.start_noise()

    def end_noise(self):
        return g.game_system.end_noise()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_NoiseBase_Sprite = globals().get('NoiseBase_Sprite', globals().get('Sprite', _RGSS.Sprite))

class NoiseBase_Sprite(_base_NoiseBase_Sprite):

    def __init__(self, viewport):
        super().__init__(viewport)
        self.bitmap = Cache.system(RubyString('noise_base'))
        self.visible = False
        self.blend_type = 1
        self._blink = True
        self.update()

    def update(self):
        self.x = -rand(self.bitmap().width() - 640)
        self.opacity = 70 if _ruby_truthy(self._blink) else 155
        self._blink ^= True
NoiseBase_Sprite = _reopen_class(NoiseBase_Sprite, _base_NoiseBase_Sprite)
_base_NoiseLine_Sprite = globals().get('NoiseLine_Sprite', globals().get('Sprite', _RGSS.Sprite))

class NoiseLine_Sprite(_base_NoiseLine_Sprite):
    VX = Array([-2, -1, -1, 0, 1, 1, 2])
    OS = Array([-50, -20, -10, 0, 10, 20, 30, 50])

    def __init__(self, viewport, start_x):
        super().__init__(viewport)
        self.bitmap = Cache.system(RubyString('noise_line'))
        self.visible = False
        self.x = start_x
        self._vector_x = self.VX[rand(len(self.VX))]
        self._opacity_speed = self.OS[rand(len(self.OS))]
        self.update()

    def update(self):
        self.x = Array([Array([self.x() + self._vector_x, 0]).max(), 640]).min()
        self.y = -rand(self.bitmap().height() - 480)
        self.opacity += self._opacity_speed
        if _ruby_truthy(rand(6) == 0):
            self._vector_x = self.VX[rand(len(self.VX))]
        if _ruby_truthy(rand(6) == 0):
            self._opacity_speed = self.OS[rand(len(self.OS))]
NoiseLine_Sprite = _reopen_class(NoiseLine_Sprite, _base_NoiseLine_Sprite)
_base_NoiseDot_Sprite = globals().get('NoiseDot_Sprite', globals().get('Sprite', _RGSS.Sprite))

class NoiseDot_Sprite(_base_NoiseDot_Sprite):

    def __init__(self, viewport):
        super().__init__(viewport)
        self.bitmap = Cache.system(RubyString('noise_dot'))
        self.visible = False
        self.update()

    def update(self):
        if _ruby_truthy(rand(50) == 0):
            self.zoom_x = (rand(100) + 1) / 100.0
            self.zoom_y = (rand(100) + 1) / 100.0
            self.angle = rand(360)
            self.x = rand(640)
            self.y = rand(480)
            self.opacity = 200
        else:
            self.opacity = 0
NoiseDot_Sprite = _reopen_class(NoiseDot_Sprite, _base_NoiseDot_Sprite)
_base_Spriteset_Noise = globals().get('Spriteset_Noise', RubyObject)

class Spriteset_Noise(_base_Spriteset_Noise):

    def __init__(self):
        self.create_noise()
        if _ruby_truthy(g.game_system.r_noise_effect()):
            self.start_noise()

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

        def _block_1338(sprite):
            return sprite.dispose()
        _RGSS.each(self._line_sprites, _block_1338)
        return self._dot_sprite.dispose()

    def start_noise(self):
        self._base_sprite.visible = True

        def _block_1339(sprite):
            sprite.visible = True
        _RGSS.each(self._line_sprites, _block_1339)
        self._dot_sprite.visible = True

    def end_noise(self):
        self._base_sprite.visible = False

        def _block_1340(sprite):
            sprite.visible = False
        _RGSS.each(self._line_sprites, _block_1340)
        self._dot_sprite.visible = False

    def update(self):
        if _ruby_truthy(g.game_system.r_noise_effect() and Graphics.frame_count() % 3 == 0):
            self._base_sprite.update()

            def _block_1341(sprite):
                return sprite.update()
            _RGSS.each(self._line_sprites, _block_1341)
            return self._dot_sprite.update()
Spriteset_Noise = _reopen_class(Spriteset_Noise, _base_Spriteset_Noise)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    r_noise_effect_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

    def __init__(self):
        self._r_noise_effect_set = Spriteset_Noise()
        g.game_temp.r_noise_effect_spriteset = self._r_noise_effect_set
        self.r_noise_effect_initialize()
    r_noise_effect_dispose = locals().get('dispose') or getattr(_base_Spriteset_Map, 'dispose', None)

    def dispose(self):
        self.r_noise_effect_dispose()
        return self._r_noise_effect_set.dispose_noise()
    r_noise_effect_update = locals().get('update') or getattr(_base_Spriteset_Map, 'update', None)

    def update(self):
        self.r_noise_effect_update()
        return self.update_noise_effect()

    def update_noise_effect(self):
        return self._r_noise_effect_set.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
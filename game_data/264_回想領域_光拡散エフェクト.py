# Transpiled by SnakeOil
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('光拡散エフェクト'), True)
_base_Reffect = globals().get('Reffect', RubyObject)

class Reffect(_base_Reffect):
    cls_span = False

    def __init__(self, viewport):
        self._sp = Array([0, 0])
        self._ma = Array([0.0, 0.0])
        self._rd = 0.0
        super().__init__(viewport)
        self.blend_type = 1
        self.cls_span ^= True

    def width(self):
        return Graphics.width()

    def height(self):
        return Graphics.height()

    def set_zoom(self, value):
        self.zoom_x = self.zoom_y = value

    def setGraphic(self, filename):
        self.bitmap = Cache.system(filename)
        self.ox = self.bitmap().width() / 2
        self.oy = self.bitmap().height() / 2

    def setStartPosition(self, typeX, typeY):
        if typeX == 0:
            _aset(self._sp, 0, rand(self.width() + 100) - 50)
        elif typeX == 1:
            _aset(self._sp, 0, -30)
        elif typeX == 2:
            _aset(self._sp, 0, self.width() / 2)
        elif typeX == 3:
            _aset(self._sp, 0, self.width() + 30)
        if typeY == 0:
            _aset(self._sp, 1, rand(self.height() + 50) - 25)
        elif typeY == 1:
            _aset(self._sp, 1, -30)
        elif typeY == 2:
            _aset(self._sp, 1, self.height() / 2)
        elif typeY == 3:
            _aset(self._sp, 1, self.height() + 30)
        self.x = self._sp[0]
        self.y = self._sp[1]

    def setMoveAngle(self, ax, ay=None):
        if ay is None:
            ay = self.ax()
        _aset(self._ma, 0, Math.cos(ax * 0.01))
        return _aset(self._ma, 1, Math.sin(ay * 0.01))

    def getX(self):
        return self._sp[0] + self._rd * self._ma[0]

    def getY(self):
        return self._sp[1] + self._rd * self._ma[1]

    def getZoom(self):
        return (self._rd * self._ma[1] / self.width() / 1.5 + 0.8) * (self.opacity() / 200.0)
Reffect = _reopen_class(Reffect, _base_Reffect)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('r_effect_sprites')
    r_effect_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.r_effect_initialize()
        self._r_effect_sprites = Array([])

    def dispose_r_effect(self):

        def _block_1347(sprite):
            return sprite.dispose()
        _RGSS.each(self._r_effect_sprites, _block_1347)
        self._r_effect_sprites = Array([])
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('r_effect_type')
    r_effect_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self.r_effect_initialize()
        self._r_effect_type = 0

    def start_effect(self, type):
        if _ruby_truthy(self._r_effect_type != type):
            g.game_temp.dispose_r_effect()
        self._r_effect_type = type

    def end_effect(self):
        g.game_temp.dispose_r_effect()
        self._r_effect_type = 0

    def end_effect_fade(self):
        self._r_effect_type = 0
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_effect(self, type):
        return g.game_system.start_effect(type)

    def end_effect(self):
        return g.game_system.end_effect()

    def end_effect_fade(self):
        return g.game_system.end_effect_fade()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Sprite_Reffect_Diffusion = globals().get('Sprite_Reffect_Diffusion', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Reffect_Diffusion(_base_Sprite_Reffect_Diffusion):
    include(lambda: Reffect)

    def __init__(self, viewport):
        super().__init__(viewport)
        if g.game_system.r_effect_type() == 1:
            self._rd = float(rand(self.width() / 3))
            self._moveSpeed = (rand(50) + 1) * 0.01 + 0.5
            self._existCount = rand(100) + 80
            self.setStartPosition(2, 2)
            self.setMoveAngle(rand(2 * Math.PI * 100))
            self.setGraphic(RubyString('RE_001'))
        elif g.game_system.r_effect_type() == 2:
            self._rd = float(rand(self.width() / 3)) + 30.0
            self._moveSpeed = (rand(50) + 1) * -0.01 - 0.5
            self._existCount = rand(100) + 90
            self.setStartPosition(2, 2)
            self.setMoveAngle(rand(2 * Math.PI * 100))
            self.setGraphic(RubyString('RE_001'))
        elif g.game_system.r_effect_type() == 3:
            self._rd = float(rand(self.width() / 2))
            self._moveSpeed = (rand(50) + 1) * 0.01 + 0.5
            self._existCount = rand(100) + 80
            self.setStartPosition(2, 1)
            self.setMoveAngle(rand(2 * Math.PI * 100), rand(Math.PI * 100))
            self.setGraphic(RubyString('RE_001'))
        elif g.game_system.r_effect_type() == 4:
            self._rd = float(rand(self.width() / 2))
            self._moveSpeed = (rand(50) + 1) * 0.01 + 0.5
            self._existCount = rand(100) + 80
            self.setStartPosition(0, 1)
            self.setMoveAngle(rand(2 * Math.PI * 100), rand(Math.PI * 100))
            self.setGraphic(RubyString('RE_001'))
        elif g.game_system.r_effect_type() == 5:
            self._rd = float(rand(self.width() / 2))
            self._moveSpeed = (rand(50) + 1) * 0.01 + 0.5
            self._existCount = rand(100) + 120
            self.setStartPosition(3, 1)
            self.setMoveAngle(rand(Math.PI * 100) + 90, rand(Math.PI * 100))
            self.setGraphic(RubyString('RE_001'))
        self._maxOpacity = rand(160) + 40
        self.opacity = 1

    def update(self):
        if _ruby_truthy(self.opacity() == 0):
            self.dispose()
            return g.game_temp.r_effect_sprites().delete(self)
        else:
            self._existCount -= 1
            self._rd = Array([self._rd + self._moveSpeed, 0.0]).max()
            self.x = self.getX()
            self.y = self.getY()
            self.zoom = self.getZoom()
            self.opacity = Array([self.opacity() + (1 if _ruby_truthy(self._existCount > 0) else -1), self._maxOpacity]).min()
Sprite_Reffect_Diffusion = _reopen_class(Sprite_Reffect_Diffusion, _base_Sprite_Reffect_Diffusion)
_base_Sprite_Reffect_Spiral = globals().get('Sprite_Reffect_Spiral', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Reffect_Spiral(_base_Sprite_Reffect_Spiral):
    include(lambda: Reffect)

    def __init__(self, viewport):
        super().__init__(viewport)
        if g.game_system.r_effect_type() == 21:
            self._rd = float(rand(200) + 1)
            self._moveSpeed = 5.0 - self._rd / 50.0
            self._nextAngle = float(rand(360))
            self._collapseSpeed = 1
            self.setStartPosition(2, 3)
            self.setGraphic(RubyString('RE_002'))
        elif g.game_system.r_effect_type() == 22:
            self._rd = float(rand(40) + 1)
            self._moveSpeed = (rand(100) + 1) * 0.01 + 1.0
            self._nextAngle = float(rand(360))
            self._collapseSpeed = 2 if _ruby_truthy(rand(3) == 0) else 1
            self.setStartPosition(0, 3)
            self.setGraphic(RubyString('RE_002'))
        elif g.game_system.r_effect_type() == 23:
            self._rd = 180
            self._moveSpeed = 1.7
            self._nextAngle = 0.0 if _ruby_truthy(self.cls_span) else 180.0
            self._collapseSpeed = 0
            self.setStartPosition(2, 3)
            self.setGraphic(RubyString('RE_002'))
        self._floteY = float(self.y())

    def update(self):
        if _ruby_truthy(self.y() <= -self.oy() or self.opacity() == 0):
            self.dispose()
            return g.game_temp.r_effect_sprites().delete(self)
        else:
            self._nextAngle += Array([self._moveSpeed, 2]).min()
            if _ruby_truthy(self._nextAngle >= 360):
                self._nextAngle = 0.0
            self.setMoveAngle(self._nextAngle * 1.74533)
            self.x = self.getX()
            self.y = _augassign_attr(self, 'floteY', '-', self._moveSpeed).round()
            self.zoom = self.getZoom()
            self.opacity -= self._collapseSpeed
Sprite_Reffect_Spiral = _reopen_class(Sprite_Reffect_Spiral, _base_Sprite_Reffect_Spiral)
_base_Sprite_Reffect_Snow = globals().get('Sprite_Reffect_Snow', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Reffect_Snow(_base_Sprite_Reffect_Snow):
    include(lambda: Reffect)

    def __init__(self, viewport):
        super().__init__(viewport)
        self.setStartPosition(0, 1)
        self.setGraphic(RubyString('RE_003'))
        if rand(100) in range(0, 49 + 1):
            self.zoom = (3 + rand(2)) / 10.0
        elif rand(100) in range(50, 89 + 1):
            self.zoom = (6 + rand(2)) / 10.0
        elif rand(100) in range(90, 99 + 1):
            self.zoom = (9 + rand(2)) / 10.0
        self.z = self.zoom_x() * 10
        self._moveSpeed = self.zoom_x() * 1.6
        self._floteY = float(self.y())
        self._rd = float(rand(10) + 1)
        self._nextAngle = float(rand(360))
        self._existCount = 1500

    def update(self):
        if _ruby_truthy(self.y() > self.height() or self.opacity() == 0):
            self.dispose()
            return g.game_temp.r_effect_sprites().delete(self)
        else:
            self._existCount -= 3
            self._nextAngle += Array([self._moveSpeed, 2]).min()
            if _ruby_truthy(self._nextAngle >= 360):
                self._nextAngle = 0.0
            self.setMoveAngle(self._nextAngle * 1.74533)
            self.x = self.getX()
            self.y = _augassign_attr(self, 'floteY', '+', self._moveSpeed).round()
            self.opacity = self._existCount
Sprite_Reffect_Snow = _reopen_class(Sprite_Reffect_Snow, _base_Sprite_Reffect_Snow)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    cls_re_add_count = 0
    r_effect_dispose = locals().get('dispose') or getattr(_base_Spriteset_Map, 'dispose', None)

    def dispose(self):
        self.r_effect_dispose()
        return g.game_temp.dispose_r_effect()
    r_effect_update = locals().get('update') or getattr(_base_Spriteset_Map, 'update', None)

    def update(self):
        self.r_effect_update()
        return self.update_r_effect()

    def update_r_effect(self):
        if not _ruby_truthy(g.game_system.r_effect_type() == 0):
            if _ruby_truthy(self.cls_re_add_count == 0):
                if g.game_system.r_effect_type() in range(1, 10 + 1):
                    sprite = Sprite_Reffect_Diffusion(self._viewport3)
                    self.cls_re_add_count = 10
                elif g.game_system.r_effect_type() in range(21, 30 + 1):
                    sprite = Sprite_Reffect_Spiral(self._viewport3)
                    self.cls_re_add_count = 10
                elif g.game_system.r_effect_type() in range(31, 40 + 1):
                    sprite = Sprite_Reffect_Snow(self._viewport3)
                    self.cls_re_add_count = 20
                g.game_temp.r_effect_sprites() << sprite
            self.cls_re_add_count -= 1

        def _block_1348(sprite):
            return sprite.update()
        return _RGSS.each(g.game_temp.r_effect_sprites(), _block_1348)
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
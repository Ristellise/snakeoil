# Transpiled by SnakeOil
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('天候：舞い上がる光'), True)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def soar_photon(self, type=False):
        return self.screen().change_weather('photon2' if _ruby_truthy(type) else 'photon1', 1, 0)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Spriteset_Weather = globals().get('Spriteset_Weather', RubyObject)

class Spriteset_Weather(_base_Spriteset_Weather):
    WSP_TYPE1 = 'photon1'
    WSP_TYPE2 = 'photon2'
    soar_photon_initialize = locals().get('__init__') or getattr(_base_Spriteset_Weather, '__init__', None)

    def __init__(self, viewport=None):
        self.soar_photon_initialize(viewport)
        self.create_photon_bitmap()

    def photon_color1(self):
        return Color(200, 255, 255, 120)

    def photon_color2(self):
        return Color(170, 255, 255, 255)

    def create_photon_bitmap(self):
        self._photon_bitmap = Bitmap(6, 6)
        self._photon_bitmap.fill_rect(0, 1, 6, 4, self.photon_color1())
        self._photon_bitmap.fill_rect(1, 0, 4, 6, self.photon_color1())
        self._photon_bitmap.fill_rect(1, 2, 4, 2, self.photon_color2())
        return self._photon_bitmap.fill_rect(2, 1, 2, 4, self.photon_color2())
    soar_photon_dispose = locals().get('dispose') or getattr(_base_Spriteset_Weather, 'dispose', None)

    def dispose(self):
        self.soar_photon_dispose()
        return self._photon_bitmap.dispose()

    def create_new_photon(self, sprite):
        sprite.x = rand(640) - 50 + self._ox
        sprite.y = rand(480) + 50 + self._oy
        sprite.opacity = rand(76) + 180
        sprite.zoom_x = sprite.zoom_y = 1.0
    set_soar_photon_type = locals().get('set_type') or getattr(_base_Spriteset_Weather, 'set_type', None)

    def set_type(self, type):
        if _ruby_truthy(self._type != type):

            def _block_1346(sprite):
                sprite.zoom_x = sprite.zoom_y = 1.0
            _RGSS.each(self._sprites, _block_1346)
        self.soar_photon_type = type
    soar_photon_update_sprite = locals().get('update_sprite') or getattr(_base_Spriteset_Weather, 'update_sprite', None)

    def update_sprite(self, sprite):
        if _ruby_truthy(self._type == 'photon1' or self._type == 'photon2'):
            if self._type == 'photon1':
                self.update_sprite_photon1(sprite)
            elif self._type == 'photon2':
                self.update_sprite_photon2(sprite)
            sprite.ox = self._ox / sprite.zoom_x()
            sprite.oy = self._oy / sprite.zoom_y()
            if _ruby_truthy(sprite.opacity() < 16):
                return self.create_new_photon(sprite)
        else:
            return self.soar_photon_update_sprite(sprite)

    def update_sprite_photon1(self, sprite):
        sprite.bitmap = self._photon_bitmap
        sprite.y -= 1
        sprite.opacity -= 2

    def update_sprite_photon2(self, sprite):
        sprite.bitmap = self._photon_bitmap
        sprite.y -= 1
        sprite.opacity -= 2
        sprite.zoom_x -= 0.006
        sprite.zoom_y += 0.06
Spriteset_Weather = _reopen_class(Spriteset_Weather, _base_Spriteset_Weather)
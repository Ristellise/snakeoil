# Transpiled by SnakeOil
_base_Spriteset_Weather = globals().get('Spriteset_Weather', RubyObject)

class Spriteset_Weather(_base_Spriteset_Weather):
    attr_accessor('type')
    attr_accessor('ox')
    attr_accessor('oy')
    attr_reader('power')

    def __init__(self, viewport=None):
        self._viewport = viewport
        self.init_members()
        self.create_rain_bitmap()
        self.create_storm_bitmap()
        self.create_snow_bitmap()

    def init_members(self):
        self._type = 'none'
        self._ox = 0
        self._oy = 0
        self._power = 0
        self._sprites = Array([])

    def dispose(self):

        def _block_1004(sprite):
            return sprite.dispose()
        _RGSS.each(self._sprites, _block_1004)
        self._rain_bitmap.dispose()
        self._storm_bitmap.dispose()
        return self._snow_bitmap.dispose()

    def particle_color1(self):
        return Color(255, 255, 255, 192)

    def particle_color2(self):
        return Color(255, 255, 255, 96)

    def create_rain_bitmap(self):
        self._rain_bitmap = Bitmap(7, 42)

        def _block_1005(i):
            return self._rain_bitmap.fill_rect(6 - i, i * 6, 1, 6, self.particle_color1())
        return _RGSS.times(7, _block_1005)

    def create_storm_bitmap(self):
        self._storm_bitmap = Bitmap(34, 64)

        def _block_1006(i):
            self._storm_bitmap.fill_rect(33 - i, i * 2, 1, 2, self.particle_color2())
            self._storm_bitmap.fill_rect(32 - i, i * 2, 1, 2, self.particle_color1())
            return self._storm_bitmap.fill_rect(31 - i, i * 2, 1, 2, self.particle_color2())
        return _RGSS.times(32, _block_1006)

    def create_snow_bitmap(self):
        self._snow_bitmap = Bitmap(6, 6)
        self._snow_bitmap.fill_rect(0, 1, 6, 4, self.particle_color2())
        self._snow_bitmap.fill_rect(1, 0, 4, 6, self.particle_color2())
        self._snow_bitmap.fill_rect(1, 2, 4, 2, self.particle_color1())
        return self._snow_bitmap.fill_rect(2, 1, 2, 4, self.particle_color1())

    def set_power(self, power):
        self._power = power

        def _block_1007():
            return self.add_sprite()
        _RGSS.times(self.sprite_max() - len(self._sprites), _block_1007)

        def _block_1008():
            return self.remove_sprite()
        return _RGSS.times(len(self._sprites) - self.sprite_max(), _block_1008)

    def sprite_max(self):
        return int(self._power * 10)

    def add_sprite(self):
        sprite = Sprite(self._viewport)
        sprite.opacity = 0
        return self._sprites.push(sprite)

    def remove_sprite(self):
        sprite = self._sprites.pop()
        if _ruby_truthy(sprite):
            return sprite.dispose()

    def update(self):
        self.update_screen()

        def _block_1009(sprite):
            return self.update_sprite(sprite)
        return _RGSS.each(self._sprites, _block_1009)

    def update_screen(self):
        return self._viewport.tone().set(-self.dimness(), -self.dimness(), -self.dimness())

    def dimness(self):
        return int(self._power * 6)

    def update_sprite(self, sprite):
        sprite.ox = self._ox
        sprite.oy = self._oy
        if self._type == 'rain':
            self.update_sprite_rain(sprite)
        elif self._type == 'storm':
            self.update_sprite_storm(sprite)
        elif self._type == 'snow':
            self.update_sprite_snow(sprite)
        if _ruby_truthy(sprite.opacity() < 64):
            return self.create_new_particle(sprite)

    def update_sprite_rain(self, sprite):
        sprite.bitmap = self._rain_bitmap
        sprite.x -= 1
        sprite.y += 6
        sprite.opacity -= 12

    def update_sprite_storm(self, sprite):
        sprite.bitmap = self._storm_bitmap
        sprite.x -= 3
        sprite.y += 6
        sprite.opacity -= 12

    def update_sprite_snow(self, sprite):
        sprite.bitmap = self._snow_bitmap
        sprite.x -= 1
        sprite.y += 3
        sprite.opacity -= 12

    def create_new_particle(self, sprite):
        sprite.x = rand(Graphics.width() + 100) - 100 + self._ox
        sprite.y = rand(Graphics.height() + 200) - 200 + self._oy
        sprite.opacity = 160 + rand(96)
Spriteset_Weather = _reopen_class(Spriteset_Weather, _base_Spriteset_Weather)
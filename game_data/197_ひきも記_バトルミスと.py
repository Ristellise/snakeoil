# Transpiled by SnakeOil
_base_TMBMIST = globals().get('TMBMIST', RubyObject)

class TMBMIST(_base_TMBMIST):
    SW_NOUSE = 63
    BLEND_TYPE = 1
    MIST_NUM = 10
TMBMIST = _reopen_class(TMBMIST, _base_TMBMIST)
_base_Sprite_Mist = globals().get('Sprite_Mist', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Mist(_base_Sprite_Mist):

    def __init__(self, viewport):
        super().__init__(viewport)
        self.bitmap = Cache.system(RubyString('mist'))
        self.blend_type = TMBMIST.BLEND_TYPE
        self.ox = self.bitmap().width() / 2
        self.oy = self.bitmap().height() / 2
        self.setup()
        self.z += rand(570)
        self.update_position()

    def setup(self):
        self._base_x = rand(Graphics.width() / 2) + Graphics.width() / 4
        self.z = 20
        self.mirror = rand(3) == 0
        return self.update_position()

    def update_position(self):
        self.x = (self._base_x - Graphics.width() / 2) * self.z() / 128 + self._base_x
        self.y = self.z() / 4 + 160
        self.zoom_x = self.z() * 0.003 + 0.25
        self.zoom_y = self.zoom_x()
        self.opacity = (600 - self.z()) * 4 if _ruby_truthy(self.z() >= 536) else self.z()

    def update(self):
        super().update()
        self.z += 1
        self.z() >= 600
        self.setup()
        return self.update_position()
Sprite_Mist = _reopen_class(Sprite_Mist, _base_Sprite_Mist)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    tmbmist_spriteset_battle_create_battleback1 = locals().get('create_battleback1') or getattr(_base_Spriteset_Battle, 'create_battleback1', None)

    def create_battleback1(self):
        self.tmbmist_spriteset_battle_create_battleback1()
        self._mist_sprites = Array([])
        if not _ruby_truthy(g.game_switches[TMBMIST.SW_NOUSE]):
            self._mist_sprites = Array(TMBMIST.MIST_NUM, lambda: Sprite_Mist(self._viewport1))
    tmbmist_spriteset_battle_dispose_battleback1 = locals().get('dispose_battleback1') or getattr(_base_Spriteset_Battle, 'dispose_battleback1', None)

    def dispose_battleback1(self):
        self.tmbmist_spriteset_battle_dispose_battleback1()

        def _block_1193(sprite):
            return sprite.dispose()
        return _RGSS.each(self._mist_sprites, _block_1193)
    tmbmist_spriteset_battle_update_battleback1 = locals().get('update_battleback1') or getattr(_base_Spriteset_Battle, 'update_battleback1', None)

    def update_battleback1(self):
        self.tmbmist_spriteset_battle_update_battleback1()

        def _block_1194(sprite):
            return sprite.update()
        return _RGSS.each(self._mist_sprites, _block_1194)
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
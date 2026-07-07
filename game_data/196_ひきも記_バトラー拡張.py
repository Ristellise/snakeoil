# Transpiled by SnakeOil
_base_TMBSPREX = globals().get('TMBSPREX', RubyObject)

class TMBSPREX(_base_TMBSPREX):
    NO_MIRROR_TROOP = Array([4, 5])
    NO_MIRROR_ENEMY = Array([181, 182, 183, 184, 185, 186])
    NO_ZOOM_TROOP = Array([5, 6])
    NO_ZOOM_ENEMY = Array([6])
    NO_BREATH_TROOP = Array([])
    NO_BREATH_ENEMY = Array([6])
TMBSPREX = _reopen_class(TMBSPREX, _base_TMBSPREX)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):
    tmbsprex_sprite_battler_initialize = locals().get('__init__') or getattr(_base_Sprite_Battler, '__init__', None)

    def __init__(self, viewport, battler=None):
        self.tmbsprex_sprite_battler_initialize(viewport, battler)
        if _ruby_truthy(battler and (not battler.actor_is())):
            if not _ruby_truthy(TMBSPREX.NO_MIRROR_TROOP.include_is(g.game_troop.troop().id())):
                if not _ruby_truthy(TMBSPREX.NO_MIRROR_ENEMY.include_is(battler.enemy().id())):
                    self.mirror = rand(3) == 0
            if not _ruby_truthy(TMBSPREX.NO_ZOOM_TROOP.include_is(g.game_troop.troop().id())):
                if not _ruby_truthy(TMBSPREX.NO_ZOOM_ENEMY.include_is(battler.enemy().id())):
                    border_y = Graphics.height() * 65 / 100
                    self.zoom_x = (battler.screen_y() - border_y) * 0.005 + 1.0
            if not _ruby_truthy(TMBSPREX.NO_BREATH_TROOP.include_is(g.game_troop.troop().id())):
                if not _ruby_truthy(TMBSPREX.NO_BREATH_ENEMY.include_is(battler.enemy().id())):
                    self._zoom_max = rand(30) + 150
                    self._zoom_count = rand(self._zoom_max)
            self._use_tmbsprex = True
    tmbsprex_sprite_battler_update = locals().get('update') or getattr(_base_Sprite_Battler, 'update', None)

    def update(self):
        self.tmbsprex_sprite_battler_update()
        if _ruby_truthy(self._use_tmbsprex):
            self.zoom_y = self.zoom_x()
            self.z = 0 + self.y()
            if _ruby_truthy(self._zoom_max and self._battler.movable_is()):
                self._zoom_count += 1
                if _ruby_truthy(self._zoom_count == self._zoom_max):
                    self._zoom_count = 0
                f = Math.sin(Math.PI * self._zoom_count / (self._zoom_max / 2))
                self.zoom_y += f * 0.015 + 0.015
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
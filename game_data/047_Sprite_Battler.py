# Transpiled by SnakeOil
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):
    attr_accessor('battler')

    def __init__(self, viewport, battler=None):
        super().__init__(viewport)
        self._battler = battler
        self._battler_visible = False
        self._effect_type = None
        self._effect_duration = 0

    def dispose(self):
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
        return super().dispose()

    def update(self):
        super().update()
        if _ruby_truthy(self._battler):
            self._use_sprite = self._battler.use_sprite_is()
            if _ruby_truthy(self._use_sprite):
                self.update_bitmap()
                self.update_origin()
                self.update_position()
            self.setup_new_effect()
            self.setup_new_animation()
            return self.update_effect()
        else:
            self.bitmap = None
            self._effect_type = None

    def update_bitmap(self):
        new_bitmap = Cache.battler(self._battler.battler_name(), self._battler.battler_hue())
        if _ruby_truthy(self.bitmap() != new_bitmap):
            self.bitmap = new_bitmap
            return self.init_visibility()

    def init_visibility(self):
        self._battler_visible = self._battler.alive_is()
        if not _ruby_truthy(self._battler_visible):
            self.opacity = 0

    def update_origin(self):
        if _ruby_truthy(self.bitmap()):
            self.ox = self.bitmap().width() / 2
            self.oy = self.bitmap().height()

    def update_position(self):
        self.x = self._battler.screen_x()
        self.y = self._battler.screen_y()
        self.z = self._battler.screen_z()

    def setup_new_effect(self):
        if _ruby_truthy(not self._battler_visible and self._battler.alive_is()):
            self.start_effect('appear')
        elif _ruby_truthy(self._battler_visible and self._battler.hidden_is()):
            self.start_effect('disappear')
        elif True:
            pass
        if _ruby_truthy(self._battler_visible and self._battler.sprite_effect_type()):
            self.start_effect(self._battler.sprite_effect_type())
            self._battler.sprite_effect_type = None

    def start_effect(self, effect_type):
        self._effect_type = effect_type
        if self._effect_type == 'appear':
            self._effect_duration = 16
            self._battler_visible = True
        elif self._effect_type == 'disappear':
            self._effect_duration = 32
            self._battler_visible = False
        elif self._effect_type == 'whiten':
            self._effect_duration = 16
            self._battler_visible = True
        elif self._effect_type == 'blink':
            self._effect_duration = 20
            self._battler_visible = True
        elif self._effect_type == 'collapse':
            self._effect_duration = 48
            self._battler_visible = False
        elif self._effect_type == 'boss_collapse':
            self._effect_duration = self.bitmap().height()
            self._battler_visible = False
        elif self._effect_type == 'instant_collapse':
            self._effect_duration = 16
            self._battler_visible = False
        return self.revert_to_normal()

    def revert_to_normal(self):
        self.blend_type = 0
        self.color().set(0, 0, 0, 0)
        self.opacity = 255
        if _ruby_truthy(self.bitmap()):
            self.ox = self.bitmap().width() / 2
        self.src_rect().y = 0

    def setup_new_animation(self):
        if _ruby_truthy(self._battler.animation_id() > 0):
            animation = g.data_animations[self._battler.animation_id()]
            mirror = self._battler.animation_mirror()
            self.start_animation(animation, mirror)
            self._battler.animation_id = 0

    def effect_is(self):
        return self._effect_type != None

    def update_effect(self):
        if _ruby_truthy(self._effect_duration > 0):
            self._effect_duration -= 1
            if self._effect_type == 'whiten':
                self.update_whiten()
            elif self._effect_type == 'blink':
                self.update_blink()
            elif self._effect_type == 'appear':
                self.update_appear()
            elif self._effect_type == 'disappear':
                self.update_disappear()
            elif self._effect_type == 'collapse':
                self.update_collapse()
            elif self._effect_type == 'boss_collapse':
                self.update_boss_collapse()
            elif self._effect_type == 'instant_collapse':
                self.update_instant_collapse()
            if _ruby_truthy(self._effect_duration == 0):
                self._effect_type = None

    def update_whiten(self):
        self.color().set(255, 255, 255, 0)
        self.color().alpha = 128 - (16 - self._effect_duration) * 10

    def update_blink(self):
        self.opacity = 255 if _ruby_truthy(self._effect_duration % 10 < 5) else 0

    def update_appear(self):
        self.opacity = (16 - self._effect_duration) * 16

    def update_disappear(self):
        self.opacity = 256 - (32 - self._effect_duration) * 10

    def update_collapse(self):
        self.blend_type = 1
        self.color().set(255, 128, 128, 128)
        self.opacity = 256 - (48 - self._effect_duration) * 6

    def update_boss_collapse(self):
        alpha = self._effect_duration * 120 / self.bitmap().height()
        self.ox = self.bitmap().width() / 2 + self._effect_duration % 2 * 4 - 2
        self.blend_type = 1
        self.color().set(255, 255, 255, 255 - alpha)
        self.opacity = alpha
        self.src_rect().y -= 1
        if _ruby_truthy(self._effect_duration % 20 == 19):
            return Sound.play_boss_collapse2()

    def update_instant_collapse(self):
        self.opacity = 0
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
# Transpiled by SnakeOil
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):
    cls_ani_checker = Array([])
    cls_ani_spr_checker = Array([])
    cls__reference_count = Hash({})

    def __init__(self, viewport=None):
        super().__init__(viewport)
        self._use_sprite = True
        self._ani_duration = 0

    def dispose(self):
        super().dispose()
        return self.dispose_animation()

    def update(self):
        super().update()
        self.update_animation()
        self.cls_ani_checker.clear()
        return self.cls_ani_spr_checker.clear()

    def animation_is(self):
        return self._animation != None

    def start_animation(self, animation, mirror=False):
        self.dispose_animation()
        self._animation = animation
        if _ruby_truthy(self._animation):
            self._ani_mirror = mirror
            self.set_animation_rate()
            self._ani_duration = self._animation.frame_max() * self._ani_rate + 1
            self.load_animation_bitmap()
            self.make_animation_sprites()
            return self.set_animation_origin()

    def set_animation_rate(self):
        self._ani_rate = 4

    def load_animation_bitmap(self):
        animation1_name = self._animation.animation1_name()
        animation1_hue = self._animation.animation1_hue()
        animation2_name = self._animation.animation2_name()
        animation2_hue = self._animation.animation2_hue()
        self._ani_bitmap1 = Cache.animation(animation1_name, animation1_hue)
        self._ani_bitmap2 = Cache.animation(animation2_name, animation2_hue)
        if _ruby_truthy(self.cls__reference_count.include_is(self._ani_bitmap1)):
            self.cls__reference_count[self._ani_bitmap1] += 1
        else:
            _aset(self.cls__reference_count, self._ani_bitmap1, 1)
        if _ruby_truthy(self.cls__reference_count.include_is(self._ani_bitmap2)):
            self.cls__reference_count[self._ani_bitmap2] += 1
        else:
            _aset(self.cls__reference_count, self._ani_bitmap2, 1)
        return Graphics.frame_reset()

    def make_animation_sprites(self):
        self._ani_sprites = Array([])
        if _ruby_truthy(self._use_sprite and (not self.cls_ani_spr_checker.include_is(self._animation))):

            def _block_1000():
                sprite = Sprite(self.viewport())
                sprite.visible = False
                return self._ani_sprites.push(sprite)
            _RGSS.times(16, _block_1000)
            if _ruby_truthy(self._animation.position() == 3):
                self.cls_ani_spr_checker.push(self._animation)
        self._ani_duplicated = self.cls_ani_checker.include_is(self._animation)
        if _ruby_truthy(not self._ani_duplicated and self._animation.position() == 3):
            return self.cls_ani_checker.push(self._animation)

    def set_animation_origin(self):
        if _ruby_truthy(self._animation.position() == 3):
            if _ruby_truthy(self.viewport() == None):
                self._ani_ox = Graphics.width() / 2
                self._ani_oy = Graphics.height() / 2
            else:
                self._ani_ox = self.viewport().rect().width() / 2
                self._ani_oy = self.viewport().rect().height() / 2
        else:
            self._ani_ox = self.x() - self.ox() + self.width() / 2
            self._ani_oy = self.y() - self.oy() + self.height() / 2
            if _ruby_truthy(self._animation.position() == 0):
                self._ani_oy -= self.height() / 2
            elif _ruby_truthy(self._animation.position() == 2):
                self._ani_oy += self.height() / 2
            elif True:
                pass

    def dispose_animation(self):
        if _ruby_truthy(self._ani_bitmap1):
            self.cls__reference_count[self._ani_bitmap1] -= 1
            if _ruby_truthy(self.cls__reference_count[self._ani_bitmap1] == 0):
                self._ani_bitmap1.dispose()
        if _ruby_truthy(self._ani_bitmap2):
            self.cls__reference_count[self._ani_bitmap2] -= 1
            if _ruby_truthy(self.cls__reference_count[self._ani_bitmap2] == 0):
                self._ani_bitmap2.dispose()
        if _ruby_truthy(self._ani_sprites):

            def _block_1001(sprite):
                return sprite.dispose()
            _RGSS.each(self._ani_sprites, _block_1001)
            self._ani_sprites = None
            self._animation = None
        self._ani_bitmap1 = None
        self._ani_bitmap2 = None

    def update_animation(self):
        if not _ruby_truthy(self.animation_is()):
            return
        self._ani_duration -= 1
        if _ruby_truthy(self._ani_duration % self._ani_rate == 0):
            if _ruby_truthy(self._ani_duration > 0):
                frame_index = self._animation.frame_max()
                frame_index -= (self._ani_duration + self._ani_rate - 1) / self._ani_rate
                self.animation_set_sprites(self._animation.frames()[frame_index])

                def _block_1002(timing):
                    if _ruby_truthy(timing.frame() == frame_index):
                        return self.animation_process_timing(timing)
                return _RGSS.each(self._animation.timings(), _block_1002)
            else:
                return self.end_animation()

    def end_animation(self):
        return self.dispose_animation()

    def animation_set_sprites(self, frame):
        cell_data = frame.cell_data()

        def _block_1003(sprite, i):
            if not _ruby_truthy(sprite):
                raise NextFromBlock()
            pattern = cell_data[i, 0]
            if _ruby_truthy(not pattern or pattern < 0):
                sprite.visible = False
                raise NextFromBlock()
            sprite.bitmap = self._ani_bitmap1 if _ruby_truthy(pattern < 100) else self._ani_bitmap2
            sprite.visible = True
            sprite.src_rect().set(pattern % 5 * 192, pattern % 100 / 5 * 192, 192, 192)
            if _ruby_truthy(self._ani_mirror):
                sprite.x = self._ani_ox - cell_data[i, 1]
                sprite.y = self._ani_oy + cell_data[i, 2]
                sprite.angle = 360 - cell_data[i, 4]
                sprite.mirror = cell_data[i, 5] == 0
            else:
                sprite.x = self._ani_ox + cell_data[i, 1]
                sprite.y = self._ani_oy + cell_data[i, 2]
                sprite.angle = cell_data[i, 4]
                sprite.mirror = cell_data[i, 5] == 1
            sprite.z = self.z() + 300 + i
            sprite.ox = 96
            sprite.oy = 96
            sprite.zoom_x = cell_data[i, 3] / 100.0
            sprite.zoom_y = cell_data[i, 3] / 100.0
            sprite.opacity = cell_data[i, 6] * self.opacity() / 255.0
            sprite.blend_type = cell_data[i, 7]
        return self._ani_sprites.each_with_index(_block_1003)

    def animation_process_timing(self, timing):
        if not _ruby_truthy(self._ani_duplicated):
            timing.se().play()
        if timing.flash_scope() == 1:
            return self.flash(timing.flash_color(), timing.flash_duration() * self._ani_rate)
        elif timing.flash_scope() == 2:
            if _ruby_truthy(self.viewport() and (not self._ani_duplicated)):
                return self.viewport().flash(timing.flash_color(), timing.flash_duration() * self._ani_rate)
        elif timing.flash_scope() == 3:
            return self.flash(None, timing.flash_duration() * self._ani_rate)
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
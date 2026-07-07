# Transpiled by SnakeOil
_base_MOG_SCENE_CREDITS = globals().get('MOG_SCENE_CREDITS', RubyObject)

class MOG_SCENE_CREDITS(_base_MOG_SCENE_CREDITS):
    TEXT_DURATION = 180
    PARTICLES = True
    MUSIC_NAME = RubyString('Ending')
    END_MUSIC_NAME = RubyString('Ending_2')
    DISABLE_SKIP_BUTTON = False
    SLIDE_EFFECT_FRAME_ID = Array([0, 3, 9, 12, 17])
    BACKGROUND_Z = 0
    PICTURES_Z = 1
    PARTICLES_Z = 2
    CREDITS_TEXT_Z = 4
    LAYOUT_Z = 3
MOG_SCENE_CREDITS = _reopen_class(MOG_SCENE_CREDITS, _base_MOG_SCENE_CREDITS)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_scene_credits', True)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def credits(self, filename):
        return self.load_bitmap(RubyString('Graphics/Credits/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def credits(self):
        return SceneManager.call(Scene_Credits)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Scene_Credits = globals().get('Scene_Credits', RubyObject)

class Scene_Credits(_base_Scene_Credits):
    include(lambda: MOG_SCENE_CREDITS)

    def main(self):
        self.setup()
        self.create_sprites()
        self.execute_loop()
        return self.dispose_sprites()

    def setup(self):
        self._effect_type = 0
        self._phase = 0
        self._music = False
        self._text_duration = self.TEXT_DURATION
        if _ruby_truthy(self._text_duration < 1):
            self._text_duration = 1
        g.credits = True
        if _ruby_truthy(self.MUSIC_NAME != None):
            BattleManager.save_bgm_and_bgs()
            RPG.BGM.fade(2000)
            return RPG.BGS.fade(2000)

    def execute_loop(self):
        Graphics.transition(60)

        def _block_1502():
            self.update()
            Input.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1502)

    def play_music(self):
        if _ruby_truthy(self._music_start != None):
            return
        self._music_start = True
        file = _rescue(lambda: RubyString('Audio/BGM/') + str(self.MUSIC_NAME), None)
        if _ruby_truthy(file != None):
            self._music = True
            return Audio.bgm_play(file, 100, 100)

    def create_sprites(self):
        self.create_background()
        self.create_particles()
        self.create_layout()
        self.create_credits()
        return self.create_pictures()

    def create_particles(self):
        if _ruby_truthy(not self.PARTICLES):
            return
        self._particles_bitmap = Array([])
        for i in range(0, 10):
            self._particles_bitmap.push(Particles_Credits(None))

    def create_pictures(self):
        self._p_index = 0
        self._p_duration = Array([0, (179 + self._text_duration) * len(self._credits)])
        self._pictures = Array([])
        for i in range(0, 999):
            if _ruby_truthy(self._pictures[i] == None):
                break
        if _ruby_truthy(len(self._pictures) > 0):
            self._real_time = (179 + self._text_duration) * len(self._credits)
            self._real_time2 = self._real_time / len(self._pictures)
            self._real_time3 = self._real_time - self._real_time2
            _aset(self._p_duration, 1, self._real_time2 - 90)
        self._end_picture = _rescue(lambda: Cache.credits(RubyString('End_Picture')), None)
        self._p_sprite = Sprite()
        self._p_sprite.bitmap = Bitmap(Graphics.width(), Graphics.height())
        self._p_sprite.opacity = 0
        self._p_sprite.z = self.PICTURES_Z
        self._p_org = Array([0, 0])
        return self.refresh_pictures()

    def update_p_sprites(self):
        if not _ruby_truthy(self._phase == 3 and self._p_duration[0] > 90):
            self._p_duration[0] += 1
        if _ruby_truthy(self._p_duration[0].between_is(0, 90)):
            self._p_sprite.opacity += 1
        elif _ruby_truthy(self._p_duration[0].between_is(91, self._p_duration[1])):
            self._p_sprite.opacity += 1
        elif _ruby_truthy(self._p_duration[0].between_is(self._p_duration[1], self._p_duration[1] + 90)):
            if not _ruby_truthy(self._phase == 3):
                self._p_sprite.opacity -= 3
        elif not _ruby_truthy(self._phase == 3):
            return self.refresh_pictures()

    def refresh_pictures(self):
        if _ruby_truthy(self._phase == 3):
            return
        _aset(self._p_duration, 0, 0)
        self._p_sprite.ox = 0
        self._p_sprite.oy = 0
        self._p_sprite.bitmap().clear()
        b_rect = Rect(0, 0, Graphics.width(), Graphics.height())
        if _ruby_truthy(self._pictures[self._p_index] != None):
            self._p_sprite.bitmap().blt(0, 0, self._pictures[self._p_index], b_rect)
        else:
            if not _ruby_truthy(self._end_picture == None):
                self._p_sprite.bitmap().blt(0, 0, self._end_picture, b_rect)
            if not _ruby_truthy(self._particles_bitmap == None):

                def _block_1503(sprite):
                    return sprite.refresh_bitmap()
                _RGSS.each(self._particles_bitmap, _block_1503)
            if not _ruby_truthy(self._end_picture == None or len(self._pictures) == 0):
                self._phase = 3
            file = _rescue(lambda: RubyString('Audio/BGM/') + str(self.END_MUSIC_NAME), None)
            if _ruby_truthy(file != None):
                Audio.bgm_play(file, 100, 100)
                self._music = True
        self._p_sprite.opacity = 0
        self._p_index += 1

    def create_background(self):
        self._background = Sprite()
        self._background.bitmap = Cache.credits(RubyString('Background'))
        self._background.z = self.BACKGROUND_Z
        self._background.opacity = 0

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = Cache.credits(RubyString('Layout'))
        self._layout.z = self.LAYOUT_Z
        self._layout.opacity = 0

    def create_credits(self):
        self._c_index = 0
        self._c_duration = Array([0, 91 + self._text_duration])
        self._credits = Array([])
        for i in range(0, 999):
            if _ruby_truthy(self._credits[i] == None):
                break
        self._c_sprite = Sprite()
        self._c_sprite.bitmap = Bitmap(Graphics.width(), Graphics.height())
        self._c_sprite.z = self.CREDITS_TEXT_Z
        self._c_org = Array([0, 0])
        return self.refresh_credits()

    def refresh_credits(self):
        self._effect_type = 0
        if _ruby_truthy(self._music and self._c_index == len(self._credits) - 1):
            fade_time = 2000 + 25 * self._text_duration
            RPG.BGM.fade(fade_time)
            if not _ruby_truthy(self._phase == 3):
                if not _ruby_truthy(self._particles_bitmap == None):

                    def _block_1504(sprite):
                        return sprite.force_fade()
                    _RGSS.each(self._particles_bitmap, _block_1504)
        if _ruby_truthy(self._credits[self._c_index] == None and self._phase == 0):
            if _ruby_truthy(self._end_picture == None):
                SceneManager.return_()
            self._phase = 1
            return
        _aset(self._c_duration, 0, 0)
        if not _ruby_truthy(self._c_sprite.bitmap() == None):
            self._c_sprite.bitmap().clear()
        if _ruby_truthy(self._credits[self._c_index] == None):
            return
        cw = self._credits[self._c_index].width()
        ch = self._credits[self._c_index].height()
        self._c_org = Array([0, 0])
        self._c_sprite.x = self._c_org[0]
        self._c_sprite.y = self._c_org[1]
        b_rect = Rect(0, 0, cw, ch)
        self._c_sprite.bitmap().blt(0, 0, self._credits[self._c_index], b_rect)
        self._c_sprite.opacity = 0
        if _ruby_truthy(self.SLIDE_EFFECT_FRAME_ID.include_is(self._c_index)):
            self._effect_type = 1
            self._c_sprite.x -= 100
        self._c_sprite.zoom_y = self._c_sprite.zoom_x()
        self._c_index += 1

    def update_c_sprites(self):
        self._c_duration[0] += 1
        if _ruby_truthy(self._c_duration[0].between_is(0, 90)):
            self._c_sprite.opacity += 3
            if _ruby_truthy(self._c_sprite.x() < 0):
                self._c_sprite.x += 1
            if _ruby_truthy(self._c_sprite.x() > 0):
                self._c_sprite.x = 0
        elif _ruby_truthy(self._c_duration[0].between_is(91, self._c_duration[1])):
            if _ruby_truthy(self._c_sprite.x() < 0):
                self._c_sprite.x += 1
            if _ruby_truthy(self._c_sprite.x() > 0):
                self._c_sprite.x = 0
        elif _ruby_truthy(self._c_duration[0].between_is(self._c_duration[1], self._c_duration[1] + 90)):
            self._c_sprite.opacity -= 3
            if _ruby_truthy(self._effect_type == 1):
                self._c_sprite.x += 1
        else:
            return self.refresh_credits()

    def dispose_sprites(self):
        Graphics.fadeout(120)
        Graphics
        self._c_sprite.bitmap().dispose()
        self._c_sprite.dispose()
        self._p_sprite.bitmap().dispose()
        self._p_sprite.dispose()
        self._background.bitmap().dispose()
        self._background.dispose()
        self._layout.bitmap().dispose()
        self._layout.dispose()
        self.dispose_particles()

        def _block_1505(sprite):
            return sprite.dispose()
        _RGSS.each(self._credits, _block_1505)

        def _block_1506(sprite):
            return sprite.dispose()
        _RGSS.each(self._pictures, _block_1506)
        if _ruby_truthy(self._end_picture != None):
            self._end_picture.dispose()
        if _ruby_truthy(self._music):
            RPG.BGM.stop()
            return BattleManager.replay_bgm_and_bgs()

    def dispose_particles(self):
        if _ruby_truthy(self._particles_bitmap == None):
            return

        def _block_1507(sprite):
            return sprite.dispose_sprites()
        _RGSS.each(self._particles_bitmap, _block_1507)

        def _block_1508(sprite):
            return sprite.dispose()
        _RGSS.each(self._particles_bitmap, _block_1508)
        self._particles_bitmap = None

    def update(self):
        if _ruby_truthy(self._phase == 0):
            self._background.opacity += 3
            self._layout.opacity += 3
        else:
            self._background.opacity -= 3
            self._layout.opacity -= 3
        if _ruby_truthy(self._background.opacity() > 60 or self._phase > 0):
            self.update_command()
        if _ruby_truthy(self._background.opacity() > 200 or self._phase > 0):
            self.update_c_sprites()
        if _ruby_truthy(self._background.opacity() > 200 or self._phase > 0):
            self.update_p_sprites()
        self.update_particles()
        if _ruby_truthy(self.MUSIC_NAME != None):
            return self.play_music()

    def update_particles(self):
        if _ruby_truthy(self._particles_bitmap == None):
            return

        def _block_1509(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_bitmap, _block_1509)

    def update_command(self):
        if _ruby_truthy(self._phase == 0 and self.DISABLE_SKIP_BUTTON):
            return
        if _ruby_truthy(Input.trigger_is('B') or Input.trigger_is('C')):
            self._phase = 3
            if _ruby_truthy(self._music):
                RPG.BGM.fade(2000)
            return SceneManager.return_()
Scene_Credits = _reopen_class(Scene_Credits, _base_Scene_Credits)
_base_Particles_Credits = globals().get('Particles_Credits', globals().get('Sprite', _RGSS.Sprite))

class Particles_Credits(_base_Particles_Credits):
    include(lambda: MOG_SCENE_CREDITS)

    def __init__(self, viewport=None):
        super().__init__(viewport)
        self._speed_x = 0
        self._speed_y = 0
        self._speed_a = 0
        self._fade = False
        self.bitmap = Cache.credits(RubyString('Particles'))
        self.blend_type = 1
        self.z = self.PARTICLES_Z
        self._width_range = Graphics.width() + self.bitmap().width()
        self._height_range = Graphics.height() + self.bitmap().height()
        self.reset_setting(True)

    def refresh_bitmap(self):
        if _ruby_truthy(self.bitmap() != None):
            pass
        self.bitmap = _rescue(lambda: Cache.credits(RubyString('Particles_2')), None)
        if _ruby_truthy(self.bitmap() != None):
            self._fade = False
            self._width_range = Graphics.width() + self.bitmap().width()
            self._height_range = Graphics.height() + self.bitmap().height()
            return self.reset_setting(True)

    def reset_setting(self, initial=False):
        zoom = (50 + rand(100)) / 100.1
        self.zoom_x = zoom
        self.zoom_y = zoom
        self.x = rand(self._width_range) - 160
        self.y = rand(self._height_range) if _ruby_truthy(initial == True) else self._height_range
        self.opacity = 0
        self.angle = rand(360)
        self._speed_y = -(1 + rand(3))
        self._speed_x = 1 + rand(2)
        self._speed_a = 1 + rand(2)

    def force_fade(self):
        self._fade = True

    def dispose_sprites(self):
        if _ruby_truthy(self.bitmap() != None):
            pass

    def update(self):
        super().update()
        self.x += self._speed_x
        self.y += self._speed_y
        self.angle += self._speed_a
        self.opacity += -2 if _ruby_truthy(self._fade) else 2
        if _ruby_truthy(self.can_reset_setting_is()):
            return self.reset_setting()

    def can_reset_setting_is(self):
        if _ruby_truthy(self.y() < -50):
            return True
        if _ruby_truthy(self.x() > self._width_range):
            return True
        return False
Particles_Credits = _reopen_class(Particles_Credits, _base_Particles_Credits)
# Transpiled by SnakeOil
_base_WdTk = globals().get('WdTk', RubyObject)

class WdTk(_base_WdTk):
    _base_PrBtEff = globals().get('PrBtEff', RubyObject)

    class PrBtEff(_base_PrBtEff):
        OUTEFF = Array(10, lambda: Hash({}))
        INEFF = Array(5, lambda: Hash({}))
        OUT_VARIABLE = True
        OUT_INDEX = 81
        _aset(OUTEFF[0], 'time', 15)
        _aset(OUTEFF[1], 'rate', 3)
        _aset(OUTEFF[1], 'time', 20)
        _aset(OUTEFF[1], 'fadeout', 10)
        _aset(OUTEFF[2], 'rate', 2)
        _aset(OUTEFF[2], 'time', 20)
        _aset(OUTEFF[2], 'type', 7)
        _aset(OUTEFF[2], 'blur', 16)
        _aset(OUTEFF[2], 'angle', 30)
        _aset(OUTEFF[2], 'fadeout', 10)
        _aset(OUTEFF[3], 'rate', 3)
        _aset(OUTEFF[3], 'time', 20)
        _aset(OUTEFF[3], 'angle', 30)
        _aset(OUTEFF[3], 'fadeout', 10)
        _aset(OUTEFF[4], 'rate', 1)
        _aset(OUTEFF[4], 'time', 20)
        _aset(OUTEFF[4], 'amp', 64)
        _aset(OUTEFF[4], 'length', 60)
        _aset(OUTEFF[4], 'fadeout', 10)
        _aset(OUTEFF[5], 'rate', 4)
        _aset(OUTEFF[5], 'time', 20)
        _aset(OUTEFF[5], 'fadeout', 0)
        _aset(OUTEFF[6], 'rate', 1)
        _aset(OUTEFF[6], 'time', 25)
        _aset(OUTEFF[6], 'fadeout', 10)
        _aset(OUTEFF[7], 'rate', 1)
        _aset(OUTEFF[7], 'time', 12)
        _aset(OUTEFF[7], 'fadeout', 10)
        _aset(OUTEFF[8], 'time', 15)
        _aset(OUTEFF[8], 'name', RubyString('BattleStart'))
        _aset(OUTEFF[9], 'rate', 1)
        _aset(OUTEFF[9], 'time', 20)
        _aset(OUTEFF[9], 'fadeout', 10)
        _aset(OUTEFF[9], 'col', 12)
        _aset(OUTEFF[9], 'row', 9)
        _aset(OUTEFF[9], 'wait', 5)
        IN_VARIABLE = True
        IN_INDEX = 82
        _aset(INEFF[0], 'time', 10)
        _aset(INEFF[1], 'time', 15)
        _aset(INEFF[2], 'time', 15)
        _aset(INEFF[2], 'name', RubyString('BattleStart'))
        _aset(INEFF[3], 'rate', 1)
        _aset(INEFF[3], 'time', 30)
        _aset(INEFF[3], 'fadein', 0)
        _aset(INEFF[3], 'length', 60)
        _aset(INEFF[3], 'amp', 64)
        _aset(INEFF[4], 'rate', 1)
        _aset(INEFF[4], 'time', 60)
        _aset(INEFF[4], 'fadein', 20)
        _aset(INEFF[4], 'col', 12)
        _aset(INEFF[4], 'row', 9)
        _aset(INEFF[4], 'wait', 0)

        @_classmethod
        def snapshot_for_effect(self):
            self._effect_bitmap = Graphics.snap_to_bitmap()

        @_classmethod
        def dispose_effect_bitmap(self):
            return self._effect_bitmap.dispose()

        @_classmethod
        def create_main_viewport(self):
            self._viewport = Viewport()
            self._viewport.z = 500

        @_classmethod
        def dispose_main_viewport(self):
            self._viewport.dispose()
            self._viewport = None

        @_classmethod
        def update_fadeout(self, i, d):
            Graphics.update()
            if _ruby_truthy(d > 0):
                self._viewport.color().alpha = 255 - 255 * (180 - i) / d

        @_classmethod
        def update_fadein(self, i, d):
            if _ruby_truthy(d > 0):
                self._viewport2.color().alpha = 255 * (180 - i) / d
            return Graphics.update()

        @_classmethod
        def perform_fadeout(self):
            index = g.game_variables[self.OUT_INDEX] if _ruby_truthy(self.OUT_VARIABLE) else self.OUT_INDEX
            eff_data = self.OUTEFF[index]
            if _ruby_truthy(index < 0 or eff_data is None):
                return
            if index == 0:
                d = eff_data['time']
                Graphics.transition(d, RubyString('Graphics/System/BattleStart'), 100)
                Graphics
                self.snapshot_for_effect()
                return
            elif index == 8:
                d = eff_data['time']
                name = RubyString('Graphics/System/') << eff_data['name']
                Graphics.transition(d, name, 100)
                Graphics
                self.snapshot_for_effect()
                return
            self.create_main_viewport()
            effect_sprites = Array([])
            Graphics.transition(0)
            Graphics.frame_rate = 60 / eff_data['rate']
            step = eff_data['rate'] * 180.0 / eff_data['time']
            if index == 1:
                opacity = eff_data['rate'] * 8 + 8

                def _block_1319(i):
                    sprite = self.make_effect_sprite1()
                    sprite.angle = 2 * i
                    sprite.opacity = 255 if _ruby_truthy(i == 0) else opacity
                    self.update_effect_size(sprite, 1.0 + 0.01 * i)
                    effect_sprites << sprite
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1319)
            elif index == 2:
                type = eff_data['type'] - 1
                tx = Graphics.width() * (1 if _ruby_truthy(type % 3 == 0) else 5 if _ruby_truthy(type % 3 == 2) else 3) / 6
                ty = Graphics.height() * (5 if _ruby_truthy(type / 3 == 0) else 1 if _ruby_truthy(type / 3 == 2) else 3) / 6
                opacity = eff_data['rate'] * 8 + 16

                def _block_1318(i):
                    if _ruby_truthy(len(effect_sprites) > eff_data['blur']):
                        sprite = effect_sprites.shift()
                    else:
                        sprite = self.make_effect_sprite1()
                    sprite.x = Graphics.width() / 2 - (Graphics.width() / 2 - tx) * i / 180
                    sprite.y = Graphics.height() / 2 - (Graphics.height() / 2 - ty) * i / 180
                    sprite.z = i
                    sprite.angle = eff_data['angle'] * i / 180
                    d = 180 - i if _ruby_truthy(i > 90) else 90
                    sprite.opacity = (255 - i) * d / 90
                    if not _ruby_truthy(effect_sprites.empty_is()):
                        effect_sprites.last().opacity = opacity * d / 90
                    self.update_effect_size(sprite, 0.2 + 0.8 * (180 - i) ** 2 / 180 ** 2)
                    effect_sprites << sprite
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1318)
            elif index == 3:
                tx = g.game_player.screen_x()
                ty = g.game_player.screen_y() - 20
                opacity = eff_data['rate'] * 8 + 8

                def _block_1317(i):
                    sprite = self.make_effect_sprite1()
                    sprite.x = tx + (Graphics.width() / 2 - tx) * i / 180
                    sprite.y = ty + (Graphics.height() / 2 - ty) * i / 180
                    sprite.z = i
                    sprite.ox = tx
                    sprite.oy = ty
                    sprite.angle = eff_data['angle'] * i / 180
                    sprite.opacity = 255 if _ruby_truthy(i == 0) else opacity
                    m = 60 ** 2 - 30 ** 2 + (30 - i) ** 2
                    self.update_effect_size(sprite, 1.0 * m / 60 ** 2, 0.75)
                    effect_sprites << sprite
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1317)
            elif index == 4:
                effect_sprites << self.make_effect_sprite1()
                effect_sprites << self.make_effect_sprite1()
                effect_sprites[1].opacity = 64
                effect_sprites[1].wave_length = eff_data['length']

                def _block_1316(i):
                    m = 180 ** 2
                    d = m - (180 - i) ** 2
                    effect_sprites[1].wave_amp = eff_data['amp'] * d / m
                    effect_sprites[1].wave_speed = i * 4
                    effect_sprites[1].opacity += 1
                    effect_sprites[1].update()
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1316)
            elif index == 5:
                effect_sprites << self.make_effect_sprite1()

                def _block_1315(i):
                    self._effect_bitmap.radial_blur(i / 3, 1)
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1315)
            elif index == 6:
                self._viewport.color().set(255, 255, 255, 0)

                def _block_1312(i):
                    sprite = self.make_effect_sprite1()
                    sprite.z = 17 - i
                    x = (16 - i) * 16
                    w = (i + 1) * 32
                    sprite.ox = w / 2
                    sprite.src_rect().set(x, 0, w, Graphics.height())
                    return effect_sprites << sprite
                _RGSS.times(17, _block_1312)

                def _block_1313(i):

                    def _block_1314(sprite, n):
                        sprite.wave_length = 96
                        sprite.wave_amp = i * n / 17 * 3 / 2
                        sprite.zoom_x = 1 + 1.0 * i / 180 * n / 17
                    effect_sprites.each_with_index(_block_1314)
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1313)
            elif index == 7:
                self._viewport.color().set(255, 255, 255, 0)
                effect_sprites << self.make_effect_sprite1()

                def _block_1311(i):
                    sprite = self.make_effect_sprite1()
                    sprite.opacity = 32
                    sprite.zoom_x = sprite.zoom_y = 1.0 + 2.0 * i / 180
                    effect_sprites << sprite
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1311)
            elif index == 9:
                effect_sprites = self.make_break_sprites(eff_data['col'], eff_data['row'])
                Graphics.wait(eff_data['wait'])
                effect_data = effect_sprites.collect()

                def _block_1309(i):
                    if _ruby_truthy(i < 90):
                        d = (45 ** 2 - (i - 45) ** 2) / 40
                    else:
                        d = (90 - i) * 2
                    d = d * eff_data['time'] / 180.0

                    def _block_1310(sprite, n):
                        data = effect_data[n]
                        m = i - data[0]
                        if _ruby_truthy(m <= 0):
                            raise NextFromBlock()
                        zoom = data[1] - (data[1] - 1) * (179 - m) ** 2 / 180 ** 2
                        if _ruby_truthy(zoom > 6):
                            raise NextFromBlock()
                        sprite.x = data[2] + data[3] * (179 - m) ** 2 / 180 ** 2
                        sprite.y = data[4] + data[5] * (179 - m) ** 2 / 180 ** 2
                        if _ruby_truthy(data[1] < 16):
                            sprite.y -= d * zoom
                        sprite.z = data[1] * 100
                        zoom_x = zoom * Math.cos(m * data[7] * Math.PI / 360)
                        zoom_y = zoom * Math.cos(m * data[8] * Math.PI / 360)
                        sprite.mirror = (zoom_x < 0) != (zoom_y < 0)
                        sprite.ox = sprite.width() - data[9] if _ruby_truthy(sprite.mirror()) else data[9]
                        sprite.zoom_x = abs(zoom_x)
                        sprite.zoom_y = abs(zoom_y)
                        sprite.angle = m * data[6] / 2 + (180 if _ruby_truthy(zoom_y < 0) else 0)
                    effect_sprites.each_with_index(_block_1310)
                    return self.update_fadeout(i, eff_data['fadeout'])
                0 .step(180, step, _block_1309)
            self.snapshot_for_effect()
            Graphics
            Graphics.frame_rate = 60
            self.dispose_main_viewport()

            def _block_1320(sprite):
                return sprite.dispose()
            return _RGSS.each(effect_sprites, _block_1320)

        @_classmethod
        def perform_fadein(self):
            index = g.game_variables[self.IN_INDEX] if _ruby_truthy(self.IN_VARIABLE) else self.IN_INDEX
            eff_data = self.INEFF[index]
            if index == 0:
                Graphics.transition(eff_data['time'])
                return
            elif index == 1:
                d = eff_data['time']
                Graphics.transition(d, RubyString('Graphics/System/BattleStart'), 100)
                return
            elif index == 2:
                d = eff_data['time']
                name = RubyString('Graphics/System/') << eff_data['name']
                Graphics.transition(d, name, 100)
                return
            self.create_main_viewport()
            self._viewport2 = Viewport()
            self._viewport2.z = 450
            Graphics.transition(0)
            effect_sprites = Array([])
            effect_sprites << self.make_back_sprite(self._viewport2)
            step = eff_data['rate'] * 180.0 / eff_data['time']
            if index == 3:
                effect_sprites[0].wave_length = eff_data['length']
                effect_sprites << self.make_effect_sprite1()
                effect_sprites[1].z += 1

                def _block_1323(i):
                    m = 180 ** 2
                    d = m - i ** 2
                    effect_sprites[0].wave_amp = eff_data['amp'] * d / m
                    effect_sprites[0].wave_speed = (180 - i) * 4
                    effect_sprites[0].opacity = (180 - i) * 3 / 2
                    effect_sprites[0].update()
                    effect_sprites[1].opacity = 255 - 255 * i / 60
                    return self.update_fadein(i, eff_data['fadein'])
                0 .step(180, step, _block_1323)
            elif index == 4:
                effect_sprites.concat(self.make_break_sprites(eff_data['col'], eff_data['row']))
                Graphics.wait(eff_data['wait'])
                effect_data = effect_sprites.collect()

                def _block_1321(i):
                    if _ruby_truthy(i < 90):
                        d = (45 ** 2 - (i - 45) ** 2) / 40
                    else:
                        d = (90 - i) * 2
                    d = d * eff_data['time'] / 180.0

                    def _block_1322(sprite, n):
                        data = effect_data[n]
                        m = i - data[0]
                        if _ruby_truthy(m <= 0):
                            raise NextFromBlock()
                        zoom = data[1] - (data[1] - 1) * (179 - m) ** 2 / 180 ** 2
                        if _ruby_truthy(zoom > 6):
                            raise NextFromBlock()
                        sprite.x = data[2] + data[3] * (179 - m) ** 2 / 180 ** 2
                        sprite.y = data[4] + data[5] * (179 - m) ** 2 / 180 ** 2
                        if _ruby_truthy(data[1] < 16):
                            sprite.y -= d * zoom
                        sprite.z = data[1] * 100
                        zoom_x = zoom * Math.cos(m * data[7] * Math.PI / 180)
                        zoom_y = zoom * Math.cos(m * data[8] * Math.PI / 180)
                        sprite.mirror = (zoom_x < 0) != (zoom_y < 0)
                        sprite.ox = sprite.width() - data[9] if _ruby_truthy(sprite.mirror()) else data[9]
                        sprite.zoom_x = abs(zoom_x)
                        sprite.zoom_y = abs(zoom_y)
                        sprite.angle = m * data[6] + (180 if _ruby_truthy(zoom_y < 0) else 0)
                        sprite.opacity = (180 - i) * 3
                    effect_sprites.each_with_index(_block_1322)
                    return self.update_fadein(i, eff_data['fadein'])
                0 .step(180, step, _block_1321)
            self.dispose_main_viewport()
            self._viewport2.dispose()
            self.dispose_effect_bitmap()

            def _block_1324(sprite):
                return sprite.dispose()
            return _RGSS.each(effect_sprites, _block_1324)

        @_classmethod
        def make_effect_sprite1(self):
            sprite = Sprite(self._viewport)
            sprite.bitmap = self._effect_bitmap
            sprite.x = sprite.ox = Graphics.width() / 2
            sprite.y = sprite.oy = Graphics.height() / 2
            return sprite

        @_classmethod
        def update_effect_size(self, sprite, zoom, rate=1.1):
            sprite.zoom_x = sprite.zoom_y = zoom
            if _ruby_truthy(zoom > 1):
                w = int(self._effect_bitmap.width() / zoom / rate) / 2
                h = int(self._effect_bitmap.height() / zoom / rate) / 2
                cx = Array([sprite.ox() - w, 0]).max()
                cy = Array([sprite.oy() - h, 0]).max()
                cw = Array([sprite.ox() + w, self._effect_bitmap.width()]).min() - cx
                ch = Array([sprite.oy() + h, self._effect_bitmap.height()]).min() - cy
                sprite.ox += sprite.src_rect().x() - cx
                sprite.oy += sprite.src_rect().y() - cy
                sprite.src_rect().set(cx, cy, cw, ch)
                return Graphics.frame_reset()

        @_classmethod
        def make_break_sprites(self, col, row):
            sprites = Array([])
            rect = Rect()

            def _block_1325(x):

                def _block_1326(y):
                    rect.x = Graphics.width() * x / col
                    rect.y = Graphics.height() * y / row
                    rect.width = Graphics.width() * (x + 1) / col - rect.x()
                    rect.height = Graphics.height() * (y + 1) / row - rect.y()
                    sprites << self.make_effect_sprite2(rect, 0)
                    return sprites << self.make_effect_sprite2(rect, 2)
                return _RGSS.times(row, _block_1326)
            _RGSS.times(col, _block_1325)
            Graphics.frame_reset()
            return sprites

        @_classmethod
        def make_effect_sprite2(self, rect, pos):
            sprite = Sprite(self._viewport)
            sprite.bitmap = Bitmap(rect.width(), rect.height())
            sprite.bitmap().blt(0, 0, self._effect_bitmap, rect)
            d = Array([rect.width(), rect.height()]).max()
            if _ruby_truthy(pos == 0):

                def _block_1327(i):
                    return sprite.bitmap().clear_rect(rect.width() * (d - i) / d, i, i, 1)
                _RGSS.times(d, _block_1327)
            else:

                def _block_1328(i):
                    return sprite.bitmap().clear_rect(0, i, rect.width() * (d - i) / d, 1)
                _RGSS.times(d, _block_1328)
            sprite.ox = rect.width() * (pos + 1) / 4
            sprite.oy = rect.height() * (pos + 1) / 4
            sprite.x = rect.x() + sprite.ox()
            sprite.y = rect.y() + sprite.oy()
            return sprite

        @_classmethod
        def make_back_sprite(self, viewport):
            sprite = Sprite(viewport)
            sprite.bitmap = Graphics.snap_to_bitmap()
            return sprite

        @_classmethod
        def make_effect_data(self, sprite):
            sx = sprite.x() - Graphics.width() / 2
            sy = sprite.y() - Graphics.height() / 2
            zoom = Math.asin(1 - Math.hypot(sx, sy) / 360) * rand(6) ** 2 / 10 + 1
            rate = 3.5
            if _ruby_truthy(zoom > 2.5 and rand(3) == 0):
                zoom = rate = 20.0
            tx = (sx - rand(17) + 8) * rate + Graphics.width() / 2
            ty = (sy - rand(13) + 6) * rate + Graphics.height() / 2
            angle = (rand(32) + 1) * (1 if _ruby_truthy(rand(2) == 0) else -1) / 4.0
            ax = (rand(32) + 1) * (1 if _ruby_truthy(rand(2) == 0) else -1) / 4.0
            ay = rand(33) * (1 if _ruby_truthy(rand(2) == 0) else -1) / 4.0
            rand(3)
            zoom
            tx
            sprite.x() - tx
            ty
            sprite.y() - ty
            angle
            ax
            ay
            return sprite.ox()
    PrBtEff = _reopen_class(PrBtEff, _base_PrBtEff)
    try:
        _material = _material or Array([])
    except Exception:
        _material = Array([])
    _material << 'PrBtEff'

    @_classmethod
    def include_is(self, sym):
        return self._material.include_is(sym)
WdTk = _reopen_class(WdTk, _base_WdTk)
_base_Scene_Map = globals().get('Scene_Map', RubyObject)

class Scene_Map(_base_Scene_Map):
    _wooden_prebteff_pre_terminate = locals().get('pre_terminate') or getattr(_base_Scene_Map, 'pre_terminate', None)

    def pre_terminate(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            WdTk.PrBtEff.snapshot_for_effect()
        return self._wooden_prebteff_pre_terminate()

    def perform_battle_transition(self):
        return WdTk.PrBtEff.perform_fadeout()
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Scene_Battle = globals().get('Scene_Battle', RubyObject)

class Scene_Battle(_base_Scene_Battle):

    def perform_transition(self):
        if _ruby_truthy(g.BTEST):
            return
        WdTk.PrBtEff.perform_fadein()
        return WdTk.PrBtEff.dispose_effect_bitmap()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
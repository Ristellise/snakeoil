# Transpiled by SnakeOil
_base_MINTO = globals().get('MINTO', RubyObject)

class MINTO(_base_MINTO):
    RGSS = Hash({})
MINTO = _reopen_class(MINTO, _base_MINTO)
_base_MINTO_System = globals().get('MINTO_System', RubyObject)

class MINTO_System(_base_MINTO_System):

    def start(self):
        self._tone_rate = 0
        self._scene_sprite = Sprite_Base()
        return super().start()

    def perform_transition(self):
        return super().perform_transition()

    def post_start(self):
        return super().post_start()

    def update(self):
        self._scene_sprite.update()
        return super().update()

    def pre_terminate(self):
        return super().pre_terminate()

    def terminate(self):
        if _ruby_truthy(self._scene_sprite.bitmap()):
            self._scene_sprite.bitmap().dispose()
        self._scene_sprite.dispose()
        self._scene_sprite = None
        return super().terminate()
MINTO_System = _reopen_class(MINTO_System, _base_MINTO_System)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):

    def blackout(self, type=0, power=10, max=100, sprite=None):
        self._tone_power = power
        self._tone_type = type
        self._tone_max = max
        return self.update_blackout(sprite)

    def update_blackout(self, sprite):
        if self._tone_type == 0:
            if _ruby_truthy(self._tone_rate != -self._tone_max):
                self._tone_rate = Array([self._tone_rate - self._tone_power, -self._tone_max]).max()
                sprite.tone().red = self._tone_rate
                sprite.tone().green = self._tone_rate
                sprite.tone().blue = self._tone_rate
        elif self._tone_type == 1:
            if _ruby_truthy(self._tone_rate != 0):
                self._tone_rate = Array([self._tone_rate + self._tone_power, 0]).min()
                sprite.tone().red = self._tone_rate
                sprite.tone().green = self._tone_rate
                sprite.tone().blue = self._tone_rate
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
_base_Object = globals().get('Object', RubyObject)

class Object(_base_Object):

    def dec(self):
        return Marshal.load(Marshal.dump(self))
Object = _reopen_class(Object, _base_Object)
_base_NilClass = globals().get('NilClass', RubyObject)

class NilClass(_base_NilClass):

    def to_d(self):
        return RubyString('BGM')
NilClass = _reopen_class(NilClass, _base_NilClass)
_base_String = globals().get('String', RubyObject)

class String(_base_String):

    def to_d(self):
        return self
String = _reopen_class(String, _base_String)
_base_Audio = globals().get('Audio', RubyObject)

class Audio(_base_Audio):

    @_classmethod
    def dispose(self):
        self.me_stop()
        return self.bgm_stop()
Audio = _reopen_class(Audio, _base_Audio)
_base_Sprite = globals().get('Sprite', RubyObject)

class Sprite(_base_Sprite):

    def rect_set(self, x, y, z=100):
        if _ruby_truthy(x):
            self.x = x
        if _ruby_truthy(y):
            self.y = y
        if _ruby_truthy(z):
            self.z = z

    def data_copy(self, data):
        if _ruby_truthy(data.disposed_is() or self.disposed_is()):
            return
        self.x = data.x()
        self.y = data.y()
        self.z = data.z() - 1
        self.visible = data.visible()
        self.ox = data.ox()
        self.oy = data.oy()
        self.angle = data.angle()
        self.mirror = data.mirror()
        self.src_rect = data.src_rect().dup()
        self.zoom_x = data.zoom_x()
        self.zoom_y = data.zoom_y()

    def blink(self):
        sprite = Sprite(self.viewport())
        if _ruby_truthy(self.bitmap()):
            sprite.bitmap = self.bitmap().dup()
        sprite.x = self.x()
        sprite.y = self.y()
        sprite.z = self.z() - 1
        sprite.visible = False
        sprite.ox = self.ox()
        sprite.oy = self.oy()
        sprite.angle = self.angle()
        sprite.mirror = self.mirror()
        sprite.opacity = self.opacity() - 95
        sprite.blend_type = 1
        sprite.color = self.color().dup()
        sprite.src_rect = self.src_rect().dup()
        sprite.zoom_x = self.zoom_x()
        sprite.zoom_y = self.zoom_y()
        return sprite

    def dup(self):
        sprite = Sprite(self.viewport())
        if _ruby_truthy(self.bitmap()):
            sprite.bitmap = self.bitmap().dup()
        sprite.x = self.x()
        sprite.y = self.y()
        sprite.z = self.z()
        sprite.visible = self.visible()
        sprite.ox = self.ox()
        sprite.oy = self.oy()
        sprite.angle = self.angle()
        sprite.mirror = self.mirror()
        sprite.opacity = self.opacity()
        sprite.blend_type = self.blend_type()
        sprite.color = self.color().dup()
        sprite.src_rect = self.src_rect().dup()
        sprite.zoom_x = self.zoom_x()
        sprite.zoom_y = self.zoom_y()
        return sprite

    def centering(self):
        if _ruby_truthy(self.bitmap() == None):
            return
        self.x = (640 - self.bitmap().width() * self.zoom_x()) / 2
        self.y = (480 - self.bitmap().height() * self.zoom_y()) / 2

    def set_zoom(self, n):
        zoom_x = n
        zoom_y = n

    def effect_is(self):
        return False
Sprite = _reopen_class(Sprite, _base_Sprite)
_base_Array = globals().get('Array', RubyObject)

class Array(_base_Array):

    def divide(self):
        array = Array([])
        data = self.dup()

        def _block_1096(i):
            if _ruby_truthy(isinstance(i, Array)):
                for a in i:
                    array.push(a)
            else:
                return array.push(i)
        _RGSS.each(data, _block_1096)
        return array

    def shuffle(self):
        data = self.dup()

        def _block_1097(i):
            j = rand(i + 1)
            data[i], data[j] = (data[j], data[i])
        data.each_index(_block_1097)
        return data

    def shuffle_bang(self):

        def _block_1098(i):
            j = rand(i + 1)
            self[i], self[j] = (self[j], self[i])
        return self.each_index(_block_1098)

    def get_rand(self):
        return self[rand(len(self))]

    def change(self, a, b):
        data = self.dup()
        _aset(data, a, self[b])
        _aset(data, b, self[a])
        return data

    def change_bang(self, a, b):
        self[a], self[b] = (self[b], self[a])
Array = _reopen_class(Array, _base_Array)
_base_Numeric = globals().get('Numeric', RubyObject)

class Numeric(_base_Numeric):

    def amp(self, n):
        amp = (abs(self) * n / 100).to_min(1)
        return self + rand(amp + 1) + rand(amp + 1) - amp

    def select(self, order, size):
        if _ruby_truthy(self - order <= -1):
            return size
        elif _ruby_truthy(self + order >= size):
            return 0
        else:
            return self + order

    def to_max(self, min, max):
        if _ruby_truthy(self > max):
            return max
        elif _ruby_truthy(self < min):
            return min
        else:
            return self

    def to_m(self, max):
        if _ruby_truthy(self > max):
            return max
        else:
            return self

    def to_min(self, min):
        if _ruby_truthy(self < min):
            return min
        else:
            return self

    def mm_rand(self, min):
        return rand(self - min + 1) + min

    def rate(self, order):
        if _ruby_truthy(order == 0):
            return 100
        return self * 100 / order
Numeric = _reopen_class(Numeric, _base_Numeric)
_base_Window = globals().get('Window', RubyObject)

class Window(_base_Window):

    def blackout(self, type=0, power=10, max=100, sprite=None):
        if sprite is None:
            sprite = self._win_viewport
        self._tone_power = power
        self._tone_type = type
        self._tone_max = max
        return self.update_blackout(sprite)

    def update_blackout(self, sprite=None):
        if sprite is None:
            sprite = self._win_viewport
        if self._tone_type == 0:
            if _ruby_truthy(self._tone_rate != -self._tone_max):
                self._tone_rate = Array([self._tone_rate - self._tone_power, -self._tone_max]).max()
                sprite.tone().red = self._tone_rate
                sprite.tone().green = self._tone_rate
                sprite.tone().blue = self._tone_rate
        elif self._tone_type == 1:
            if _ruby_truthy(self._tone_rate != 0):
                self._tone_rate = Array([self._tone_rate + self._tone_power, 0]).min()
                sprite.tone().red = self._tone_rate
                sprite.tone().green = self._tone_rate
                sprite.tone().blue = self._tone_rate

    def right(self, x):
        self.x = x - self.width()

    def down(self, y):
        self.y = 480 - self.height() - y

    def centering(self):
        self.x = (640 - self.width()) / 2
        self.y = (480 - self.height()) / 2
Window = _reopen_class(Window, _base_Window)
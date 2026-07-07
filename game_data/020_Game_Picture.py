# Transpiled by SnakeOil
_base_Game_Picture = globals().get('Game_Picture', RubyObject)

class Game_Picture(_base_Game_Picture):
    attr_reader('number')
    attr_reader('name')
    attr_reader('origin')
    attr_reader('x')
    attr_reader('y')
    attr_reader('zoom_x')
    attr_reader('zoom_y')
    attr_reader('opacity')
    attr_reader('blend_type')
    attr_reader('tone')
    attr_reader('angle')

    def __init__(self, number):
        self._number = number
        self.init_basic()
        self.init_target()
        self.init_tone()
        self.init_rotate()

    def init_basic(self):
        self._name = RubyString('')
        self._origin = self._x = self._y = 0
        self._zoom_x = self._zoom_y = 100.0
        self._opacity = 255.0
        self._blend_type = 1

    def init_target(self):
        self._target_x = self._x
        self._target_y = self._y
        self._target_zoom_x = self._zoom_x
        self._target_zoom_y = self._zoom_y
        self._target_opacity = self._opacity
        self._duration = 0

    def init_tone(self):
        self._tone = Tone()
        self._tone_target = Tone()
        self._tone_duration = 0

    def init_rotate(self):
        self._angle = 0
        self._rotate_speed = 0

    def show(self, name, origin, x, y, zoom_x, zoom_y, opacity, blend_type):
        self._name = name
        self._origin = origin
        self._x = float(x)
        self._y = float(y)
        self._zoom_x = float(zoom_x)
        self._zoom_y = float(zoom_y)
        self._opacity = float(opacity)
        self._blend_type = blend_type
        self.init_target()
        self.init_tone()
        return self.init_rotate()

    def move(self, origin, x, y, zoom_x, zoom_y, opacity, blend_type, duration):
        self._origin = origin
        self._target_x = float(x)
        self._target_y = float(y)
        self._target_zoom_x = float(zoom_x)
        self._target_zoom_y = float(zoom_y)
        self._target_opacity = float(opacity)
        self._blend_type = blend_type
        self._duration = duration

    def rotate(self, speed):
        self._rotate_speed = speed

    def start_tone_change(self, tone, duration):
        self._tone_target = tone.clone()
        self._tone_duration = duration
        if _ruby_truthy(self._tone_duration == 0):
            self._tone = self._tone_target.clone()

    def erase(self):
        self._name = RubyString('')

    def update(self):
        self.update_move()
        self.update_tone_change()
        return self.update_rotate()

    def update_move(self):
        if _ruby_truthy(self._duration == 0):
            return
        d = self._duration
        self._x = (self._x * (d - 1) + self._target_x) / d
        self._y = (self._y * (d - 1) + self._target_y) / d
        self._zoom_x = (self._zoom_x * (d - 1) + self._target_zoom_x) / d
        self._zoom_y = (self._zoom_y * (d - 1) + self._target_zoom_y) / d
        self._opacity = (self._opacity * (d - 1) + self._target_opacity) / d
        self._duration -= 1

    def update_tone_change(self):
        if _ruby_truthy(self._tone_duration == 0):
            return
        d = self._tone_duration
        self._tone.red = (self._tone.red() * (d - 1) + self._tone_target.red()) / d
        self._tone.green = (self._tone.green() * (d - 1) + self._tone_target.green()) / d
        self._tone.blue = (self._tone.blue() * (d - 1) + self._tone_target.blue()) / d
        self._tone.gray = (self._tone.gray() * (d - 1) + self._tone_target.gray()) / d
        self._tone_duration -= 1

    def update_rotate(self):
        if _ruby_truthy(self._rotate_speed == 0):
            return
        self._angle += self._rotate_speed / 2.0
        while _ruby_truthy(self._angle < 0):
            self._angle += 360
        self._angle %= 360
Game_Picture = _reopen_class(Game_Picture, _base_Game_Picture)
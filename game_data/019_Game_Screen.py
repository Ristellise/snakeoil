# Transpiled by SnakeOil
_base_Game_Screen = globals().get('Game_Screen', RubyObject)

class Game_Screen(_base_Game_Screen):
    attr_reader('brightness')
    attr_reader('tone')
    attr_reader('flash_color')
    attr_reader('pictures')
    attr_reader('shake')
    attr_reader('weather_type')
    attr_reader('weather_power')

    def __init__(self):
        self._pictures = Game_Pictures()
        self.clear()

    def clear(self):
        self.clear_fade()
        self.clear_tone()
        self.clear_flash()
        self.clear_shake()
        self.clear_weather()
        return self.clear_pictures()

    def clear_fade(self):
        self._brightness = 255
        self._fadeout_duration = 0
        self._fadein_duration = 0

    def clear_tone(self):
        self._tone = Tone()
        self._tone_target = Tone()
        self._tone_duration = 0

    def clear_flash(self):
        self._flash_color = Color()
        self._flash_duration = 0

    def clear_shake(self):
        self._shake_power = 0
        self._shake_speed = 0
        self._shake_duration = 0
        self._shake_direction = 1
        self._shake = 0

    def clear_weather(self):
        self._weather_type = 'none'
        self._weather_power = 0
        self._weather_power_target = 0
        self._weather_duration = 0

    def clear_pictures(self):

        def _block_846(picture):
            return picture.erase()
        return _RGSS.each(self._pictures, _block_846)

    def start_fadeout(self, duration):
        self._fadeout_duration = duration
        self._fadein_duration = 0

    def start_fadein(self, duration):
        self._fadein_duration = duration
        self._fadeout_duration = 0

    def start_tone_change(self, tone, duration):
        self._tone_target = tone.clone()
        self._tone_duration = duration
        if _ruby_truthy(self._tone_duration == 0):
            self._tone = self._tone_target.clone()

    def start_flash(self, color, duration):
        self._flash_color = color.clone()
        self._flash_duration = duration

    def start_shake(self, power, speed, duration):
        self._shake_power = power
        self._shake_speed = speed
        self._shake_duration = duration

    def change_weather(self, type, power, duration):
        if _ruby_truthy(type != 'none' or duration == 0):
            self._weather_type = type
        self._weather_power_target = 0.0 if _ruby_truthy(type == 'none') else float(power)
        self._weather_duration = duration
        if _ruby_truthy(duration == 0):
            self._weather_power = self._weather_power_target

    def update(self):
        self.update_fadeout()
        self.update_fadein()
        self.update_tone()
        self.update_flash()
        self.update_shake()
        self.update_weather()
        return self.update_pictures()

    def update_fadeout(self):
        if _ruby_truthy(self._fadeout_duration > 0):
            d = self._fadeout_duration
            self._brightness = self._brightness * (d - 1) / d
            self._fadeout_duration -= 1

    def update_fadein(self):
        if _ruby_truthy(self._fadein_duration > 0):
            d = self._fadein_duration
            self._brightness = (self._brightness * (d - 1) + 255) / d
            self._fadein_duration -= 1

    def update_tone(self):
        if _ruby_truthy(self._tone_duration > 0):
            d = self._tone_duration
            self._tone.red = (self._tone.red() * (d - 1) + self._tone_target.red()) / d
            self._tone.green = (self._tone.green() * (d - 1) + self._tone_target.green()) / d
            self._tone.blue = (self._tone.blue() * (d - 1) + self._tone_target.blue()) / d
            self._tone.gray = (self._tone.gray() * (d - 1) + self._tone_target.gray()) / d
            self._tone_duration -= 1

    def update_flash(self):
        if _ruby_truthy(self._flash_duration > 0):
            d = self._flash_duration
            self._flash_color.alpha = self._flash_color.alpha() * (d - 1) / d
            self._flash_duration -= 1

    def update_shake(self):
        if _ruby_truthy(self._shake_duration > 0 or self._shake != 0):
            delta = self._shake_power * self._shake_speed * self._shake_direction / 10.0
            if _ruby_truthy(self._shake_duration <= 1 and self._shake * (self._shake + delta) < 0):
                self._shake = 0
            else:
                self._shake += delta
            if _ruby_truthy(self._shake > self._shake_power * 2):
                self._shake_direction = -1
            if _ruby_truthy(self._shake < -self._shake_power * 2):
                self._shake_direction = 1
            self._shake_duration -= 1

    def update_weather(self):
        if _ruby_truthy(self._weather_duration > 0):
            d = self._weather_duration
            self._weather_power = (self._weather_power * (d - 1) + self._weather_power_target) / d
            self._weather_duration -= 1
            if _ruby_truthy(self._weather_duration == 0 and self._weather_power_target == 0):
                self._weather_type = 'none'

    def update_pictures(self):

        def _block_847(picture):
            return picture.update()
        return _RGSS.each(self._pictures, _block_847)

    def start_flash_for_damage(self):
        return self.start_flash(Color(255, 0, 0, 128), 8)
Game_Screen = _reopen_class(Game_Screen, _base_Game_Screen)
# Transpiled by SnakeOil
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('ディスプレイオフ演出'), True)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_off_display(self):
        while _ruby_truthy(g.game_message.visible()):
            Fiber.yield_()
        self.screen().start_off_display()
        return self.wait(19)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Screen = globals().get('Game_Screen', RubyObject)

class Game_Screen(_base_Game_Screen):
    _off_display_clear = locals().get('clear') or getattr(_base_Game_Screen, 'clear', None)

    def clear(self):
        self._off_display_clear()
        return self.clear_off_display()

    def clear_off_display(self):
        self._off_display_duration = 0

    def start_off_display(self):
        self._off_display_duration = 19
        self._display_sprite = Sprite()
        self._display_sprite.z = 1000
        self._display_sprite.x = self._display_sprite.ox = Graphics.width() / 2
        self._display_sprite.y = self._display_sprite.oy = Graphics.height() / 2
        self._display_sprite.color = Color(255, 255, 255, 0)
        self._display_sprite.bitmap = Graphics.snap_to_bitmap()
        self._fadeout_duration = 1
    _off_display_update = locals().get('update') or getattr(_base_Game_Screen, 'update', None)

    def update(self):
        self._off_display_update()
        return self.update_off_display()

    def update_off_display(self):
        if not _ruby_truthy(self._off_display_duration == 0):
            c = 19 - self._off_display_duration
            if _ruby_truthy(range(13, 19 + 1).member_is(self._off_display_duration)):
                self._display_sprite.zoom_x = 1.1 + 0.15 * c
            elif _ruby_truthy(range(6, 9 + 1).member_is(self._off_display_duration)):
                self._display_sprite.zoom_x = 0.9 - 0.2 * (c - 10)
            elif _ruby_truthy(range(2, 5 + 1).member_is(self._off_display_duration)):
                self._display_sprite.zoom_x = 0.1 / (c - 13)
            elif True:
                pass
            if _ruby_truthy(range(8, 19 + 1).member_is(self._off_display_duration)):
                self._display_sprite.zoom_y = (self._display_sprite.zoom_y() * (0.95 - (0.05 * c + c) * 0.05)).round(3)
            if _ruby_truthy(range(9, 17 + 1).member_is(self._off_display_duration)):
                self._display_sprite.tone().red += 10
                self._display_sprite.color().alpha += c * 5
            if _ruby_truthy(self._off_display_duration == 1):
                self._display_sprite.bitmap().dispose()
                self._display_sprite.dispose()
                self._display_sprite = None
            self._off_display_duration -= 1
            return Graphics.frame_reset()
Game_Screen = _reopen_class(Game_Screen, _base_Game_Screen)
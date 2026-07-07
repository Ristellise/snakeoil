# Transpiled by SnakeOil
_base_Sprite_Timer = globals().get('Sprite_Timer', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Timer(_base_Sprite_Timer):

    def __init__(self, viewport):
        super().__init__(viewport)
        self.create_bitmap()
        self.update()

    def dispose(self):
        self.bitmap().dispose()
        return super().dispose()

    def create_bitmap(self):
        self.bitmap = Bitmap(96, 48)
        self.bitmap().font().size = 32
        return self.bitmap().font().color().set(255, 255, 255)

    def update(self):
        super().update()
        self.update_bitmap()
        self.update_position()
        return self.update_visibility()

    def update_bitmap(self):
        if _ruby_truthy(g.game_timer.sec() != self._total_sec):
            self._total_sec = g.game_timer.sec()
            return self.redraw()

    def redraw(self):
        self.bitmap().clear()
        return self.bitmap().draw_text(self.bitmap().rect(), self.timer_text(), 1)

    def timer_text(self):
        return sprintf(RubyString('%02d:%02d'), self._total_sec / 60, self._total_sec % 60)

    def update_position(self):
        self.x = Graphics.width() - self.bitmap().width()
        self.y = 0
        self.z = 200

    def update_visibility(self):
        self.visible = g.game_timer.working_is()
Sprite_Timer = _reopen_class(Sprite_Timer, _base_Sprite_Timer)
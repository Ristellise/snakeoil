# Transpiled by SnakeOil
_base_Window_SkillStatus = globals().get('Window_SkillStatus', Window_Base)

class Window_SkillStatus(_base_Window_SkillStatus):

    def __init__(self, x, y):
        super().__init__(x, y, self.window_width(), self.fitting_height(4))
        self._actor = None

    def window_width(self):
        return Graphics.width() - 160

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        if not _ruby_truthy(self._actor):
            return
        self.draw_actor_face(self._actor, 0, 0)
        return self.draw_actor_simple_status(self._actor, 108, self.line_height() / 2)
Window_SkillStatus = _reopen_class(Window_SkillStatus, _base_Window_SkillStatus)
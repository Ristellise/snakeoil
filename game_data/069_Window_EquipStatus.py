# Transpiled by SnakeOil
_base_Window_EquipStatus = globals().get('Window_EquipStatus', Window_Base)

class Window_EquipStatus(_base_Window_EquipStatus):

    def __init__(self, x, y):
        super().__init__(x, y, self.window_width(), self.window_height())
        self._actor = None
        self._temp_actor = None
        self.refresh()

    def window_width(self):
        return 208

    def window_height(self):
        return self.fitting_height(self.visible_line_number())

    def visible_line_number(self):
        return 7

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        if _ruby_truthy(self._actor):
            self.draw_actor_name(self._actor, 4, 0)

        def _block_1039(i):
            return self.draw_item(0, self.line_height() * (1 + i), 2 + i)
        return _RGSS.times(6, _block_1039)

    def set_temp_actor(self, temp_actor):
        if _ruby_truthy(self._temp_actor == temp_actor):
            return
        self._temp_actor = temp_actor
        return self.refresh()

    def draw_item(self, x, y, param_id):
        self.draw_param_name(x + 4, y, param_id)
        if _ruby_truthy(self._actor):
            self.draw_current_param(x + 94, y, param_id)
        self.draw_right_arrow(x + 126, y)
        if _ruby_truthy(self._temp_actor):
            return self.draw_new_param(x + 150, y, param_id)

    def draw_param_name(self, x, y, param_id):
        self.change_color(self.system_color())
        return self.draw_text(x, y, 80, self.line_height(), Vocab.param(param_id))

    def draw_current_param(self, x, y, param_id):
        self.change_color(self.normal_color())
        return self.draw_text(x, y, 32, self.line_height(), self._actor.param(param_id), 2)

    def draw_right_arrow(self, x, y):
        self.change_color(self.system_color())
        return self.draw_text(x, y, 22, self.line_height(), RubyString('→'), 1)

    def draw_new_param(self, x, y, param_id):
        new_value = self._temp_actor.param(param_id)
        self.change_color(self.param_change_color(new_value - self._actor.param(param_id)))
        return self.draw_text(x, y, 32, self.line_height(), new_value, 2)
Window_EquipStatus = _reopen_class(Window_EquipStatus, _base_Window_EquipStatus)
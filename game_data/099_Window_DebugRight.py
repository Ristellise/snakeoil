# Transpiled by SnakeOil
_base_Window_DebugRight = globals().get('Window_DebugRight', Window_Selectable)

class Window_DebugRight(_base_Window_DebugRight):
    attr_reader('mode')
    attr_reader('top_id')

    def __init__(self, x, y, width):
        super().__init__(x, y, width, self.fitting_height(10))
        self._mode = 'switch'
        self._top_id = 1
        self.refresh()

    def item_max(self):
        return 10

    def refresh(self):
        self.contents().clear()
        return self.draw_all_items()

    def draw_item(self, index):
        data_id = self._top_id + index
        id_text = sprintf(RubyString('%04d:'), data_id)
        id_width = self.text_size(id_text).width()
        if _ruby_truthy(self._mode == 'switch'):
            name = g.data_system.switches()[data_id]
            status = RubyString('[ON]') if _ruby_truthy(g.game_switches[data_id]) else RubyString('[OFF]')
        else:
            name = g.data_system.variables()[data_id]
            status = g.game_variables[data_id]
        if not _ruby_truthy(name):
            name = RubyString('')
        rect = self.item_rect_for_text(index)
        self.change_color(self.normal_color())
        self.draw_text(rect, id_text)
        rect.x += id_width
        rect.width -= id_width + 60
        self.draw_text(rect, name)
        rect.width += 60
        return self.draw_text(rect, status, 2)

    def set_mode(self, mode):
        if _ruby_truthy(self._mode != mode):
            self._mode = mode
            return self.refresh()

    def set_top_id(self, id):
        if _ruby_truthy(self._top_id != id):
            self._top_id = id
            return self.refresh()

    def current_id(self):
        return self.top_id() + self.index()

    def update(self):
        super().update()
        if _ruby_truthy(self.active() and self.mode() == 'switch'):
            self.update_switch_mode()
        if _ruby_truthy(self.active() and self.mode() == 'variable'):
            return self.update_variable_mode()

    def update_switch_mode(self):
        if _ruby_truthy(Input.trigger_is('C')):
            Sound.play_ok()
            _aset(g.game_switches, self.current_id(), not g.game_switches[self.current_id()])
            return self.redraw_current_item()

    def update_variable_mode(self):
        if not _ruby_truthy(isinstance(g.game_variables[self.current_id()], Numeric)):
            return
        value = g.game_variables[self.current_id()]
        if _ruby_truthy(Input.repeat_is('RIGHT')):
            value += 1
        if _ruby_truthy(Input.repeat_is('LEFT')):
            value -= 1
        if _ruby_truthy(Input.repeat_is('R')):
            value += 10
        if _ruby_truthy(Input.repeat_is('L')):
            value -= 10
        if _ruby_truthy(g.game_variables[self.current_id()] != value):
            _aset(g.game_variables, self.current_id(), value)
            Sound.play_cursor()
            return self.redraw_current_item()
Window_DebugRight = _reopen_class(Window_DebugRight, _base_Window_DebugRight)
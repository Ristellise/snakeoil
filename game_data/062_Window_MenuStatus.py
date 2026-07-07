# Transpiled by SnakeOil
_base_Window_MenuStatus = globals().get('Window_MenuStatus', Window_Selectable)

class Window_MenuStatus(_base_Window_MenuStatus):
    attr_reader('pending_index')

    def __init__(self, x, y):
        super().__init__(x, y, self.window_width(), self.window_height())
        self._pending_index = -1
        self.refresh()

    def window_width(self):
        return Graphics.width() - 160

    def window_height(self):
        return Graphics.height()

    def item_max(self):
        return len(g.game_party.members())

    def item_height(self):
        return (self.height() - self.standard_padding() * 2) / 4

    def draw_item(self, index):
        actor = g.game_party.members()[index]
        enabled = g.game_party.battle_members().include_is(actor)
        rect = self.item_rect(index)
        self.draw_item_background(index)
        self.draw_actor_face(actor, rect.x() + 1, rect.y() + 1, enabled)
        return self.draw_actor_simple_status(actor, rect.x() + 108, rect.y() + self.line_height() / 2)

    def draw_item_background(self, index):
        if _ruby_truthy(index == self._pending_index):
            return self.contents().fill_rect(self.item_rect(index), self.pending_color())

    def process_ok(self):
        super().process_ok()
        g.game_party.menu_actor = g.game_party.members()[self.index()]

    def select_last(self):
        return self.select(g.game_party.menu_actor().index() or 0)

    def set_pending_index(self, index):
        last_pending_index = self._pending_index
        self._pending_index = index
        self.redraw_item(self._pending_index)
        return self.redraw_item(last_pending_index)
Window_MenuStatus = _reopen_class(Window_MenuStatus, _base_Window_MenuStatus)
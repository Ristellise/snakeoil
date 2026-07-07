# Transpiled by SnakeOil
_base_Window_MenuActor = globals().get('Window_MenuActor', Window_MenuStatus)

class Window_MenuActor(_base_Window_MenuActor):

    def __init__(self):
        super().__init__(0, 0)
        self.visible = False

    def process_ok(self):
        if not _ruby_truthy(self._cursor_all):
            g.game_party.target_actor = g.game_party.members()[self.index()]
        return self.call_ok_handler()

    def select_last(self):
        return self.select(g.game_party.target_actor().index() or 0)

    def select_for_item(self, item):
        self._cursor_fix = item.for_user_is()
        self._cursor_all = item.for_all_is()
        if _ruby_truthy(self._cursor_fix):
            return self.select(g.game_party.menu_actor().index())
        elif _ruby_truthy(self._cursor_all):
            return self.select(0)
        else:
            return self.select_last()
Window_MenuActor = _reopen_class(Window_MenuActor, _base_Window_MenuActor)
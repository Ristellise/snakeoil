# Transpiled by SnakeOil
_base_Window_BattleItem = globals().get('Window_BattleItem', Window_ItemList)

class Window_BattleItem(_base_Window_BattleItem):

    def __init__(self, help_window, info_viewport):
        y = help_window.height()
        super().__init__(0, y, Graphics.width(), info_viewport.rect().y() - y)
        self.visible = False
        self._help_window = help_window
        self._info_viewport = info_viewport

    def include_is(self, item):
        return g.game_party.usable_is(item)

    def show(self):
        self.select_last()
        self._help_window.show()
        return super().show()

    def hide(self):
        self._help_window.hide()
        return super().hide()
Window_BattleItem = _reopen_class(Window_BattleItem, _base_Window_BattleItem)
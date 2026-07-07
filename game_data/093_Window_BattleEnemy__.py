# Transpiled by SnakeOil
_base_Window_BattleEnemy = globals().get('Window_BattleEnemy', Window_Selectable)

class Window_BattleEnemy(_base_Window_BattleEnemy):

    def __init__(self, info_viewport):
        super().__init__(0, info_viewport.rect().y(), self.window_width(), self.fitting_height(4))
        self.refresh()
        self.visible = False
        self._info_viewport = info_viewport

    def window_width(self):
        return Graphics.width()

    def col_max(self):
        return 2

    def item_max(self):
        return len(g.game_troop.alive_members())

    def enemy(self):
        return g.game_troop.alive_members()[self._index]

    def draw_item(self, index):
        self.change_color(self.normal_color())
        name = g.game_troop.alive_members()[index].name()
        return self.draw_text(self.item_rect_for_text(index), name)

    def show(self):
        if _ruby_truthy(self._info_viewport):
            width_remain = Graphics.width() - self.width()
            self.x = width_remain
            self._info_viewport.rect().width = width_remain
            self.select(0)
        return super().show()

    def hide(self):
        if _ruby_truthy(self._info_viewport):
            self._info_viewport.rect().width = Graphics.width()
        return super().hide()
Window_BattleEnemy = _reopen_class(Window_BattleEnemy, _base_Window_BattleEnemy)
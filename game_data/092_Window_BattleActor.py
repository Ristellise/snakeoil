# Transpiled by SnakeOil
_base_Window_BattleActor = globals().get('Window_BattleActor', Window_BattleStatus)

class Window_BattleActor(_base_Window_BattleActor):

    def __init__(self, info_viewport):
        super().__init__()
        self.y = info_viewport.rect().y()
        self.visible = False
        self.openness = 255
        self._info_viewport = info_viewport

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
Window_BattleActor = _reopen_class(Window_BattleActor, _base_Window_BattleActor)
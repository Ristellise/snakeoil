# Transpiled by SnakeOil
_base_Window_BattleSkill = globals().get('Window_BattleSkill', Window_SkillList)

class Window_BattleSkill(_base_Window_BattleSkill):

    def __init__(self, help_window, info_viewport):
        y = help_window.height()
        super().__init__(0, y, Graphics.width(), info_viewport.rect().y() - y)
        self.visible = False
        self._help_window = help_window
        self._info_viewport = info_viewport

    def show(self):
        self.select_last()
        self._help_window.show()
        return super().show()

    def hide(self):
        self._help_window.hide()
        return super().hide()
Window_BattleSkill = _reopen_class(Window_BattleSkill, _base_Window_BattleSkill)
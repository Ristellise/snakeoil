# Transpiled by SnakeOil
_base_Window_SkillCommand = globals().get('Window_SkillCommand', Window_Command)

class Window_SkillCommand(_base_Window_SkillCommand):
    attr_reader('skill_window')

    def __init__(self, x, y):
        super().__init__(x, y)
        self._actor = None

    def window_width(self):
        return 160

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        self.refresh()
        return self.select_last()

    def visible_line_number(self):
        return 4

    def make_command_list(self):
        if not _ruby_truthy(self._actor):
            return

        def _block_1038(stype_id):
            name = g.data_system.skill_types()[stype_id]
            return self.add_command(name, 'skill', True, stype_id)
        return _RGSS.each(self._actor.added_skill_types().sort(), _block_1038)

    def update(self):
        super().update()
        if _ruby_truthy(self._skill_window):
            self._skill_window.stype_id = self.current_ext()

    def set_skill_window(self, skill_window):
        self._skill_window = skill_window
        return self.update()

    def select_last(self):
        skill = self._actor.last_skill().object()
        if _ruby_truthy(skill):
            return self.select_ext(skill.stype_id())
        else:
            return self.select(0)
Window_SkillCommand = _reopen_class(Window_SkillCommand, _base_Window_SkillCommand)
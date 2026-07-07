# Transpiled by SnakeOil
_base_Window_SkillList = globals().get('Window_SkillList', Window_Selectable)

class Window_SkillList(_base_Window_SkillList):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._actor = None
        self._stype_id = 0
        self._data = Array([])

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        self.refresh()
        self.oy = 0

    def set_stype_id(self, stype_id):
        if _ruby_truthy(self._stype_id == stype_id):
            return
        self._stype_id = stype_id
        self.refresh()
        self.oy = 0

    def col_max(self):
        return 2

    def item_max(self):
        self._data
        return len(self._data)

    def item(self):
        self._data and self.index() >= 0
        return self._data[self.index()]

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def include_is(self, item):
        return item and item.stype_id() == self._stype_id

    def enable_is(self, item):
        return self._actor and self._actor.usable_is(item)

    def make_item_list(self):
        self._data = self._actor.skills().select() if _ruby_truthy(self._actor) else Array([])

    def select_last(self):
        return self.select(self._data.index(self._actor.last_skill().object()) or 0)

    def draw_item(self, index):
        skill = self._data[index]
        if _ruby_truthy(skill):
            rect = self.item_rect(index)
            rect.width -= 4
            self.draw_item_name(skill, rect.x(), rect.y(), self.enable_is(skill))
            return self.draw_skill_cost(rect, skill)

    def draw_skill_cost(self, rect, skill):
        if _ruby_truthy(self._actor.skill_tp_cost(skill) > 0):
            self.change_color(self.tp_cost_color(), self.enable_is(skill))
            return self.draw_text(rect, self._actor.skill_tp_cost(skill), 2)
        elif _ruby_truthy(self._actor.skill_mp_cost(skill) > 0):
            self.change_color(self.mp_cost_color(), self.enable_is(skill))
            return self.draw_text(rect, self._actor.skill_mp_cost(skill), 2)
        elif True:
            pass

    def update_help(self):
        return self._help_window.set_item(self.item())

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_SkillList = _reopen_class(Window_SkillList, _base_Window_SkillList)
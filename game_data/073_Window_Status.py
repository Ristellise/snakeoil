# Transpiled by SnakeOil
_base_Window_Status = globals().get('Window_Status', Window_Selectable)

class Window_Status(_base_Window_Status):

    def __init__(self, actor):
        super().__init__(0, 0, Graphics.width(), Graphics.height())
        self._actor = actor
        self.refresh()
        self.activate()

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        self.draw_block1(self.line_height() * 0)
        self.draw_horz_line(self.line_height() * 1)
        self.draw_block2(self.line_height() * 2)
        self.draw_horz_line(self.line_height() * 6)
        self.draw_block3(self.line_height() * 7)
        self.draw_horz_line(self.line_height() * 13)
        return self.draw_block4(self.line_height() * 14)

    def draw_block1(self, y):
        self.draw_actor_name(self._actor, 4, y)
        self.draw_actor_class(self._actor, 128, y)
        return self.draw_actor_nickname(self._actor, 288, y)

    def draw_block2(self, y):
        self.draw_actor_face(self._actor, 8, y)
        self.draw_basic_info(136, y)
        return self.draw_exp_info(304, y)

    def draw_block3(self, y):
        self.draw_parameters(32, y)
        return self.draw_equipments(288, y)

    def draw_block4(self, y):
        return self.draw_description(4, y)

    def draw_horz_line(self, y):
        line_y = y + self.line_height() / 2 - 1
        return self.contents().fill_rect(0, line_y, self.contents_width(), 2, self.line_color())

    def line_color(self):
        color = self.normal_color()
        color.alpha = 48
        return color

    def draw_basic_info(self, x, y):
        self.draw_actor_level(self._actor, x, y + self.line_height() * 0)
        self.draw_actor_icons(self._actor, x, y + self.line_height() * 1)
        self.draw_actor_hp(self._actor, x, y + self.line_height() * 2)
        return self.draw_actor_mp(self._actor, x, y + self.line_height() * 3)

    def draw_parameters(self, x, y):

        def _block_1040(i):
            return self.draw_actor_param(self._actor, x, y + self.line_height() * i, i + 2)
        return _RGSS.times(6, _block_1040)

    def draw_exp_info(self, x, y):
        s1 = RubyString('-------') if _ruby_truthy(self._actor.max_level_is()) else self._actor.exp()
        s2 = RubyString('-------') if _ruby_truthy(self._actor.max_level_is()) else self._actor.next_level_exp() - self._actor.exp()
        s_next = sprintf(Vocab.ExpNext, Vocab.level())
        self.change_color(self.system_color())
        self.draw_text(x, y + self.line_height() * 0, 180, self.line_height(), Vocab.ExpTotal)
        self.draw_text(x, y + self.line_height() * 2, 180, self.line_height(), s_next)
        self.change_color(self.normal_color())
        self.draw_text(x, y + self.line_height() * 1, 180, self.line_height(), s1, 2)
        return self.draw_text(x, y + self.line_height() * 3, 180, self.line_height(), s2, 2)

    def draw_equipments(self, x, y):

        def _block_1041(item, i):
            return self.draw_item_name(item, x, y + self.line_height() * i)
        return self._actor.equips().each_with_index(_block_1041)

    def draw_description(self, x, y):
        return self.draw_text_ex(x, y, self._actor.description())
Window_Status = _reopen_class(Window_Status, _base_Window_Status)
# Transpiled by SnakeOil
_base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

class Window_BattleStatus(_base_Window_BattleStatus):

    def __init__(self):
        super().__init__(0, 0, self.window_width(), self.window_height())
        self.refresh()
        self.openness = 0

    def window_width(self):
        return Graphics.width() - 128

    def window_height(self):
        return self.fitting_height(self.visible_line_number())

    def visible_line_number(self):
        return 4

    def item_max(self):
        return len(g.game_party.battle_members())

    def refresh(self):
        self.contents().clear()
        return self.draw_all_items()

    def draw_item(self, index):
        actor = g.game_party.battle_members()[index]
        self.draw_basic_area(self.basic_area_rect(index), actor)
        return self.draw_gauge_area(self.gauge_area_rect(index), actor)

    def basic_area_rect(self, index):
        rect = self.item_rect_for_text(index)
        rect.width -= self.gauge_area_width() + 10
        return rect

    def gauge_area_rect(self, index):
        rect = self.item_rect_for_text(index)
        rect.x += rect.width() - self.gauge_area_width()
        rect.width = self.gauge_area_width()
        return rect

    def gauge_area_width(self):
        return 220

    def draw_basic_area(self, rect, actor):
        self.draw_actor_name(actor, rect.x() + 0, rect.y(), 100)
        return self.draw_actor_icons(actor, rect.x() + 104, rect.y(), rect.width() - 104)

    def draw_gauge_area(self, rect, actor):
        if _ruby_truthy(g.data_system.opt_display_tp()):
            return self.draw_gauge_area_with_tp(rect, actor)
        else:
            return self.draw_gauge_area_without_tp(rect, actor)

    def draw_gauge_area_with_tp(self, rect, actor):
        self.draw_actor_hp(actor, rect.x() + 0, rect.y(), 72)
        self.draw_actor_mp(actor, rect.x() + 82, rect.y(), 64)
        return self.draw_actor_tp(actor, rect.x() + 156, rect.y(), 64)

    def draw_gauge_area_without_tp(self, rect, actor):
        self.draw_actor_hp(actor, rect.x() + 0, rect.y(), 134)
        return self.draw_actor_mp(actor, rect.x() + 144, rect.y(), 76)
Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)
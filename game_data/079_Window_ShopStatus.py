# Transpiled by SnakeOil
_base_Window_ShopStatus = globals().get('Window_ShopStatus', Window_Base)

class Window_ShopStatus(_base_Window_ShopStatus):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._item = None
        self._page_index = 0
        self.refresh()

    def refresh(self):
        self.contents().clear()
        self.draw_possession(4, 0)
        if _ruby_truthy(isinstance(self._item, RPG.EquipItem)):
            return self.draw_equip_info(4, self.line_height() * 2)

    def set_item(self, item):
        self._item = item
        return self.refresh()

    def draw_possession(self, x, y):
        rect = Rect(x, y, self.contents().width() - 4 - x, self.line_height())
        self.change_color(self.system_color())
        self.draw_text(rect, Vocab.Possession)
        self.change_color(self.normal_color())
        return self.draw_text(rect, g.game_party.item_number(self._item), 2)

    def draw_equip_info(self, x, y):

        def _block_1044(actor, i):
            return self.draw_actor_equip_info(x, y + self.line_height() * (i * 2.4), actor)
        return self.status_members().each_with_index(_block_1044)

    def status_members(self):
        return g.game_party.members()[self._page_index * self.page_size(), self.page_size()]

    def page_size(self):
        return 4

    def page_max(self):
        return (len(g.game_party.members()) + self.page_size() - 1) / self.page_size()

    def draw_actor_equip_info(self, x, y, actor):
        enabled = actor.equippable_is(self._item)
        self.change_color(self.normal_color(), enabled)
        self.draw_text(x, y, 112, self.line_height(), actor.name())
        item1 = self.current_equipped_item(actor, self._item.etype_id())
        if _ruby_truthy(enabled):
            self.draw_actor_param_change(x, y, actor, item1)
        return self.draw_item_name(item1, x, y + self.line_height(), enabled)

    def draw_actor_param_change(self, x, y, actor, item1):
        rect = Rect(x, y, self.contents().width() - 4 - x, self.line_height())
        change = self._item.params()[self.param_id()] - (item1.params()[self.param_id()] if _ruby_truthy(item1) else 0)
        self.change_color(self.param_change_color(change))
        return self.draw_text(rect, sprintf(RubyString('%+d'), change), 2)

    def param_id(self):
        return isinstance(self._item, RPG.Weapon)

    def current_equipped_item(self, actor, etype_id):
        list = Array([])

        def _block_1045(slot_etype_id, i):
            if _ruby_truthy(slot_etype_id == etype_id):
                return list.push(actor.equips()[i])
        actor.equip_slots().each_with_index(_block_1045)

        def _block_1046(item):
            item
            return item.params()[self.param_id()]
        return list.min_by(_block_1046)

    def update(self):
        super().update()
        return self.update_page()

    def update_page(self):
        if _ruby_truthy((self.visible() and Input.trigger_is('A')) and self.page_max() > 1):
            self._page_index = (self._page_index + 1) % self.page_max()
            return self.refresh()
Window_ShopStatus = _reopen_class(Window_ShopStatus, _base_Window_ShopStatus)
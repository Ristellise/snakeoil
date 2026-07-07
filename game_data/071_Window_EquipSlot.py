# Transpiled by SnakeOil
_base_Window_EquipSlot = globals().get('Window_EquipSlot', Window_Selectable)

class Window_EquipSlot(_base_Window_EquipSlot):
    attr_reader('status_window')
    attr_reader('item_window')

    def __init__(self, x, y, width):
        super().__init__(x, y, width, self.window_height())
        self._actor = None
        self.refresh()

    def window_height(self):
        return self.fitting_height(self.visible_line_number())

    def visible_line_number(self):
        return 5

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        return self.refresh()

    def update(self):
        super().update()
        if _ruby_truthy(self._item_window):
            self._item_window.slot_id = self.index()

    def item_max(self):
        self._actor
        return len(self._actor.equip_slots())

    def item(self):
        self._actor
        return self._actor.equips()[self.index()]

    def draw_item(self, index):
        if not _ruby_truthy(self._actor):
            return
        rect = self.item_rect_for_text(index)
        self.change_color(self.system_color(), self.enable_is(index))
        self.draw_text(rect.x(), rect.y(), 92, self.line_height(), self.slot_name(index))
        return self.draw_item_name(self._actor.equips()[index], rect.x() + 92, rect.y(), self.enable_is(index))

    def slot_name(self, index):
        self._actor
        return Vocab.etype(self._actor.equip_slots()[index])

    def enable_is(self, index):
        self._actor
        return self._actor.equip_change_ok_is(index)

    def current_item_enabled_is(self):
        return self.enable_is(self.index())

    def set_status_window(self, status_window):
        self._status_window = status_window
        return self.call_update_help()

    def set_item_window(self, item_window):
        self._item_window = item_window
        return self.update()

    def update_help(self):
        super().update_help()
        if _ruby_truthy(self._help_window):
            self._help_window.set_item(self.item())
        if _ruby_truthy(self._status_window):
            return self._status_window.set_temp_actor(None)
Window_EquipSlot = _reopen_class(Window_EquipSlot, _base_Window_EquipSlot)
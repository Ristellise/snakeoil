# Transpiled by SnakeOil
_base_Window_EquipItem = globals().get('Window_EquipItem', Window_ItemList)

class Window_EquipItem(_base_Window_EquipItem):
    attr_reader('status_window')

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._actor = None
        self._slot_id = 0

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        self.refresh()
        self.oy = 0

    def set_slot_id(self, slot_id):
        if _ruby_truthy(self._slot_id == slot_id):
            return
        self._slot_id = slot_id
        self.refresh()
        self.oy = 0

    def include_is(self, item):
        if _ruby_truthy(item == None):
            return True
        if not _ruby_truthy(isinstance(item, RPG.EquipItem)):
            return False
        if _ruby_truthy(self._slot_id < 0):
            return False
        if _ruby_truthy(item.etype_id() != self._actor.equip_slots()[self._slot_id]):
            return False
        return self._actor.equippable_is(item)

    def enable_is(self, item):
        return True

    def select_last(self):
        pass

    def set_status_window(self, status_window):
        self._status_window = status_window
        return self.call_update_help()

    def update_help(self):
        super().update_help()
        if _ruby_truthy(self._actor and self._status_window):
            temp_actor = Marshal.load(Marshal.dump(self._actor))
            temp_actor.force_change_equip(self._slot_id, self.item())
            return self._status_window.set_temp_actor(temp_actor)
Window_EquipItem = _reopen_class(Window_EquipItem, _base_Window_EquipItem)
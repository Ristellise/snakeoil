# Transpiled by SnakeOil
_base_Scene_Equip = globals().get('Scene_Equip', Scene_MenuBase)

class Scene_Equip(_base_Scene_Equip):

    def start(self):
        super().start()
        self.create_help_window()
        self.create_status_window()
        self.create_command_window()
        self.create_slot_window()
        return self.create_item_window()

    def create_status_window(self):
        self._status_window = Window_EquipStatus(0, self._help_window.height())
        self._status_window.viewport = self._viewport
        self._status_window.actor = self._actor

    def create_command_window(self):
        wx = self._status_window.width()
        wy = self._help_window.height()
        ww = Graphics.width() - self._status_window.width()
        self._command_window = Window_EquipCommand(wx, wy, ww)
        self._command_window.viewport = self._viewport
        self._command_window.help_window = self._help_window
        self._command_window.set_handler('equip', self.method('command_equip'))
        self._command_window.set_handler('optimize', self.method('command_optimize'))
        self._command_window.set_handler('clear', self.method('command_clear'))
        self._command_window.set_handler('cancel', self.method('return_scene'))
        self._command_window.set_handler('pagedown', self.method('next_actor'))
        return self._command_window.set_handler('pageup', self.method('prev_actor'))

    def create_slot_window(self):
        wx = self._status_window.width()
        wy = self._command_window.y() + self._command_window.height()
        ww = Graphics.width() - self._status_window.width()
        self._slot_window = Window_EquipSlot(wx, wy, ww)
        self._slot_window.viewport = self._viewport
        self._slot_window.help_window = self._help_window
        self._slot_window.status_window = self._status_window
        self._slot_window.actor = self._actor
        self._slot_window.set_handler('ok', self.method('on_slot_ok'))
        return self._slot_window.set_handler('cancel', self.method('on_slot_cancel'))

    def create_item_window(self):
        wx = 0
        wy = self._slot_window.y() + self._slot_window.height()
        ww = Graphics.width()
        wh = Graphics.height() - wy
        self._item_window = Window_EquipItem(wx, wy, ww, wh)
        self._item_window.viewport = self._viewport
        self._item_window.help_window = self._help_window
        self._item_window.status_window = self._status_window
        self._item_window.actor = self._actor
        self._item_window.set_handler('ok', self.method('on_item_ok'))
        self._item_window.set_handler('cancel', self.method('on_item_cancel'))
        self._slot_window.item_window = self._item_window

    def command_equip(self):
        self._slot_window.activate()
        return self._slot_window.select(0)

    def command_optimize(self):
        Sound.play_equip()
        self._actor.optimize_equipments()
        self._status_window.refresh()
        self._slot_window.refresh()
        return self._command_window.activate()

    def command_clear(self):
        Sound.play_equip()
        self._actor.clear_equipments()
        self._status_window.refresh()
        self._slot_window.refresh()
        return self._command_window.activate()

    def on_slot_ok(self):
        self._item_window.activate()
        return self._item_window.select(0)

    def on_slot_cancel(self):
        self._slot_window.unselect()
        return self._command_window.activate()

    def on_item_ok(self):
        Sound.play_equip()
        self._actor.change_equip(self._slot_window.index(), self._item_window.item())
        self._slot_window.activate()
        self._slot_window.refresh()
        self._item_window.unselect()
        return self._item_window.refresh()

    def on_item_cancel(self):
        self._slot_window.activate()
        return self._item_window.unselect()

    def on_actor_change(self):
        self._status_window.actor = self._actor
        self._slot_window.actor = self._actor
        self._item_window.actor = self._actor
        return self._command_window.activate()
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
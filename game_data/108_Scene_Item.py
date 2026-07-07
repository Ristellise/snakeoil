# Transpiled by SnakeOil
_base_Scene_Item = globals().get('Scene_Item', Scene_ItemBase)

class Scene_Item(_base_Scene_Item):

    def start(self):
        super().start()
        self.create_help_window()
        self.create_category_window()
        return self.create_item_window()

    def create_category_window(self):
        self._category_window = Window_ItemCategory()
        self._category_window.viewport = self._viewport
        self._category_window.help_window = self._help_window
        self._category_window.y = self._help_window.height()
        self._category_window.set_handler('ok', self.method('on_category_ok'))
        return self._category_window.set_handler('cancel', self.method('return_scene'))

    def create_item_window(self):
        wy = self._category_window.y() + self._category_window.height()
        wh = Graphics.height() - wy
        self._item_window = Window_ItemList(0, wy, Graphics.width(), wh)
        self._item_window.viewport = self._viewport
        self._item_window.help_window = self._help_window
        self._item_window.set_handler('ok', self.method('on_item_ok'))
        self._item_window.set_handler('cancel', self.method('on_item_cancel'))
        self._category_window.item_window = self._item_window

    def on_category_ok(self):
        self._item_window.activate()
        return self._item_window.select_last()

    def on_item_ok(self):
        g.game_party.last_item().object = self.item()
        return self.determine_item()

    def on_item_cancel(self):
        self._item_window.unselect()
        return self._category_window.activate()

    def play_se_for_item(self):
        return Sound.play_use_item()

    def use_item(self):
        super().use_item()
        return self._item_window.redraw_current_item()
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
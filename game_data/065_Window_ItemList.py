# Transpiled by SnakeOil
_base_Window_ItemList = globals().get('Window_ItemList', Window_Selectable)

class Window_ItemList(_base_Window_ItemList):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._category = 'none'
        self._data = Array([])

    def set_category(self, category):
        if _ruby_truthy(self._category == category):
            return
        self._category = category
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
        if self._category == 'item':
            return isinstance(item, RPG.Item) and (not item.key_item_is())
        elif self._category == 'weapon':
            return isinstance(item, RPG.Weapon)
        elif self._category == 'armor':
            return isinstance(item, RPG.Armor)
        elif self._category == 'key_item':
            return isinstance(item, RPG.Item) and item.key_item_is()
        else:
            pass

    def enable_is(self, item):
        return g.game_party.usable_is(item)

    def make_item_list(self):
        self._data = g.game_party.all_items().select()
        if _ruby_truthy(self.include_is(None)):
            return self._data.push(None)

    def select_last(self):
        return self.select(self._data.index(g.game_party.last_item().object()) or 0)

    def draw_item(self, index):
        item = self._data[index]
        if _ruby_truthy(item):
            rect = self.item_rect(index)
            rect.width -= 4
            self.draw_item_name(item, rect.x(), rect.y(), self.enable_is(item))
            return self.draw_item_number(rect, item)

    def draw_item_number(self, rect, item):
        return self.draw_text(rect, sprintf(RubyString(':%2d'), g.game_party.item_number(item)), 2)

    def update_help(self):
        return self._help_window.set_item(self.item())

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_ItemList = _reopen_class(Window_ItemList, _base_Window_ItemList)
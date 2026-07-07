# Transpiled by SnakeOil
_base_CAO = globals().get('CAO', RubyObject)

class CAO(_base_CAO):
    _base_ItemChoice = globals().get('ItemChoice', RubyObject)

    class ItemChoice(_base_ItemChoice):
        PLUS_ID = 1000
        ITEM_LINE = 4
        HELP_LINE = 2
        POS_TOP = False
    ItemChoice = _reopen_class(ItemChoice, _base_ItemChoice)
CAO = _reopen_class(CAO, _base_CAO)
_base_CAO__Dummy_ItemList = globals().get('CAO__Dummy_ItemList', Window_ItemList)

class CAO__Dummy_ItemList(_base_CAO__Dummy_ItemList):

    def __init__(self):
        self._category = 'none'

    def count(self, category):
        self._category = category
        return g.game_party.all_items().count()
CAO__Dummy_ItemList = _reopen_class(CAO__Dummy_ItemList, _base_CAO__Dummy_ItemList)
_register_scoped(['CAO', 'Dummy_ItemList'], CAO__Dummy_ItemList)
_base_Game_Party = globals().get('Game_Party', RubyObject)

class Game_Party(_base_Game_Party):

    def item_count(self, category):
        return CAO.Dummy_ItemList().count(category)
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Game_Message = globals().get('Game_Message', RubyObject)

class Game_Message(_base_Game_Message):
    attr_accessor('item_choice_category')
    attr_accessor('item_choice_from_goods')
    attr_accessor('item_choice_goods')
    attr_accessor('item_choice_hide_number')
    attr_accessor('item_choice_cancel_disabled')
    attr_accessor('item_choice_show_nothing')
    attr_accessor('item_choice_line')
    attr_accessor('item_choice_help_line')

    def clear_item_choice(self):
        self._item_choice_category = 'key_item'
        self._item_choice_from_goods = False
        self._item_choice_goods = Array([])
        self._item_choice_hide_number = False
        self._item_choice_cancel_disabled = False
        self._item_choice_show_nothing = False
Game_Message = _reopen_class(Game_Message, _base_Game_Message)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    _cao_itemchoice_command_302 = locals().get('command_302') or getattr(_base_Game_Interpreter, 'command_302', None)

    def command_302(self):
        if _ruby_truthy(g.game_message.item_choice_from_goods()):
            goods = Array([self._params])
            while _ruby_truthy(self.next_event_code() == 605):
                self._index += 1
                goods.push(self._list[self._index].parameters())
            g.game_message.item_choice_goods = Array([])

            def _block_1271(param):
                if param[0] == 0:
                    item = g.data_items[param[1]]
                elif param[0] == 1:
                    item = g.data_weapons[param[1]]
                elif param[0] == 2:
                    item = g.data_armors[param[1]]
                if _ruby_truthy(item):
                    return g.game_message.item_choice_goods().push(item)
            return _RGSS.each(goods, _block_1271)
        else:
            return self._cao_itemchoice_command_302()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_ItemList = globals().get('Window_ItemList', RubyObject)

class Window_ItemList(_base_Window_ItemList):
    _cao_itemchoice_include_is = locals().get('include_is') or getattr(_base_Window_ItemList, 'include_is', None)

    def include_is(self, item):
        if isinstance(self._category, String):
            return item and item.note().include_is(RubyString(f'<{self._category}>'))
        elif self._category == 'all':
            return item != None
        elif self._category == 'all_item':
            return isinstance(item, RPG.Item)
        elif self._category == 'equip':
            return isinstance(item, RPG.Weapon) or isinstance(item, RPG.Armor)
        elif self._category == 'sell':
            if _ruby_truthy(item == None):
                return False
            if _ruby_truthy(item.respond_to_is('key_item?') and item.key_item_is()):
                return False
            if _ruby_truthy(item.price() == 0):
                return False
            return True
        else:
            return self._cao_itemchoice_include_is(item)
Window_ItemList = _reopen_class(Window_ItemList, _base_Window_ItemList)
_base_Window_KeyItem = globals().get('Window_KeyItem', RubyObject)

class Window_KeyItem(_base_Window_KeyItem):

    def dispose(self):
        if _ruby_truthy(self._help_window):
            self._help_window.dispose()
        return super().dispose()

    def open(self):
        if _ruby_truthy(self._help_window):
            self._help_window.open()
        return super().open()

    def close(self):
        if _ruby_truthy(self._help_window):
            self._help_window.close()
        return super().close()
    if not _ruby_truthy(g._bang):
        _cao_itemchoice_make_item_list = locals().get('make_item_list') or getattr(_base_Window_KeyItem, 'make_item_list', None)

    def make_item_list(self):
        if _ruby_truthy(g.game_message.item_choice_show_nothing()):
            if _ruby_truthy(g.game_message.item_choice_from_goods()):
                self._data = g.game_message.item_choice_goods()
            else:
                items = g.data_items + g.data_weapons + g.data_armors
                self._data = items.select()
        elif _ruby_truthy(g.game_message.item_choice_from_goods()):
            self._data = g.game_party.all_items() & g.game_message.item_choice_goods()
        else:
            self._cao_itemchoice_make_item_list()
        return self.create_help_window()

    def create_help_window(self):
        try:
            g.game_message.item_choice_line = g.game_message.item_choice_line() or CAO.ItemChoice.ITEM_LINE
        except Exception:
            g.game_message.item_choice_line = CAO.ItemChoice.ITEM_LINE
        try:
            g.game_message.item_choice_help_line = g.game_message.item_choice_help_line() or CAO.ItemChoice.HELP_LINE
        except Exception:
            g.game_message.item_choice_help_line = CAO.ItemChoice.HELP_LINE
        if _ruby_truthy(self._help_window):
            self._help_window.dispose()
        if _ruby_truthy(g.game_message.item_choice_help_line() != 0):
            self.help_window = Window_Help(g.game_message.item_choice_help_line())
            self._help_window.openness = 0
            self._help_window.open()
        self.height = self.fitting_height(g.game_message.item_choice_line())
        return self.update_placement()

    def enable_is(self, item):
        return True

    def set_variable(self, value):
        return _aset(g.game_variables, g.game_message.item_choice_variable_id(), value)

    def on_ok(self):
        if _ruby_truthy(self.item() == None):
            self.variable = 0
        else:
            self.variable = self.item()
        return self.close()

    def cancel_enabled_is(self):
        return False
    if not _ruby_truthy(g._bang):
        _cao_itemchoice_update = locals().get('update') or getattr(_base_Window_KeyItem, 'update', None)

    def update(self):
        self._cao_itemchoice_update()
        if _ruby_truthy(self._help_window):
            self._help_window.update()
        if _ruby_truthy((self.open_is() and self.active()) and Input.trigger_is('B')):
            Input.update()
            if _ruby_truthy(g.game_message.item_choice_cancel_disabled()):
                return Sound.play_buzzer()
            else:
                Sound.play_cancel()
                self.deactivate()
                return self.on_cancel()

    def update_placement(self):
        if _ruby_truthy(g.game_message.item_choice_help_line() == 0):
            help_height = 0
        else:
            help_height = self._help_window.height()
        if _ruby_truthy(CAO.ItemChoice.POS_TOP):
            if _ruby_truthy(self._message_window.close_is()):
                self.y = help_height
            elif _ruby_truthy(self.height() + help_height < self._message_window.y()):
                self.y = help_height
            else:
                self.y = self._message_window.y() + self._message_window.height() + help_height
        else:
            mbh = Graphics.height() - (self._message_window.y() + self._message_window.height())
            if _ruby_truthy(self._message_window.close_is()):
                self.y = Graphics.height() - self.height()
            elif _ruby_truthy(self.height() + help_height < mbh):
                self.y = Graphics.height() - self.height()
            else:
                self.y = self._message_window.y() - self.height()
        if _ruby_truthy(g.game_message.item_choice_help_line() != 0):
            self._help_window.y = self.y() - self._help_window.height()
    _cao_itemchoice_draw_item_number = locals().get('draw_item_number') or getattr(_base_Window_KeyItem, 'draw_item_number', None)

    def draw_item_number(self, rect, item):
        if _ruby_truthy(g.game_message.item_choice_hide_number()):
            return
        return self._cao_itemchoice_draw_item_number(rect, item)
Window_KeyItem = _reopen_class(Window_KeyItem, _base_Window_KeyItem)
_base_Window_Message = globals().get('Window_Message', RubyObject)

class Window_Message(_base_Window_Message):

    def input_item(self):
        self._item_window.start()
        self._item_window.category = g.game_message.item_choice_category() or 'key_item'
        while _ruby_truthy(self._item_window.active()):
            Fiber.yield_()
        return g.game_message.clear_item_choice()
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
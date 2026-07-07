# Transpiled by SnakeOil
_base_WD_itemdictionary = globals().get('WD_itemdictionary', RubyObject)

class WD_itemdictionary(_base_WD_itemdictionary):

    def i_dictionary_switch_on(self, id):
        if _ruby_truthy(g.game_system.i_dic_sw() == None):
            g.game_system.i_dic_sw = Array([])
        if _ruby_truthy(g.game_system.i_dic_sw()[id] == None):
            _aset(g.game_system.i_dic_sw(), id, False)
        return _aset(g.game_system.i_dic_sw(), id, True)

    def i_dictionary_switch_off(self, id):
        if _ruby_truthy(g.game_system.i_dic_sw() == None):
            g.game_system.i_dic_sw = Array([])
        if _ruby_truthy(g.game_system.i_dic_sw()[id] == None):
            _aset(g.game_system.i_dic_sw(), id, False)
        return _aset(g.game_system.i_dic_sw(), id, False)

    def i_dictionary_switch_on_is(self, id):
        if _ruby_truthy(g.game_system.i_dic_sw() == None):
            g.game_system.i_dic_sw = Array([])
        if _ruby_truthy(g.game_system.i_dic_sw()[id] == None):
            _aset(g.game_system.i_dic_sw(), id, False)
        return g.game_system.i_dic_sw()[id]

    def w_dictionary_switch_on(self, id):
        if _ruby_truthy(g.game_system.w_dic_sw() == None):
            g.game_system.w_dic_sw = Array([])
        if _ruby_truthy(g.game_system.w_dic_sw()[id] == None):
            _aset(g.game_system.w_dic_sw(), id, False)
        return _aset(g.game_system.w_dic_sw(), id, True)

    def w_dictionary_switch_off(self, id):
        if _ruby_truthy(g.game_system.w_dic_sw() == None):
            g.game_system.w_dic_sw = Array([])
        if _ruby_truthy(g.game_system.w_dic_sw()[id] == None):
            _aset(g.game_system.w_dic_sw(), id, False)
        return _aset(g.game_system.w_dic_sw(), id, False)

    def w_dictionary_switch_on_is(self, id):
        if _ruby_truthy(g.game_system.w_dic_sw() == None):
            g.game_system.w_dic_sw = Array([])
        if _ruby_truthy(g.game_system.w_dic_sw()[id] == None):
            _aset(g.game_system.w_dic_sw(), id, False)
        return g.game_system.w_dic_sw()[id]

    def a_dictionary_switch_on(self, id):
        if _ruby_truthy(g.game_system.a_dic_sw() == None):
            g.game_system.a_dic_sw = Array([])
        if _ruby_truthy(g.game_system.a_dic_sw()[id] == None):
            _aset(g.game_system.a_dic_sw(), id, False)
        return _aset(g.game_system.a_dic_sw(), id, True)

    def a_dictionary_switch_off(self, id):
        if _ruby_truthy(g.game_system.a_dic_sw() == None):
            g.game_system.a_dic_sw = Array([])
        if _ruby_truthy(g.game_system.a_dic_sw()[id] == None):
            _aset(g.game_system.a_dic_sw(), id, False)
        return _aset(g.game_system.a_dic_sw(), id, False)

    def a_dictionary_switch_on_is(self, id):
        if _ruby_truthy(g.game_system.a_dic_sw() == None):
            g.game_system.a_dic_sw = Array([])
        if _ruby_truthy(g.game_system.a_dic_sw()[id] == None):
            _aset(g.game_system.a_dic_sw(), id, False)
        return g.game_system.a_dic_sw()[id]

    def t_dictionary_switch_on(self, item):
        if _ruby_truthy(isinstance(item, RPG.Item)):
            self.i_dictionary_switch_on(item.id())
        if _ruby_truthy(isinstance(item, RPG.Weapon)):
            self.w_dictionary_switch_on(item.id())
        if _ruby_truthy(isinstance(item, RPG.Armor)):
            return self.a_dictionary_switch_on(item.id())

    def t_dictionary_switch_on_is(self, item):
        if _ruby_truthy(isinstance(item, RPG.Item)):
            return self.i_dictionary_switch_on_is(item.id())
        if _ruby_truthy(isinstance(item, RPG.Weapon)):
            return self.w_dictionary_switch_on_is(item.id())
        if _ruby_truthy(isinstance(item, RPG.Armor)):
            return self.a_dictionary_switch_on_is(item.id())

    def print_dictionary_is(self, item):
        if _ruby_truthy(item != None):
            if _ruby_truthy(len(item.name()) > 0):
                hantei = RE_MATCH('<図鑑無効>', item.note())
                if _ruby_truthy(hantei == None):
                    return True
        return False

    def item_dictionary_perfection(self):
        dic_max = 0
        dic_num = 0

        def _block_1410(item):
            if _ruby_truthy(self.print_dictionary_is(item)):
                dic_max += 1
                if _ruby_truthy(self.i_dictionary_switch_on_is(item.id()) == True):
                    dic_num += 1
        _RGSS.each(g.data_items, _block_1410)

        def _block_1411(item):
            if _ruby_truthy(self.print_dictionary_is(item)):
                dic_max += 1
                if _ruby_truthy(self.w_dictionary_switch_on_is(item.id()) == True):
                    dic_num += 1
        _RGSS.each(g.data_weapons, _block_1411)

        def _block_1412(item):
            if _ruby_truthy(self.print_dictionary_is(item)):
                dic_max += 1
                if _ruby_truthy(self.a_dictionary_switch_on_is(item.id()) == True):
                    dic_num += 1
        _RGSS.each(g.data_armors, _block_1412)
        return 100 * dic_num / dic_max
WD_itemdictionary = _reopen_class(WD_itemdictionary, _base_WD_itemdictionary)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    include(lambda: WD_itemdictionary)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('i_dic_sw')
    attr_accessor('w_dic_sw')
    attr_accessor('a_dic_sw')
    wd_orig_initialize001 = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self.wd_orig_initialize001()
        self._i_dic_sw = Array([])
        self._w_dic_sw = Array([])
        self._a_dic_sw = Array([])
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):
    include(lambda: WD_itemdictionary)
    wd_orig_gain_item001 = locals().get('gain_item') or getattr(_base_Game_Party, 'gain_item', None)

    def gain_item(self, item, amount, include_equip=False):
        self.wd_orig_gain_item001(item, amount, (include_equip := False))
        if _ruby_truthy(amount > 0):
            return self.t_dictionary_switch_on(item)
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Scene_ItemDictionary = globals().get('Scene_ItemDictionary', Scene_ItemBase)

class Scene_ItemDictionary(_base_Scene_ItemDictionary):

    def start(self):
        super().start()
        self.create_help_window()
        self.create_category_window()
        self.create_status_window()
        self.create_item_window()
        return self.create_perfection_window()

    def create_category_window(self):
        self._category_window = Window_ItemCategory()
        self._category_window.viewport = self._viewport
        self._category_window.help_window = self._help_window
        self._category_window.y = self._help_window.height()
        self._category_window.set_handler('ok', self.method('on_category_ok'))
        return self._category_window.set_handler('cancel', self.method('return_scene'))

    def create_item_window(self):
        wy = self._category_window.y() + self._category_window.height()
        wh = Graphics.height() - wy - 48
        self._item_window = Window_ItemDictionaryList(Graphics.width() - 172 - 48, wy, 172 + 48, wh)
        self._item_window.viewport = self._viewport
        self._item_window.help_window = self._help_window
        self._item_window.status_window = self._status_window
        self._item_window.set_handler('cancel', self.method('on_item_cancel'))
        self._category_window.item_window = self._item_window

    def create_status_window(self):
        wy = self._category_window.y() + self._category_window.height()
        wh = Graphics.height() - wy
        self._status_window = Window_ItemDictionaryStatus(0, wy, Graphics.width() - 172 - 48, wh)
        self._status_window.viewport = self._viewport
        return self._status_window.set_item(None)

    def create_perfection_window(self):
        wy = self._item_window.y() + self._item_window.height()
        wh = 48
        self._perfection_window = Window_ItemDictionaryPerfection(Graphics.width() - 172 - 48, wy, 172 + 48, wh)
        self._perfection_window.viewport = self._viewport

    def on_category_ok(self):
        self._item_window.activate()
        return self._item_window.select_last()

    def on_item_cancel(self):
        self._item_window.unselect()
        self._category_window.activate()
        return self._status_window.set_item(None)
Scene_ItemDictionary = _reopen_class(Scene_ItemDictionary, _base_Scene_ItemDictionary)
_base_Window_ItemDictionaryList = globals().get('Window_ItemDictionaryList', Window_Selectable)

class Window_ItemDictionaryList(_base_Window_ItemDictionaryList):
    include(lambda: WD_itemdictionary)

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
        return 1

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

    def make_item_list(self):
        self._data = Array([])

        def _block_1413(item):
            if _ruby_truthy(self.print_dictionary_is(item)):
                if _ruby_truthy(self.include_is(item)):
                    return self._data.push(item)
        _RGSS.each(g.data_items, _block_1413)

        def _block_1414(item):
            if _ruby_truthy(self.print_dictionary_is(item)):
                if _ruby_truthy(self.include_is(item)):
                    return self._data.push(item)
        _RGSS.each(g.data_weapons, _block_1414)

        def _block_1415(item):
            if _ruby_truthy(self.print_dictionary_is(item)):
                if _ruby_truthy(self.include_is(item)):
                    return self._data.push(item)
        _RGSS.each(g.data_armors, _block_1415)
        if _ruby_truthy(self.include_is(None)):
            return self._data.push(None)

    def select_last(self):
        return self.select(0)

    def draw_item(self, index):
        item = self._data[index]
        if _ruby_truthy(item):
            rect = self.item_rect(index)
            rect.width -= 4
            if _ruby_truthy(self.t_dictionary_switch_on_is(item)):
                self.change_color(self.normal_color(), True)
                return self.draw_item_name(item, rect.x(), rect.y(), True)
            else:
                self.change_color(self.normal_color(), False)
                return self.draw_text(rect.x() + 24, rect.y(), 172, self.line_height(), RubyString('？？？？？？？'))

    def update_help(self):
        if _ruby_truthy(self.t_dictionary_switch_on_is(self.item())):
            self._help_window.set_item(self.item())
            return self._status_window.set_item(self.item(), self._index, True)
        else:
            self._help_window.set_text(RubyString('？？？？？？？'))
            return self._status_window.set_item(self.item(), self._index, False)

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()

    def set_status_window(self, status_window):
        self._status_window = status_window
Window_ItemDictionaryList = _reopen_class(Window_ItemDictionaryList, _base_Window_ItemDictionaryList)
_base_Window_ItemDictionaryPerfection = globals().get('Window_ItemDictionaryPerfection', Window_Selectable)

class Window_ItemDictionaryPerfection(_base_Window_ItemDictionaryPerfection):
    include(lambda: WD_itemdictionary)

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self.refresh(width)

    def refresh(self, width):
        self.contents().clear()
        return self.draw_text(0, 0, width - 24, self.line_height(), RubyString(f'図鑑完成度: {self.item_dictionary_perfection()} %'), 1)
Window_ItemDictionaryPerfection = _reopen_class(Window_ItemDictionaryPerfection, _base_Window_ItemDictionaryPerfection)
_base_Window_ItemDictionaryStatus = globals().get('Window_ItemDictionaryStatus', Window_Selectable)

class Window_ItemDictionaryStatus(_base_Window_ItemDictionaryStatus):
    include(lambda: WD_itemdictionary)

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._item = None
        self.refresh()

    def set_item(self, item, index=-1, print=False):
        if _ruby_truthy(self._item == item and self._index == index):
            return
        self._item = item
        self._index = index
        self._print = print
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        self.contents().font().size = 24
        if _ruby_truthy(self._print):
            if _ruby_truthy(isinstance(self._item, RPG.Item)):
                if _ruby_truthy(WD_itemdictionary_layout.I_id_display):
                    text1 = sprintf(RubyString(f'%0{WD_itemdictionary_layout.I_id_display_digit}d'), self._index + 1)
                    x = WD_itemdictionary_layout.I_id_display_x
                    y = WD_itemdictionary_layout.I_id_display_y
                    width = WD_itemdictionary_layout.I_id_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
                if _ruby_truthy(WD_itemdictionary_layout.I_name_display):
                    x = WD_itemdictionary_layout.I_name_display_x
                    y = WD_itemdictionary_layout.I_name_display_y
                    self.draw_item_name(self._item, x, y, True)
                font_size = WD_itemdictionary_layout.C_font_size
                self.contents().font().size = font_size
                if _ruby_truthy(WD_itemdictionary_layout.I_price_display):
                    text1 = WD_itemdictionary_layout.I_price_display_text1
                    text2 = self._item.price()
                    text3 = Vocab.currency_unit()
                    x = WD_itemdictionary_layout.I_price_display_x
                    y = WD_itemdictionary_layout.I_price_display_y
                    width = WD_itemdictionary_layout.I_price_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    cx = self.text_size(Vocab.currency_unit()).width()
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width - cx - 2, font_size, text2, 2)
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text3, 2)
                    self.change_color(self.normal_color())
                if _ruby_truthy(WD_itemdictionary_layout.I_occasion_display):
                    text1 = WD_itemdictionary_layout.I_occasion_display_text1
                    text2 = WD_itemdictionary_layout.I_occasion_display_text2
                    text3 = WD_itemdictionary_layout.I_occasion_display_text3
                    text4 = WD_itemdictionary_layout.I_occasion_display_text4
                    text5 = WD_itemdictionary_layout.I_occasion_display_text5
                    x = WD_itemdictionary_layout.I_occasion_display_x
                    y = WD_itemdictionary_layout.I_occasion_display_y
                    width = WD_itemdictionary_layout.I_occasion_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    if self._item.occasion() == 0:
                        self.draw_text(x, y, width, font_size, text2, 2)
                    elif self._item.occasion() == 1:
                        self.draw_text(x, y, width, font_size, text3, 2)
                    elif self._item.occasion() == 2:
                        self.draw_text(x, y, width, font_size, text4, 2)
                    elif self._item.occasion() == 3:
                        self.draw_text(x, y, width, font_size, text5, 2)
                if _ruby_truthy(WD_itemdictionary_layout.I_consumable_display):
                    text1 = WD_itemdictionary_layout.I_consumable_display_text1
                    text2 = WD_itemdictionary_layout.I_consumable_display_text2
                    text3 = WD_itemdictionary_layout.I_consumable_display_text3
                    x = WD_itemdictionary_layout.I_consumable_display_x
                    y = WD_itemdictionary_layout.I_consumable_display_y
                    width = WD_itemdictionary_layout.I_consumable_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    if _ruby_truthy(self._item.consumable()):
                        self.draw_text(x, y, width, font_size, text2, 2)
                    else:
                        self.draw_text(x, y, width, font_size, text3, 2)
                if _ruby_truthy(WD_itemdictionary_layout.I_option_display):
                    text1 = WD_itemdictionary_layout.I_option_display_text1
                    text2 = WD_itemdictionary_layout.I_option_display_text2
                    x = WD_itemdictionary_layout.I_option_display_x
                    y = WD_itemdictionary_layout.I_option_display_y
                    width = WD_itemdictionary_layout.I_option_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    i = 0

                    def _block_1416(matched):
                        i += 1
                        return self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, matched[0], 0)
                    self._item.note().scan('<図鑑特徴:(.*)>', _block_1416)
                    if _ruby_truthy(i == 0):
                        return self.contents().draw_text(x + font_size, y + font_size, width - font_size, font_size, text2, 0)
            elif _ruby_truthy(isinstance(self._item, RPG.Weapon)):
                if _ruby_truthy(WD_itemdictionary_layout.W_id_display):
                    text1 = sprintf(RubyString(f'%0{WD_itemdictionary_layout.W_id_display_digit}d'), self._index + 1)
                    x = WD_itemdictionary_layout.W_id_display_x
                    y = WD_itemdictionary_layout.W_id_display_y
                    width = WD_itemdictionary_layout.W_id_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
                if _ruby_truthy(WD_itemdictionary_layout.W_name_display):
                    x = WD_itemdictionary_layout.W_name_display_x
                    y = WD_itemdictionary_layout.W_name_display_y
                    self.draw_item_name(self._item, x, y, True)
                font_size = WD_itemdictionary_layout.C_font_size
                self.contents().font().size = font_size
                if _ruby_truthy(WD_itemdictionary_layout.W_type_display):
                    text1 = WD_itemdictionary_layout.W_type_display_text1
                    text2 = g.data_system.weapon_types()[self._item.wtype_id()]
                    x = WD_itemdictionary_layout.W_type_display_x
                    y = WD_itemdictionary_layout.W_type_display_y
                    width = WD_itemdictionary_layout.W_type_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_price_display):
                    text1 = WD_itemdictionary_layout.W_price_display_text1
                    text2 = self._item.price()
                    text3 = Vocab.currency_unit()
                    x = WD_itemdictionary_layout.W_price_display_x
                    y = WD_itemdictionary_layout.W_price_display_y
                    width = WD_itemdictionary_layout.W_price_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    cx = self.text_size(Vocab.currency_unit()).width()
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width - cx - 2, font_size, text2, 2)
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text3, 2)
                    self.change_color(self.normal_color())
                if _ruby_truthy(WD_itemdictionary_layout.W_atk_display):
                    text1 = Vocab.param(2)
                    text2 = self._item.params()[2]
                    x = WD_itemdictionary_layout.W_atk_display_x
                    y = WD_itemdictionary_layout.W_atk_display_y
                    width = WD_itemdictionary_layout.W_atk_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_def_display):
                    text1 = Vocab.param(3)
                    text2 = self._item.params()[3]
                    x = WD_itemdictionary_layout.W_def_display_x
                    y = WD_itemdictionary_layout.W_def_display_y
                    width = WD_itemdictionary_layout.W_def_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_mat_display):
                    text1 = Vocab.param(4)
                    text2 = self._item.params()[4]
                    x = WD_itemdictionary_layout.W_mat_display_x
                    y = WD_itemdictionary_layout.W_mat_display_y
                    width = WD_itemdictionary_layout.W_mat_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_mdf_display):
                    text1 = Vocab.param(5)
                    text2 = self._item.params()[5]
                    x = WD_itemdictionary_layout.W_mdf_display_x
                    y = WD_itemdictionary_layout.W_mdf_display_y
                    width = WD_itemdictionary_layout.W_mdf_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_agi_display):
                    text1 = Vocab.param(6)
                    text2 = self._item.params()[6]
                    x = WD_itemdictionary_layout.W_agi_display_x
                    y = WD_itemdictionary_layout.W_agi_display_y
                    width = WD_itemdictionary_layout.W_agi_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_luk_display):
                    text1 = Vocab.param(7)
                    text2 = self._item.params()[7]
                    x = WD_itemdictionary_layout.W_luk_display_x
                    y = WD_itemdictionary_layout.W_luk_display_y
                    width = WD_itemdictionary_layout.W_luk_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_mhp_display):
                    text1 = Vocab.param(0)
                    text2 = self._item.params()[0]
                    x = WD_itemdictionary_layout.W_mhp_display_x
                    y = WD_itemdictionary_layout.W_mhp_display_y
                    width = WD_itemdictionary_layout.W_mhp_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_mmp_display):
                    text1 = Vocab.param(1)
                    text2 = self._item.params()[1]
                    x = WD_itemdictionary_layout.W_mmp_display_x
                    y = WD_itemdictionary_layout.W_mmp_display_y
                    width = WD_itemdictionary_layout.W_mmp_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.W_option_display):
                    text1 = WD_itemdictionary_layout.W_option_display_text1
                    text2 = WD_itemdictionary_layout.W_option_display_text2
                    x = WD_itemdictionary_layout.W_option_display_x
                    y = WD_itemdictionary_layout.W_option_display_y
                    width = WD_itemdictionary_layout.W_option_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    i = 0

                    def _block_1417(matched):
                        i += 1
                        return self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, matched[0], 0)
                    self._item.note().scan('<図鑑特徴:(.*)>', _block_1417)
                    if _ruby_truthy(i == 0):
                        return self.contents().draw_text(x + font_size, y + font_size, width - font_size, font_size, text2, 0)
            elif _ruby_truthy(isinstance(self._item, RPG.Armor)):
                if _ruby_truthy(WD_itemdictionary_layout.A_id_display):
                    text1 = sprintf(RubyString(f'%0{WD_itemdictionary_layout.A_id_display_digit}d'), self._index + 1)
                    x = WD_itemdictionary_layout.A_id_display_x
                    y = WD_itemdictionary_layout.A_id_display_y
                    width = WD_itemdictionary_layout.A_id_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
                if _ruby_truthy(WD_itemdictionary_layout.A_name_display):
                    x = WD_itemdictionary_layout.A_name_display_x
                    y = WD_itemdictionary_layout.A_name_display_y
                    self.draw_item_name(self._item, x, y, True)
                font_size = WD_itemdictionary_layout.C_font_size
                self.contents().font().size = font_size
                if _ruby_truthy(WD_itemdictionary_layout.A_type_display):
                    text1 = WD_itemdictionary_layout.A_type_display_text1
                    text2 = g.data_system.armor_types()[self._item.atype_id()]
                    x = WD_itemdictionary_layout.A_type_display_x
                    y = WD_itemdictionary_layout.A_type_display_y
                    width = WD_itemdictionary_layout.A_type_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_price_display):
                    text1 = WD_itemdictionary_layout.A_price_display_text1
                    text2 = self._item.price()
                    text3 = Vocab.currency_unit()
                    x = WD_itemdictionary_layout.A_price_display_x
                    y = WD_itemdictionary_layout.A_price_display_y
                    width = WD_itemdictionary_layout.A_price_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    cx = self.text_size(Vocab.currency_unit()).width()
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width - cx - 2, font_size, text2, 2)
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text3, 2)
                    self.change_color(self.normal_color())
                if _ruby_truthy(WD_itemdictionary_layout.A_atk_display):
                    text1 = Vocab.param(2)
                    text2 = self._item.params()[2]
                    x = WD_itemdictionary_layout.A_atk_display_x
                    y = WD_itemdictionary_layout.A_atk_display_y
                    width = WD_itemdictionary_layout.A_atk_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_def_display):
                    text1 = Vocab.param(3)
                    text2 = self._item.params()[3]
                    x = WD_itemdictionary_layout.A_def_display_x
                    y = WD_itemdictionary_layout.A_def_display_y
                    width = WD_itemdictionary_layout.A_def_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_mat_display):
                    text1 = Vocab.param(4)
                    text2 = self._item.params()[4]
                    x = WD_itemdictionary_layout.A_mat_display_x
                    y = WD_itemdictionary_layout.A_mat_display_y
                    width = WD_itemdictionary_layout.A_mat_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_mdf_display):
                    text1 = Vocab.param(5)
                    text2 = self._item.params()[5]
                    x = WD_itemdictionary_layout.A_mdf_display_x
                    y = WD_itemdictionary_layout.A_mdf_display_y
                    width = WD_itemdictionary_layout.A_mdf_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_agi_display):
                    text1 = Vocab.param(6)
                    text2 = self._item.params()[6]
                    x = WD_itemdictionary_layout.A_agi_display_x
                    y = WD_itemdictionary_layout.A_agi_display_y
                    width = WD_itemdictionary_layout.A_agi_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_luk_display):
                    text1 = Vocab.param(7)
                    text2 = self._item.params()[7]
                    x = WD_itemdictionary_layout.A_luk_display_x
                    y = WD_itemdictionary_layout.A_luk_display_y
                    width = WD_itemdictionary_layout.A_luk_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_mhp_display):
                    text1 = Vocab.param(0)
                    text2 = self._item.params()[0]
                    x = WD_itemdictionary_layout.A_mhp_display_x
                    y = WD_itemdictionary_layout.A_mhp_display_y
                    width = WD_itemdictionary_layout.A_mhp_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_mmp_display):
                    text1 = Vocab.param(1)
                    text2 = self._item.params()[1]
                    x = WD_itemdictionary_layout.A_mmp_display_x
                    y = WD_itemdictionary_layout.A_mmp_display_y
                    width = WD_itemdictionary_layout.A_mmp_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    self.draw_text(x, y, width, font_size, text2, 2)
                if _ruby_truthy(WD_itemdictionary_layout.A_option_display):
                    text1 = WD_itemdictionary_layout.A_option_display_text1
                    text2 = WD_itemdictionary_layout.A_option_display_text2
                    x = WD_itemdictionary_layout.A_option_display_x
                    y = WD_itemdictionary_layout.A_option_display_y
                    width = WD_itemdictionary_layout.A_option_display_width
                    self.change_color(self.system_color())
                    self.draw_text(x, y, width, font_size, text1, 0)
                    self.change_color(self.normal_color())
                    i = 0

                    def _block_1418(matched):
                        i += 1
                        return self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, matched[0], 0)
                    self._item.note().scan('<図鑑特徴:(.*)>', _block_1418)
                    if _ruby_truthy(i == 0):
                        return self.contents().draw_text(x + font_size, y + font_size, width - font_size, font_size, text2, 0)
            elif True:
                pass
        elif _ruby_truthy(self._item != None):
            if _ruby_truthy(isinstance(self._item, RPG.Item)):
                if _ruby_truthy(WD_itemdictionary_layout.I_id_display):
                    text1 = sprintf(RubyString(f'%0{WD_itemdictionary_layout.I_id_display_digit}d'), self._index + 1)
                    x = WD_itemdictionary_layout.I_id_display_x
                    y = WD_itemdictionary_layout.I_id_display_y
                    width = WD_itemdictionary_layout.I_id_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
                if _ruby_truthy(WD_itemdictionary_layout.I_name_display):
                    text1 = RubyString('- No Data -')
                    x = WD_itemdictionary_layout.I_name_display_x
                    y = WD_itemdictionary_layout.I_name_display_y
                    width = WD_itemdictionary_layout.I_name_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
            if _ruby_truthy(isinstance(self._item, RPG.Weapon)):
                if _ruby_truthy(WD_itemdictionary_layout.W_id_display):
                    text1 = sprintf(RubyString(f'%0{WD_itemdictionary_layout.W_id_display_digit}d'), self._index + 1)
                    x = WD_itemdictionary_layout.W_id_display_x
                    y = WD_itemdictionary_layout.W_id_display_y
                    width = WD_itemdictionary_layout.W_id_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
                if _ruby_truthy(WD_itemdictionary_layout.W_name_display):
                    text1 = RubyString('- No Data -')
                    x = WD_itemdictionary_layout.W_name_display_x
                    y = WD_itemdictionary_layout.W_name_display_y
                    width = WD_itemdictionary_layout.W_name_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
            if _ruby_truthy(isinstance(self._item, RPG.Armor)):
                if _ruby_truthy(WD_itemdictionary_layout.A_id_display):
                    text1 = sprintf(RubyString(f'%0{WD_itemdictionary_layout.A_id_display_digit}d'), self._index + 1)
                    x = WD_itemdictionary_layout.A_id_display_x
                    y = WD_itemdictionary_layout.A_id_display_y
                    width = WD_itemdictionary_layout.A_id_display_width
                    height = self.line_height()
                    self.draw_text(x, y, width, height, text1, 0)
                if _ruby_truthy(WD_itemdictionary_layout.A_name_display):
                    text1 = RubyString('- No Data -')
                    x = WD_itemdictionary_layout.A_name_display_x
                    y = WD_itemdictionary_layout.A_name_display_y
                    width = WD_itemdictionary_layout.A_name_display_width
                    height = self.line_height()
                    return self.draw_text(x, y, width, height, text1, 0)
        elif True:
            pass
Window_ItemDictionaryStatus = _reopen_class(Window_ItemDictionaryStatus, _base_Window_ItemDictionaryStatus)
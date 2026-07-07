# Transpiled by SnakeOil
_base_WD_monsterdictionary = globals().get('WD_monsterdictionary', RubyObject)

class WD_monsterdictionary(_base_WD_monsterdictionary):

    def m_dictionary_encount_switch_on(self, id):
        if _ruby_truthy(g.game_system.m_dic_encount_sw() == None):
            g.game_system.m_dic_encount_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_encount_sw()[id] == None):
            _aset(g.game_system.m_dic_encount_sw(), id, False)
        return _aset(g.game_system.m_dic_encount_sw(), id, True)

    def m_dictionary_encount_switch_off(self, id):
        if _ruby_truthy(g.game_system.m_dic_encount_sw() == None):
            g.game_system.m_dic_encount_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_encount_sw()[id] == None):
            _aset(g.game_system.m_dic_encount_sw(), id, False)
        return _aset(g.game_system.m_dic_encount_sw(), id, False)

    def m_dictionary_encount_switch_on_is(self, id):
        if _ruby_truthy(g.game_system.m_dic_encount_sw() == None):
            g.game_system.m_dic_encount_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_encount_sw()[id] == None):
            _aset(g.game_system.m_dic_encount_sw(), id, False)
        return g.game_system.m_dic_encount_sw()[id]

    def m_dictionary_victory_switch_on(self, id):
        if _ruby_truthy(g.game_system.m_dic_victory_sw() == None):
            g.game_system.m_dic_victory_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_victory_sw()[id] == None):
            _aset(g.game_system.m_dic_victory_sw(), id, False)
        return _aset(g.game_system.m_dic_victory_sw(), id, True)

    def m_dictionary_victory_switch_off(self, id):
        if _ruby_truthy(g.game_system.m_dic_victory_sw() == None):
            g.game_system.m_dic_victory_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_victory_sw()[id] == None):
            _aset(g.game_system.m_dic_victory_sw(), id, False)
        return _aset(g.game_system.m_dic_victory_sw(), id, False)

    def m_dictionary_victory_switch_on_is(self, id):
        if _ruby_truthy(g.game_system.m_dic_victory_sw() == None):
            g.game_system.m_dic_victory_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_victory_sw()[id] == None):
            _aset(g.game_system.m_dic_victory_sw(), id, False)
        return g.game_system.m_dic_victory_sw()[id]

    def m_dictionary_drop_switch_on(self, id, n):
        if _ruby_truthy(g.game_system.m_dic_drop_sw() == None):
            g.game_system.m_dic_drop_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_drop_sw()[id] == None):
            _aset(g.game_system.m_dic_drop_sw(), id, Array([]))
        if _ruby_truthy(g.game_system.m_dic_drop_sw()[id][n] == None):
            _aset(g.game_system.m_dic_drop_sw()[id], n, False)
        return _aset(g.game_system.m_dic_drop_sw()[id], n, True)

    def m_dictionary_drop_switch_off(self, id, n):
        if _ruby_truthy(g.game_system.m_dic_drop_sw() == None):
            g.game_system.m_dic_drop_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_drop_sw()[id] == None):
            _aset(g.game_system.m_dic_drop_sw(), id, Array([]))
        if _ruby_truthy(g.game_system.m_dic_drop_sw()[id][n] == None):
            _aset(g.game_system.m_dic_drop_sw()[id], n, False)
        return _aset(g.game_system.m_dic_drop_sw()[id], n, False)

    def m_dictionary_drop_switch_on_is(self, id, n):
        if _ruby_truthy(g.game_system.m_dic_drop_sw() == None):
            g.game_system.m_dic_drop_sw = Array([])
        if _ruby_truthy(g.game_system.m_dic_drop_sw()[id] == None):
            _aset(g.game_system.m_dic_drop_sw(), id, Array([]))
        if _ruby_truthy(g.game_system.m_dic_drop_sw()[id][n] == None):
            _aset(g.game_system.m_dic_drop_sw()[id], n, False)
        return g.game_system.m_dic_drop_sw()[id][n]

    def m_dictionary_genoside_number_add(self, id, n):
        if _ruby_truthy(g.game_system.m_dic_genoside_num() == None):
            g.game_system.m_dic_genoside_num = Array([])
        if _ruby_truthy(g.game_system.m_dic_genoside_num()[id] == None):
            _aset(g.game_system.m_dic_genoside_num(), id, 0)
        g.game_system.m_dic_genoside_num()[id] += n

    def m_dictionary_genoside_number(self, id):
        if _ruby_truthy(g.game_system.m_dic_genoside_num() == None):
            g.game_system.m_dic_genoside_num = Array([])
        if _ruby_truthy(g.game_system.m_dic_genoside_num()[id] == None):
            _aset(g.game_system.m_dic_genoside_num(), id, 0)
        return g.game_system.m_dic_genoside_num()[id]

    def print_dictionary_is(self, enemy):
        if _ruby_truthy(enemy != None):
            if _ruby_truthy(len(enemy.name()) > 0):
                hantei = RE_MATCH('<図鑑無効>', enemy.note())
                if _ruby_truthy(hantei == None):
                    return True
        return False

    def monster_dictionary_perfection(self):
        dic_max = 0
        dic_num = 0

        def _block_1421(enemy):
            if _ruby_truthy(self.print_dictionary_is(enemy)):
                dic_max += 1
                if _ruby_truthy(WD_monsterdictionary_layout.Perfection_timing == 1):
                    if _ruby_truthy(self.m_dictionary_encount_switch_on_is(enemy.id()) == True):
                        dic_num += 1
                elif _ruby_truthy(WD_monsterdictionary_layout.Perfection_timing == 2):
                    if _ruby_truthy(self.m_dictionary_victory_switch_on_is(enemy.id()) == True):
                        dic_num += 1
                elif True:
                    pass
        _RGSS.each(g.data_enemies, _block_1421)
        return 100 * dic_num / dic_max
WD_monsterdictionary = _reopen_class(WD_monsterdictionary, _base_WD_monsterdictionary)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    include(lambda: WD_monsterdictionary)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('m_dic_encount_sw')
    attr_accessor('m_dic_victory_sw')
    attr_accessor('m_dic_drop_sw')
    attr_accessor('m_dic_genoside_num')
    wd_orig_initialize002 = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self.wd_orig_initialize002()
        self._m_dic_encount_sw = Array([])
        self._m_dic_victory_sw = Array([])
        self._m_dic_drop_sw = Array([])
        self._m_dic_genoside_num = Array([])
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Troop = globals().get('Game_Troop', Game_Unit)

class Game_Troop(_base_Game_Troop):
    include(lambda: WD_monsterdictionary)

    def dictionary1(self):
        for enemy in self.members():
            if not _ruby_truthy(enemy.hidden_is()):
                self.m_dictionary_encount_switch_on(enemy.enemy_id())

    def dictionary2(self):
        for enemy in self.dead_members():
            if not _ruby_truthy(enemy.hidden_is()):
                self.m_dictionary_victory_switch_on(enemy.enemy_id())
            if not _ruby_truthy(enemy.hidden_is()):
                self.m_dictionary_genoside_number_add(enemy.enemy_id(), 1)
Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    wd_orig_battle_start002 = locals().get('battle_start') or getattr(_base_BattleManager, 'battle_start', None)

    @_classmethod
    def battle_start(self):
        self.wd_orig_battle_start002()
        return g.game_troop.dictionary1()
    wd_orig_process_victory002 = locals().get('process_victory') or getattr(_base_BattleManager, 'process_victory', None)

    @_classmethod
    def process_victory(self):
        g.game_troop.dictionary2()
        return self.wd_orig_process_victory002()
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    wd_orig_command_335_002 = locals().get('command_335') or getattr(_base_Game_Interpreter, 'command_335', None)

    def command_335(self):
        self.wd_orig_command_335_002()
        return g.game_troop.dictionary1()
    wd_orig_command_336_002 = locals().get('command_336') or getattr(_base_Game_Interpreter, 'command_336', None)

    def command_336(self):
        self.wd_orig_command_336_002()
        return g.game_troop.dictionary1()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):
    include(lambda: WD_monsterdictionary)

    def make_drop_items(self):
        n = -1

        def _block_1422(r, di):
            n += 1
            if _ruby_truthy(di.kind() > 0 and rand * di.denominator() < self.drop_item_rate()):
                self.m_dictionary_drop_switch_on(self._enemy_id, n)
                return r.push(self.item_object(di.kind(), di.data_id()))
            else:
                return r
        return self.enemy().drop_items().inject(Array([]), _block_1422)
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Scene_MonsterDictionary = globals().get('Scene_MonsterDictionary', Scene_ItemBase)

class Scene_MonsterDictionary(_base_Scene_MonsterDictionary):

    def start(self):
        super().start()
        self.create_status_window()
        self.create_item_window()
        return self.create_perfection_window()

    def create_item_window(self):
        wy = 0
        wh = Graphics.height() - 48
        self._item_window = Window_MonsterDictionaryList(Graphics.width() - 172 - 48, wy, 172 + 48, wh)
        self._item_window.viewport = self._viewport
        self._item_window.status_window = self._status_window
        self._item_window.set_handler('cancel', self.method('return_scene'))
        return self._item_window.update_help()

    def create_status_window(self):
        wy = 0
        wh = Graphics.height()
        self._status_window = Window_MonsterDictionaryStatus(0, wy, Graphics.width() - 172 - 48, wh)
        self._status_window.viewport = self._viewport

    def create_perfection_window(self):
        wy = self._item_window.y() + self._item_window.height()
        wh = 48
        self._perfection_window = Window_MonsterDictionaryPerfection(Graphics.width() - 172 - 48, wy, 172 + 48, wh)
        self._perfection_window.viewport = self._viewport
Scene_MonsterDictionary = _reopen_class(Scene_MonsterDictionary, _base_Scene_MonsterDictionary)
_base_Window_MonsterDictionaryList = globals().get('Window_MonsterDictionaryList', Window_Selectable)

class Window_MonsterDictionaryList(_base_Window_MonsterDictionaryList):
    include(lambda: WD_monsterdictionary)

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._data = Array([])
        self.refresh()
        self.activate()
        self.select(0)

    def col_max(self):
        return 1

    def item_max(self):
        self._data
        return len(self._data)

    def enemy(self):
        self._data and self.index() >= 0
        return self._data[self.index()]

    def make_item_list(self):
        self._data = Array([])

        def _block_1423(enemy):
            if _ruby_truthy(self.print_dictionary_is(enemy)):
                return self._data.push(enemy)
        return _RGSS.each(g.data_enemies, _block_1423)

    def draw_item(self, index):
        enemy = self._data[index]
        if _ruby_truthy(enemy):
            rect = self.item_rect(index)
            rect.width -= 4
            if _ruby_truthy(self.m_dictionary_encount_switch_on_is(enemy.id())):
                self.change_color(self.normal_color(), True)
                return self.draw_text(rect.x(), rect.y(), 172, self.line_height(), enemy.name())
            else:
                self.change_color(self.normal_color(), False)
                return self.draw_text(rect.x(), rect.y(), 172, self.line_height(), RubyString('？？？？？？？'))

    def call_update_help(self):
        if _ruby_truthy(self.active()):
            return self.update_help()

    def update_help(self):
        if _ruby_truthy(self._status_window):
            if _ruby_truthy(self.m_dictionary_encount_switch_on_is(self.enemy().id())):
                return self._status_window.set_item(self.enemy(), self._index, True)
            else:
                return self._status_window.set_item(self.enemy(), self._index, False)

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()

    def set_status_window(self, status_window):
        self._status_window = status_window
Window_MonsterDictionaryList = _reopen_class(Window_MonsterDictionaryList, _base_Window_MonsterDictionaryList)
_base_Window_MonsterDictionaryPerfection = globals().get('Window_MonsterDictionaryPerfection', Window_Selectable)

class Window_MonsterDictionaryPerfection(_base_Window_MonsterDictionaryPerfection):
    include(lambda: WD_monsterdictionary)

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self.refresh(width)

    def refresh(self, width):
        self.contents().clear()
        return self.draw_text(0, 0, width - 24, self.line_height(), RubyString(f'図鑑完成度: {self.monster_dictionary_perfection()} %'), 1)
Window_MonsterDictionaryPerfection = _reopen_class(Window_MonsterDictionaryPerfection, _base_Window_MonsterDictionaryPerfection)
_base_Window_MonsterDictionaryStatus = globals().get('Window_MonsterDictionaryStatus', Window_Selectable)

class Window_MonsterDictionaryStatus(_base_Window_MonsterDictionaryStatus):
    include(lambda: WD_monsterdictionary)

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._enemy = None
        self.refresh()

    def set_item(self, enemy, index=-1, print=False):
        if _ruby_truthy(self._enemy == enemy and self._index == index):
            return
        self._enemy = enemy
        self._index = index
        self._print = print
        return self.refresh()

    def item_object(self, kind, data_id):
        if _ruby_truthy(kind == 1):
            return g.data_items[data_id]
        if _ruby_truthy(kind == 2):
            return g.data_weapons[data_id]
        if _ruby_truthy(kind == 3):
            return g.data_armors[data_id]
        return None

    def refresh(self):
        self.contents().clear()
        self.contents().font().size = 24
        if _ruby_truthy(self._print):
            if _ruby_truthy(WD_monsterdictionary_layout.M_id_display):
                text1 = sprintf(RubyString(f'%0{WD_monsterdictionary_layout.M_id_display_digit}d'), self._index + 1)
                x = WD_monsterdictionary_layout.M_id_display_x
                y = WD_monsterdictionary_layout.M_id_display_y
                width = WD_monsterdictionary_layout.M_id_display_width
                height = self.line_height()
                self.draw_text(x, y, width, height, text1, 0)
            if _ruby_truthy(WD_monsterdictionary_layout.M_name_display):
                text1 = self._enemy.name()
                x = WD_monsterdictionary_layout.M_name_display_x
                y = WD_monsterdictionary_layout.M_name_display_y
                width = WD_monsterdictionary_layout.M_name_display_width
                height = self.line_height()
                self.draw_text(x, y, width, height, text1, 0)
            if _ruby_truthy(WD_monsterdictionary_layout.M_pic_display):
                pic_name = self._enemy.battler_name()
                pic_hue = self._enemy.battler_hue()
                x = WD_monsterdictionary_layout.M_pic_display_x
                y = WD_monsterdictionary_layout.M_pic_display_y
                opacity = WD_monsterdictionary_layout.M_pic_display_opacity
                bitmap = Cache.battler(pic_name, pic_hue)
                rect = Rect(0, 0, bitmap.width(), bitmap.height())
                self.contents().blt(x - rect.width() / 2, y - rect.height(), bitmap, rect, opacity)
            font_size = WD_monsterdictionary_layout.C_font_size
            self.contents().font().size = font_size
            if _ruby_truthy(WD_monsterdictionary_layout.M_mhp_display):
                text1 = Vocab.param(0)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[0]
                x = WD_monsterdictionary_layout.M_mhp_display_x
                y = WD_monsterdictionary_layout.M_mhp_display_y
                width = WD_monsterdictionary_layout.M_mhp_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_mmp_display):
                text1 = Vocab.param(1)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[1]
                x = WD_monsterdictionary_layout.M_mmp_display_x
                y = WD_monsterdictionary_layout.M_mmp_display_y
                width = WD_monsterdictionary_layout.M_mmp_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_atk_display):
                text1 = Vocab.param(2)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[2]
                x = WD_monsterdictionary_layout.M_atk_display_x
                y = WD_monsterdictionary_layout.M_atk_display_y
                width = WD_monsterdictionary_layout.M_atk_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_def_display):
                text1 = Vocab.param(3)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[3]
                x = WD_monsterdictionary_layout.M_def_display_x
                y = WD_monsterdictionary_layout.M_def_display_y
                width = WD_monsterdictionary_layout.M_def_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_mat_display):
                text1 = Vocab.param(4)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[4]
                x = WD_monsterdictionary_layout.M_mat_display_x
                y = WD_monsterdictionary_layout.M_mat_display_y
                width = WD_monsterdictionary_layout.M_mat_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_mdf_display):
                text1 = Vocab.param(5)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[5]
                x = WD_monsterdictionary_layout.M_mdf_display_x
                y = WD_monsterdictionary_layout.M_mdf_display_y
                width = WD_monsterdictionary_layout.M_mdf_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_agi_display):
                text1 = Vocab.param(6)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[6]
                x = WD_monsterdictionary_layout.M_agi_display_x
                y = WD_monsterdictionary_layout.M_agi_display_y
                width = WD_monsterdictionary_layout.M_agi_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_luk_display):
                text1 = Vocab.param(7)
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.params()[7]
                x = WD_monsterdictionary_layout.M_luk_display_x
                y = WD_monsterdictionary_layout.M_luk_display_y
                width = WD_monsterdictionary_layout.M_luk_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_feature_display):
                text1 = WD_monsterdictionary_layout.M_feature_display_text1
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = WD_monsterdictionary_layout.M_feature_display_text2
                x = WD_monsterdictionary_layout.M_feature_display_x
                y = WD_monsterdictionary_layout.M_feature_display_y
                width = WD_monsterdictionary_layout.M_feature_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                i = 0
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):

                    def _block_1424(matched):
                        i += 1
                        return self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, matched[0], 0)
                    self._enemy.note().scan('<図鑑特徴:(.*)>', _block_1424)
                if _ruby_truthy(i == 0):
                    self.contents().draw_text(x + font_size, y + font_size, width - font_size, font_size, text2, 0)
            if _ruby_truthy(WD_monsterdictionary_layout.M_exp_display):
                text1 = WD_monsterdictionary_layout.M_exp_display_text1
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.exp()
                x = WD_monsterdictionary_layout.M_exp_display_x
                y = WD_monsterdictionary_layout.M_exp_display_y
                width = WD_monsterdictionary_layout.M_exp_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                self.draw_text(x, y, width, font_size, text2, 2)
            if _ruby_truthy(WD_monsterdictionary_layout.M_gold_display):
                text1 = WD_monsterdictionary_layout.M_gold_display_text1
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = self._enemy.gold()
                text3 = Vocab.currency_unit()
                x = WD_monsterdictionary_layout.M_gold_display_x
                y = WD_monsterdictionary_layout.M_gold_display_y
                width = WD_monsterdictionary_layout.M_gold_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                cx = self.text_size(Vocab.currency_unit()).width()
                self.change_color(self.normal_color())
                self.draw_text(x, y, width - cx - 2, font_size, text2, 2)
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text3, 2)
                self.change_color(self.normal_color())
            if _ruby_truthy(WD_monsterdictionary_layout.M_drop_display):
                text1 = WD_monsterdictionary_layout.M_drop_display_text1
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = WD_monsterdictionary_layout.M_drop_display_text2
                x = WD_monsterdictionary_layout.M_drop_display_x
                y = WD_monsterdictionary_layout.M_drop_display_y
                width = WD_monsterdictionary_layout.M_drop_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                i = 0

                def _block_1425(di):
                    if _ruby_truthy(di.kind() > 0):
                        i += 1
                        item = self.item_object(di.kind(), di.data_id())
                        n = self.i(-1)
                        if _ruby_truthy(self.m_dictionary_drop_switch_on_is(self._enemy.id(), n)):
                            text2 = item.name()
                            text3 = RubyString(f'1/{di.denominator()}')
                        else:
                            text2 = RubyString('？？？？？？？')
                            text3 = RubyString('')
                        self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, text2, 0)
                        return self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, text3, 2)
                _RGSS.each(self._enemy.drop_items(), _block_1425)
                if _ruby_truthy(i == 0):
                    self.contents().draw_text(x + font_size, y + font_size, width - font_size, font_size, text2, 0)
            if _ruby_truthy(WD_monsterdictionary_layout.M_help_display):
                text1 = WD_monsterdictionary_layout.M_help_display_text1
                text2 = RubyString('？')
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):
                    text2 = WD_monsterdictionary_layout.M_help_display_text2
                x = WD_monsterdictionary_layout.M_help_display_x
                y = WD_monsterdictionary_layout.M_help_display_y
                width = WD_monsterdictionary_layout.M_help_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                i = 0
                if _ruby_truthy(self.m_dictionary_victory_switch_on_is(self._enemy.id())):

                    def _block_1426(matched):
                        i += 1
                        return self.contents().draw_text(x + font_size, y + font_size * i, width - font_size, font_size, matched[0], 0)
                    self._enemy.note().scan('<図鑑説明:(.*)>', _block_1426)
                if _ruby_truthy(i == 0):
                    self.contents().draw_text(x + font_size, y + font_size, width - font_size, font_size, text2, 0)
            if _ruby_truthy(WD_monsterdictionary_layout.M_geno_display):
                text1 = WD_monsterdictionary_layout.M_geno_display_text1
                text2 = RubyString(f'{self.m_dictionary_genoside_number(self._enemy.id())}')
                x = WD_monsterdictionary_layout.M_geno_display_x
                y = WD_monsterdictionary_layout.M_geno_display_y
                width = WD_monsterdictionary_layout.M_geno_display_width
                self.change_color(self.system_color())
                self.draw_text(x, y, width, font_size, text1, 0)
                self.change_color(self.normal_color())
                return self.draw_text(x, y, width, font_size, text2, 2)
        elif _ruby_truthy(self._enemy != None):
            if _ruby_truthy(WD_monsterdictionary_layout.M_id_display):
                text1 = sprintf(RubyString(f'%0{WD_monsterdictionary_layout.M_id_display_digit}d'), self._index + 1)
                x = WD_monsterdictionary_layout.M_id_display_x
                y = WD_monsterdictionary_layout.M_id_display_y
                width = WD_monsterdictionary_layout.M_id_display_width
                height = self.line_height()
                self.draw_text(x, y, width, height, text1, 0)
            if _ruby_truthy(WD_monsterdictionary_layout.M_name_display):
                text1 = RubyString('- No Data -')
                x = WD_monsterdictionary_layout.M_name_display_x
                y = WD_monsterdictionary_layout.M_name_display_y
                width = WD_monsterdictionary_layout.M_name_display_width
                height = self.line_height()
                return self.draw_text(x, y, width, height, text1, 0)
        elif True:
            pass
Window_MonsterDictionaryStatus = _reopen_class(Window_MonsterDictionaryStatus, _base_Window_MonsterDictionaryStatus)
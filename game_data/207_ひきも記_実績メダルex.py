# Transpiled by SnakeOil
_base_TMMEDAL = globals().get('TMMEDAL', RubyObject)

class TMMEDAL(_base_TMMEDAL):
    COMMAND_MEDAL = RubyString('称号リスト')
    HIDE_COMMAND = False
    HIDE_UNDISCOVERED = False
    DATE_SORT = False
    REVERSE_SORT = False
    CATEGORY_POS = 0
    SE_GAIN_MEDAL = RPG.SE(RubyString('Powerup'), 90, 140)
    CATEGORY_NAME = Array([RubyString('友達'), RubyString('マスター'), RubyString('その他')])
    MEDAL_DATA = Hash({})
    _aset(MEDAL_DATA, 1, Array([RubyString('思慮する少年1'), 125, RubyString('主人公が心を開いた証'), RubyString('主人公とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 2, Array([RubyString('思慮する少年2'), 125, RubyString('主人公が目覚めた証'), RubyString('二週目主人公とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 3, Array([RubyString('気満ちる鉄血1'), 125, RubyString('黒ギャルが心を開いた証'), RubyString('黒ギャルとのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 4, Array([RubyString('気満ちる鉄血2'), 125, RubyString('黒ギャルが目覚めた証'), RubyString('二週目黒ギャルとのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 5, Array([RubyString('傷心の月1'), 125, RubyString('お嬢様が心を開いた証'), RubyString('お嬢様とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 6, Array([RubyString('傷心の月2'), 125, RubyString('お嬢様が目覚めた証'), RubyString('二週目お嬢様とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 7, Array([RubyString('愉悦のウサギ1'), 125, RubyString('図書委員が心を開いた証'), RubyString('図書委員とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 8, Array([RubyString('愉悦のウサギ2'), 125, RubyString('図書委員が目覚めた証'), RubyString('二週目図書委員とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 9, Array([RubyString('初恋の夢1'), 125, RubyString('先生が心を開いた証'), RubyString('先生とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 10, Array([RubyString('初恋の夢2'), 125, RubyString('先生が目覚めた証'), RubyString('二週目先生とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 11, Array([RubyString('熱情の剣舞1'), 125, RubyString('姉が心を開いた証'), RubyString('姉とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 12, Array([RubyString('熱情の剣舞2'), 125, RubyString('姉が目覚めた証'), RubyString('二週目姉とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 13, Array([RubyString('黒の輪舞曲1'), 125, RubyString('未来猫が心を開いた証'), RubyString('未来猫とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 14, Array([RubyString('黒の輪舞曲2'), 125, RubyString('未来猫が目覚めた証'), RubyString('二週目未来猫とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 15, Array([RubyString('忌の檻1'), 125, RubyString('ロリボインが心を開いた証'), RubyString('ロリ巨乳とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 16, Array([RubyString('忌の檻2'), 125, RubyString('ロリボインが目覚めた証'), RubyString('二週目ロリ巨乳とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 17, Array([RubyString('牛乳戦車1'), 125, RubyString('超乳未来人が心を開いた証'), RubyString('超乳未来人とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 18, Array([RubyString('牛乳戦車2'), 125, RubyString('超乳未来人が目覚めた証'), RubyString('二週目超乳未来人とのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 19, Array([RubyString('混沌の星1'), 125, RubyString('ライダーが心を開いた証'), RubyString('ライダーとのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 20, Array([RubyString('混沌の星2'), 125, RubyString('ライダーが目覚めた証'), RubyString('二週目ライダーとのバトルで入手'), 1, 0]))
    _aset(MEDAL_DATA, 21, Array([RubyString('パン屋マスター'), 125, RubyString('パン屋の常連になった証'), RubyString('パン買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 22, Array([RubyString('アメ屋マスター'), 125, RubyString('アメ屋の常連になった証'), RubyString('アメ買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 23, Array([RubyString('服屋マスター'), 125, RubyString('服屋に精通した証'), RubyString('服買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 24, Array([RubyString('音楽マスター'), 125, RubyString('音楽に精通した証'), RubyString('音楽買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 25, Array([RubyString('学者マスター'), 125, RubyString('文具屋の常連になった証'), RubyString('文具買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 26, Array([RubyString('お土産マスター'), 125, RubyString('お土産を爆買いした証'), RubyString('お土産買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 27, Array([RubyString('スイーツマスター'), 125, RubyString('スイーツの仲間入りした証'), RubyString('スイーツ買い物総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 28, Array([RubyString('商人マスター'), 125, RubyString('銭もうけした証'), RubyString('売却総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 29, Array([RubyString('慈善マスター'), 125, RubyString('募金しまくった証'), RubyString('募金総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 30, Array([RubyString('借金マスター'), 125, RubyString('借金を返済し続けた証'), RubyString('借金返済総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 31, Array([RubyString('カジノマスター'), 125, RubyString('賭博に興じた証'), RubyString('カジノ商品交換総額で入手'), 1, 1]))
    _aset(MEDAL_DATA, 32, Array([RubyString('エネミーマスター'), 125, RubyString('全ての敵を見た証'), RubyString('敵図鑑コンプリートで入手'), 1, 1]))
    _aset(MEDAL_DATA, 33, Array([RubyString('メモリーマスター'), 125, RubyString('全てのMemoryを入手した証'), RubyString('Memoryリストコンプリートで入手'), 1, 1]))
    _aset(MEDAL_DATA, 34, Array([RubyString('同人マスター'), 125, RubyString('全ての同人誌を入手した証'), RubyString('同人リストコンプリートで入手'), 1, 1]))
    _aset(MEDAL_DATA, 35, Array([RubyString('ストーリーマスター'), 125, RubyString('エンディングを迎えた証'), RubyString('ゲームクリアで入手'), 1, 1]))
    _aset(MEDAL_DATA, 36, Array([RubyString('バトルマスター'), 125, RubyString('メンタルバトルを300行った証'), RubyString('戦闘回数で入手'), 1, 1]))
    _aset(MEDAL_DATA, 37, Array([RubyString('崩壊世界マスター'), 125, RubyString('堕天使を倒した証'), RubyString('二週目隠しダンジョンクリアで入手'), 1, 1]))
    _aset(MEDAL_DATA, 38, Array([RubyString('二週目ＥＤマスター'), 125, RubyString('特殊エンドを見た証'), RubyString('二週目隠しクリア＋ゲームクリアで入手'), 1, 1]))
TMMEDAL = _reopen_class(TMMEDAL, _base_TMMEDAL)
_base_Game_Party = globals().get('Game_Party', RubyObject)

class Game_Party(_base_Game_Party):
    attr_reader('medals')
    attr_reader('new_medals')
    attr_accessor('medal_info_count')
    attr_accessor('medal_info_opacity')
    tmmedal_game_party_initialize = locals().get('__init__') or getattr(_base_Game_Party, '__init__', None)

    def __init__(self):
        self.tmmedal_game_party_initialize()
        self._medals = Array([])
        self._new_medals = Array([])
        self._medal_info_count = 0
        self._medal_info_opacity = 0

    def gain_medal(self, medal_id):
        if _ruby_truthy(self._medals[medal_id]):
            return
        t = Time.now().strftime(RubyString(' (%Y/%m/%d %H:%M)'))
        _aset(self._medals, medal_id, t)
        return self._new_medals.push(Array([medal_id, t]))

    def delete_new_medal(self):
        return self._new_medals.shift()
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def gain_medal(self, medal_id):
        return g.game_party.gain_medal(medal_id)

    def has_medal_is(self, medal_id):
        return g.game_party.medals()[medal_id]
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_MenuCommand = globals().get('Window_MenuCommand', RubyObject)

class Window_MenuCommand(_base_Window_MenuCommand):
    tmmedal_window_menucommand_add_original_commands = locals().get('add_original_commands') or getattr(_base_Window_MenuCommand, 'add_original_commands', None)

    def add_original_commands(self):
        self.tmmedal_window_menucommand_add_original_commands()
        if not _ruby_truthy(TMMEDAL.HIDE_COMMAND and (not self.medal_enabled())):
            pass

    def medal_enabled(self):
        return g.game_party.medals().empty_is()
Window_MenuCommand = _reopen_class(Window_MenuCommand, _base_Window_MenuCommand)
_base_Window_MedalInfo = globals().get('Window_MedalInfo', Window_Base)

class Window_MedalInfo(_base_Window_MedalInfo):

    def __init__(self):
        super().__init__(Graphics.width() - self.window_width(), 0, self.window_width(), self.fitting_height(1))
        self.opacity = 0
        self.contents_opacity = g.game_party.medal_info_opacity()
        self.refresh()

    def window_width(self):
        return 240

    def update(self):
        super().update()
        if _ruby_truthy(g.game_party.medal_info_count() > 0):
            self.contents_opacity += 16
            g.game_party.medal_info_count -= 1
            if _ruby_truthy(g.game_party.medal_info_count() == 0):
                g.game_party.delete_new_medal()
        else:
            self.contents_opacity -= 16
            if _ruby_truthy(self.contents_opacity() == 0):
                if not _ruby_truthy(g.game_party.new_medals().empty_is()):
                    self.open()
        g.game_party.medal_info_opacity = self.contents_opacity()

    def open(self):
        self.refresh()
        TMMEDAL.SE_GAIN_MEDAL.play()
        g.game_party.medal_info_count = 150
        self.contents_opacity = 0
        return self

    def refresh(self):
        self.contents().clear()
        if not _ruby_truthy(g.game_party.new_medals().empty_is()):
            self.draw_background(self.contents().rect())
            medal = TMMEDAL.MEDAL_DATA[g.game_party.new_medals()[0][0]]
            rect = self.contents().rect().clone()
            self.draw_icon(medal[1], rect.x(), rect.y())
            rect.x += 24
            rect.width -= 24
            return self.draw_text(rect, medal[0])

    def draw_background(self, rect):
        temp_rect = rect.clone()
        temp_rect.width /= 2
        self.contents().gradient_fill_rect(temp_rect, self.back_color2(), self.back_color1())
        temp_rect.x = temp_rect.width()
        return self.contents().gradient_fill_rect(temp_rect, self.back_color1(), self.back_color2())

    def back_color1(self):
        return Color(0, 0, 0, 192)

    def back_color2(self):
        return Color(0, 0, 0, 0)
Window_MedalInfo = _reopen_class(Window_MedalInfo, _base_Window_MedalInfo)
_base_Window_MedalCategory = globals().get('Window_MedalCategory', Window_Command)

class Window_MedalCategory(_base_Window_MedalCategory):
    attr_reader('item_window')

    def __init__(self):
        super().__init__(0, 0)

    def window_width(self):
        return 160

    def visible_line_number(self):
        return len(TMMEDAL.CATEGORY_NAME)

    def update(self):
        super().update()
        if _ruby_truthy(self._item_window):
            self._item_window.category = self.current_symbol()

    def make_command_list(self):

        def _block_1221(category):
            return self.add_command(category, category.to_sym())
        return _RGSS.each(TMMEDAL.CATEGORY_NAME, _block_1221)

    def set_item_window(self, item_window):
        self._item_window = item_window
        return self.update()
Window_MedalCategory = _reopen_class(Window_MedalCategory, _base_Window_MedalCategory)
_base_Window_MedalCategoryHorz = globals().get('Window_MedalCategoryHorz', Window_HorzCommand)

class Window_MedalCategoryHorz(_base_Window_MedalCategoryHorz):
    attr_reader('item_window')

    def __init__(self):
        super().__init__(0, 0)

    def window_width(self):
        return Graphics.width()

    def col_max(self):
        return len(TMMEDAL.CATEGORY_NAME)

    def update(self):
        super().update()
        if _ruby_truthy(self._item_window):
            self._item_window.category = self.current_symbol()

    def make_command_list(self):

        def _block_1222(category):
            return self.add_command(category, category.to_sym())
        return _RGSS.each(TMMEDAL.CATEGORY_NAME, _block_1222)

    def set_item_window(self, item_window):
        self._item_window = item_window
        return self.update()
Window_MedalCategoryHorz = _reopen_class(Window_MedalCategoryHorz, _base_Window_MedalCategoryHorz)
_base_Window_Medal = globals().get('Window_Medal', Window_Selectable)

class Window_Medal(_base_Window_Medal):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._category = 'none'
        self.refresh()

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

    def make_item_list(self):
        self._data = Array([])

        def _block_1223(i):
            item = g.game_party.medals()[i]
            if _ruby_truthy(TMMEDAL.HIDE_UNDISCOVERED and (not item)):
                raise NextFromBlock()
            medal = TMMEDAL.MEDAL_DATA[i]
            if _ruby_truthy(TMMEDAL.CATEGORY_NAME[medal[5]].to_sym() == self._category):
                return self._data.push(Array([i, item, medal[4]]))
        _RGSS.each(TMMEDAL.MEDAL_DATA.keys(), _block_1223)
        i = 1 if _ruby_truthy(TMMEDAL.DATE_SORT and TMMEDAL.HIDE_UNDISCOVERED) else 2

        def _block_1224(a, b):
            return a[i] + b[i]
        self._data.sort_bang(_block_1224)
        if _ruby_truthy(TMMEDAL.REVERSE_SORT):
            return self._data.reverse_bang()

    def draw_item(self, index):
        item = self._data[index]
        medal = TMMEDAL.MEDAL_DATA[item[0]]
        rect = self.item_rect(index)
        if _ruby_truthy(item[1]):
            self.draw_icon(medal[1], rect.x(), rect.y())
            if _ruby_truthy(TMMEDAL.CATEGORY_POS == 0):
                self.draw_text(rect, item[1], 2)
        rect.x += 24
        rect.width -= 216 if _ruby_truthy(TMMEDAL.CATEGORY_POS == 0) else 24
        return self.draw_text(rect, medal[0] if _ruby_truthy(item[1]) else RubyString('？') * len(medal[0]))

    def update_help(self):
        if _ruby_truthy(self.item()):
            medal = TMMEDAL.MEDAL_DATA[self.item()[0]]
            return self._help_window.set_text(medal[2] if _ruby_truthy(self.item()[1]) else medal[3])

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_Medal = _reopen_class(Window_Medal, _base_Window_Medal)
_base_Scene_Map = globals().get('Scene_Map', RubyObject)

class Scene_Map(_base_Scene_Map):
    tmmedal_scene_map_create_all_windows = locals().get('create_all_windows') or getattr(_base_Scene_Map, 'create_all_windows', None)

    def create_all_windows(self):
        self.tmmedal_scene_map_create_all_windows()
        return self.create_medal_window()

    def create_medal_window(self):
        self._medal_window = Window_MedalInfo()
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):
    tmmedal_scene_menu_create_command_window = locals().get('create_command_window') or getattr(_base_Scene_Menu, 'create_command_window', None)

    def create_command_window(self):
        self.tmmedal_scene_menu_create_command_window()
        return self._command_window.set_handler('medal', self.method('command_medal'))

    def command_medal(self):
        return SceneManager.call(Scene_Medal)
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Scene_Medal = globals().get('Scene_Medal', Scene_MenuBase)

class Scene_Medal(_base_Scene_Medal):

    def start(self):
        super().start()
        self.create_help_window()
        self.create_category_window()
        return self.create_item_window()

    def create_category_window(self):
        if _ruby_truthy(TMMEDAL.CATEGORY_POS == 0):
            self._category_window = Window_MedalCategoryHorz()
        else:
            self._category_window = Window_MedalCategory()
        self._category_window.viewport = self._viewport
        self._category_window.help_window = self._help_window
        self._category_window.y = self._help_window.height()
        self._category_window.set_handler('ok', self.method('on_category_ok'))
        return self._category_window.set_handler('cancel', self.method('return_scene'))

    def create_item_window(self):
        if _ruby_truthy(TMMEDAL.CATEGORY_POS == 0):
            wx = 0
            ww = Graphics.width()
            wy = self._help_window.height() + self._category_window.height()
        else:
            wx = self._category_window.width() if _ruby_truthy(TMMEDAL.CATEGORY_POS == 1) else 0
            ww = Graphics.width() - self._category_window.width()
            wy = self._help_window.height()
        wh = Graphics.height() - wy
        self._item_window = Window_Medal(wx, wy, ww, wh)
        self._item_window.viewport = self._viewport
        self._item_window.help_window = self._help_window
        self._item_window.set_handler('cancel', self.method('on_medal_cancel'))
        self._category_window.item_window = self._item_window
        if _ruby_truthy(TMMEDAL.CATEGORY_POS == 2):
            self._category_window.x = self._item_window.width()

    def on_category_ok(self):
        self._item_window.activate()
        return self._item_window.select(0)

    def on_medal_cancel(self):
        self._item_window.unselect()
        return self._category_window.activate()
Scene_Medal = _reopen_class(Scene_Medal, _base_Scene_Medal)
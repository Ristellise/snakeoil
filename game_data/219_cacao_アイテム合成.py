# Transpiled by SnakeOil
_base_CAO = globals().get('CAO', RubyObject)

class CAO(_base_CAO):
    _base_ItemMake = globals().get('ItemMake', RubyObject)

    class ItemMake(_base_ItemMake):
        DISPLAY_BOOKNAME = False
        DISPLAY_NUMBER = True
        PLUS_GA_UE = True
        ICON_SECRET = 16
        VACAB_SECRET_NAME = RubyString(' ---------------')
        VACAB_SECRET_PRICE = RubyString('??????')
        VACAB_SECRET_NUMBER = RubyString('??')
        VACAB_SECRET_HELP = RubyString('')
        VOCAB_GOLD = RubyString('所持金')
        VOCAB_PRICE = RubyString('価格')
        VOCAB_PLUS_ITEM = RubyString('増やすアイテム')
        VOCAB_MINUS_ITEM = RubyString('減らすアイテム')
        FILE_BACKGROUND = RubyString('')
        FILE_FOREGROUND = RubyString('')
    ItemMake = _reopen_class(ItemMake, _base_ItemMake)
CAO = _reopen_class(CAO, _base_CAO)
_base_CAO = globals().get('CAO', RubyObject)

class CAO(_base_CAO):
    _base_ItemMake = getattr(_base_CAO, 'ItemMake', RubyObject)

    class ItemMake(_base_ItemMake):
        FILE_RECIPE = RubyString('imRecipes.rvdata2')
        FILE_BOOK = RubyString('imBooks.rvdata2')
        VOCAB_RECIPE_NUMBER = RubyString('%03d:')
        VOCAB_QUANTITY = RubyString('%1$02d(%2$02d)')
_base_DataManager = globals().get('DataManager', object)

class DataManager(_base_DataManager):
    _cao_item_make_load_normal_database = locals().get('load_normal_database') or getattr(_base_DataManager, 'load_normal_database', None)

    @_classmethod
    def load_normal_database(self):
        self._cao_item_make_load_normal_database()
        g.data_imrecipes = load_data(RubyString(f'Data/{CAO.ItemMake.FILE_RECIPE}'))
        g.data_imbooks = load_data(RubyString(f'Data/{CAO.ItemMake.FILE_BOOK}'))
    _cao_item_make_create_game_objects = locals().get('create_game_objects') or getattr(_base_DataManager, 'create_game_objects', None)

    @_classmethod
    def create_game_objects(self):
        self._cao_item_make_create_game_objects()
        g.game_imrecipes = Game_ItemMakeRecipes()
    _cao_item_make_make_save_contents = locals().get('make_save_contents') or getattr(_base_DataManager, 'make_save_contents', None)

    @_classmethod
    def make_save_contents(self):
        contents = self._cao_item_make_make_save_contents()
        _aset(contents, 'imrecipes', g.game_imrecipes)
        return contents
    _cao_item_make_extract_save_contents = locals().get('extract_save_contents') or getattr(_base_DataManager, 'extract_save_contents', None)

    @_classmethod
    def extract_save_contents(self, contents):
        self._cao_item_make_extract_save_contents(contents)
        if _ruby_truthy(contents['imrecipes']):
            g.game_imrecipes = contents['imrecipes']
        else:
            return g.game_imrecipes.init()
    _cao_item_make_setup_new_game = locals().get('setup_new_game') or getattr(_base_DataManager, 'setup_new_game', None)

    @_classmethod
    def setup_new_game(self):
        self._cao_item_make_setup_new_game()
        return g.game_imrecipes.init()
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_CustomizeError = globals().get('CustomizeError', Exception)

class CustomizeError(_base_CustomizeError):
    pass
CustomizeError = _reopen_class(CustomizeError, _base_CustomizeError)
_base_RPG = globals().get('RPG', RubyObject)

class RPG(_base_RPG):
    _base_ItemMake = getattr(_base_RPG, 'ItemMake', RubyObject)

    class ItemMake(_base_ItemMake):
        pass
_base_RPG__ItemMake__Item = globals().get('RPG__ItemMake__Item', RubyObject)

class RPG__ItemMake__Item(_base_RPG__ItemMake__Item):
    CLASS_ID_TABLE = Hash({RubyString('i'): 0, RubyString('I'): 0, RubyString('w'): 1, RubyString('W'): 1, RubyString('a'): 2, RubyString('A'): 2})
    attr_accessor('class_id')
    attr_accessor('item_id')
    attr_accessor('quantity')

    def is_item_is(self):
        return self._class_id == 0

    def is_weapon_is(self):
        return self._class_id == 1

    def is_armor_is(self):
        return self._class_id == 2

    def __init__(self, param):
        if isinstance(param, Integer):
            if param in range(1001, 3999 + 1):
                self._class_id = param / 1000 - 1
                self._item_id = param % 1000
                self._quantity = 1
            elif param in range(100101, 399999 + 1):
                self._class_id = param / 100000 - 1
                self._item_id = param % 100000 / 100
                self._quantity = param % 100
            else:
                fail(param)
        elif isinstance(param, String):
            if _ruby_truthy(param['([IWA])(\\\\d+)(?::(\\\\d+))?']):
                self._class_id = self.CLASS_ID_TABLE[g.group_1]
                self._item_id = int(g.group_2)
                self._quantity = int(g.group_3) if _ruby_truthy(g.group_3) else 1
            else:
                fail(param)
        else:
            self.raise_(RubyString('must not happen'))

    def object(self):
        if _ruby_truthy(self.is_item_is()):
            return g.data_items[self._item_id]
        if _ruby_truthy(self.is_weapon_is()):
            return g.data_weapons[self._item_id]
        if _ruby_truthy(self.is_armor_is()):
            return g.data_armors[self._item_id]
        return None

    def fail(self, param):
        return Kernel.raise_(CustomizeError, "アイテムの定義が不正です。\n\n"\
      "スクリプト: #{$RGSS_SCRIPTS[__FILE__[/(\d+)/,1].to_i][1]}\n"\
      "パラメータ: #{param}", RubyString(''))
RPG__ItemMake__Item = _reopen_class(RPG__ItemMake__Item, _base_RPG__ItemMake__Item)
_register_scoped(['RPG', 'ItemMake', 'Item'], RPG__ItemMake__Item)
_base_RPG__ItemMake__Recipe = globals().get('RPG__ItemMake__Recipe', RubyObject)

class RPG__ItemMake__Recipe(_base_RPG__ItemMake__Recipe):
    attr_accessor('id')
    attr_accessor('name')
    attr_accessor('icon_index')
    attr_accessor('description')
    attr_accessor('price')
    attr_accessor('plus_items')
    attr_accessor('minus_items')

    def __init__(self):
        self._id = 0
        self._name = RubyString('')
        self._icon_index = 0
        self._description = RubyString('')
        self._price = 0
        self._plus_items = Array([])
        self._minus_items = Array([])
RPG__ItemMake__Recipe = _reopen_class(RPG__ItemMake__Recipe, _base_RPG__ItemMake__Recipe)
_register_scoped(['RPG', 'ItemMake', 'Recipe'], RPG__ItemMake__Recipe)
_base_RPG__ItemMake__Book = globals().get('RPG__ItemMake__Book', RubyObject)

class RPG__ItemMake__Book(_base_RPG__ItemMake__Book):
    attr_accessor('id')
    attr_accessor('name')
    attr_accessor('icon_index')
    attr_accessor('list')
    attr_accessor('display_price')
    attr_accessor('plus_number')
    attr_accessor('minus_number')
    attr_accessor('plus_name')
    attr_accessor('minus_name')
    attr_accessor('background_name')
    attr_accessor('foreground_name')
    attr_accessor('visible_window')
    attr_accessor('visible_secret')
    attr_accessor('specify_quantity')
    attr_accessor('make_se')

    def __init__(self):
        self._id = 0
        self._name = RubyString('')
        self._icon_index = 0
        self._list = Array([])
        self._display_price = True
        self._plus_number = 4
        self._minus_number = 4
        self._fixed_display = True
        self._plus_name = RubyString('')
        self._minus_name = RubyString('')
        self._background_name = RubyString('')
        self._foreground_name = RubyString('')
        self._visible_window = True
        self._visible_secret = True
        self._specify_quantity = False
        self._make_se = RPG.SE()

    def recipes(self):
        return self._list.map()

    def each(self, _yield_block=None):
        if not _ruby_truthy(_yield_block is not None):
            return

        def _block_1249(id):
            return _yield_block(g.game_imrecipes[id])
        return _RGSS.each(self._list, _block_1249)
RPG__ItemMake__Book = _reopen_class(RPG__ItemMake__Book, _base_RPG__ItemMake__Book)
_register_scoped(['RPG', 'ItemMake', 'Book'], RPG__ItemMake__Book)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('item_make_books')
    attr_accessor('item_make_simplicial')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_ItemMakeRecipes = globals().get('Game_ItemMakeRecipes', RubyObject)

class Game_ItemMakeRecipes(_base_Game_ItemMakeRecipes):

    def __init__(self):
        self._data = Array([])

    def init(self):
        self._data.clear()

        def _block_1250(i):
            return _aset(self._data, i, Game_ItemMakeRecipe(i))
        return _RGSS.each(range(1, len(g.data_imrecipes)), _block_1250)

    def __getitem__(self, id):
        return self._data[id]
Game_ItemMakeRecipes = _reopen_class(Game_ItemMakeRecipes, _base_Game_ItemMakeRecipes)
_base_Game_ItemMakeRecipe = globals().get('Game_ItemMakeRecipe', RubyObject)

class Game_ItemMakeRecipe(_base_Game_ItemMakeRecipe):
    attr_reader('id')
    attr_accessor('new')
    attr_accessor('secret')
    attr_accessor('count')

    def __init__(self, id):
        self._id = id
        self._new = True
        self._secret = False
        self._count = 0

    def recipe(self):
        return g.data_imrecipes[self._id]

    def plus_items(self):
        return self.recipe().plus_items()

    def minus_items(self):
        return self.recipe().minus_items()

    def name(self):
        return self.recipe().name()

    def icon_index(self):
        return self.recipe().icon_index()

    def price(self):
        return self.recipe().price()

    def description(self):
        text = self.recipe().description()
        if _ruby_truthy(isinstance(text, Integer)):
            item = RPG.ItemMake.Item(text).object()
            return item.description() if _ruby_truthy(item) else RubyString('')
        else:
            return text
Game_ItemMakeRecipe = _reopen_class(Game_ItemMakeRecipe, _base_Game_ItemMakeRecipe)

@_classmethod
def create_book_object_list(self, *args):
    return self.listing_id(args).map()

@_classmethod
def can_change_item_is(self, recipe, amount=1):
    if not _ruby_truthy(recipe):
        return False
    if _ruby_truthy(recipe.secret()):
        return False
    if not _ruby_truthy(recipe.price() * amount <= g.game_party.gold()):
        return False
    if not _ruby_truthy(recipe.minus_items().all_is()):
        return False
    return True

@_classmethod
def count_changeable(self, recipe):
    max = recipe.plus_items().map().min()

    def _block_1251():
        self.can_change_item_is(recipe, max)
        raise BreakFromBlock()
        max -= 1
    _RGSS.times(max, _block_1251)
    return max

@_classmethod
def change_item(self, recipe, amount=1):
    g.game_party.lose_gold(recipe.price() * amount)

    def _block_1252(item):
        return g.game_party.lose_item(item.object(), item.quantity() * amount)
    _RGSS.each(recipe.minus_items(), _block_1252)

    def _block_1253(item):
        return g.game_party.gain_item(item.object(), item.quantity() * amount)
    _RGSS.each(recipe.plus_items(), _block_1253)
    recipe = True
    recipe.count += 1 * amount

@_classmethod
def activate_recipe(self, *args):

    def _block_1254(id):
        g.game_imrecipes[id].secret = False
    return _RGSS.each(self.listing_id(args), _block_1254)

@_classmethod
def activate_book(self, *args):

    def _block_1255(id):

        def _block_1256(recipe):
            recipe.secret = False
        return _RGSS.each(g.data_imbooks[id].recipes(), _block_1256)
    return _RGSS.each(self.listing_id(args), _block_1255)

@_classmethod
def deactivate_recipe(self, *args):

    def _block_1257(id):
        g.game_imrecipes[id].secret = True
    return _RGSS.each(self.listing_id(args), _block_1257)

@_classmethod
def deactivate_book(self, *args):

    def _block_1258(id):

        def _block_1259(recipe):
            recipe.secret = True
        return _RGSS.each(g.data_imbooks[id].recipes(), _block_1259)
    return _RGSS.each(self.listing_id(args), _block_1258)

@_classmethod
def listing_id(self, list):
    if isinstance(list, Integer):
        return Array([list])
    elif isinstance(list, Range):
        return list.to_a()
    elif isinstance(list, Array):
        return list.to_a().flatten().map().flatten()
    else:
        return self.raise_(ArgumentError, RubyString('invalid value'), caller(2))

@_classmethod
def display_price_is(self):
    return g.game_temp.item_make_books()[0].display_price()

@_classmethod
def visible_window_is(self):
    return g.game_temp.item_make_books()[0].visible_window()

@_classmethod
def background_name(self):
    book = g.game_temp.item_make_books()[0]
    return book.background_name() or CAO.ItemMake.FILE_BACKGROUND

@_classmethod
def foreground_name(self):
    book = g.game_temp.item_make_books()[0]
    return book.foreground_name() or CAO.ItemMake.FILE_FOREGROUND
_base_Window_ItemMakeGold = globals().get('Window_ItemMakeGold', Window_Base)

class Window_ItemMakeGold(_base_Window_ItemMakeGold):

    def __init__(self):
        super().__init__(0, 0, Graphics.width() / 2, self.fitting_height(1))
        self.x = Graphics.width() - self.width()
        self.y = Graphics.height() - self.height()
        if not _ruby_truthy(CAO.ItemMake.display_price_is()):
            self.hide()
        self.refresh()

    def refresh(self):
        self.contents().clear()
        self.change_color(self.system_color())
        self.draw_text(4, 0, self.contents().width() - 8, self.line_height(), CAO.ItemMake.VOCAB_GOLD)
        return self.draw_currency_value(g.game_party.gold(), Vocab.currency_unit(), 4, 0, self.contents().width() - 8)
Window_ItemMakeGold = _reopen_class(Window_ItemMakeGold, _base_Window_ItemMakeGold)
_base_Window_ItemMakeBook = globals().get('Window_ItemMakeBook', Window_Selectable)

class Window_ItemMakeBook(_base_Window_ItemMakeBook):

    def __init__(self):
        super().__init__(0, 0, Graphics.width() / 2, self.fitting_height(self.visible_line_number()) + 8)
        if _ruby_truthy(g.game_temp.item_make_simplicial()):
            self.hide().deactivate()
        else:
            self.show().activate()
        self.select(0)
        self.refresh()

    def update(self):
        last_index = self._index
        super().update()
        if _ruby_truthy(self._index != last_index):
            self.draw_command_name()
            return self.call_handler('reelected')

    def book(self):
        return g.game_temp.item_make_books()[self._index]

    def item_rect(self, index):
        rect = Rect()
        rect.width = 28
        rect.height = self.item_height()
        rect.x = index * (self.item_width() + self.spacing()) + (self.item_width() - rect.width()) / 2
        rect.y = 0 if _ruby_truthy(CAO.ItemMake.DISPLAY_BOOKNAME) else 2
        return rect

    def draw_item(self, index):
        rect = self.item_rect(index)
        return self.draw_icon(g.game_temp.item_make_books()[index].icon_index(), rect.x() + 2, rect.y() + 2)

    def draw_command_name(self):
        rect = Rect(0, self.item_height() + 4, self.contents_width(), self.line_height())
        self.contents().clear_rect(rect)
        self.change_color(self.normal_color())
        return self.draw_text(rect, self.book().name(), 1)

    def refresh(self):
        super().refresh()
        return self.draw_command_name()

    def update_padding_bottom(self):
        pass

    def item_max(self):
        return len(g.game_temp.item_make_books())

    def item_height(self):
        return self.line_height() + 4

    def visible_line_number(self):
        return 2 if _ruby_truthy(CAO.ItemMake.DISPLAY_BOOKNAME) else 1

    def col_max(self):
        return len(g.game_temp.item_make_books())

    def spacing(self):
        return 0

    def cursor_down(self, wrap=False):
        pass

    def cursor_up(self, wrap=False):
        pass

    def cursor_pagedown(self):
        pass

    def cursor_pageup(self):
        pass

    def horizontal_is(self):
        return True
Window_ItemMakeBook = _reopen_class(Window_ItemMakeBook, _base_Window_ItemMakeBook)
_base_Window_ItemMakeRecipe = globals().get('Window_ItemMakeRecipe', Window_Selectable)

class Window_ItemMakeRecipe(_base_Window_ItemMakeRecipe):

    def __init__(self, width, height):
        self._data = Array([])
        super().__init__(0, 0, width, height)
        self.activate()
        self.select(0)

    def item_max(self):
        return len(self._data)

    def update(self):
        last_index = self._index
        super().update()
        if _ruby_truthy(self._index != last_index):
            return self.call_handler('reelected')

    def set_book(self, book):
        if _ruby_truthy(self._book == book):
            return
        self._book = book
        self._data = self._book.recipes()
        if not _ruby_truthy(self._book.visible_secret()):

            def _block_1260(recipe):
                return recipe.secret()
            self._data.select_bang(_block_1260)
        self.select(0)
        self.create_contents()
        return self.refresh()

    def draw_item(self, index):
        rect = self.item_rect(index)
        if _ruby_truthy(CAO.ItemMake.DISPLAY_NUMBER):
            rect.x += 4
            rect.width -= 8
            self.change_color(self.normal_color())
            text = sprintf(CAO.ItemMake.VOCAB_RECIPE_NUMBER, index + 1)
            self.draw_text(rect, text)
            tw = self.contents().text_size(text).width()
            rect.x += tw
            rect.width -= tw
        return self.draw_item_name(rect, self._data[index])

    def draw_item_name(self, rect, recipe):
        if not _ruby_truthy(recipe):
            return
        if _ruby_truthy(recipe.secret()):
            icon_index = CAO.ItemMake.ICON_SECRET
            item_name = CAO.ItemMake.VACAB_SECRET_NAME
            enabled = False
        else:
            icon_index = recipe.icon_index()
            item_name = recipe.name()
            enabled = self.make_item_is(recipe)
        self.draw_icon(icon_index, rect.x(), rect.y(), enabled)
        self.change_color(self.normal_color(), enabled)
        return self.draw_text(rect.x() + 24, rect.y(), rect.width(), self.line_height(), item_name)

    def recipe(self):
        return self._data[self._index] if _ruby_truthy(self._data and self._index >= 0) else None

    def make_item_is(self, recipe):
        if not _ruby_truthy(CAO.ItemMake.can_change_item_is(recipe)):
            return False
        return recipe.plus_items().all_is()

    def current_item_enabled_is(self):
        return self.make_item_is(self._data[self._index])

    def update_help(self):
        if _ruby_truthy(self.recipe() and self.recipe().secret()):
            return self._help_window.set_text(CAO.ItemMake.VACAB_SECRET_HELP)
        else:
            return self._help_window.set_item(self.recipe())
Window_ItemMakeRecipe = _reopen_class(Window_ItemMakeRecipe, _base_Window_ItemMakeRecipe)
_base_Window_ItemMakeNumber = globals().get('Window_ItemMakeNumber', Window_Selectable)

class Window_ItemMakeNumber(_base_Window_ItemMakeNumber):
    attr_reader('number')

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._recipe = None
        self._max = 1
        self._number = 1

    def set(self, book, recipe):
        self._recipe = recipe
        self._max = CAO.ItemMake.count_changeable(self._recipe)
        self._number = 1
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        self.draw_item_name(self._recipe, 0, self.item_y())
        return self.draw_number()

    def draw_number(self):
        self.change_color(self.normal_color())
        self.draw_text(self.cursor_x() - 28, self.number_y(), 22, self.line_height(), RubyString('×'))
        return self.draw_text(self.cursor_x(), self.number_y(), self.cursor_width() - 4, self.line_height(), self._number, 2)

    def item_y(self):
        return self.contents_height() / 2 - self.line_height() - 4

    def number_y(self):
        return self.contents_height() / 2 + 4

    def cursor_width(self):
        return self.figures() * 10 + 12

    def cursor_x(self):
        return self.contents_width() - self.cursor_width() - 4

    def figures(self):
        return 2

    def update(self):
        super().update()
        if _ruby_truthy(self.active()):
            last_number = self._number
            self.update_number()
            if _ruby_truthy(self._number != last_number):
                Sound.play_cursor()
                return self.refresh()

    def update_number(self):
        if _ruby_truthy(Input.repeat_is('RIGHT')):
            self.change_number(1)
        if _ruby_truthy(Input.repeat_is('LEFT')):
            self.change_number(-1)
        if _ruby_truthy(Input.repeat_is('UP')):
            self.change_number(10)
        if _ruby_truthy(Input.repeat_is('DOWN')):
            return self.change_number(-10)

    def change_number(self, amount):
        self._number = Array([Array([self._number + amount, self._max]).min(), 1]).max()

    def update_cursor(self):
        return self.cursor_rect().set(self.cursor_x(), self.number_y(), self.cursor_width(), self.line_height())
Window_ItemMakeNumber = _reopen_class(Window_ItemMakeNumber, _base_Window_ItemMakeNumber)
_base_Window_ItemMakeStatus = globals().get('Window_ItemMakeStatus', Window_Base)

class Window_ItemMakeStatus(_base_Window_ItemMakeStatus):
    include(lambda: CAO.ItemMake)
    NUM_SIZE = -6
    NUM_DOWN = 4
    attr_writer('book')
    attr_writer('recipe')

    def __init__(self, width, height):
        super().__init__(0, 0, width, height)

    def refresh(self):
        self.contents().clear()
        if not _ruby_truthy(self._recipe):
            return
        y = 0
        if _ruby_truthy(CAO.ItemMake.display_price_is()):
            self.draw_price(y)
            y += self.line_height() + 8
        if _ruby_truthy(self.PLUS_GA_UE):
            self.draw_plus_items(y)
            return self.draw_minus_items((y := (y + self.line_height() * (self._book.plus_number() + 1))))
        else:
            self.draw_minus_items(y)
            return self.draw_plus_items((y := (y + self.line_height() * (self._book.minus_number() + 1))))

    def draw_price(self, y):
        unit = Vocab.currency_unit()
        self.change_color(self.system_color())
        self.draw_text(0, y, self.contents_width(), self.line_height(), self.VOCAB_PRICE)
        self.draw_text(0, y, self.contents_width(), self.line_height(), unit, 2)
        self.change_color(self.normal_color())
        return self.draw_text(0, y, self.contents_width() - self.text_size(unit).width() - 2, self.line_height(), self.VACAB_SECRET_PRICE if _ruby_truthy(self._recipe.secret()) else self._recipe.price(), 2)

    def draw_item_name(self, imitem, x, y, enabled=True):
        if _ruby_truthy(self._recipe.secret()):
            icon_index = self.ICON_SECRET
            item_name = self.VACAB_SECRET_NAME
            number = RubyString(f'{self.VACAB_SECRET_NUMBER}({self.VACAB_SECRET_NUMBER})')
            enabled = True
        else:
            if not _ruby_truthy(imitem):
                return
            icon_index = imitem.object().icon_index()
            item_name = imitem.object().name()
            stock = g.game_party.item_number(imitem.object())
            number = sprintf(self.VOCAB_QUANTITY, imitem.quantity(), stock)
        self.draw_icon(icon_index, x, y, enabled)
        self.change_color(self.normal_color(), enabled)
        self.draw_text(x + 24, y, self.contents_width() - x - 24, self.line_height(), item_name)

        def _block_1261():
            return self.draw_text(self.contents_width() - 48, y + self.NUM_DOWN, 48, self.line_height(), number, 2)
        return self.change_size(self.NUM_SIZE, _block_1261)

    def draw_plus_items(self, y):
        self.change_color(self.system_color())
        self.draw_text(0, y, self.contents_width(), self.line_height(), self._book.plus_name() or self.VOCAB_PLUS_ITEM)

        def _block_1262(i):
            y += self.line_height()
            return self.draw_item_name(self._recipe.plus_items()[i], 8, y)
        return _RGSS.times(self._book.plus_number(), _block_1262)

    def draw_minus_items(self, y):
        self.change_color(self.system_color())
        self.draw_text(0, y, self.contents_width(), self.line_height(), self._book.minus_name() or self.VOCAB_MINUS_ITEM)

        def _block_1263(i):
            y += self.line_height()
            imitem = self._recipe.minus_items()[i]
            return self.draw_item_name(imitem, 8, y, imitem and imitem.quantity() <= g.game_party.item_number(imitem.object()))
        return _RGSS.times(self._book.minus_number(), _block_1263)

    def change_size(self, size, _yield_block=None):
        self.contents().font().size += size
        _yield_block()
        self.contents().font().size -= size
Window_ItemMakeStatus = _reopen_class(Window_ItemMakeStatus, _base_Window_ItemMakeStatus)
_base_Scene_ItemMake = globals().get('Scene_ItemMake', Scene_MenuBase)

class Scene_ItemMake(_base_Scene_ItemMake):

    def prepare(self, category):
        g.game_temp.item_make_simplicial = len(category) == 1 and isinstance(category[0], Integer)
        g.game_temp.item_make_books = CAO.ItemMake.create_book_object_list(*category)

    def start(self):
        super().start()
        self._help_window = Window_Help()
        self.create_category_window()
        self.create_gold_window()
        self.create_recipe_window()
        self.create_status_window()
        self.create_number_window()
        self.create_foreground()
        self.transparent_window()
        return self.refresh_recipe()

    def terminate(self):
        super().terminate()
        return self.dispose_foreground()

    def create_background(self):
        super().create_background()
        filename = CAO.ItemMake.background_name()
        if not _ruby_truthy(filename.empty_is()):
            self._background_sprite2 = Sprite()
            self._background_sprite2.bitmap = Cache.system(filename)

    def dispose_background(self):
        super().dispose_background()
        if _ruby_truthy(self._background_sprite2):
            return self._background_sprite2.dispose()

    def create_foreground(self):
        filename = CAO.ItemMake.foreground_name()
        if not _ruby_truthy(filename.empty_is()):
            self._foreground_sprite = Sprite()
            self._foreground_sprite.bitmap = Cache.system(filename)
            self._foreground_sprite.z = self._help_window.z()

    def dispose_foreground(self):
        if _ruby_truthy(self._foreground_sprite):
            return self._foreground_sprite.dispose()

    def create_category_window(self):
        self._category_window = Window_ItemMakeBook()
        self._category_window.x = 0
        self._category_window.y = self._help_window.y() + self._help_window.height()
        self._category_window.select(0)
        return self._category_window.set_handler('reelected', self.method('refresh_recipe'))

    def create_gold_window(self):
        self._gold_window = Window_ItemMakeGold()

    def create_recipe_window(self):
        ww = Graphics.width() / 2
        wh = Graphics.height() - self._help_window.height()
        if _ruby_truthy(self._category_window.visible()):
            wh -= self._category_window.height()
        self._recipe_window = Window_ItemMakeRecipe(ww, wh)
        self._recipe_window.help_window = self._help_window
        self._recipe_window.x = 0
        self._recipe_window.y = self._help_window.y() + self._help_window.height()
        if _ruby_truthy(self._category_window.visible()):
            self._recipe_window.y += self._category_window.height()
        self._recipe_window.set_handler('ok', self.method('on_recipe_ok'))
        self._recipe_window.set_handler('cancel', self.method('return_scene'))
        return self._recipe_window.set_handler('reelected', self.method('refresh_status'))

    def create_status_window(self):
        ww = Graphics.width() / 2
        wh = Graphics.height() - self._help_window.height()
        if _ruby_truthy(self._gold_window.visible()):
            wh -= self._gold_window.height()
        self._status_window = Window_ItemMakeStatus(ww, wh)
        self._status_window.x = ww
        self._status_window.y = self._help_window.y() + self._help_window.height()

    def create_number_window(self):
        self._number_window = Window_ItemMakeNumber(0, 0, 280, 100)
        self._number_window.x = (Graphics.width() - self._number_window.width()) / 2
        self._number_window.y = (Graphics.height() - self._number_window.height()) / 2
        self._number_window.hide()
        self._number_window.set_handler('ok', self.method('on_number_ok'))
        return self._number_window.set_handler('cancel', self.method('on_number_cancel'))

    def transparent_window(self):
        if _ruby_truthy(CAO.ItemMake.visible_window_is()):
            return
        self._help_window.opacity = 0
        self._category_window.opacity = 0
        self._gold_window.opacity = 0
        self._recipe_window.opacity = 0
        self._status_window.opacity = 0

    def refresh_recipe(self):
        self._recipe_window.book = self._category_window.book()
        return self.refresh_status()

    def refresh_status(self):
        self._status_window.book = self._category_window.book()
        self._status_window.recipe = self._recipe_window.recipe()
        return self._status_window.refresh()

    def on_recipe_ok(self):
        if _ruby_truthy(self._category_window.book().specify_quantity()):
            self._number_window.set(self._category_window.book(), self._recipe_window.recipe())
            return self._number_window.show().activate()
        else:
            self.do_make()
            return self._recipe_window.activate()

    def on_number_ok(self):
        self.do_make(self._number_window.number())
        return self.end_number_input()

    def on_number_cancel(self):
        Sound.play_cancel()
        return self.end_number_input()

    def do_make(self, amount=1):
        self._category_window.book().make_se().play()
        CAO.ItemMake.change_item(self._recipe_window.recipe(), amount)
        self._recipe_window.refresh()
        self._status_window.refresh()
        return self._gold_window.refresh()

    def end_number_input(self):
        self._number_window.hide()
        return self._recipe_window.activate()
Scene_ItemMake = _reopen_class(Scene_ItemMake, _base_Scene_ItemMake)
_base_Scene_ItemMake = globals().get('Scene_ItemMake', object)

class Scene_ItemMake(_base_Scene_ItemMake):

    @_classmethod
    def start(self, *params):
        SceneManager.call(Scene_ItemMake)
        return SceneManager.scene().prepare(params)
Scene_ItemMake = _reopen_class(Scene_ItemMake, _base_Scene_ItemMake)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_item_make(self, *params):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        Scene_ItemMake.start(*params)
        return Fiber.yield_()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
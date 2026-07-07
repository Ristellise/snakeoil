# Transpiled by SnakeOil
_base_CAO = globals().get('CAO', RubyObject)

class CAO(_base_CAO):
    _base_PSLOT = globals().get('PSLOT', RubyObject)

    class PSLOT(_base_PSLOT):
        PATTERN = Hash({})
        _aset(PATTERN, 0, Array(['text', 32, RubyString(''), RubyString(''), Array([1, 7, 0, 4, 2, 6, 3, 5]), Array([3, 6, 1, 5, 7, 4, 0, 2]), Array([5, 0, 6, 4, 2, 7, 3, 1])]))
        _aset(PATTERN, 1, Array(['image', RubyString('symbol'), RubyString('back'), RubyString('fore'), Array([5, 6, 0, 1, 4, 7, 2, 3]), Array([3, 1, 2, 7, 5, 6, 4, 0]), Array([0, 1, 2, 3, 4, 5, 6, 7]), Array([3, 1, 2, 7, 5, 6, 4, 0]), Array([5, 6, 0, 1, 4, 7, 2, 3])]))
        _aset(PATTERN, 2, Array(['icon', None, RubyString(''), RubyString(''), Array([184, 185, 186, 187, 188, 189, 190, 191]), Array([191, 188, 186, 190, 187, 184, 189, 185]), Array([188, 184, 189, 191, 186, 190, 185, 187])]))
        _aset(PATTERN, 3, Array(['text', 20, RubyString(''), RubyString(''), Array([8, 9, 10])]))
        _aset(PATTERN, 4, Array(['image', RubyString('SlotSymbol'), RubyString('SlotBack'), RubyString('SlotFrame'), Array([1, 3, 4, 2, 5, 0, 3, 1, 4, 2, 0, 5]), Array([2, 5, 1, 3, 4, 0, 4, 5, 1, 3, 5, 2]), Array([5, 2, 4, 5, 0, 1, 3, 2, 5, 5, 4, 1])]))
        SYMBOL_TEXT = Array([RubyString('７'), RubyString('＠'), RubyString('＊'), RubyString('＃'), RubyString('★'), RubyString('▲'), RubyString('◆'), RubyString('◎'), RubyString('遅'), RubyString('普'), RubyString('速')])
        DEFAULT_SPEED = 4
        DEFAULT_POSITION = 1
        SOUND_REEL_STOP = RubyString('Decision3')
    PSLOT = _reopen_class(PSLOT, _base_PSLOT)
CAO = _reopen_class(CAO, _base_CAO)
_base_Sound = globals().get('Sound', object)

class Sound(_base_Sound):
    cls_reel_stop = RPG.SE(CAO.PSLOT.SOUND_REEL_STOP)

    @_classmethod
    def play_reel_stop(self):
        return self.cls_reel_stop.play()
Sound = _reopen_class(Sound, _base_Sound)
_base_SceneManager = globals().get('SceneManager', object)

class SceneManager(_base_SceneManager):
    attr_accessor('result')
SceneManager = _reopen_class(SceneManager, _base_SceneManager)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_pslot(self, id, option=Hash({})):
        while _ruby_truthy(g.game_message.visible()):
            Fiber.yield_()
        SceneManager.call(Scene_PetitSlot)
        SceneManager.scene().prepare(id, option)
        return Fiber.yield_()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_PetitSlot = globals().get('Game_PetitSlot', RubyObject)

class Game_PetitSlot(_base_Game_PetitSlot):
    attr_reader('id')
    attr_reader('mode')
    attr_reader('reels')
    attr_accessor('speed')
    attr_reader('x')
    attr_reader('y')
    attr_reader('foreground_name')
    attr_reader('background_name')
    attr_reader('symbol_number')
    attr_reader('reel_number')
    attr_reader('symbol_width')
    attr_reader('symbol_height')
    attr_reader('font_size')
    attr_reader('symbol_name')

    def __init__(self, id, option=Hash({})):
        params = CAO.PSLOT.PATTERN[id]
        self._id = id
        self._mode = params[0]
        self._background_name = params[2]
        self._foreground_name = params[3]
        self._reels = params.drop(4)
        self._symbol_number = len(self._reels.max_by())
        self._reel_number = len(self._reels)
        self.init_symbol_size(params[1])
        self.init_options(option)
        self.init_position()

    def init_options(self, option):
        self.__x = option['x']
        self.__y = option['y']
        self._mx = option['mx'] or 0
        self._my = option['my'] or 0
        self._pos = option['pos'] or CAO.PSLOT.DEFAULT_POSITION
        self._background_name = option['bg'] or self._background_name
        self._foreground_name = option['fg'] or self._foreground_name
        self._speed = (option['speed'] or option['spd']) or CAO.PSLOT.DEFAULT_SPEED

    def init_position(self):
        if _ruby_truthy(self.__x == None or self.__y == None):
            self.calc_position()
        else:
            self._x = self.__x or 0
            self._y = self.__y or 0
        self._x += self._mx
        self._y += self._my

    def width(self):
        return self._symbol_width * self._reel_number

    def height(self):
        return self._symbol_height

    def reel_width(self):
        return self._symbol_width

    def reel_height(self):
        return self._symbol_height * self._symbol_number

    def reel_bitmap_width(self):
        return self._symbol_width * self._reel_number

    def reel_bitmap_height(self):
        return self._symbol_height * self._symbol_number + self._symbol_height

    def show_window_is(self):
        return self._background_name and (not self.show_background_is())

    def show_foreground_is(self):
        return self._foreground_name and (not self._foreground_name.empty_is())

    def show_background_is(self):
        return self._background_name and (not self._background_name.empty_is())

    def symbol(self, reel_index, index):
        if _ruby_truthy(index == 0):
            return self._reels[reel_index][0]
        return self._reels[reel_index][self._symbol_number - index]

    def init_symbol_size(self, param):
        self._font_size = Font.default_size()
        self._symbol_name = RubyString('')
        if self._mode == 'text':
            if _ruby_truthy(param > 0):
                self._font_size = param
            b = Bitmap(32, 32)
            b.font().size = self._font_size
            r = b.text_size(RubyString('あ'))
            self._symbol_width = r.width() + 4
            self._symbol_height = r.height() + 4
            return b.dispose()
        elif self._mode == 'image':
            self._symbol_name = param
            b = Cache.picture(self._symbol_name)
            self._symbol_width = b.width()
            self._symbol_height = b.width()
        elif self._mode == 'icon':
            self._symbol_width = 24
            self._symbol_height = 24
        else:
            return self.raise_(RubyString('must not happen'))

    def calc_position(self):
        if self._pos == 1:
            bitmap = Cache.character(g.game_player.character_name())
            sign = g.game_player.character_name()['^[\\\\!\\\\$].']
            ch = bitmap.height() / (4 if _ruby_truthy(sign and sign.include_is(RubyString('$'))) else 8)
            self._x = g.game_player.x() * 32 + 16 - self.width() / 2
            self._y = g.game_player.y() * 32 - 4 - ch + 32 - self.height()
        elif self._pos == 2:
            ev = g.game_map.events()[g.game_map.interpreter().event_id()]
            bitmap = Cache.character(ev.character_name())
            sign = ev.character_name()['^[\\\\!\\\\$].']
            ch = bitmap.height() / (4 if _ruby_truthy(sign and sign.include_is(RubyString('$'))) else 8)
            self._x = ev.x() * 32 + 16 - self.width() / 2
            self._y = ev.y() * 32 - 4 - ch + 32 - self.height()
        else:
            self._x = (Graphics.width() - self.width()) / 2
            self._y = (Graphics.height() - self.height()) / 2
Game_PetitSlot = _reopen_class(Game_PetitSlot, _base_Game_PetitSlot)
_base_Game_PetitSlotResult = globals().get('Game_PetitSlotResult', RubyObject)

class Game_PetitSlotResult(_base_Game_PetitSlotResult):
    include(lambda: Enumerable)

    def __init__(self, data):
        self._data = data

    def each(self, _yield_block=None):
        if _ruby_truthy('expression'):

            def _block_1240(n):
                return _yield_block(n)
            return _RGSS.each(self._data, _block_1240)
        else:
            return _RGSS.each(self._data)

    def inspect(self):
        return RubyString(f'Result: {self.complete_is()} - ') + self._data.inspect()

    def __getitem__(self, index):
        return self._data[index]

    def match_is(self, *args):
        if _ruby_truthy(isinstance(args[0], Array)):
            return self._data == args[0]
        else:
            if _ruby_truthy(len(self._data) != len(args)):
                return False
            return self._data.sort() == args.sort()
        return self.raise_(g._bang.class_(), g._bang.message(), caller(1))

    def complete_is(self):
        return self._data.count(self._data[0]) == len(self._data)

    def irreg_is(self):
        return len(self._data) == len(self._data.uniq())

    def count_map(self):
        hash = Hash(0)

        def _block_1241(n):
            return _aset(hash, n, hash[n] + 1)
        _RGSS.each(self._data, _block_1241)
        return hash
Game_PetitSlotResult = _reopen_class(Game_PetitSlotResult, _base_Game_PetitSlotResult)
_base_Sprite_PetitSlot = globals().get('Sprite_PetitSlot', globals().get('Sprite', _RGSS.Sprite))

class Sprite_PetitSlot(_base_Sprite_PetitSlot):

    def __init__(self, pslot, reel_index, viewport):
        super().__init__(viewport)
        self._reel_index = reel_index
        self._pslot = pslot
        self._stop_index = -1
        self._real_y = Float(self._pslot.reel_height())
        self.x = self._pslot.reel_width() * reel_index
        self.oy = self._real_y
        self.create_bitmap()

    def create_bitmap(self):
        reel = (self._pslot.reels()[self._reel_index] + Array([self._pslot.reels()[self._reel_index][0]])).reverse_bang()
        bitmap = Bitmap(self._pslot.reel_bitmap_width(), self._pslot.reel_bitmap_height())
        rect = Rect(0, 0, self._pslot.symbol_width(), self._pslot.symbol_height())
        if self._pslot.mode() == 'text':
            bitmap.font().size = self._pslot.font_size()

            def _block_1244(n):
                return CAO.PSLOT.SYMBOL_TEXT[n]
            reel.map_bang(_block_1244)

            def _block_1245(c, i):
                rect.y = rect.height() * i
                return bitmap.draw_text(rect, c, 1)
            reel.each_with_index(_block_1245)
        elif self._pslot.mode() == 'image':

            def _block_1243(n, i):
                rect.y = n * rect.height()
                return bitmap.blt(0, rect.height() * i, Cache.picture(self._pslot.symbol_name()), rect)
            reel.each_with_index(_block_1243)
        elif self._pslot.mode() == 'icon':

            def _block_1242(n, i):
                rect.x = n % 16 * rect.width()
                rect.y = n / 16 * rect.height()
                return bitmap.blt(0, rect.height() * i, Cache.system(RubyString('Iconset')), rect)
            reel.each_with_index(_block_1242)
        else:
            self.raise_(RubyString('must not happen'))
        self.bitmap = bitmap

    def dispose(self):
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
        return super().dispose()

    def update(self):
        super().update()
        if _ruby_truthy(self.stopping_is()):
            return
        self._real_y -= self._pslot.speed()
        if _ruby_truthy(self.selected_is() and self._real_y <= self._stop_index * self._pslot.symbol_height()):
            self.oy = self._stop_index * self._pslot.symbol_height()
        else:
            if _ruby_truthy(self._real_y < 0):
                self._real_y += self._pslot.reel_height()
            self.oy = self._real_y

    def index(self):
        return self.oy() / self._pslot.height()

    def stop(self):
        self._stop_index = self.index()

    def symbol(self):
        return self._pslot.symbol(self._reel_index, self.index())

    def selected_is(self):
        return self._stop_index >= 0

    def stopping_is(self):
        return self.selected_is() and self.oy() == self._stop_index * self._pslot.symbol_height()
Sprite_PetitSlot = _reopen_class(Sprite_PetitSlot, _base_Sprite_PetitSlot)
_base_Spriteset_PetitSlotReel = globals().get('Spriteset_PetitSlotReel', RubyObject)

class Spriteset_PetitSlotReel(_base_Spriteset_PetitSlotReel):
    attr_reader('viewport')

    def __init__(self, pslot, z):
        self._pslot = pslot
        self._viewport = Viewport(0, 0, self._pslot.width(), self._pslot.height())
        self._viewport.z = z + 1
        self.create_background()
        self.create_reel_sprite()
        self.create_foreground()
        self.move(self._pslot.x(), self._pslot.y())

    def create_reel_sprite(self):
        self._reel_sprites = Array(self._pslot.reel_number(), lambda i: Sprite_PetitSlot(self._pslot, i, self._viewport))

    def create_background(self):
        if not _ruby_truthy(self._pslot.show_background_is()):
            return
        self._background_sprite = Sprite()
        self._background_sprite.z = self._viewport.z() - 1
        self._background_sprite.bitmap = Cache.picture(self._pslot.background_name())

    def create_foreground(self):
        if not _ruby_truthy(self._pslot.show_foreground_is()):
            return
        self._foreground_sprite = Sprite()
        self._foreground_sprite.z = self._viewport.z() + 1
        self._foreground_sprite.bitmap = Cache.picture(self._pslot.foreground_name())

    def dispose_background(self):
        if not _ruby_truthy(self._background_sprite):
            return
        return self._background_sprite.dispose()

    def dispose_foreground(self):
        if not _ruby_truthy(self._foreground_sprite):
            return
        return self._foreground_sprite.dispose()

    def move(self, x, y):
        self._viewport.rect().x = x
        self._viewport.rect().y = y
        if _ruby_truthy(self._background_sprite):
            dw = (self._pslot.width() - self._background_sprite.bitmap().width()) / 2
            dh = (self._pslot.height() - self._background_sprite.bitmap().height()) / 2
            self._background_sprite.x = x + dw
            self._background_sprite.y = y + dh
        if _ruby_truthy(self._foreground_sprite):
            dw = (self._pslot.width() - self._foreground_sprite.bitmap().width()) / 2
            dh = (self._pslot.height() - self._foreground_sprite.bitmap().height()) / 2
            self._foreground_sprite.x = x + dw
            self._foreground_sprite.y = y + dh

    def update(self):

        def _block_1246(sp):
            return sp.update()
        return _RGSS.each(self._reel_sprites, _block_1246)

    def dispose(self):
        self.dispose_background()
        self.dispose_foreground()

        def _block_1247(sp):
            return sp.dispose()
        return _RGSS.each(self._reel_sprites, _block_1247)

    def stopping_is(self):
        return self._reel_sprites.all_is()

    def selected_is(self):
        return self._reel_sprites.all_is()

    def stop(self):
        sp = self._reel_sprites.find()
        if _ruby_truthy(sp):
            return sp.stop()

    def result(self):

        def _block_1248(sp):
            return sp.symbol()
        return self._reel_sprites.map(_block_1248)
Spriteset_PetitSlotReel = _reopen_class(Spriteset_PetitSlotReel, _base_Spriteset_PetitSlotReel)
_base_Window_PetitSlot = globals().get('Window_PetitSlot', Window_Selectable)

class Window_PetitSlot(_base_Window_PetitSlot):

    def __init__(self, pslot):
        self._pslot = pslot
        super().__init__(0, 0, self.window_width(), self.window_height())
        self.x = self._pslot.x()
        self.y = self._pslot.y()
        self.opacity = 255 if _ruby_truthy(self._pslot.show_window_is()) else 0
        self.activate()

    def window_width(self):
        return self._pslot.width() + self.standard_padding() * 2

    def window_height(self):
        return self._pslot.height() + self.standard_padding() * 2

    def update_padding(self):
        self.padding = 0

    def set_x(self, value):
        return super().set_x(value - self.standard_padding())

    def set_y(self, value):
        return super().set_y(value - self.standard_padding())

    def process_ok(self):
        Sound.play_reel_stop()
        Input.update()
        self.deactivate()
        return self.call_ok_handler()
Window_PetitSlot = _reopen_class(Window_PetitSlot, _base_Window_PetitSlot)
_base_Scene_PetitSlot = globals().get('Scene_PetitSlot', Scene_MenuBase)

class Scene_PetitSlot(_base_Scene_PetitSlot):

    def __init__(self):
        self._background_bitmap = Graphics.snap_to_bitmap()

    def prepare(self, id, option):
        self._pslot = Game_PetitSlot(id, option)

    def start(self):
        super().start()
        self._slot_window = Window_PetitSlot(self._pslot)
        self._reel_spriteset = Spriteset_PetitSlotReel(self._pslot, self._slot_window.z())
        self.move_slot(self._pslot.x(), self._pslot.y())
        return self._slot_window.set_handler('ok', self.method('on_ok'))

    def terminate(self):
        SceneManager.result = Game_PetitSlotResult(self._reel_spriteset.result())
        super().terminate()
        return self._reel_spriteset.dispose()

    def update(self):
        super().update()
        self._reel_spriteset.update()
        if _ruby_truthy(self._reel_spriteset.stopping_is()):
            Graphics.wait(Graphics.frame_rate() / 2)
            return self.return_scene()

    def create_background(self):
        self._background_sprite = Sprite()
        self._background_sprite.bitmap = self._background_bitmap

    def dispose_background(self):
        self._background_bitmap.dispose()
        return self._background_sprite.dispose()

    def transition_speed(self):
        return 0

    def move_slot(self, x, y):
        self._slot_window.x = x
        self._slot_window.y = y
        return self._reel_spriteset.move(x, y)

    def on_ok(self):
        self._reel_spriteset.stop()
        if not _ruby_truthy(self._reel_spriteset.selected_is()):
            return self._slot_window.activate()
Scene_PetitSlot = _reopen_class(Scene_PetitSlot, _base_Scene_PetitSlot)
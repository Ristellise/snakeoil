# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, 'CanariAlternate_Mouse', True)
_base_Calt = globals().get('Calt', RubyObject)

class Calt(_base_Calt):
    MOUSE_CURSOR_TYPE = 0
    MOUSE_CURSOR_GRAPHIC_NAME = RubyString('Graphics/Characters/!$S-ポインタ')
    MOUSE_CURSOR_WIDTH = 32
    MOUSE_CURSOR_HEIGHT = 32
    MOUSE_CURSOR_OX = 0
    MOUSE_CURSOR_OY = 0
    MOUSE_ANIME_PATTERN = Array([0, 1, 2])
    MOUSE_ANIME_COUNT = 18
    MOUSE_CURSOR_COUNT = 300
    MOUSE_WHEEL_REPEAT = 10
    MOUSE_WHEEL_REPEAT_SYMBOL = Array(['UP', 'DOWN', 'LEFT', 'RIGHT'])
    MOUSE_POS_X = RubyString('base_x + [width - width  / 20, width - MouseCursor.width ].max')
    MOUSE_POS_Y = RubyString('base_y + [        height /  3,         MouseCursor.height].min')
    ACTIVE_WINDOW_CRITERION = RubyString('window.active && window.open? && window.visible')
Calt = _reopen_class(Calt, _base_Calt)
_base_MouseCursor = globals().get('MouseCursor', RubyObject)

class MouseCursor(_base_MouseCursor):
    OBSERVED_SUBJECT_WINDOW = Array([Array(['Scene_Base', 'C', 'B', 'A', 'UP', 'DOWN', 'MOVE', True]), Array(['Scene_Gameover', 'C', False, False, False, False, False, True]), Array(['Scene_Map', 'C', 'B', 'A', 'L', 'R', 'MOVE', True]), Array(['Scene_Battle', 'C', 'B', 'A', 'DASH', 'WALK', False, True]), Array(['Window_Base', 'C', 'B', 'R', 'UP', 'DOWN', 'MOVE', True]), Array(['Window_Message', 'C', 'B', 'A', False, False, False, True]), Array(['Window_ScrollText', 'C', False, 'A', False, False, False, True]), Array(['Window_Selectable', 'CPLUS', 'B', False, 'UP', 'DOWN', False, True]), Array(['Window_Command', 'CPLUS', 'B', 'R', 'UP', 'DOWN', False, True]), Array(['Window_SkillCommand', 'CPLUS', 'B', 'R', 'UP', 'DOWN', False, True]), Array(['Window_ItemList', 'CPLUS', 'B', 'A', Array(['L']), Array(['R']), False, True]), Array(['Window_SkillList', 'CPLUS', 'B', 'A', Array(['L']), Array(['R']), False, True]), Array(['Window_EquipCommand', 'C', 'B', 'A', 'UP', 'DOWN', False, True]), Array(['Window_EquipCommand', 'CPLUS', 'B', 'A', Array(['L']), Array(['R']), False, True]), Array(['Window_Status', 'C', 'B', 'A', 'L', 'R', False, True]), Array(['Window_BattleEnemy', 'C', 'B', 'A', 'L', 'R', False, True]), Array(['Window_DistributeParameterList', 'C', 'B', 'A', 'UP', 'DOWN', 'MOVE', True]), Array(['Window_PetitSlot', 'C', 'B', 'R', 'UP', 'DOWN', 'MOVE', True]), Array(['Window_ShopNumber', 'CPLUS', 'B', False, 'RIGHT', 'LEFT', False, True]), Array(['Window_ShopStatus', 'C', 'B', 'R', None, None, False, True]), Array(['Window_NameInput', 'CPLUS', 'B', 'A', 'L', 'R', False, True]), Array(['Window_NumberInput', 'CPLUS', 'B', False, 'UP', 'DOWN', False, True]), Array(['Window_DebugRight', 'CPLUS', 'B', False, 'RIGHT', 'LEFT', False, True]), Array(['Scene_File', 'C', 'B', False, 'UP', 'DOWN', False, True])])
MouseCursor = _reopen_class(MouseCursor, _base_MouseCursor)
_base_InputMouse = globals().get('InputMouse', RubyObject)

class InputMouse(_base_InputMouse):
    TRUE = 1
    FALSE = 0
    SM_SWAPBUTTON = 23
    VK_LBUTTON = 1
    VK_RBUTTON = 2
    VK_MBUTTON = 4
    DllLordError = False
    try:
        WindowHandle = Win32API(RubyString('CAMouse'), RubyString('GetWindowHandle'), RubyString('v'), RubyString('l')).call()
        GetWheelDelta = Win32API(RubyString('CAMouse'), RubyString('GetWheelDelta'), RubyString('v'), RubyString('l'))
        CreateHook = Win32API(RubyString('CAMouse'), RubyString('CreateHook'), RubyString('v'), RubyString('l'))
        DisposeHook = Win32API(RubyString('CAMouse'), RubyString('DisposeHook'), RubyString('v'), RubyString('l'))
        RegenerationHook = Win32API(RubyString('CAMouse'), RubyString('RegenerationHook'), RubyString('v'), RubyString('l'))
        ShowCursor = Win32API(RubyString('user32'), RubyString('ShowCursor'), RubyString('l'), RubyString('l'))
        GetCursorPos = Win32API(RubyString('user32'), RubyString('GetCursorPos'), RubyString('p'), RubyString('i'))
        SetCursorPos = Win32API(RubyString('user32'), RubyString('SetCursorPos'), Array(['i', 'i']), RubyString('i'))
        GetClientRect = Win32API(RubyString('user32'), RubyString('GetClientRect'), Array(['l', 'p']), RubyString('i'))
        ScreenToClient = Win32API(RubyString('user32'), RubyString('ScreenToClient'), Array(['l', 'p']), RubyString('i'))
        ClientToScreen = Win32API(RubyString('user32'), RubyString('ClientToScreen'), Array(['l', 'p']), RubyString('i'))
        GetAsyncKeyState = Win32API(RubyString('user32'), RubyString('GetAsyncKeyState'), RubyString('i'), RubyString('i'))
        GetSystemMetrics = Win32API(RubyString('user32'), RubyString('GetSystemMetrics'), RubyString('i'), RubyString('i'))
        if _ruby_truthy(WindowHandle == 0):
            DllLordError = True
    except Exception:
        if _ruby_truthy(g.TEST):
            msgbox(RubyString('DLLの読み込みに失敗しました！！'))
        DllLordError = True
    cls_client_rect = RubyString('') * 16
    cls_pos = RubyString('') * 8
    cls_last_frame_count = 0

    @_classmethod
    def init(self):
        self.cls_input = Array(5, 0)
        self.cls_delta = 0
        self.cls_x = -1
        self.cls_y = -1
        self.cls_inputted = False
        self.cls_showing = False
        if _ruby_truthy(self.DllLordError):
            return
        CreateHook.call()
        return self.show()

    @_classmethod
    def dispose(self):
        if _ruby_truthy(self.DllLordError):
            return
        return DisposeHook.call()

    @_classmethod
    def x(self):
        return self.cls_x

    @_classmethod
    def y(self):
        return self.cls_y

    @_classmethod
    def set_pos(self, x, y):
        if _ruby_truthy(self.DllLordError):
            return False
        if _ruby_truthy(self.FALSE == GetClientRect.call(WindowHandle, self.cls_client_rect)):
            return False
        width, height = self.cls_client_rect.unpack(RubyString('l4'))[range(2, 3 + 1)]
        x = x * width / Graphics.width()
        y = y * height / Graphics.height()
        set_pos = Array([x, y]).pack(RubyString('ll'))
        if _ruby_truthy(self.FALSE == ClientToScreen.call(WindowHandle, set_pos)):
            return False
        screen_x, screen_y = set_pos.unpack(RubyString('ll'))
        if _ruby_truthy(self.FALSE == SetCursorPos.call(screen_x, screen_y)):
            return False
        if _ruby_truthy(self.cls_showing and (not (self.cls_x == -1 or self.cls_y == -1))):
            self.cls_x, self.cls_y = self.get_pos()
        else:
            self.cls_x, self.cls_y = self.get_pos()
            self.cls_x == -1 or self.cls_y == -1
            self.show()
            self.hide()
        return True

    @_classmethod
    def press_is(self, index):
        return self.cls_input[index] > 0

    @_classmethod
    def trigger_is(self, index):
        return self.cls_input[index] == 1

    @_classmethod
    def repeat_is(self, index):
        value = self.cls_input[index]
        value > 23
        value % 6 == 5
        return value % 23 == 0

    @_classmethod
    def input_is(self):
        if _ruby_truthy(self.cls_inputted):
            return True
        if _ruby_truthy(self.cls_delta != 0):
            return True
        if _ruby_truthy(self.press_is(self.VK_LBUTTON)):
            return True
        if _ruby_truthy(self.press_is(self.VK_RBUTTON)):
            return True
        if _ruby_truthy(self.press_is(self.VK_MBUTTON)):
            return True
        return False

    @_classmethod
    def wheel_delta(self):
        return self.cls_delta

    @_classmethod
    def update(self):
        if _ruby_truthy(self.DllLordError):
            return
        self.cls_inputted = self.input_is() or self.cls_inputted
        self.update_input()
        if _ruby_truthy(self.cls_last_frame_count == Graphics.all_frame_count()):
            return
        RegenerationHook.call()
        self.cls_inputted = False
        self.cls_x, self.cls_y = self.get_pos()
        if _ruby_truthy(self.cls_x == -1 or self.cls_y == -1):
            self.show()
            _aset(self.cls_input, self.VK_LBUTTON, 0)
            _aset(self.cls_input, self.VK_RBUTTON, 0)
            _aset(self.cls_input, self.VK_MBUTTON, 0)
            self.cls_delta = 0
        else:
            self.hide()
        self.cls_last_frame_count = Graphics.all_frame_count()

    @_classmethod
    def show(self):
        if _ruby_truthy(self.DllLordError):
            return
        if _ruby_truthy(self.cls_showing):
            return
        while _ruby_truthy(count < 0):
            count = ShowCursor.call(self.TRUE)
        if _ruby_truthy(count > 0):
            ShowCursor.call(self.FALSE)
        self.cls_showing = True
    private

    @_classmethod
    def hide(self):
        while _ruby_truthy(count >= 0):
            count = ShowCursor.call(self.FALSE)
        if _ruby_truthy(count < -1):
            ShowCursor.call(self.TRUE)
        self.cls_showing = False

    @_classmethod
    def get_pos(self):
        if _ruby_truthy(self.FALSE == GetCursorPos.call(self.cls_pos)):
            return (-1, -1)
        if _ruby_truthy(self.FALSE == ScreenToClient.call(WindowHandle, self.cls_pos)):
            return (-1, -1)
        x, y = self.cls_pos.unpack(RubyString('ll'))
        if _ruby_truthy(x < 0 or y < 0):
            return (-1, -1)
        if _ruby_truthy(self.FALSE == GetClientRect.call(WindowHandle, self.cls_client_rect)):
            return (-1, -1)
        width, height = self.cls_client_rect.unpack(RubyString('l4'))[range(2, 3 + 1)]
        if _ruby_truthy(x >= width or y >= height):
            return (-1, -1)
        x = x * Graphics.width() / width
        y = y * Graphics.height() / height
        return (x, y)

    @_classmethod
    def update_input(self):
        state_l = GetAsyncKeyState.call(self.VK_LBUTTON)
        state_r = GetAsyncKeyState.call(self.VK_RBUTTON)
        state_m = GetAsyncKeyState.call(self.VK_MBUTTON)
        if not _ruby_truthy(self.FALSE == GetSystemMetrics.call(self.SM_SWAPBUTTON)):
            temp = state_l
            state_l = state_r
            state_r = temp
        state_l != 0
        self.cls_input[self.VK_LBUTTON] += 1
        _aset(self.cls_input, self.VK_LBUTTON, 0)
        state_r != 0
        self.cls_input[self.VK_RBUTTON] += 1
        _aset(self.cls_input, self.VK_RBUTTON, 0)
        state_m != 0
        self.cls_input[self.VK_MBUTTON] += 1
        _aset(self.cls_input, self.VK_MBUTTON, 0)
        self.cls_delta = GetWheelDelta.call()
InputMouse = _reopen_class(InputMouse, _base_InputMouse)
_base_SceneManager = globals().get('SceneManager', RubyObject)

class SceneManager(_base_SceneManager):
    __Mouse__run = locals().get('run') or getattr(_base_SceneManager, 'run', None)

    @_classmethod
    def run(self):
        InputMouse.init()
        return self.__Mouse__run()
SceneManager = _reopen_class(SceneManager, _base_SceneManager)
_base_MouseCursor = globals().get('MouseCursor', RubyObject)

class MouseCursor(_base_MouseCursor):
    LENGTH = 7
    cls_last_x = None
    cls_last_y = None
    cls_sprite = None
    cls_moved_by_input = False
    cls_active = True
    cls_visible = True
    cls_visible_count = 0
    cls_input_mouse = Array(LENGTH, None)
    cls_obs_subject = Array(LENGTH, None)
    cls_invalid_smp = Array(LENGTH, None)

    @_classmethod
    def active(self):
        return self.cls_active

    @_classmethod
    def visible(self):
        return self.cls_visible

    @_classmethod
    def set_visible(self, visible):
        self.cls_visible = visible
        self.cls_visible_count = 0 if _ruby_truthy(visible) else Calt.MOUSE_CURSOR_COUNT

    @_classmethod
    def input_mouse(self):
        return self.cls_input_mouse

    @_classmethod
    def obs_subject(self):
        return self.cls_obs_subject

    @_classmethod
    def invalid_smp(self):
        return self.cls_invalid_smp

    @_classmethod
    def x(self):
        return InputMouse.x()

    @_classmethod
    def y(self):
        return InputMouse.y()

    @_classmethod
    def bitmap_name(self):
        return Calt.MOUSE_CURSOR_GRAPHIC_NAME

    @_classmethod
    def width(self):
        return Calt.MOUSE_CURSOR_WIDTH

    @_classmethod
    def height(self):
        return Calt.MOUSE_CURSOR_HEIGHT

    @_classmethod
    def ox(self):
        return Calt.MOUSE_CURSOR_OX

    @_classmethod
    def oy(self):
        return Calt.MOUSE_CURSOR_OY

    @_classmethod
    def anime_pattern(self):
        return Calt.MOUSE_ANIME_PATTERN

    @_classmethod
    def anime_count(self):
        return Calt.MOUSE_ANIME_COUNT

    @_classmethod
    def cursor_hide(self):
        if not _ruby_truthy(self.cls_sprite and (not self.cls_sprite.disposed_is())):
            return
        self.cls_sprite.visible = False

    @_classmethod
    def snap_to_bitmap(self, _yield_block=None):
        if not _ruby_truthy(self.cls_sprite and (not self.cls_sprite.disposed_is())):
            if _yield_block is not None:
                return _yield_block()
            return Graphics._Graphics__Mouse__snap_to_bitmap()
        temp = self.cls_sprite.visible()
        self.cls_sprite.visible = False
        if _yield_block is not None:
            result = _yield_block()
        else:
            result = Graphics._Graphics__Mouse__snap_to_bitmap()
        self.cls_sprite.visible = temp
        return result

    @_classmethod
    def valid_is(self):
        return self.x() > -1 and self.y() > -1

    @_classmethod
    def set_pos(self, new_x, new_y):
        if not _ruby_truthy(self.valid_is()):
            return False
        if not _ruby_truthy(0 <= new_x and new_x < Graphics.width()):
            return False
        if not _ruby_truthy(0 <= new_y and new_y < Graphics.height()):
            return False
        if _ruby_truthy(self.cls_last_x != self.x() or self.cls_last_y != self.y()):
            self.cls_moved_by_input = True
        InputMouse.set_pos(new_x, new_y)
        self.cls_last_x = self.x()
        self.cls_last_y = self.y()
        return True

    @_classmethod
    def update(self):
        self.update_parameter()
        self.update_visible()
        return self.update_mouse_cursor()
    private

    @_classmethod
    def update_parameter(self):
        input_index = Array(self.LENGTH, lambda i: i)
        self.cls_input_mouse = Array(self.LENGTH, None)
        self.cls_obs_subject = Array(self.LENGTH, None)
        self.cls_invalid_smp = Array(self.LENGTH, None)

        def _block_1117(value, subject):

            def _block_1118(i):
                symbol = value[i]
                if _ruby_truthy(symbol):
                    symbol = self.convert_symbol(symbol, subject)
                if _ruby_truthy(isinstance(symbol, Array)):
                    symbol = symbol[0]
                if _ruby_truthy(symbol != None):
                    _aset(self.cls_input_mouse, i, symbol)
                    _aset(self.cls_obs_subject, i, subject)
                    raise NextFromBlock()
                else:
                    raise NextFromBlock()
            input_index.reject_bang(_block_1118)
            if _ruby_truthy(input_index.empty_is()):
                raise BreakFromBlock()
        self.observed_subject_each(_block_1117)
        if _ruby_truthy(g.TEST):
            g.debug_input_mouse = self.cls_input_mouse
            g.debug_obs_subject = self.cls_obs_subject.collect()
            g.debug_invalid_smp = self.cls_invalid_smp

    @_classmethod
    def observed_subject_each(self, _yield_block=None):
        active_windows = self.get_active_windows()
        if _ruby_truthy(g.TEST):
            g.debug_active_windows = active_windows

        def _block_1119(value):
            if not _ruby_truthy(value):
                raise NextFromBlock()
            if _ruby_truthy(isinstance(value[0], String)):
                windows = active_windows
                subject = windows.find()
                if not _ruby_truthy(subject):
                    subject = windows[0]
                _yield_block(value[1, self.LENGTH], subject)
                raise NextFromBlock()
            klass = _const_get(self, value[0])
            if _ruby_truthy(klass <= Window):
                windows = active_windows.select()
                if _ruby_truthy(windows.empty_is()):
                    raise NextFromBlock()
                subject = windows.find()
                if not _ruby_truthy(subject):
                    subject = windows[0]
                _yield_block(value[1, self.LENGTH], subject)
                raise NextFromBlock()
            elif _ruby_truthy(klass <= Scene_Base):
                subject = SceneManager.scene()
                if not _ruby_truthy(isinstance(subject, klass)):
                    raise NextFromBlock()
                _yield_block(value[1, self.LENGTH], subject)
                raise NextFromBlock()
            elif True:
                pass
        return _RGSS.each(self.OBSERVED_SUBJECT_WINDOW.reverse(), _block_1119)

    @_classmethod
    def get_active_windows(self):
        return Window.get_all_windows().select()

    @_classmethod
    def convert_symbol(self, symbol, subject):
        if _ruby_truthy(isinstance(symbol, Array) and len(symbol) >= 2):

            def _block_1120(i):
                index = i * 2
                criterion = symbol[index + 1]
                if _ruby_truthy(not criterion or self.eval(criterion)):
                    symbol = symbol[index]
                    raise BreakFromBlock()
            _RGSS.times(len(symbol) / 2, _block_1120)
        equal_sym = 'SE_UP'
        if _ruby_truthy(symbol == equal_sym or (isinstance(symbol, Array) and symbol[0] == equal_sym)):
            if _ruby_truthy(subject.col_max() >= 2):
                return_sym = 'LEFT'
                return Array([return_sym]) if _ruby_truthy(isinstance(symbol, Array)) else return_sym
            else:
                return_sym = 'UP'
                return Array([return_sym]) if _ruby_truthy(isinstance(symbol, Array)) else return_sym
        equal_sym = 'SE_DO'
        if _ruby_truthy(symbol == equal_sym or (isinstance(symbol, Array) and symbol[0] == equal_sym)):
            if _ruby_truthy(subject.col_max() >= 2):
                return_sym = 'RIGHT'
                return Array([return_sym]) if _ruby_truthy(isinstance(symbol, Array)) else return_sym
            else:
                return_sym = 'DOWN'
                return Array([return_sym]) if _ruby_truthy(isinstance(symbol, Array)) else return_sym
        equal_sym = 'CPLUS'
        if _ruby_truthy(symbol == equal_sym or (isinstance(symbol, Array) and symbol[0] == equal_sym)):
            if _ruby_truthy(subject.mouse_in_cursor_is()):
                return_sym = 'C'
                return Array([return_sym]) if _ruby_truthy(isinstance(symbol, Array)) else return_sym
            else:
                return_sym = 'CURSOR'
                return Array([return_sym]) if _ruby_truthy(isinstance(symbol, Array)) else return_sym
        return symbol

    @_classmethod
    def update_visible(self):
        self.cls_active = self.cls_input_mouse[6]
        if _ruby_truthy(not self.cls_active):
            self.cls_visible = False
        elif _ruby_truthy(((self.cls_moved_by_input or InputMouse.input_is()) or self.cls_last_x != self.x()) or self.cls_last_y != self.y()):
            self.cls_visible = True
            self.cls_visible_count = 0
        elif _ruby_truthy(not Calt.MOUSE_CURSOR_COUNT):
            self.cls_visible = True
        elif _ruby_truthy(Calt.MOUSE_CURSOR_COUNT >= 0):
            if _ruby_truthy(self.cls_visible_count >= Calt.MOUSE_CURSOR_COUNT):
                self.cls_visible = False
            else:
                self.cls_visible = True
                self.cls_visible_count += 1
        elif True:
            pass
        self.cls_last_x = self.x()
        self.cls_last_y = self.y()
        self.cls_moved_by_input = False

    @_classmethod
    def update_mouse_cursor(self):
        if _ruby_truthy(Calt.MOUSE_CURSOR_TYPE == 0):
            if _ruby_truthy(not self.cls_sprite or self.cls_sprite.disposed_is()):
                self.cls_sprite = Sprite_Mouse()
            if _ruby_truthy(self.valid_is()):
                if _ruby_truthy(self.cls_visible):
                    if _ruby_truthy(self.cls_sprite.visible()):
                        self.cls_sprite.opacity = Array([255, self.cls_sprite.opacity() + 15]).min()
                    else:
                        self.cls_sprite.opacity = 0
                elif _ruby_truthy(self.cls_sprite.visible()):
                    self.cls_sprite.opacity = Array([0, self.cls_sprite.opacity() - 15]).max()
                else:
                    self.cls_sprite.opacity = 0
                self.cls_sprite.visible = self.cls_visible or self.cls_sprite.opacity() > 0
            else:
                self.cls_sprite.visible = False
            return self.cls_sprite.update()
        elif _ruby_truthy(Calt.MOUSE_CURSOR_TYPE == 1):
            if _ruby_truthy(self.cls_visible):
                return InputMouse.show()
        elif True:
            pass
MouseCursor = _reopen_class(MouseCursor, _base_MouseCursor)
_base_Graphics = globals().get('Graphics', RubyObject)

class Graphics(_base_Graphics):
    if not _ruby_truthy(g._bang):
        cls_all_frame_count = 0
    if not _ruby_truthy(g._bang):
        __Mouse__fadeout = locals().get('fadeout') or getattr(_base_Graphics, 'fadeout', None)
        __Mouse__fadein = locals().get('fadein') or getattr(_base_Graphics, 'fadein', None)
        __Mouse__freeze = locals().get('freeze') or getattr(_base_Graphics, 'freeze', None)
        __Mouse__transition = locals().get('transition') or getattr(_base_Graphics, 'transition', None)
        __Mouse__snap_to_bitmap = locals().get('snap_to_bitmap') or getattr(_base_Graphics, 'snap_to_bitmap', None)
        __Mouse__frame_count = locals().get('set_frame_count') or getattr(_base_Graphics, 'set_frame_count', None)

    @_classmethod
    def fadeout(self, duration):
        MouseCursor.cursor_hide()
        return self.__Mouse__fadeout(duration)

    @_classmethod
    def fadein(self, duration):
        MouseCursor.cursor_hide()
        return self.__Mouse__fadein(duration)

    @_classmethod
    def freeze(self):
        MouseCursor.cursor_hide()
        return self.__Mouse__freeze()

    @_classmethod
    def transition(self, *args):
        MouseCursor.cursor_hide()
        return self.__Mouse__transition(*args)

    @_classmethod
    def snap_to_bitmap(self):
        return MouseCursor.snap_to_bitmap()

    @_classmethod
    def set_frame_count(self, count):
        self.cls_all_frame_count = self.all_frame_count() - count
        return self.__Mouse__frame_count(count)

    @_classmethod
    def all_frame_count(self):
        return self.cls_all_frame_count + self.frame_count()
Graphics = _reopen_class(Graphics, _base_Graphics)
_base_Sprite_Mouse = globals().get('Sprite_Mouse', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Mouse(_base_Sprite_Mouse):

    def __init__(self):
        super().__init__()
        self._bitmap_name = None
        self._anime_pattern = MouseCursor.anime_pattern()
        self._anime_index = 0
        self._anime_count = 0
        self.z = 9999
        self.visible = False
        self.opacity = 0
        self.create_bitmap()
        self.create_src_rect()

    def create_bitmap(self):
        self._bitmap_name = MouseCursor.bitmap_name()
        self.bitmap = Bitmap(self._bitmap_name)

    def create_src_rect(self):
        rect_i = self._anime_pattern[self._anime_index]
        rect_w = MouseCursor.width()
        rect_h = MouseCursor.height()
        x_size = self.bitmap().width() / rect_w
        rect_x = rect_w * (rect_i % x_size)
        rect_y = rect_h * (rect_i / x_size)
        self.src_rect = Rect(rect_x, rect_y, rect_w, rect_h)

    def dispose(self):
        if not _ruby_truthy(self.bitmap() and (not self.bitmap().disposed_is())):
            self.bitmap().dispose()
            self.bitmap = None
        return super().dispose()

    def update(self):
        super().update()
        self.x = MouseCursor.x()
        self.y = MouseCursor.y()
        self.ox = MouseCursor.ox()
        self.oy = MouseCursor.oy()
        self.update_bitmap()
        return self.update_anime()

    def update_bitmap(self):
        if not _ruby_truthy(self._bitmap_name == MouseCursor.bitmap_name()):
            if _ruby_truthy(self.bitmap() and (not self.bitmap().disposed_is())):
                self.bitmap().dispose()
            self.create_bitmap()
            self._anime_index = 0
            self._anime_count = 0

    def update_anime(self):
        if _ruby_truthy(not self._anime_pattern is MouseCursor.anime_pattern()):
            self._anime_pattern = MouseCursor.anime_pattern()
            self._anime_index = 0
            self._anime_count = 0
            self.create_src_rect()
        elif _ruby_truthy(self._anime_count > MouseCursor.anime_count()):
            self._anime_index += 1
            if not _ruby_truthy(self._anime_index < len(self._anime_pattern)):
                self._anime_index = 0
            self._anime_count = 0
            self.create_src_rect()
        elif True:
            pass
        self._anime_count += 1
Sprite_Mouse = _reopen_class(Sprite_Mouse, _base_Sprite_Mouse)
_base_Input = globals().get('Input', RubyObject)

class Input(_base_Input):
    PRESET_SYMBOL = Array(['SHIFT', 'CTRL', 'ALT', 'DOWN', 'LEFT', 'RIGHT', 'UP', 'A', 'B', 'C', 'X', 'Y', 'Z', 'L', 'R', 'F5', 'F6', 'F7', 'F8', 'F9'])
    VK_MOUSE_L = InputMouse.VK_LBUTTON
    VK_MOUSE_R = InputMouse.VK_RBUTTON
    VK_MOUSE_M = InputMouse.VK_MBUTTON
    cls_input_result_dir4 = None
    cls_input_result_dir8 = None
    cls_input_table = Hash({})
    cls_input_a_fix = Hash({})
    cls_wheel_count = 0
    cls_wheel_rotate = 0
    cls_last_frame_count = 0
    if not _ruby_truthy(g._bang):
        __Mouse__update = locals().get('update') or getattr(_base_Input, 'update', None)
        __Mouse__press_is = locals().get('press_is') or getattr(_base_Input, 'press_is', None)
        __Mouse__trigger_is = locals().get('trigger_is') or getattr(_base_Input, 'trigger_is', None)
        __Mouse__repeat_is = locals().get('repeat_is') or getattr(_base_Input, 'repeat_is', None)
        __Mouse__dir4 = locals().get('dir4') or getattr(_base_Input, 'dir4', None)
        __Mouse__dir8 = locals().get('dir8') or getattr(_base_Input, 'dir8', None)

    @_classmethod
    def update(self):
        self.__Mouse__update()
        InputMouse.update()
        self.clear_input_result()
        return self.update_input_table()

    @_classmethod
    def press_is(self, sym):
        return True if _ruby_truthy(self.cls_input_table[sym]) else False

    @_classmethod
    def trigger_is(self, sym):
        return True if _ruby_truthy(self.cls_input_table[sym] == 0) else False

    @_classmethod
    def repeat_is(self, sym):
        if not ((value := self.cls_input_table[sym]), value is not None and value is not False)[1]:
            return False
        return value % 6 == 5 if _ruby_truthy(value > 23) else value % 23 == 0

    @_classmethod
    def dir4(self):
        if _ruby_truthy(self.cls_input_result_dir4 != None):
            return self.cls_input_result_dir4
        result = self.__Mouse__dir4()
        if _ruby_truthy(result == 0):
            if _ruby_truthy(MouseCursor.active() and self.press_is('MOVE')):
                result = self.dir4_move()
        else:
            MouseCursor.visible = False
        return result

    @_classmethod
    def dir8(self):
        if _ruby_truthy(self.cls_input_result_dir8 != None):
            return self.cls_input_result_dir8
        result = self.__Mouse__dir8()
        if _ruby_truthy(result == 0):
            if _ruby_truthy(MouseCursor.active() and self.press_is('MOVE')):
                result = self.dir8_move()
        else:
            MouseCursor.visible = False
        return result
    private

    @_classmethod
    def dir4_move(self):
        if not _ruby_truthy(MouseCursor.valid_is()):
            return 0
        mx = ((MouseCursor.x() + g.game_map.display_x() * 32) / 32).floor()
        my = ((MouseCursor.y() + g.game_map.display_y() * 32) / 32).floor()
        dx = g.game_player.distance_x_from(mx)
        dy = g.game_player.distance_y_from(my)
        if _ruby_truthy(dx == 0 and dy == 0):
            return 0
        if _ruby_truthy(abs(dx) > abs(dy)):
            return 6 if _ruby_truthy(dx < 0) else 4
        else:
            return 2 if _ruby_truthy(dy < 0) else 8

    @_classmethod
    def dir8_move(self):
        if not _ruby_truthy(MouseCursor.valid_is()):
            return 0
        mx = ((MouseCursor.x() + g.game_map.display_x() * 32) / 32).floor()
        my = ((MouseCursor.y() + g.game_map.display_y() * 32) / 32).floor()
        dx = g.game_player.distance_x_from(mx)
        dy = g.game_player.distance_y_from(my)
        if _ruby_truthy(dx == 0 and dy == 0):
            return 0
        if _ruby_truthy(abs(dx) > abs(dy) * 2):
            return 6 if _ruby_truthy(dx < 0) else 4
        elif _ruby_truthy(abs(dx) * 2 < abs(dy)):
            return 2 if _ruby_truthy(dy < 0) else 8
        else:
            return (3 if _ruby_truthy(dy < 0) else 9) if _ruby_truthy(dx < 0) else 1 if _ruby_truthy(dy < 0) else 7

    @_classmethod
    def clear_input_result(self):
        self.cls_input_result_dir4 = None
        self.cls_input_result_dir8 = None

    @_classmethod
    def update_input_table(self):
        input_mouse = MouseCursor.input_mouse()
        obs_subject = MouseCursor.obs_subject()
        invalid_smp = MouseCursor.invalid_smp()
        old_input_table = self.cls_input_table.clone()
        self.cls_input_table.clear()
        rem_frame_count = Graphics.all_frame_count() - self.cls_last_frame_count
        if _ruby_truthy(rem_frame_count >= 2):
            old_input_table.clear()
            self.cls_wheel_rotate = 0
            self.cls_wheel_count = 0
        self.cls_last_frame_count += rem_frame_count
        if _ruby_truthy((symbol := input_mouse[0]) and InputMouse.press_is(self.VK_MOUSE_L)):
            if _ruby_truthy(invalid_smp[0]):
                Window.invalid_set_mouse_pos = True
            if _ruby_truthy(symbol == 'CURSOR'):
                if _ruby_truthy(InputMouse.trigger_is(self.VK_MOUSE_L)):
                    obs_subject[0].reserve_set_mouse_pos = True
            elif _ruby_truthy((count := old_input_table[symbol]) and count >= 0):
                _aset(self.cls_input_table, symbol, count + 1)
            else:
                _aset(self.cls_input_table, symbol, 0 if _ruby_truthy(InputMouse.trigger_is(self.VK_MOUSE_L)) else 23)
        if _ruby_truthy((symbol := input_mouse[1]) and InputMouse.press_is(self.VK_MOUSE_R)):
            if _ruby_truthy(invalid_smp[1]):
                Window.invalid_set_mouse_pos = True
            if _ruby_truthy(symbol == 'CURSOR'):
                if _ruby_truthy(InputMouse.trigger_is(self.VK_MOUSE_R)):
                    obs_subject[1].reserve_set_mouse_pos = True
            elif _ruby_truthy((count := old_input_table[symbol]) and count >= 0):
                _aset(self.cls_input_table, symbol, count + 1)
            else:
                _aset(self.cls_input_table, symbol, 0 if _ruby_truthy(InputMouse.trigger_is(self.VK_MOUSE_R)) else 23)
        if _ruby_truthy((symbol := input_mouse[2]) and InputMouse.press_is(self.VK_MOUSE_M)):
            if _ruby_truthy(invalid_smp[2]):
                Window.invalid_set_mouse_pos = True
            if _ruby_truthy(symbol == 'CURSOR'):
                if _ruby_truthy(InputMouse.trigger_is(self.VK_MOUSE_M)):
                    obs_subject[2].reserve_set_mouse_pos = True
            elif _ruby_truthy((count := old_input_table[symbol]) and count >= 0):
                _aset(self.cls_input_table, symbol, count + 1)
            else:
                _aset(self.cls_input_table, symbol, 0 if _ruby_truthy(InputMouse.trigger_is(self.VK_MOUSE_M)) else 23)
        if _ruby_truthy(self.cls_wheel_rotate == 0):
            self.cls_wheel_rotate = int(InputMouse.wheel_delta() / 120)
        elif _ruby_truthy(self.cls_wheel_rotate > 0):
            new_rotate = int(InputMouse.wheel_delta() / 120)
            self.cls_wheel_rotate = self.cls_wheel_rotate + new_rotate if _ruby_truthy(new_rotate >= 0) else new_rotate
        else:
            new_rotate = int(InputMouse.wheel_delta() / 120)
            self.cls_wheel_rotate = self.cls_wheel_rotate + new_rotate if _ruby_truthy(new_rotate <= 0) else new_rotate
        if _ruby_truthy((symbol := input_mouse[3]) and self.cls_wheel_rotate > 0):
            if _ruby_truthy(invalid_smp[3]):
                Window.invalid_set_mouse_pos = True
            if _ruby_truthy(symbol == 'CURSOR'):
                obs_subject[3].reserve_set_mouse_pos = True
            elif _ruby_truthy(rem_frame_count == 0):
                if _ruby_truthy((count := old_input_table[symbol]) and count >= 0):
                    _aset(self.cls_input_table, symbol, count + 1)
                else:
                    _aset(self.cls_input_table, symbol, 23 if _ruby_truthy(self.cls_wheel_count > 0) else 0)
            elif _ruby_truthy(Calt.MOUSE_WHEEL_REPEAT_SYMBOL.include_is(symbol)):
                count = old_input_table[symbol]
                _aset(self.cls_input_table, symbol, 23 if _ruby_truthy(self.cls_wheel_count > 0 or (count and count >= 0)) else 0)
            else:
                _aset(self.cls_input_table, symbol, 0)
        if _ruby_truthy((symbol := input_mouse[4]) and self.cls_wheel_rotate < 0):
            if _ruby_truthy(invalid_smp[4]):
                Window.invalid_set_mouse_pos = True
            if _ruby_truthy(symbol == 'CURSOR'):
                obs_subject[4].reserve_set_mouse_pos = True
            elif _ruby_truthy(rem_frame_count == 0):
                if _ruby_truthy((count := old_input_table[symbol]) and count >= 0):
                    _aset(self.cls_input_table, symbol, count + 1)
                else:
                    _aset(self.cls_input_table, symbol, 23 if _ruby_truthy(self.cls_wheel_count > 0) else 0)
            elif _ruby_truthy(Calt.MOUSE_WHEEL_REPEAT_SYMBOL.include_is(symbol)):
                count = old_input_table[symbol]
                _aset(self.cls_input_table, symbol, 23 if _ruby_truthy(self.cls_wheel_count > 0 or (count and count >= 0)) else 0)
            else:
                _aset(self.cls_input_table, symbol, 0)
        if _ruby_truthy(self.cls_wheel_rotate != 0):
            self.cls_wheel_count = Calt.MOUSE_WHEEL_REPEAT
            if _ruby_truthy(abs(self.cls_wheel_rotate) > 30):
                self.cls_wheel_rotate = Array([Array([self.cls_wheel_rotate, 30]).min(), -30]).max()
            if _ruby_truthy(rem_frame_count != 0):
                self.cls_wheel_rotate += 1 if _ruby_truthy(self.cls_wheel_rotate < 0) else -1
        elif _ruby_truthy(self.cls_wheel_count > 0):
            self.cls_wheel_count -= 1
        elif True:
            pass
        if _ruby_truthy((symbol := input_mouse[5]) and MouseCursor.visible()):
            if _ruby_truthy(invalid_smp[5]):
                Window.invalid_set_mouse_pos = True
            count = old_input_table[symbol]
            _aset(self.cls_input_table, symbol, count + 1 if _ruby_truthy(count) else 0)
            if _ruby_truthy(symbol == 'CURSOR' and (not count)):
                obs_subject[5].reserve_set_mouse_pos = True

        def _block_1121(symbol):
            if not _ruby_truthy(self.__Mouse__press_is(symbol)):
                raise NextFromBlock()
            count = old_input_table[symbol]
            return _aset(self.cls_input_table, symbol, count + 1 if _ruby_truthy(count) else 0)
        _RGSS.each(self.PRESET_SYMBOL, _block_1121)
        scene_class = SceneManager.scene().class_()
        if _ruby_truthy(self.cls_input_a_fix[scene_class]):
            if _ruby_truthy(self.cls_input_table['WALK'] == 0 or self.cls_input_table['A']):
                return _aset(self.cls_input_a_fix, scene_class, False)
            elif _ruby_truthy(input_mouse.include_is('DASH') and MouseCursor.visible()):
                return _aset(self.cls_input_table, 'A', -1)
            elif True:
                pass
        elif _ruby_truthy(self.cls_input_table['DASH'] == 0 and (not self.cls_input_table['A'])):
            _aset(self.cls_input_a_fix, scene_class, True)
            return _aset(self.cls_input_table, 'A', -1)
Input = _reopen_class(Input, _base_Input)
_base_Window = globals().get('Window', RubyObject)

class Window(_base_Window):
    cls_all_windows = Array([])
    cls_invalid_set_mouse_pos = False
    cls_invalid_set_cursor_index = False

    @_classmethod
    def get_all_windows(self):

        def _block_1122(window):
            return window.disposed_is()
        self.cls_all_windows.reject_bang(_block_1122)
        return self.cls_all_windows.clone()

    @_classmethod
    def set_invalid_set_mouse_pos(self, invalid):
        return invalid

    @_classmethod
    def set_invalid_set_cursor_index(self, invalid):
        return invalid
    attr_accessor('reserve_set_mouse_pos')
    if not _ruby_truthy(g._bang):
        __Mouse__initialize = locals().get('__init__') or getattr(_base_Window, '__init__', None)

    def __init__(self, x, y, width, height):
        self.__Mouse__initialize(x, y, width, height)
        self.cls_all_windows.push(self)
        self._reserve_set_mouse_pos = False
        self._mouse_x = -1
        self._mouse_y = -1
        self._absolute_x = -1
        self._absolute_y = -1
        self._observed_absolute_x = -1
        self._observed_absolute_y = -1
        self._observed_index = -1
        self._change_active = True
        self._window_moving = -1
    if not _ruby_truthy(g._bang):
        __Mouse__active = locals().get('set_active') or getattr(_base_Window, 'set_active', None)

    def set_active(self, active):
        self.__Mouse__active(active)
        self._change_active = active

    def cursor_exist_is(self):
        return self.cursor_rect().width() > 0 and self.cursor_rect().height() > 0

    def reader_ok_enabled_is(self):
        return False

    def mouse_in_window_is(self):
        self.get_mouse_pos()
        if not _ruby_truthy(0 <= self._mouse_x and self._mouse_x < self.width()):
            return False
        if not _ruby_truthy(0 <= self._mouse_y and self._mouse_y < self.height()):
            return False
        return True

    def mouse_in_upper_padding_is(self):
        self.get_mouse_pos()
        if not _ruby_truthy(0 <= self._mouse_x and self._mouse_x < self.width()):
            return False
        if not _ruby_truthy(0 <= self._mouse_y and self._mouse_y < self.padding()):
            return False
        return True

    def mouse_in_under_padding_is(self):
        self.get_mouse_pos()
        if not _ruby_truthy(0 <= self._mouse_x and self._mouse_x < self.width()):
            return False
        if not _ruby_truthy(self.height() - self.padding_bottom() <= self._mouse_y and self._mouse_y < self.height()):
            return False
        return True

    def mouse_in_left_padding_is(self):
        self.get_mouse_pos()
        if not _ruby_truthy(0 <= self._mouse_x and self._mouse_x < self.padding()):
            return False
        if not _ruby_truthy(0 <= self._mouse_y and self._mouse_y < self.height()):
            return False
        return True

    def mouse_in_right_padding_is(self):
        self.get_mouse_pos()
        if not _ruby_truthy(self.width() - self.padding() <= self._mouse_x and self._mouse_x < self.width()):
            return False
        if not _ruby_truthy(0 <= self._mouse_y and self._mouse_y < self.height()):
            return False
        return True

    def mouse_in_contents_is(self):
        self.get_mouse_pos()
        if not _ruby_truthy(self.padding() <= self._mouse_x and self._mouse_x < self.width() - self.padding()):
            return False
        if not _ruby_truthy(self.padding() <= self._mouse_y and self._mouse_y < self.height() - self.padding_bottom()):
            return False
        return True

    def mouse_in_cursor_is(self):
        if not _ruby_truthy(MouseCursor.valid_is()):
            return False
        self.get_mouse_pos()
        cursor_x = self.cursor_rect().x() + self.padding() - self.ox()
        cursor_y = self.cursor_rect().y() + self.padding() - self.oy()
        if not _ruby_truthy(cursor_x <= self._mouse_x and self._mouse_x < cursor_x + self.cursor_rect().width()):
            return False
        if not _ruby_truthy(cursor_y <= self._mouse_y and self._mouse_y < cursor_y + self.cursor_rect().height()):
            return False
        return True

    def set_mouse_pos_from_cursor(self, force=False):
        if not _ruby_truthy(force):
            if _ruby_truthy(self.cls_invalid_set_mouse_pos or self._window_moving >= 0):
                return False
        if not _ruby_truthy(MouseCursor.valid_is()):
            return False
        self.get_absolute_pos()
        base_x = self._absolute_x + self.padding() + self.cursor_rect().x() - self.ox()
        base_y = self._absolute_y + self.padding() + self.cursor_rect().y() - self.oy()
        width = self.cursor_rect().width()
        height = self.cursor_rect().height()
        dest_x = self.eval(Calt.MOUSE_POS_X)
        dest_y = self.eval(Calt.MOUSE_POS_Y)
        MouseCursor.set_pos(dest_x, dest_y)
        return True

    def set_cursor_index_from_mouse(self, force=False):
        if not _ruby_truthy(force):
            if _ruby_truthy((self.cls_invalid_set_cursor_index or self._window_moving == 0) or self._change_active):
                return False
        if not _ruby_truthy(MouseCursor.active()):
            return False
        if not _ruby_truthy(self.mouse_in_contents_is()):
            return False
        relative_x = self._mouse_x - self.padding() + self.ox()
        relative_y = self._mouse_y - self.padding() + self.oy()
        rect = self.reader_item_rect(self.reader_index())
        if _ruby_truthy(((rect.x() <= relative_x and relative_x < rect.x() + rect.width()) and rect.y() <= relative_y) and relative_y < rect.y() + rect.height()):
            return True

        def _block_1123(i):
            rect = self.reader_item_rect(i)
            if not _ruby_truthy(rect.x() <= relative_x and relative_x < rect.x() + rect.width()):
                raise NextFromBlock()
            if not _ruby_truthy(rect.y() <= relative_y and relative_y < rect.y() + rect.height()):
                raise NextFromBlock()
            self.writer_index = i
            self._observed_index = self.reader_index()
            if not _ruby_truthy(self.cls_invalid_set_mouse_pos):
                Sound.play_cursor()
                self.cls_invalid_set_mouse_pos = True
            return True
        _RGSS.times(self.reader_item_max(), _block_1123)
        return False

    def observe_update(self):
        if _ruby_truthy(self.cls_invalid_set_mouse_pos):
            self._reserve_set_mouse_pos = False
        elif _ruby_truthy(self.reader_index() != self._observed_index or self._change_active):
            if _ruby_truthy(self.active() and self.cursor_exist_is()):
                self._reserve_set_mouse_pos = True
        elif True:
            pass
        self.get_absolute_pos()
        if _ruby_truthy((self._change_active or self._absolute_x != self._observed_absolute_x) or self._absolute_y != self._observed_absolute_y):
            self._window_moving += 1
        else:
            self._window_moving = -1
        self._observed_absolute_x = self._absolute_x
        self._observed_absolute_y = self._absolute_y
        self._observed_index = self.reader_index()
        self._change_active = False

    def post_observe_update(self):
        if _ruby_truthy(self.set_mouse_pos_is()):
            self._reserve_set_mouse_pos = False

    def set_mouse_pos_is(self):
        return self._window_moving < 0 and self._reserve_set_mouse_pos

    def get_mouse_pos(self):
        if _ruby_truthy(MouseCursor.valid_is()):
            self._mouse_x = MouseCursor.x() - self.x()
            self._mouse_y = MouseCursor.y() - self.y()
            if _ruby_truthy(self.viewport()):
                self._mouse_x -= self.viewport().rect().x() - self.viewport().ox()
                self._mouse_y -= self.viewport().rect().y() - self.viewport().oy()
        else:
            self._mouse_x = -1
            self._mouse_y = -1

    def get_absolute_pos(self):
        self._absolute_x = self.x()
        self._absolute_y = self.y()
        if _ruby_truthy(self.viewport()):
            self._absolute_x += self.viewport().rect().x() - self.viewport().ox()
            self._absolute_y += self.viewport().rect().y() - self.viewport().oy()

    def reader_item_max(self):
        return 0

    def reader_item_rect(self, index):
        return self.cursor_rect()

    def set_writer_index(self, index):
        pass

    def reader_index(self):
        return -1
Window = _reopen_class(Window, _base_Window)
_base_Window_Selectable = globals().get('Window_Selectable', Window_Base)

class Window_Selectable(_base_Window_Selectable):
    __Mouse__index = locals().get('set_index') or getattr(_base_Window_Selectable, 'set_index', None)

    def set_index(self, index):
        self.__Mouse__index(index)
        self.cls_invalid_set_cursor_index = True
    __Mouse__process_cursor_move = locals().get('process_cursor_move') or getattr(_base_Window_Selectable, 'process_cursor_move', None)

    def process_cursor_move(self):
        last_index = self._index
        self.__Mouse__process_cursor_move()
        if not _ruby_truthy(self._index == last_index and self.cursor_movable_is()):
            return
        return self.set_cursor_index_from_mouse()

    def reader_ok_enabled_is(self):
        return self.ok_enabled_is()

    def reader_item_max(self):
        return self.item_max()

    def reader_item_rect(self, index):
        return self.item_rect(index)

    def set_writer_index(self, index):
        self.index = index

    def reader_index(self):
        return self._index
Window_Selectable = _reopen_class(Window_Selectable, _base_Window_Selectable)
_base_Window_NumberInput = globals().get('Window_NumberInput', Window_Base)

class Window_NumberInput(_base_Window_NumberInput):
    __Mouse__process_cursor_move = locals().get('process_cursor_move') or getattr(_base_Window_NumberInput, 'process_cursor_move', None)

    def process_cursor_move(self):
        last_index = self._index
        self.__Mouse__process_cursor_move()
        if not _ruby_truthy((self._index == last_index and self.active()) and self.open_is()):
            return
        return self.set_cursor_index_from_mouse()

    def reader_ok_enabled_is(self):
        return True

    def reader_item_max(self):
        return self._digits_max

    def reader_item_rect(self, index):
        return self.item_rect(index)

    def set_writer_index(self, index):
        self._index = index

    def reader_index(self):
        return self._index
Window_NumberInput = _reopen_class(Window_NumberInput, _base_Window_NumberInput)
_base_Window_NameInput = globals().get('Window_NameInput', Window_Selectable)

class Window_NameInput(_base_Window_NameInput):
    __Mouse__process_jump = locals().get('process_jump') or getattr(_base_Window_NameInput, 'process_jump', None)

    def process_jump(self):
        self.__Mouse__process_jump()
        return self.update_cursor()

    def reader_item_max(self):
        return 90
Window_NameInput = _reopen_class(Window_NameInput, _base_Window_NameInput)
_base_Window_SaveFile = globals().get('Window_SaveFile', Window_Base)

class Window_SaveFile(_base_Window_SaveFile):

    def mouse_in_cursor_is(self):
        return self.mouse_in_window_is()
Window_SaveFile = _reopen_class(Window_SaveFile, _base_Window_SaveFile)
_base_Scene_File = globals().get('Scene_File', Scene_MenuBase)

class Scene_File(_base_Scene_File):
    __Mouse__start = locals().get('start') or getattr(_base_Scene_File, 'start', None)

    def start(self):
        self.__Mouse__start()
        self._observed_index = -1
    __Mouse__update_cursor = locals().get('update_cursor') or getattr(_base_Scene_File, 'update_cursor', None)

    def update_cursor(self):
        last_index = self._index
        self.__Mouse__update_cursor()
        if _ruby_truthy(self._index == last_index):
            return self.set_cursor_index_from_mouse()

    def set_mouse_pos_from_cursor(self):
        return self._savefile_windows[self._index].set_mouse_pos_from_cursor()

    def set_cursor_index_from_mouse(self):
        if not _ruby_truthy(MouseCursor.active()):
            return False

        def _block_1124(i):
            if not _ruby_truthy(self._savefile_windows[i].mouse_in_window_is()):
                raise NextFromBlock()
            if _ruby_truthy(self._index != i):
                self._savefile_windows[self._index].selected = False
                self._index = i
                self._savefile_windows[self._index].selected = True
                Sound.play_cursor()
                Window.invalid_set_mouse_pos = True
            return True
        _RGSS.times(self.item_max(), _block_1124)
        return False

    def update_mouse_cursor(self):
        if _ruby_truthy(self._index != self._observed_index):
            self.set_mouse_pos_from_cursor()
        self._observed_index = self._index
        return super().update_mouse_cursor()
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):
    __Mouse__update_basic = locals().get('update_basic') or getattr(_base_Scene_Base, 'update_basic', None)

    def update_basic(self):
        self.update_mouse_cursor()
        MouseCursor.update()
        return self.__Mouse__update_basic()

    def update_mouse_cursor(self):
        all_windows = Window.get_all_windows()
        set_windows = all_windows.select()
        if not _ruby_truthy(set_windows.empty_is()):
            window = set_windows.find()
            if not _ruby_truthy(window):
                window = all_windows.find()
                if _ruby_truthy(window):
                    window.reserve_set_mouse_pos = True
                else:
                    window = set_windows[0]
            window.set_mouse_pos_from_cursor()

        def _block_1125(window):
            return window.post_observe_update()
        _RGSS.each(all_windows, _block_1125)
        Window.invalid_set_mouse_pos = False
        Window.invalid_set_cursor_index = False
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
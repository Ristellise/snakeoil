# Transpiled by SnakeOil
_base_WND_SIZE = globals().get('WND_SIZE', RubyObject)

class WND_SIZE(_base_WND_SIZE):
    INPUT_KEY = 'F5'
    SIZE_LIST = Array([Array([544, 416]), Array([640, 480]), Array([800, 600]), Array([1088, 832]), Array([0, 0])])
    FILE_SAVE = RubyString('System/test')
WND_SIZE = _reopen_class(WND_SIZE, _base_WND_SIZE)
_base_WLIB = globals().get('WLIB', RubyObject)

class WLIB(_base_WLIB):
    SM_CYCAPTION = 4
    SM_CXDLGFRAME = 7
    SM_CYDLGFRAME = 8
    SWP_NOSIZE = 1
    SWP_NOMOVE = 2
    SWP_NOZORDER = 4
    cls_FindWindow = Win32API(RubyString('user32'), RubyString('FindWindow'), RubyString('pp'), RubyString('l'))
    cls_GetDesktopWindow = Win32API(RubyString('user32'), RubyString('GetDesktopWindow'), RubyString('v'), RubyString('l'))
    cls_SetWindowPos = Win32API(RubyString('user32'), RubyString('SetWindowPos'), RubyString('lliiiii'), RubyString('i'))
    cls_GetClientRect = Win32API(RubyString('user32'), RubyString('GetClientRect'), RubyString('lp'), RubyString('i'))
    cls_GetWindowRect = Win32API(RubyString('user32'), RubyString('GetWindowRect'), RubyString('lp'), RubyString('i'))
    cls_GetWindowLong = Win32API(RubyString('user32'), RubyString('GetWindowLong'), RubyString('li'), RubyString('l'))
    cls_GetSystemMetrics = Win32API(RubyString('user32'), RubyString('GetSystemMetrics'), RubyString('i'), RubyString('i'))
    cls_SystemParametersInfo = Win32API(RubyString('user32'), RubyString('SystemParametersInfo'), RubyString('iipi'), RubyString('i'))
    GAME_HANDLE = Win32API(RubyString('user32'), RubyString('GetForegroundWindow'), RubyString('v'), RubyString('l')).call()
    GAME_STYLE = cls_GetWindowLong.call(GAME_HANDLE, -16)
    GAME_EXSTYLE = cls_GetWindowLong.call(GAME_HANDLE, -20)
    HDSK = cls_GetDesktopWindow.call()
    module_function

    def GetWindowRect(self, hwnd):
        r = Array([0, 0, 0, 0]).pack(RubyString('l4'))
        if _ruby_truthy(self.cls_GetWindowRect.call(hwnd, r) != 0):
            result = Rect(*r.unpack(RubyString('l4')))
            result.width -= result.x()
            result.height -= result.y()
        else:
            result = None
        return result

    def GetClientRect(self, hwnd):
        r = Array([0, 0, 0, 0]).pack(RubyString('l4'))
        if _ruby_truthy(self.cls_GetClientRect.call(hwnd, r) != 0):
            result = Rect(*r.unpack(RubyString('l4')))
        else:
            result = None
        return result

    def GetSystemMetrics(self, index):
        return self.cls_GetSystemMetrics.call(index)

    def SetWindowPos(self, hwnd, x, y, width, height, z, flag):
        return self.cls_SetWindowPos.call(hwnd, z, x, y, width, height, flag) != 0

    def GetGameWindowRect(self):
        return GetWindowRect(self.GAME_HANDLE)

    def GetGameClientRect(self):
        return GetClientRect(self.GAME_HANDLE)

    def GetDesktopRect(self):
        r = Array([0, 0, 0, 0]).pack(RubyString('l4'))
        if _ruby_truthy(self.cls_SystemParametersInfo.call(48, 0, r, 0) != 0):
            result = Rect(*r.unpack(RubyString('l4')))
            result.width -= result.x()
            result.height -= result.y()
        else:
            result = None
        return result

    def GetFrameSize(self):
        return Array([GetSystemMetrics(self.SM_CYCAPTION), GetSystemMetrics(self.SM_CXDLGFRAME), GetSystemMetrics(self.SM_CYDLGFRAME)])

    def MoveGameWindow(self, x, y):
        return SetWindowPos(self.GAME_HANDLE, x, y, 0, 0, 0, self.SWP_NOSIZE | self.SWP_NOZORDER)

    def MoveGameWindowCenter(self):
        dr = GetDesktopRect
        wr = GetGameWindowRect
        x = (dr.width() - wr.width()) / 2
        y = (dr.height() - wr.height()) / 2
        return SetWindowPos(self.GAME_HANDLE, x, y, 0, 0, 0, self.SWP_NOSIZE | self.SWP_NOZORDER)

    def SetGameWindowSize(self, width, height):
        dr = GetDesktopRect
        wr = GetGameWindowRect
        cr = GetGameClientRect
        if not _ruby_truthy((dr and wr) and cr):
            return False
        frame = GetFrameSize
        ft = frame[0] + frame[2]
        fl = frame[1]
        fs = frame[1] * 2
        fb = frame[2]
        if _ruby_truthy(((width <= 0 or height <= 0) or width >= dr.width()) or height >= dr.height()):
            w = dr.width() + fs
            h = dr.height() + ft + fb
            return SetWindowPos(self.GAME_HANDLE, -fl, -ft, w, h, 0, self.SWP_NOZORDER)
        else:
            w = width + fs
            h = height + ft + fb
            SetWindowPos(self.GAME_HANDLE, 0, 0, w, h, 0, self.SWP_NOMOVE | self.SWP_NOZORDER)
            return MoveGameWindowCenter
WLIB = _reopen_class(WLIB, _base_WLIB)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):
    cls_screen_mode = 0

    @_classmethod
    def set_screen_mode(self, index):
        self.cls_screen_mode = index % len(WND_SIZE.SIZE_LIST)

    @_classmethod
    def screen_mode(self):
        pass
    _cao_update_wndsize = locals().get('update') or getattr(_base_Scene_Base, 'update', None)

    def update(self):
        self._cao_update_wndsize()
        if _ruby_truthy(Input.trigger_is(WND_SIZE.INPUT_KEY)):
            Scene_Base.screen_mode += 1
            if not _ruby_truthy(WLIB.SetGameWindowSize(*WND_SIZE.SIZE_LIST[self.cls_screen_mode])):
                Sound.play_buzzer()
            if _ruby_truthy(WND_SIZE.FILE_SAVE):
                return save_data(Scene_Base.screen_mode(), WND_SIZE.FILE_SAVE)
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)

def remove_large_window(self):
    dr = WLIB.GetDesktopRect()

    def _block_1226(wsz):
        return (len(wsz) != 2 or dr.width() < wsz[0]) or dr.height() < wsz[1]
    return WND_SIZE.SIZE_LIST.reject_bang(_block_1226)

def init_window_size(self):
    if _ruby_truthy(WND_SIZE.FILE_SAVE and File.file_is(WND_SIZE.FILE_SAVE)):
        Scene_Base.screen_mode = load_data(WND_SIZE.FILE_SAVE)
        return WLIB.SetGameWindowSize(*WND_SIZE.SIZE_LIST[Scene_Base.screen_mode()])
remove_large_window
init_window_size
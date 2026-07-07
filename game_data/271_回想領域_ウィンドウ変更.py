# Transpiled by SnakeOil
_base_Change_Window = globals().get('Change_Window', RubyObject)

class Change_Window(_base_Change_Window):
    WINDOW_V = 68
    SKIN_INFO = Hash({0: Array([RubyString('Window'), RubyString('デフォルト')]), 1: Array([RubyString('Window3'), RubyString('文字無')])})
Change_Window = _reopen_class(Change_Window, _base_Change_Window)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('ウィンドウスキン変更'), True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('skin_id')
    change_skin_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.change_skin_initialize()
        self._skin_id = 0
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):
    include(lambda: Change_Window)
    change_skin_initialize = locals().get('__init__') or getattr(_base_Window_Base, '__init__', None)

    def __init__(self, x, y, width, height):
        self.change_skin_initialize(x, y, width, height)
        self.change_window_skin()

    def change_window_skin(self):
        if _ruby_truthy(g.game_switches[156] == True):
            self.windowskin = Cache.system(RubyString('Window2'))
        else:
            self.windowskin = Cache.system(self.SKIN_INFO[g.game_variables[self.WINDOW_V]][0])
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
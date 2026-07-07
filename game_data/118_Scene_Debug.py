# Transpiled by SnakeOil
_base_Scene_Debug = globals().get('Scene_Debug', Scene_MenuBase)

class Scene_Debug(_base_Scene_Debug):

    def start(self):
        super().start()
        self.create_left_window()
        self.create_right_window()
        return self.create_debug_help_window()

    def terminate(self):
        return super().terminate()

    def create_left_window(self):
        self._left_window = Window_DebugLeft(0, 0)
        self._left_window.set_handler('ok', self.method('on_left_ok'))
        return self._left_window.set_handler('cancel', self.method('return_scene'))

    def create_right_window(self):
        wx = self._left_window.width()
        ww = Graphics.width() - wx
        self._right_window = Window_DebugRight(wx, 0, ww)
        self._right_window.set_handler('cancel', self.method('on_right_cancel'))
        self._left_window.right_window = self._right_window

    def create_debug_help_window(self):
        wx = self._right_window.x()
        wy = self._right_window.height()
        ww = self._right_window.width()
        wh = Graphics.height() - wy
        self._debug_help_window = Window_Base(wx, wy, ww, wh)

    def on_left_ok(self):
        self.refresh_help_window()
        self._right_window.activate()
        return self._right_window.select(0)

    def on_right_cancel(self):
        self._left_window.activate()
        self._right_window.unselect()
        return self._debug_help_window.contents().clear()

    def refresh_help_window(self):
        return self._debug_help_window.draw_text_ex(4, 0, self.help_text())

    def help_text(self):
        if _ruby_truthy(self._left_window.mode() == 'switch'):
            pass
        else:
            return RubyString('← (Left)    :  -1') + RubyString('→ (Right)   :  +1') + RubyString('L (Pageup)   : -10') + RubyString('R (Pagedown) : +10')
Scene_Debug = _reopen_class(Scene_Debug, _base_Scene_Debug)
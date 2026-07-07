# Transpiled by SnakeOil
_base_HZM_VXA = globals().get('HZM_VXA', RubyObject)

class HZM_VXA(_base_HZM_VXA):
    _base_CommonMenu = globals().get('CommonMenu', RubyObject)

    class CommonMenu(_base_CommonMenu):
        MENU_LIST = Hash({RubyString('E-Select'): Array([100])})
        MENU_DISPLAY = 1
        MENU_SECRET = RubyString('？？？')
    CommonMenu = _reopen_class(CommonMenu, _base_CommonMenu)
HZM_VXA = _reopen_class(HZM_VXA, _base_HZM_VXA)
_base_Window_MenuCommand = globals().get('Window_MenuCommand', RubyObject)

class Window_MenuCommand(_base_Window_MenuCommand):
    hzm_commonMenu_Window_MenuCommand_add_original_commands = locals().get('add_original_commands') or getattr(_base_Window_MenuCommand, 'add_original_commands', None)

    def add_original_commands(self):
        self.hzm_commonMenu_Window_MenuCommand_add_original_commands()

        def _block_1516(key, value):
            show_flag = True if _ruby_truthy(len(value) == 1) else g.game_switches[value[1]]
            if _ruby_truthy(show_flag or HZM_VXA.CommonMenu.MENU_DISPLAY == 0):
                text = key
            else:
                if not _ruby_truthy(HZM_VXA.CommonMenu.MENU_DISPLAY == 1):
                    raise NextFromBlock()
                text = HZM_VXA.CommonMenu.MENU_SECRET
            return self.add_command(str(text), 'hzm_vxa_commonMenu', show_flag, value[0])
        return _RGSS.each(HZM_VXA.CommonMenu.MENU_LIST, _block_1516)
Window_MenuCommand = _reopen_class(Window_MenuCommand, _base_Window_MenuCommand)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):
    hzm_commonMenu_create_command_window = locals().get('create_command_window') or getattr(_base_Scene_Menu, 'create_command_window', None)

    def create_command_window(self):
        self.hzm_commonMenu_create_command_window()
        return self._command_window.set_handler('hzm_vxa_commonMenu', self.method('hzm_vxa_commonMenu'))

    def hzm_vxa_commonMenu(self):
        g.game_temp.reserve_common_event(int(self._command_window.current_ext()))
        return self.return_scene()
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
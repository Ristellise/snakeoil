# Transpiled by SnakeOil
_base_Scene_Menu = globals().get('Scene_Menu', Scene_MenuBase)

class Scene_Menu(_base_Scene_Menu):

    def start(self):
        super().start()
        self.create_command_window()
        self.create_gold_window()
        return self.create_status_window()

    def create_command_window(self):
        self._command_window = Window_MenuCommand()
        self._command_window.set_handler('item', self.method('command_item'))
        self._command_window.set_handler('skill', self.method('command_personal'))
        self._command_window.set_handler('equip', self.method('command_personal'))
        self._command_window.set_handler('status', self.method('command_personal'))
        self._command_window.set_handler('formation', self.method('command_formation'))
        self._command_window.set_handler('save', self.method('command_save'))
        self._command_window.set_handler('game_end', self.method('command_game_end'))
        return self._command_window.set_handler('cancel', self.method('return_scene'))

    def create_gold_window(self):
        self._gold_window = Window_Gold()
        self._gold_window.x = 0
        self._gold_window.y = Graphics.height() - self._gold_window.height()

    def create_status_window(self):
        self._status_window = Window_MenuStatus(self._command_window.width(), 0)

    def command_item(self):
        return SceneManager.call(Scene_Item)

    def command_personal(self):
        self._status_window.select_last()
        self._status_window.activate()
        self._status_window.set_handler('ok', self.method('on_personal_ok'))
        return self._status_window.set_handler('cancel', self.method('on_personal_cancel'))

    def command_formation(self):
        self._status_window.select_last()
        self._status_window.activate()
        self._status_window.set_handler('ok', self.method('on_formation_ok'))
        return self._status_window.set_handler('cancel', self.method('on_formation_cancel'))

    def command_save(self):
        return SceneManager.call(Scene_Save)

    def command_game_end(self):
        return SceneManager.call(Scene_End)

    def on_personal_ok(self):
        if self._command_window.current_symbol() == 'skill':
            return SceneManager.call(Scene_Skill)
        elif self._command_window.current_symbol() == 'equip':
            return SceneManager.call(Scene_Equip)
        elif self._command_window.current_symbol() == 'status':
            return SceneManager.call(Scene_Status)

    def on_personal_cancel(self):
        self._status_window.unselect()
        return self._command_window.activate()

    def on_formation_ok(self):
        if _ruby_truthy(self._status_window.pending_index() >= 0):
            g.game_party.swap_order(self._status_window.index(), self._status_window.pending_index())
            self._status_window.pending_index = -1
            self._status_window.redraw_item(self._status_window.index())
        else:
            self._status_window.pending_index = self._status_window.index()
        return self._status_window.activate()

    def on_formation_cancel(self):
        if _ruby_truthy(self._status_window.pending_index() >= 0):
            self._status_window.pending_index = -1
            return self._status_window.activate()
        else:
            self._status_window.unselect()
            return self._command_window.activate()
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
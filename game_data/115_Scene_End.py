# Transpiled by SnakeOil
_base_Scene_End = globals().get('Scene_End', Scene_MenuBase)

class Scene_End(_base_Scene_End):

    def start(self):
        super().start()
        return self.create_command_window()

    def pre_terminate(self):
        super().pre_terminate()
        return self.close_command_window()

    def create_background(self):
        super().create_background()
        return self._background_sprite.tone().set(0, 0, 0, 128)

    def create_command_window(self):
        self._command_window = Window_GameEnd()
        self._command_window.set_handler('to_title', self.method('command_to_title'))
        self._command_window.set_handler('shutdown', self.method('command_shutdown'))
        return self._command_window.set_handler('cancel', self.method('return_scene'))

    def close_command_window(self):
        self._command_window.close()
        while not _ruby_truthy(self._command_window.close_is()):
            self.update()

    def command_to_title(self):
        self.close_command_window()
        self.fadeout_all()
        return SceneManager.goto(Scene_Title)

    def command_shutdown(self):
        self.close_command_window()
        self.fadeout_all()
        return SceneManager.exit()
Scene_End = _reopen_class(Scene_End, _base_Scene_End)
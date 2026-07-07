# Transpiled by SnakeOil
_base_Scene_Title = globals().get('Scene_Title', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Title(_base_Scene_Title):

    def start(self):
        super().start()
        SceneManager.clear()
        Graphics
        self.create_background()
        self.create_foreground()
        self.create_command_window()
        return self.play_title_music()

    def transition_speed(self):
        return 20

    def terminate(self):
        super().terminate()
        SceneManager.snapshot_for_background()
        self.dispose_background()
        return self.dispose_foreground()

    def create_background(self):
        self._sprite1 = Sprite()
        self._sprite1.bitmap = Cache.title1(g.data_system.title1_name())
        self._sprite2 = Sprite()
        self._sprite2.bitmap = Cache.title2(g.data_system.title2_name())
        self.center_sprite(self._sprite1)
        return self.center_sprite(self._sprite2)

    def create_foreground(self):
        self._foreground_sprite = Sprite()
        self._foreground_sprite.bitmap = Bitmap(Graphics.width(), Graphics.height())
        self._foreground_sprite.z = 100
        if _ruby_truthy(g.data_system.opt_draw_title()):
            return self.draw_game_title()

    def draw_game_title(self):
        self._foreground_sprite.bitmap().font().size = 48
        rect = Rect(0, 0, Graphics.width(), Graphics.height() / 2)
        return self._foreground_sprite.bitmap().draw_text(rect, g.data_system.game_title(), 1)

    def dispose_background(self):
        self._sprite1.bitmap().dispose()
        self._sprite1.dispose()
        self._sprite2.bitmap().dispose()
        return self._sprite2.dispose()

    def dispose_foreground(self):
        self._foreground_sprite.bitmap().dispose()
        return self._foreground_sprite.dispose()

    def center_sprite(self, sprite):
        sprite.ox = sprite.bitmap().width() / 2
        sprite.oy = sprite.bitmap().height() / 2
        sprite.x = Graphics.width() / 2
        sprite.y = Graphics.height() / 2

    def create_command_window(self):
        self._command_window = Window_TitleCommand()
        self._command_window.set_handler('new_game', self.method('command_new_game'))
        self._command_window.set_handler('continue', self.method('command_continue'))
        return self._command_window.set_handler('shutdown', self.method('command_shutdown'))

    def close_command_window(self):
        self._command_window.close()
        while not _ruby_truthy(self._command_window.close_is()):
            self.update()

    def command_new_game(self):
        DataManager.setup_new_game()
        self.close_command_window()
        self.fadeout_all()
        g.game_map.autoplay()
        return SceneManager.goto(Scene_Map)

    def command_continue(self):
        self.close_command_window()
        return SceneManager.call(Scene_Load)

    def command_shutdown(self):
        self.close_command_window()
        self.fadeout_all()
        return SceneManager.exit()

    def play_title_music(self):
        g.data_system.title_bgm().play()
        RPG.BGS.stop()
        return RPG.ME.stop()
Scene_Title = _reopen_class(Scene_Title, _base_Scene_Title)
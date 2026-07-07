# Transpiled by SnakeOil
_base_Scene_Load = globals().get('Scene_Load', Scene_File)

class Scene_Load(_base_Scene_Load):

    def help_window_text(self):
        return Vocab.LoadMessage

    def first_savefile_index(self):
        return DataManager.latest_savefile_index()

    def on_savefile_ok(self):
        super().on_savefile_ok()
        if _ruby_truthy(DataManager.load_game(self._index)):
            return self.on_load_success()
        else:
            return Sound.play_buzzer()

    def on_load_success(self):
        Sound.play_load()
        self.fadeout_all()
        g.game_system.on_after_load()
        return SceneManager.goto(Scene_Map)
Scene_Load = _reopen_class(Scene_Load, _base_Scene_Load)
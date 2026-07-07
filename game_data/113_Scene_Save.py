# Transpiled by SnakeOil
_base_Scene_Save = globals().get('Scene_Save', Scene_File)

class Scene_Save(_base_Scene_Save):

    def help_window_text(self):
        return Vocab.SaveMessage

    def first_savefile_index(self):
        return DataManager.last_savefile_index()

    def on_savefile_ok(self):
        super().on_savefile_ok()
        if _ruby_truthy(DataManager.save_game(self._index)):
            return self.on_save_success()
        else:
            return Sound.play_buzzer()

    def on_save_success(self):
        Sound.play_save()
        return self.return_scene()
Scene_Save = _reopen_class(Scene_Save, _base_Scene_Save)
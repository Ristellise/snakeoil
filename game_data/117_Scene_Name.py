# Transpiled by SnakeOil
_base_Scene_Name = globals().get('Scene_Name', Scene_MenuBase)

class Scene_Name(_base_Scene_Name):

    def prepare(self, actor_id, max_char):
        self._actor_id = actor_id
        self._max_char = max_char

    def start(self):
        super().start()
        self._actor = g.game_actors[self._actor_id]
        self._edit_window = Window_NameEdit(self._actor, self._max_char)
        self._input_window = Window_NameInput(self._edit_window)
        return self._input_window.set_handler('ok', self.method('on_input_ok'))

    def on_input_ok(self):
        self._actor.name = self._edit_window.name()
        return self.return_scene()
Scene_Name = _reopen_class(Scene_Name, _base_Scene_Name)
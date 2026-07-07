# Transpiled by SnakeOil
_base_Scene_Status = globals().get('Scene_Status', Scene_MenuBase)

class Scene_Status(_base_Scene_Status):

    def start(self):
        super().start()
        self._status_window = Window_Status(self._actor)
        self._status_window.set_handler('cancel', self.method('return_scene'))
        self._status_window.set_handler('pagedown', self.method('next_actor'))
        return self._status_window.set_handler('pageup', self.method('prev_actor'))

    def on_actor_change(self):
        self._status_window.actor = self._actor
        return self._status_window.activate()
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
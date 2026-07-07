# Transpiled by SnakeOil
_base_Scene_MenuBase = globals().get('Scene_MenuBase', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_MenuBase(_base_Scene_MenuBase):

    def start(self):
        super().start()
        self.create_background()
        self._actor = g.game_party.menu_actor()

    def terminate(self):
        super().terminate()
        return self.dispose_background()

    def create_background(self):
        self._background_sprite = Sprite()
        self._background_sprite.bitmap = SceneManager.background_bitmap()
        return self._background_sprite.color().set(16, 16, 16, 128)

    def dispose_background(self):
        return self._background_sprite.dispose()

    def create_help_window(self):
        self._help_window = Window_Help()
        self._help_window.viewport = self._viewport

    def next_actor(self):
        self._actor = g.game_party.menu_actor_next()
        return self.on_actor_change()

    def prev_actor(self):
        self._actor = g.game_party.menu_actor_prev()
        return self.on_actor_change()

    def on_actor_change(self):
        pass
Scene_MenuBase = _reopen_class(Scene_MenuBase, _base_Scene_MenuBase)
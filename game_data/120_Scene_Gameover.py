# Transpiled by SnakeOil
_base_Scene_Gameover = globals().get('Scene_Gameover', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Gameover(_base_Scene_Gameover):

    def start(self):
        super().start()
        self.play_gameover_music()
        self.fadeout_frozen_graphics()
        return self.create_background()

    def terminate(self):
        super().terminate()
        return self.dispose_background()

    def update(self):
        super().update()
        if _ruby_truthy(Input.trigger_is('C')):
            return self.goto_title()

    def perform_transition(self):
        return Graphics.transition(self.fadein_speed())

    def play_gameover_music(self):
        RPG.BGM.stop()
        RPG.BGS.stop()
        return g.data_system.gameover_me().play()

    def fadeout_frozen_graphics(self):
        Graphics.transition(self.fadeout_speed())
        return Graphics

    def create_background(self):
        self._sprite = Sprite()
        self._sprite.bitmap = Cache.system(RubyString('GameOver'))

    def dispose_background(self):
        self._sprite.bitmap().dispose()
        return self._sprite.dispose()

    def fadeout_speed(self):
        return 60

    def fadein_speed(self):
        return 120

    def goto_title(self):
        self.fadeout_all()
        return SceneManager.goto(Scene_Title)
Scene_Gameover = _reopen_class(Scene_Gameover, _base_Scene_Gameover)
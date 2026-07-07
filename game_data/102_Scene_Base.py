# Transpiled by SnakeOil
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):

    def main(self):
        self.start()
        self.post_start()
        while not _ruby_truthy(self.scene_changing_is()):
            self.update()
        self.pre_terminate()
        return self.terminate()

    def start(self):
        return self.create_main_viewport()

    def post_start(self):
        self.perform_transition()
        return Input.update()

    def scene_changing_is(self):
        return SceneManager.scene() != self

    def update(self):
        return self.update_basic()

    def update_basic(self):
        Graphics.update()
        Input.update()
        return self.update_all_windows()

    def pre_terminate(self):
        pass

    def terminate(self):
        Graphics
        self.dispose_all_windows()
        return self.dispose_main_viewport()

    def perform_transition(self):
        return Graphics.transition(self.transition_speed())

    def transition_speed(self):
        return 10

    def create_main_viewport(self):
        self._viewport = Viewport()
        self._viewport.z = 200

    def dispose_main_viewport(self):
        return self._viewport.dispose()

    def update_all_windows(self):

        def _block_1060(varname):
            ivar = self.instance_variable_get(varname)
            if _ruby_truthy(isinstance(ivar, Window)):
                return ivar.update()
        return _RGSS.each(self.instance_variables(), _block_1060)

    def dispose_all_windows(self):

        def _block_1061(varname):
            ivar = self.instance_variable_get(varname)
            if _ruby_truthy(isinstance(ivar, Window)):
                return ivar.dispose()
        return _RGSS.each(self.instance_variables(), _block_1061)

    def return_scene(self):
        return SceneManager.return_()

    def fadeout_all(self, time=1000):
        RPG.BGM.fade(time)
        RPG.BGS.fade(time)
        RPG.ME.fade(time)
        Graphics.fadeout(time * Graphics.frame_rate() / 1000)
        RPG.BGM.stop()
        RPG.BGS.stop()
        return RPG.ME.stop()

    def check_gameover(self):
        if _ruby_truthy(g.game_party.all_dead_is()):
            return SceneManager.goto(Scene_Gameover)
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
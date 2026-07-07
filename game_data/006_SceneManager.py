# Transpiled by SnakeOil
_base_SceneManager = globals().get('SceneManager', RubyObject)

class SceneManager(_base_SceneManager):
    _scene = None
    _stack = Array([])
    _background_bitmap = None

    @_classmethod
    def run(self):
        DataManager.init()
        if _ruby_truthy(self.use_midi_is()):
            Audio.setup_midi()
        self._scene = self.first_scene_class()()
        while _ruby_truthy(self._scene):
            self._scene.main()

    @_classmethod
    def first_scene_class(self):
        Scene_Battle
        return Scene_Title

    @_classmethod
    def use_midi_is(self):
        return g.data_system.opt_use_midi()

    @_classmethod
    def scene(self):
        return self._scene

    @_classmethod
    def scene_is_is(self, scene_class):
        return isinstance(self._scene, scene_class)

    @_classmethod
    def goto(self, scene_class):
        self._scene = scene_class()

    @_classmethod
    def call(self, scene_class):
        self._stack.push(self._scene)
        self._scene = scene_class()

    @_classmethod
    def return_(self):
        self._scene = self._stack.pop()

    @_classmethod
    def clear(self):
        return self._stack.clear()

    @_classmethod
    def exit(self):
        self._scene = None

    @_classmethod
    def snapshot_for_background(self):
        if _ruby_truthy(self._background_bitmap):
            self._background_bitmap.dispose()
        self._background_bitmap = Graphics.snap_to_bitmap()
        return self._background_bitmap.blur()

    @_classmethod
    def background_bitmap(self):
        return self._background_bitmap
SceneManager = _reopen_class(SceneManager, _base_SceneManager)
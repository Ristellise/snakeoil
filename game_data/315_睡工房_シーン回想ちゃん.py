# Transpiled by SnakeOil
_base_SUI = globals().get('SUI', RubyObject)

class SUI(_base_SUI):
    _base_GALLERY = globals().get('GALLERY', RubyObject)

    class GALLERY(_base_GALLERY):
        SCENE_VAR = 50
    GALLERY = _reopen_class(GALLERY, _base_GALLERY)
SUI = _reopen_class(SUI, _base_SUI)
_base_Scene_SceneGallery = globals().get('Scene_SceneGallery', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_SceneGallery(_base_Scene_SceneGallery):
    cls_start = False
    cls_filter = 0
    cls_index = -1

    def __init__(self):
        pass

    def start(self):
        super().start()
        self.cls_start = False
        self._last = -1
        self._viewport = Viewport(0, 0, Graphics.width(), Graphics.height())
        self._viewport.z = 145
        self.create_background()
        self.create_help_window()
        self.create_filter_window()
        return self.create_main_window()

    def terminate(self):
        super().terminate()
        self.dispose_background()
        self._viewport.dispose()
        self._viewport = None

    def play_bgm(self):
        pass

    def create_background(self):
        self._back = Sprite()
        self._back.bitmap = SceneManager.background_bitmap()
        return self._back.color().set(16, 16, 16, 128)

    def create_help_window(self):
        self._help_window = Window_Help(1)
        self._help_window.viewport = self._viewport
        self._help_window.width = 230
        self._help_window.create_contents()
        return self._help_window.draw_text(0, -2, self._help_window.contents().width(), self._help_window.contents().height(), RubyString('＊ シーン回想 ＊'), 1)

    def create_main_window(self):
        self._main_window = Window_Gallery(RubyString('cg_thumb'), self._viewport, True, self.cls_filter)
        self._main_window.index = self.cls_index
        self._main_window.opacity = 96 if _ruby_truthy(self.cls_index == -1) else 255
        self._main_window.contents_opacity = 96 if _ruby_truthy(self.cls_index == -1) else 255
        if _ruby_truthy(self.cls_index > -1):
            self._main_window.activate()
        self._main_window.set_handler('ok', self.method('main_ok'))
        return self._main_window.set_handler('cancel', self.method('main_cancel'))

    def create_filter_window(self):
        self._filter_window = Window_Filter(self._viewport)
        self._filter_window.set_handler('ok', self.method('filter_ok'))
        self._filter_window.set_handler('cancel', self.method('filter_cancel'))
        self._filter_window.index = self.cls_filter
        if _ruby_truthy(self.cls_index == -1):
            return self._filter_window.activate()

    def dispose_background(self):
        self._back.bitmap().dispose()
        return self._back.dispose()

    def update(self):
        super().update()
        if _ruby_truthy(self._filter_window.active()):
            return self.update_filter_help()

    def update_filter_help(self):
        if _ruby_truthy(self._last == self._filter_window.index()):
            return
        self._last = self._filter_window.index()
        self._main_window.create_list(self._filter_window.index())
        self._main_window.top_row = 0
        self._main_window.refresh()
        self._main_window.help_window().set_text(SUI.GALLERY.CG_FILTER[self._filter_window.index()][1])
        self._main_window.help_window().update()
        self._filter_window.check = self._main_window.item_max() != 0

    def filter_ok(self):
        self._main_window.opacity = 255
        self._main_window.contents_opacity = 255
        self._main_window.activate()
        self._main_window.index = 0
        self.cls_filter = self._filter_window.index()

    def filter_cancel(self):
        _aset(g.game_variables, SUI.GALLERY.SCENE_VAR, 1000)
        self.cls_filter = 0
        self.cls_index = -1
        SceneManager.return_()
        return g.game_map.autoplay()

    def main_ok(self):
        _aset(g.game_variables, SUI.GALLERY.SCENE_VAR, self._main_window.getId())
        self.cls_index = self._main_window.index()
        _aset(g.game_switches, 45, True)
        return SceneManager.return_()

    def main_cancel(self):
        self._main_window.index = -1
        self._main_window.opacity = 96
        self._main_window.contents_opacity = 96
        self._filter_window.activate()
        self._last = -1

    @_classmethod
    def start(self):
        self.cls_start = True

    @_classmethod
    def start_is(self):
        return self.cls_start

    @_classmethod
    def reset(self):
        self.cls_start = False
        self.cls_filter = 0
        self.cls_index = -1
Scene_SceneGallery = _reopen_class(Scene_SceneGallery, _base_Scene_SceneGallery)
_base_Scene_Map = globals().get('Scene_Map', RubyObject)

class Scene_Map(_base_Scene_Map):
    sui_update_scene2 = locals().get('update_scene') or getattr(_base_Scene_Map, 'update_scene', None)

    def update_scene(self):
        self.sui_update_scene2()
        if _ruby_truthy(not self.scene_changing_is() and Scene_SceneGallery.start_is()):
            return SceneManager.call(Scene_SceneGallery)
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Scene_Title = globals().get('Scene_Title', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Title(_base_Scene_Title):
    sui_scene_start = locals().get('start') or getattr(_base_Scene_Title, 'start', None)

    def start(self):
        Scene_SceneGallery.reset()
        return self.sui_scene_start()
Scene_Title = _reopen_class(Scene_Title, _base_Scene_Title)
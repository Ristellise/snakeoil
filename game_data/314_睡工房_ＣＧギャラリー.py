# Transpiled by SnakeOil
_base_SUI = globals().get('SUI', RubyObject)

class SUI(_base_SUI):
    _base_GALLERY = globals().get('GALLERY', RubyObject)

    class GALLERY(_base_GALLERY):
        CG_DIR = RubyString('Graphics/Pictures/')
        CG_BGM = RubyString('(beco)urbanlight')
        ALL_OPEN_MODE = RubyString('all_view')
        CG_FILTER = Array([Array([99, RubyString('全てのサムネイルを表示します。')]), Array([100, RubyString('謎の白い光で隠された状態です。')]), Array([101, RubyString('何も隠されていない状態です。')])])
    GALLERY = _reopen_class(GALLERY, _base_GALLERY)
SUI = _reopen_class(SUI, _base_SUI)
_base_Window_Gallery = globals().get('Window_Gallery', Window_Selectable)

class Window_Gallery(_base_Window_Gallery):

    def __init__(self, map, viewport, scene_flg=False, filter=0):
        self._list = Array([])
        super().__init__(0, self.fitting_height(1), Graphics.width(), Graphics.height() - self.fitting_height(1) * 2)
        self.viewport = viewport
        self._map = map
        self._scene_flg = scene_flg
        self.create_list(filter)
        self._offset = 5 if _ruby_truthy(Graphics.width() == 544) else 0
        self.refresh()
        self.create_title_window()

    def col_max(self):
        return Graphics.width() == 544

    def item_max(self):
        return len(self._list)

    def item_width(self):
        pass

    def item_height(self):
        pass

    def spacing(self):
        pass

    def create_list(self, filter):
        if not _ruby_truthy(self._list == None):
            self._list.clear()
        if _ruby_truthy(self._list == None):
            self._list = Array([])
        for i in range(0, len(SUI.CG_LIST)):
            if _ruby_truthy(self._scene_flg == False or SUI.CG_LIST[i][4] == 1):
                if _ruby_truthy(filter == 0 or filter == SUI.CG_LIST[i][3]):
                    self._list << SUI.CG_LIST[i]

    def check_is(self):
        return g.savec.check(self._list[self._index][1] + RubyString('_01')) or g.savec.check(SUI.GALLERY.ALL_OPEN_MODE)

    def getFilename(self):
        return self._list[self._index][1]

    def getId(self):
        return self._list[self._index][2]

    def refresh(self):
        self.create_contents()
        icons = Cache.load_bitmap(SUI.GALLERY.CG_DIR, self._map)
        for i in range(0, len(self._list)):
            col = i % self.col_max()
            row = i / self.col_max()
            x = col * self.item_width() + 13 + self._offset * (col + 1)
            y = row * self.item_height() + 7
            if _ruby_truthy(g.savec.check(self._list[i][1] + RubyString('_01')) or g.savec.check(SUI.GALLERY.ALL_OPEN_MODE)):
                rect = Rect(self._list[i][2] % 10 * 100, self._list[i][2] / 10 * 75, 100, 75)
                self.contents().blt(x, y, icons, rect)
            else:
                self.contents().blt(x, y, icons, Rect(0, 0, 100, 75))
        if _ruby_truthy(len(self._list) == 0):
            rect = Rect()
            rect.y = self.contents().height() / 2 - 32 / 2
            rect.width = self.contents().width()
            rect.height = 32
            self.contents().font().size = 32
            self.contents().draw_text(rect, RubyString('表示できるサムネイルがありません。'), 1)
        self._last = -1

    def item_rect(self, index):
        rect = Rect(0, 0, 0, 0)
        rect.width = self.item_width()
        rect.height = self.item_height()
        rect.x = index % self.col_max() * self.item_width() + 3 + self._offset * (index % self.col_max() + 1)
        rect.y = index / self.col_max() * self.item_height()
        return rect

    def top_row(self):
        return self.oy() / self.item_height()

    def create_contents(self):
        self.contents().dispose()
        self.contents = Bitmap(self.width() - self.padding() * 2, Array([self.height() - self.padding() * 2, self.row_max() * self.item_height()]).max())

    def process_ok(self):
        if _ruby_truthy(self.check_is()):
            Audio.se_play(RubyString('Audio/SE/Book1'), 75, 100)
            Input.update()
            self.deactivate()
            return self.call_ok_handler()
        else:
            return Sound.play_buzzer()

    def create_title_window(self):
        self._help_window = Window_Help(1)
        self._help_window.viewport = self.viewport()
        self._help_window.y = self.y() + self.height()

    def update_help(self):
        if _ruby_truthy(self.index() == -1):
            return
        if _ruby_truthy(self._last == self._index):
            return
        self._last = self._index
        return self._help_window.set_text(self._list[self._index][0])

    def dispose(self):
        self._help_window.dispose()
        return super().dispose()
Window_Gallery = _reopen_class(Window_Gallery, _base_Window_Gallery)
_base_Window_Filter = globals().get('Window_Filter', Window_Selectable)

class Window_Filter(_base_Window_Filter):

    def __init__(self, viewport):
        self._list = SUI.GALLERY.CG_FILTER
        super().__init__(250, 0, Graphics.width() - 250, self.fitting_height(1))
        self.viewport = viewport
        self._index = 0
        self.refresh()

    def refresh(self):
        self.contents().clear()
        self.contents().draw_text(10, -2, 100, 24, RubyString('フィルタ'))

        def _block_1517(i):
            return self.draw_text_ex(self.item_rect(i).x() + 2, self.item_rect(i).y(), RubyString(f'I[{self._list[i][0]}]'))
        return _RGSS.times(len(self._list), _block_1517)

    def col_max(self):
        return len(self._list)

    def item_max(self):
        return len(self._list)

    def spacing(self):
        pass

    def item_width(self):
        pass

    def item_rect(self, index):
        rect = Rect()
        rect.width = self.item_width()
        rect.height = self.item_height()
        rect.x = index % self.col_max() * (self.item_width() + self.spacing()) + 100
        rect.y = index / self.col_max() * self.item_height()
        return rect

    def set_check(self, flg):
        self._check = flg

    def check_is(self):
        return self._check

    def process_ok(self):
        if _ruby_truthy(self.check_is()):
            Sound.play_ok()
            Input.update()
            self.deactivate()
            return self.call_ok_handler()
        else:
            return Sound.play_buzzer()
Window_Filter = _reopen_class(Window_Filter, _base_Window_Filter)
_base_Scene_CgGallery = globals().get('Scene_CgGallery', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_CgGallery(_base_Scene_CgGallery):
    cls_start = False

    def __init__(self):
        pass

    def start(self):
        super().start()
        self.cls_start = False
        self._last = -1
        self._viewport = Viewport(0, 0, Graphics.width(), Graphics.height())
        self._viewport.z = 150
        self.play_bgm()
        self.create_background()
        self.create_help_window()
        self.create_main_window()
        self.create_filter_window()
        return self.create_cg_window()

    def terminate(self):
        super().terminate()
        self.dispose_background()
        self.dispose_cg_window()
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
        return self._help_window.draw_text(0, -2, self._help_window.contents().width(), self._help_window.contents().height(), RubyString('＊ ＣＧギャラリー ＊'), 1)

    def create_cg_window(self):
        self._cg_window = Sprite()
        self._cg_window.bitmap = Bitmap(32, 32)
        self._cg_window.x = 0
        self._cg_window.y = 0
        self._cg_window.z = self._viewport.z() + 1
        self._cg_window.visible = False

    def dispose_cg_window(self):
        self._cg_window.bitmap().dispose()
        return self._cg_window.dispose()

    def create_main_window(self):
        self._main_window = Window_Gallery(RubyString('cg_thumb'), self._viewport)
        self._main_window.opacity = 96
        self._main_window.contents_opacity = 96
        self._main_window.set_handler('ok', self.method('main_ok'))
        return self._main_window.set_handler('cancel', self.method('main_cancel'))

    def create_filter_window(self):
        self._filter_window = Window_Filter(self._viewport)
        self._filter_window.set_handler('ok', self.method('filter_ok'))
        self._filter_window.set_handler('cancel', self.method('filter_cancel'))
        return self._filter_window.activate()

    def dispose_background(self):
        self._back.bitmap().dispose()
        return self._back.dispose()

    def update(self):
        super().update()
        if _ruby_truthy(self._filter_window.active()):
            self.update_filter_help()
        if not _ruby_truthy(self._viewport.visible()):
            return self.update_cg_selection()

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

    def filter_cancel(self):
        SceneManager.return_()
        return g.game_map.autoplay()

    def main_ok(self):
        self._cg = self._main_window.getFilename()
        self._cg_index = 0
        self._viewport.visible = False
        return self.next_show()

    def main_cancel(self):
        self._main_window.index = -1
        self._main_window.opacity = 96
        self._main_window.contents_opacity = 96
        self._filter_window.activate()
        self._last = -1

    def update_cg_selection(self):
        if _ruby_truthy(Input.trigger_is('B')):
            Sound.play_cancel()
            self._main_window.activate()
            self._cg_window.visible = False
            self._viewport.visible = True
        elif _ruby_truthy(Input.trigger_is('C')):
            if _ruby_truthy(self.next_show()):
                return Audio.se_play(RubyString('Audio/SE/Book1'), 75, 100)
            else:
                Sound.play_cancel()
                self._main_window.activate()
                self._cg_window.visible = False
                self._viewport.visible = True
        elif True:
            pass

    def next_show(self):
        self._cg_index += 1
        try:
            if not _ruby_truthy(self._cg_window.bitmap().disposed_is()):
                self._cg_window.bitmap().dispose()
            self._cg_window.bitmap = Bitmap(SUI.GALLERY.CG_DIR + self._cg + RubyString('_') + sprintf(RubyString('%02d'), self._cg_index))
        except Exception:
            return False
        return True

    @_classmethod
    def start(self):
        self.cls_start = True

    @_classmethod
    def start_is(self):
        return self.cls_start
Scene_CgGallery = _reopen_class(Scene_CgGallery, _base_Scene_CgGallery)
_base_Scene_Map = globals().get('Scene_Map', RubyObject)

class Scene_Map(_base_Scene_Map):
    sui_update_scene = locals().get('update_scene') or getattr(_base_Scene_Map, 'update_scene', None)

    def update_scene(self):
        self.sui_update_scene()
        if _ruby_truthy(not self.scene_changing_is() and Scene_CgGallery.start_is()):
            return SceneManager.call(Scene_CgGallery)
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
# Transpiled by SnakeOil
_base_MOG_SCROLL_BAR = globals().get('MOG_SCROLL_BAR', RubyObject)

class MOG_SCROLL_BAR(_base_MOG_SCROLL_BAR):
    SCROLL_BAR_POSITION = Array([-6, 8])
    SCROLL_BAR_Z = 100
    SCROLL_BAR_COLOR = Array([72, 96])
    SCROLL_BACKGROUND_COLOR = Array([64, 96])
MOG_SCROLL_BAR = _reopen_class(MOG_SCROLL_BAR, _base_MOG_SCROLL_BAR)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_scroll_bar', True)
_base_Window_Selectable = globals().get('Window_Selectable', Window_Base)

class Window_Selectable(_base_Window_Selectable):
    include(lambda: MOG_SCROLL_BAR)

    def create_scroll_bar(self):
        self._scroll_bitmap = True
        if _ruby_truthy(self.row_max() < 1):
            return
        self._sc_active = self.active()
        self._sb_sprite = Array([])
        self._sb_sprite_px = 0

        def _block_1439(i):
            _aset(self._sb_sprite, i, Sprite())
            self._sb_sprite[i].opacity = 0
            self._sb_sprite[i].bitmap = Bitmap(4, self.height() - 16)
        _RGSS.times(2, _block_1439)
        self.refresh_scroll_bar()
        return self.update_scroll_bar()

    def refresh_scroll_bar(self):
        if _ruby_truthy(self._sb_sprite == None):
            return
        self._sc_active = self.active()
        self.refresh_scroll_point()
        return self.refresh_scroll_background()

    def refresh_scroll_point(self):
        self._sb_sprite[1].bitmap().clear()
        row_max_sc = 20 if _ruby_truthy(self.row_max() > 20) else self.row_max()
        self._sb_row_zize = self._sb_sprite[1].bitmap().height() / row_max_sc + 1
        self._row_range_y = float(self._sb_sprite[1].bitmap().height()) / self.row_max()
        self._sb_row_max = self.y() + self.height() + 8 - (self._sb_row_zize + 16)
        sc_rect = Rect(self.SCROLL_BAR_COLOR[0], self.SCROLL_BAR_COLOR[1], 4, 8)
        sc_rect2 = Rect(0, 0, 6, self._sb_row_zize)
        self._sb_sprite[1].bitmap().stretch_blt(sc_rect2, self.windowskin(), sc_rect)
        self._sb_sprite[1].z = self.z() + self.SCROLL_BAR_Z + 1
        self._sb_sprite[1].opacity = 0
        self._sb_sprite[1].visible = self.can_scroll_bar_visible_is()

    def refresh_scroll_background(self):
        self._sb_sprite[0].bitmap().clear()
        self._sb_sprite_px = self.width() - (-self.SCROLL_BAR_POSITION[0] + self._sb_sprite[0].bitmap().width())
        sc_rect = Rect(self.SCROLL_BACKGROUND_COLOR[0], self.SCROLL_BACKGROUND_COLOR[1], 6, 8)
        sc_rect2 = Rect(0, 0, 6, self._sb_sprite[0].bitmap().height())
        self._sb_sprite[0].bitmap().stretch_blt(sc_rect2, self.windowskin(), sc_rect)
        self._sb_sprite[0].z = self.z() + self.SCROLL_BAR_Z
        self._sb_sprite[0].opacity = 0
        self._sb_sprite[0].visible = self.can_scroll_bar_visible_is()

    def can_scroll_bar_visible_is(self):
        if _ruby_truthy(self.row_max() <= self.page_row_max()):
            return False
        return True
    mog_sc_dispose = locals().get('dispose') or getattr(_base_Window_Selectable, 'dispose', None)

    def dispose(self):
        self.mog_sc_dispose()
        return self.dispose_scroll_bar()

    def dispose_scroll_bar(self):
        if _ruby_truthy(self._sb_sprite == None):
            return

        def _block_1440(sprite):
            sprite.bitmap().dispose()
            return sprite.dispose()
        return _RGSS.each(self._sb_sprite, _block_1440)
    mog_sc_update = locals().get('update') or getattr(_base_Window_Selectable, 'update', None)

    def update(self):
        self.mog_sc_update()
        return self.update_scroll_bar()

    def update_scroll_bar(self):
        if _ruby_truthy(self._scroll_bitmap == None):
            self.create_scroll_bar()
        if _ruby_truthy(self._sb_sprite == None):
            return
        if _ruby_truthy(self._sc_active != self.active()):
            self.refresh_scroll_bar()
        self._sb_sprite[0].y = self.y() + 8
        self._sb_sprite[1].y = self.scroll_bar_y()
        if _ruby_truthy(self._sb_sprite[1].y() > self._sb_row_max):
            self._sb_sprite[1].y = self._sb_row_max

        def _block_1441(sprite):
            sprite.x = self.x() + self._sb_sprite_px
            return self.update_sc_visible(sprite)
        return _RGSS.each(self._sb_sprite, _block_1441)

    def update_sc_visible(self, sprite):
        if _ruby_truthy(self.active()):
            sprite.opacity += 15
            if _ruby_truthy(not self.visible()):
                sprite.opacity = 0
        else:
            sprite.opacity -= 30
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle) or SceneManager.scene_is_is(Scene_Map)):
            sprite.opacity = 0

    def scroll_bar_y(self):
        return self.y() + self.SCROLL_BAR_POSITION[1] + self._row_range_y * self.row()
Window_Selectable = _reopen_class(Window_Selectable, _base_Window_Selectable)
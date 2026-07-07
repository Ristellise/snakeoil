# Transpiled by SnakeOil
_base_Scene_File = globals().get('Scene_File', Scene_MenuBase)

class Scene_File(_base_Scene_File):

    def start(self):
        super().start()
        self.create_help_window()
        self.create_savefile_viewport()
        self.create_savefile_windows()
        return self.init_selection()

    def terminate(self):
        super().terminate()
        self._savefile_viewport.dispose()

        def _block_1071(window):
            return window.dispose()
        return _RGSS.each(self._savefile_windows, _block_1071)

    def update(self):
        super().update()

        def _block_1072(window):
            return window.update()
        _RGSS.each(self._savefile_windows, _block_1072)
        return self.update_savefile_selection()

    def create_help_window(self):
        self._help_window = Window_Help(1)
        return self._help_window.set_text(self.help_window_text())

    def help_window_text(self):
        return RubyString('')

    def create_savefile_viewport(self):
        self._savefile_viewport = Viewport()
        self._savefile_viewport.rect().y = self._help_window.height()
        self._savefile_viewport.rect().height -= self._help_window.height()

    def create_savefile_windows(self):
        self._savefile_windows = Array(self.item_max(), lambda i: Window_SaveFile(self.savefile_height(), i))

        def _block_1073(window):
            window.viewport = self._savefile_viewport
        return _RGSS.each(self._savefile_windows, _block_1073)

    def init_selection(self):
        self._index = self.first_savefile_index()
        self._savefile_windows[self._index].selected = True
        self.top_index = self._index - self.visible_max() / 2
        return self.ensure_cursor_visible()

    def item_max(self):
        return DataManager.savefile_max()

    def visible_max(self):
        return 4

    def savefile_height(self):
        return self._savefile_viewport.rect().height() / self.visible_max()

    def first_savefile_index(self):
        return 0

    def index(self):
        return self._index

    def top_index(self):
        return self._savefile_viewport.oy() / self.savefile_height()

    def set_top_index(self, index):
        if _ruby_truthy(index < 0):
            index = 0
        if _ruby_truthy(index > self.item_max() - self.visible_max()):
            index = self.item_max() - self.visible_max()
        self._savefile_viewport.oy = index * self.savefile_height()

    def bottom_index(self):
        return self.top_index() + self.visible_max() - 1

    def set_bottom_index(self, index):
        self.top_index = index - (self.visible_max() - 1)

    def update_savefile_selection(self):
        if _ruby_truthy(Input.trigger_is('C')):
            return self.on_savefile_ok()
        if _ruby_truthy(Input.trigger_is('B')):
            return self.on_savefile_cancel()
        return self.update_cursor()

    def on_savefile_ok(self):
        pass

    def on_savefile_cancel(self):
        Sound.play_cancel()
        return self.return_scene()

    def update_cursor(self):
        last_index = self._index
        if _ruby_truthy(Input.repeat_is('DOWN')):
            self.cursor_down(Input.trigger_is('DOWN'))
        if _ruby_truthy(Input.repeat_is('UP')):
            self.cursor_up(Input.trigger_is('UP'))
        if _ruby_truthy(Input.trigger_is('R')):
            self.cursor_pagedown()
        if _ruby_truthy(Input.trigger_is('L')):
            self.cursor_pageup()
        if _ruby_truthy(self._index != last_index):
            Sound.play_cursor()
            self._savefile_windows[last_index].selected = False
            self._savefile_windows[self._index].selected = True

    def cursor_down(self, wrap):
        if _ruby_truthy(self._index < self.item_max() - 1 or wrap):
            self._index = (self._index + 1) % self.item_max()
        return self.ensure_cursor_visible()

    def cursor_up(self, wrap):
        if _ruby_truthy(self._index > 0 or wrap):
            self._index = (self._index - 1 + self.item_max()) % self.item_max()
        return self.ensure_cursor_visible()

    def cursor_pagedown(self):
        if _ruby_truthy(self.top_index() + self.visible_max() < self.item_max()):
            self.top_index += self.visible_max()
            self._index = Array([self._index + self.visible_max(), self.item_max() - 1]).min()

    def cursor_pageup(self):
        if _ruby_truthy(self.top_index() > 0):
            self.top_index -= self.visible_max()
            self._index = Array([self._index - self.visible_max(), 0]).max()

    def ensure_cursor_visible(self):
        if _ruby_truthy(self.index() < self.top_index()):
            self.top_index = self.index()
        if _ruby_truthy(self.index() > self.bottom_index()):
            self.bottom_index = self.index()
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
# Transpiled by SnakeOil
_base_Window_HorzCommand = globals().get('Window_HorzCommand', Window_Command)

class Window_HorzCommand(_base_Window_HorzCommand):

    def visible_line_number(self):
        return 1

    def col_max(self):
        return 4

    def spacing(self):
        return 8

    def contents_width(self):
        return (self.item_width() + self.spacing()) * self.item_max() - self.spacing()

    def contents_height(self):
        return self.item_height()

    def top_col(self):
        return self.ox() / (self.item_width() + self.spacing())

    def set_top_col(self, col):
        if _ruby_truthy(col < 0):
            col = 0
        if _ruby_truthy(col > self.col_max() - 1):
            col = self.col_max() - 1
        self.ox = col * (self.item_width() + self.spacing())

    def bottom_col(self):
        return self.top_col() + self.col_max() - 1

    def set_bottom_col(self, col):
        self.top_col = col - (self.col_max() - 1)

    def ensure_cursor_visible(self):
        if _ruby_truthy(self.index() < self.top_col()):
            self.top_col = self.index()
        if _ruby_truthy(self.index() > self.bottom_col()):
            self.bottom_col = self.index()

    def item_rect(self, index):
        rect = super().item_rect()
        rect.x = index * (self.item_width() + self.spacing())
        rect.y = 0
        return rect

    def alignment(self):
        return 1

    def cursor_down(self, wrap=False):
        pass

    def cursor_up(self, wrap=False):
        pass

    def cursor_pagedown(self):
        pass

    def cursor_pageup(self):
        pass
Window_HorzCommand = _reopen_class(Window_HorzCommand, _base_Window_HorzCommand)
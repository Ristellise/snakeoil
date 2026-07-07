# Transpiled by SnakeOil
_base_Window_Command = globals().get('Window_Command', Window_Selectable)

class Window_Command(_base_Window_Command):

    def __init__(self, x, y):
        self.clear_command_list()
        self.make_command_list()
        super().__init__(x, y, self.window_width(), self.window_height())
        self.refresh()
        self.select(0)
        self.activate()

    def window_width(self):
        return 160

    def window_height(self):
        return self.fitting_height(self.visible_line_number())

    def visible_line_number(self):
        return self.item_max()

    def item_max(self):
        return len(self._list)

    def clear_command_list(self):
        self._list = Array([])

    def make_command_list(self):
        pass

    def add_command(self, name, symbol, enabled=True, ext=None):
        return self._list.push(Hash({'name': name, 'symbol': symbol, 'enabled': enabled, 'ext': ext}))

    def command_name(self, index):
        return self._list[index]['name']

    def command_enabled_is(self, index):
        return self._list[index]['enabled']

    def current_data(self):
        self.index() >= 0
        return self._list[self.index()]

    def current_item_enabled_is(self):
        self.current_data()
        return self.current_data()['enabled']

    def current_symbol(self):
        self.current_data()
        return self.current_data()['symbol']

    def current_ext(self):
        self.current_data()
        return self.current_data()['ext']

    def select_symbol(self, symbol):

        def _block_1036(i):
            if _ruby_truthy(self._list[i]['symbol'] == symbol):
                return self.select(i)
        return self._list.each_index(_block_1036)

    def select_ext(self, ext):

        def _block_1037(i):
            if _ruby_truthy(self._list[i]['ext'] == ext):
                return self.select(i)
        return self._list.each_index(_block_1037)

    def draw_item(self, index):
        self.change_color(self.normal_color(), self.command_enabled_is(index))
        return self.draw_text(self.item_rect_for_text(index), self.command_name(index), self.alignment())

    def alignment(self):
        return 0

    def ok_enabled_is(self):
        return True

    def call_ok_handler(self):
        if _ruby_truthy(self.handle_is(self.current_symbol())):
            return self.call_handler(self.current_symbol())
        elif _ruby_truthy(self.handle_is('ok')):
            return super().call_ok_handler()
        else:
            return self.activate()

    def refresh(self):
        self.clear_command_list()
        self.make_command_list()
        self.create_contents()
        return super().refresh()
Window_Command = _reopen_class(Window_Command, _base_Window_Command)
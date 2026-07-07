# Transpiled by SnakeOil
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def __init__(self):
        super().__init__(0, 0, self.window_width(), self.window_height())
        self.z = 200
        self.openness = 0
        self.create_all_windows()
        self.create_back_bitmap()
        self.create_back_sprite()
        self.clear_instance_variables()

    def window_width(self):
        return Graphics.width()

    def window_height(self):
        return self.fitting_height(self.visible_line_number())

    def clear_instance_variables(self):
        self._fiber = None
        self._background = 0
        self._position = 2
        return self.clear_flags()

    def clear_flags(self):
        self._show_fast = False
        self._line_show_fast = False
        self._pause_skip = False

    def visible_line_number(self):
        return 4

    def dispose(self):
        super().dispose()
        self.dispose_all_windows()
        self.dispose_back_bitmap()
        return self.dispose_back_sprite()

    def update(self):
        super().update()
        self.update_all_windows()
        self.update_back_sprite()
        return self.update_fiber()

    def update_fiber(self):
        if _ruby_truthy(self._fiber):
            return self._fiber.resume()
        elif _ruby_truthy(g.game_message.busy_is() and (not g.game_message.scroll_mode())):
            self._fiber = Fiber()
            return self._fiber.resume()
        else:
            g.game_message.visible = False

    def create_all_windows(self):
        self._gold_window = Window_Gold()
        self._gold_window.x = Graphics.width() - self._gold_window.width()
        self._gold_window.y = 0
        self._gold_window.openness = 0
        self._choice_window = Window_ChoiceList(self)
        self._number_window = Window_NumberInput(self)
        self._item_window = Window_KeyItem(self)

    def create_back_bitmap(self):
        self._back_bitmap = Bitmap(self.width(), self.height())
        rect1 = Rect(0, 0, self.width(), 12)
        rect2 = Rect(0, 12, self.width(), self.height() - 24)
        rect3 = Rect(0, self.height() - 12, self.width(), 12)
        self._back_bitmap.gradient_fill_rect(rect1, self.back_color2(), self.back_color1(), True)
        self._back_bitmap.fill_rect(rect2, self.back_color1())
        return self._back_bitmap.gradient_fill_rect(rect3, self.back_color1(), self.back_color2(), True)

    def back_color1(self):
        if _ruby_truthy(g.game_switches[52] == True):
            return Color(0, 0, 0, 100)
        else:
            return Color(0, 0, 0, 160)

    def back_color2(self):
        return Color(0, 0, 0, 0)

    def create_back_sprite(self):
        self._back_sprite = Sprite()
        self._back_sprite.bitmap = self._back_bitmap
        self._back_sprite.visible = False
        self._back_sprite.z = self.z() - 1

    def dispose_all_windows(self):
        self._gold_window.dispose()
        self._choice_window.dispose()
        self._number_window.dispose()
        return self._item_window.dispose()

    def dispose_back_bitmap(self):
        return self._back_bitmap.dispose()

    def dispose_back_sprite(self):
        return self._back_sprite.dispose()

    def update_all_windows(self):
        self._gold_window.update()
        self._choice_window.update()
        self._number_window.update()
        return self._item_window.update()

    def update_back_sprite(self):
        self._back_sprite.visible = self._background == 1
        self._back_sprite.y = self.y()
        self._back_sprite.opacity = self.openness()
        return self._back_sprite.update()

    def fiber_main(self):
        g.game_message.visible = True
        self.update_background()
        self.update_placement()

        def _block_1052():
            if _ruby_truthy(g.game_message.has_text_is()):
                self.process_all_text()
            self.process_input()
            g.game_message.clear()
            self._gold_window.close()
            Fiber.yield_()
            if not _ruby_truthy(self.text_continue_is()):
                raise BreakFromBlock()
        loop(_block_1052)
        self.close_and_wait()
        g.game_message.visible = False
        self._fiber = None

    def update_background(self):
        self._background = g.game_message.background()
        self.opacity = 255 if _ruby_truthy(self._background == 0) else 0

    def update_placement(self):
        self._position = g.game_message.position()
        self.y = self._position * (Graphics.height() - self.height()) / 2
        self._gold_window.y = 0 if _ruby_truthy(self.y() > 0) else Graphics.height() - self._gold_window.height()

    def process_all_text(self):
        self.open_and_wait()
        text = self.convert_escape_characters(g.game_message.all_text())
        pos = Hash({})
        self.new_page(text, pos)
        while not _ruby_truthy(text.empty_is()):
            self.process_character(text.slice_bang(0, 1), text, pos)

    def process_input(self):
        if _ruby_truthy(g.game_message.choice_is()):
            return self.input_choice()
        elif _ruby_truthy(g.game_message.num_input_is()):
            return self.input_number()
        elif _ruby_truthy(g.game_message.item_choice_is()):
            return self.input_item()
        elif not _ruby_truthy(self._pause_skip):
            return self.input_pause()

    def open_and_wait(self):
        self.open()
        while not _ruby_truthy(self.open_is()):
            Fiber.yield_()

    def close_and_wait(self):
        self.close()
        while not _ruby_truthy(self.all_close_is()):
            Fiber.yield_()

    def all_close_is(self):
        return ((self.close_is() and self._choice_window.close_is()) and self._number_window.close_is()) and self._item_window.close_is()

    def text_continue_is(self):
        return g.game_message.has_text_is() and (not self.settings_changed_is())

    def settings_changed_is(self):
        return self._background != g.game_message.background() or self._position != g.game_message.position()

    def wait(self, duration):

        def _block_1053():
            return Fiber.yield_()
        return _RGSS.times(duration, _block_1053)

    def update_show_fast(self):
        if _ruby_truthy(Input.trigger_is('C')):
            self._show_fast = True

    def wait_for_one_character(self):
        self.update_show_fast()
        if not _ruby_truthy(self._show_fast or self._line_show_fast):
            return Fiber.yield_()

    def new_page(self, text, pos):
        self.contents().clear()
        self.draw_face(g.game_message.face_name(), g.game_message.face_index(), 0, 0)
        self.reset_font_settings()
        _aset(pos, 'x', self.new_line_x())
        _aset(pos, 'y', 0)
        _aset(pos, 'new_x', self.new_line_x())
        _aset(pos, 'height', self.calc_line_height(text))
        return self.clear_flags()

    def new_line_x(self):
        return g.game_message.face_name().empty_is()

    def process_normal_character(self, c, pos):
        super().process_normal_character(c, pos)
        return self.wait_for_one_character()

    def process_new_line(self, text, pos):
        self._line_show_fast = False
        super().process_new_line(text, pos)
        if _ruby_truthy(self.need_new_page_is(text, pos)):
            self.input_pause()
            return self.new_page(text, pos)

    def need_new_page_is(self, text, pos):
        return pos['y'] + pos['height'] > self.contents().height() and (not text.empty_is())

    def process_new_page(self, text, pos):
        text.slice_bang('^\\\\n')
        self.input_pause()
        return self.new_page(text, pos)

    def process_draw_icon(self, icon_index, pos):
        super().process_draw_icon(icon_index, pos)
        return self.wait_for_one_character()

    def process_escape_character(self, code, text, pos):
        if code.upcase() == RubyString('$'):
            return self._gold_window.open()
        elif code.upcase() == RubyString('.'):
            return self.wait(15)
        elif code.upcase() == RubyString('|'):
            return self.wait(60)
        elif code.upcase() == RubyString('!'):
            return self.input_pause()
        elif code.upcase() == RubyString('>'):
            self._line_show_fast = True
        elif code.upcase() == RubyString('<'):
            self._line_show_fast = False
        elif code.upcase() == RubyString('^'):
            self._pause_skip = True
        else:
            return super().process_escape_character(code, text, pos)

    def input_pause(self):
        self.pause = True
        self.wait(10)
        while not _ruby_truthy(Input.trigger_is('B') or Input.trigger_is('C')):
            Fiber.yield_()
        Input.update()
        self.pause = False

    def input_choice(self):
        self._choice_window.start()
        while _ruby_truthy(self._choice_window.active()):
            Fiber.yield_()

    def input_number(self):
        self._number_window.start()
        while _ruby_truthy(self._number_window.active()):
            Fiber.yield_()

    def input_item(self):
        self._item_window.start()
        while _ruby_truthy(self._item_window.active()):
            Fiber.yield_()
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
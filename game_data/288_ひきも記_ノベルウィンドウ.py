# Transpiled by SnakeOil
_base_TMNOVEL = globals().get('TMNOVEL', RubyObject)

class TMNOVEL(_base_TMNOVEL):
    SW_NOVEL = 72
    SW_FONT_BOLD = 73
    SW_FONT_ITALIC = 74
    VN_FONT = 66
    CHOICE_WINDOW_POS = 1
    FONTS = Array([RubyString('VL Gothic'), RubyString('ＭＳ 明朝')])
TMNOVEL = _reopen_class(TMNOVEL, _base_TMNOVEL)
_base_Window_Base = globals().get('Window_Base', RubyObject)

class Window_Base(_base_Window_Base):

    def novel_is(self):
        return g.game_switches[TMNOVEL.SW_NOVEL]

    def setup_novel_font(self):
        if _ruby_truthy(self.novel_is()):
            index = g.game_variables[TMNOVEL.VN_FONT]
            self.contents().font().name = Array([TMNOVEL.FONTS[index]]) + TMNOVEL.FONTS
            self.contents().font().bold = g.game_switches[TMNOVEL.SW_FONT_BOLD]
            self.contents().font().italic = g.game_switches[TMNOVEL.SW_FONT_ITALIC]
        else:
            self.contents().font().name = Font.default_name()
            self.contents().font().bold = Font.default_bold()
            self.contents().font().italic = Font.default_italic()
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_Novel = globals().get('Window_Novel', Window_Base)

class Window_Novel(_base_Window_Novel):

    def __init__(self):
        super().__init__(0, 0, Graphics.width(), Graphics.height())
        self.z = 300
        self.opacity = 0
        self.back_opacity = 0
        self.hide()
        self.deactivate()

    def update(self):
        super().update()
        self.visible = self.novel_is()
Window_Novel = _reopen_class(Window_Novel, _base_Window_Novel)
_base_Window_ChoiceList = globals().get('Window_ChoiceList', RubyObject)

class Window_ChoiceList(_base_Window_ChoiceList):
    attr_reader('branch')
    tmnovel_window_choicelist_reset_font_settings = locals().get('reset_font_settings') or getattr(_base_Window_ChoiceList, 'reset_font_settings', None)

    def reset_font_settings(self):
        self.tmnovel_window_choicelist_reset_font_settings()
        if _ruby_truthy(self.novel_is()):
            return self.setup_novel_font()
    tmnovel_window_choicelist_start = locals().get('start') or getattr(_base_Window_ChoiceList, 'start', None)

    def start(self):
        self.setup_novel_font()
        return self.tmnovel_window_choicelist_start()
    tmnovel_window_choicelist_call_ok_handler = locals().get('call_ok_handler') or getattr(_base_Window_ChoiceList, 'call_ok_handler', None)

    def call_ok_handler(self):
        self._branch = self.index()
        return self.tmnovel_window_choicelist_call_ok_handler()
    tmnovel_window_choicelist_call_cancel_handler = locals().get('call_cancel_handler') or getattr(_base_Window_ChoiceList, 'call_cancel_handler', None)

    def call_cancel_handler(self):
        self._branch = g.game_message.choice_cancel_type() - 1
        return self.tmnovel_window_choicelist_call_cancel_handler()
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)
_base_Window_Message = globals().get('Window_Message', RubyObject)

class Window_Message(_base_Window_Message):
    tmnovel_window_message_clear_instance_variables = locals().get('clear_instance_variables') or getattr(_base_Window_Message, 'clear_instance_variables', None)

    def clear_instance_variables(self):
        self.tmnovel_window_message_clear_instance_variables()
        self._novel_line_y = 0
    tmnovel_window_message_update = locals().get('update') or getattr(_base_Window_Message, 'update', None)

    def update(self):
        self.tmnovel_window_message_update()
        self.visible = not self.novel_is()
    tmnovel_window_message_create_all_windows = locals().get('create_all_windows') or getattr(_base_Window_Message, 'create_all_windows', None)

    def create_all_windows(self):
        self.tmnovel_window_message_create_all_windows()
        self._novel_window = Window_Novel()
    tmnovel_window_message_dispose_all_windows = locals().get('dispose_all_windows') or getattr(_base_Window_Message, 'dispose_all_windows', None)

    def dispose_all_windows(self):
        self.tmnovel_window_message_dispose_all_windows()
        return self._novel_window.dispose()
    tmnovel_window_message_update_all_windows = locals().get('update_all_windows') or getattr(_base_Window_Message, 'update_all_windows', None)

    def update_all_windows(self):
        self.tmnovel_window_message_update_all_windows()
        return self._novel_window.update()
    tmnovel_window_message_process_all_text = locals().get('process_all_text') or getattr(_base_Window_Message, 'process_all_text', None)

    def process_all_text(self):
        if _ruby_truthy(self.novel_is()):
            self._novel_window.setup_novel_font()
        return self.tmnovel_window_message_process_all_text()
    tmnovel_window_message_process_input = locals().get('process_input') or getattr(_base_Window_Message, 'process_input', None)

    def process_input(self):
        if _ruby_truthy((((self.novel_is() and (not g.game_message.choice_is())) and (not g.game_message.num_input_is())) and (not g.game_message.item_choice_is())) and self._novel_line_y == 0):
            return
        return self.tmnovel_window_message_process_input()
    tmnovel_window_message_open_and_wait = locals().get('open_and_wait') or getattr(_base_Window_Message, 'open_and_wait', None)

    def open_and_wait(self):
        if not _ruby_truthy(self.novel_is()):
            return self.tmnovel_window_message_open_and_wait()
    tmnovel_window_message_process_normal_character = locals().get('process_normal_character') or getattr(_base_Window_Message, 'process_normal_character', None)

    def process_normal_character(self, c, pos):
        if _ruby_truthy(self.novel_is()):
            _aset(pos, 'y', self._novel_line_y)
            self._novel_window.process_normal_character(c, pos)
            return self.wait_for_one_character()
        else:
            return self.tmnovel_window_message_process_normal_character(c, pos)
    tmnovel_window_message_process_new_line = locals().get('process_new_line') or getattr(_base_Window_Message, 'process_new_line', None)

    def process_new_line(self, text, pos):
        if _ruby_truthy(self.novel_is()):
            self._line_show_fast = False
            self._novel_line_y += pos['height']
            self._novel_window.process_new_line(text, pos)
            if _ruby_truthy(self.need_new_page_is(text, pos)):
                self.input_pause()
                self.new_page(text, pos)
                self._novel_line_y = 0
                return self._novel_window.contents().clear()
        else:
            return self.tmnovel_window_message_process_new_line(text, pos)
    tmnovel_window_message_need_new_page_is = locals().get('need_new_page_is') or getattr(_base_Window_Message, 'need_new_page_is', None)

    def need_new_page_is(self, text, pos):
        if _ruby_truthy(self.novel_is()):
            return self._novel_line_y + pos['height'] > self._novel_window.contents().height()
        else:
            return self.tmnovel_window_message_need_new_page_is(text, pos)
    tmnovel_window_message_process_escape_character = locals().get('process_escape_character') or getattr(_base_Window_Message, 'process_escape_character', None)

    def process_escape_character(self, code, text, pos):
        if _ruby_truthy(self.novel_is()):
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
            elif code.upcase() == RubyString('F'):
                self.new_page(text, pos)
                self._novel_line_y = 0
                return self._novel_window.contents().clear()
            else:
                return self._novel_window.process_escape_character(code, text, pos)
        else:
            return self.tmnovel_window_message_process_escape_character(code, text, pos)
    tmnovel_window_message_input_choice = locals().get('input_choice') or getattr(_base_Window_Message, 'input_choice', None)

    def input_choice(self):
        if _ruby_truthy(self.novel_is() and TMNOVEL.CHOICE_WINDOW_POS == 1):
            self.input_pause()
            self._choice_window.start()
            self._choice_window.x = 32
            if _ruby_truthy(self._novel_line_y + self._novel_window.standard_padding() + self._choice_window.height() > self._novel_window.contents().height()):
                self._novel_line_y = 0
                self._novel_window.contents().clear()
            self._choice_window.y = self._novel_line_y + self._novel_window.standard_padding()
            self._choice_window.opacity = 0
            self._choice_window.back_opacity = 0
            while _ruby_truthy(self._choice_window.active()):
                Fiber.yield_()

            def _block_1427(i):
                rect = self._choice_window.contents().rect()
                rect.height = self._choice_window.line_height()
                rect.y = i * rect.height()
                return self._novel_window.contents().blt(32, self._choice_window.y() + rect.y(), self._choice_window.contents(), rect, 255 if _ruby_truthy(i == self._choice_window.branch()) else 128)
            _RGSS.times(len(g.game_message.choices()), _block_1427)
            self._novel_line_y += self._choice_window.height()
        else:
            self._choice_window.opacity = 255
            self._choice_window.back_opacity = 192
            return self.tmnovel_window_message_input_choice()
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
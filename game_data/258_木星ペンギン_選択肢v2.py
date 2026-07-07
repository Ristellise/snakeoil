# Transpiled by SnakeOil
_base_WdTk = globals().get('WdTk', RubyObject)

class WdTk(_base_WdTk):
    _base_ChoiceEX = globals().get('ChoiceEX', RubyObject)

    class ChoiceEX(_base_ChoiceEX):
        RowMax = 12
        Store = True
        Help = RubyString('選択肢ヘルプ')
    ChoiceEX = _reopen_class(ChoiceEX, _base_ChoiceEX)
    try:
        _material = _material or Array([])
    except Exception:
        _material = Array([])
    _material << 'ChoiceEX'

    @_classmethod
    def include_is(self, sym):
        return self._material.include_is(sym)
WdTk = _reopen_class(WdTk, _base_WdTk)
_base_Game_Message = globals().get('Game_Message', RubyObject)

class Game_Message(_base_Game_Message):
    attr_accessor('choice_x')
    attr_accessor('choice_y')
    attr_accessor('choice_row_max')
    attr_accessor('choice_enables')
    attr_accessor('choice_help')
    _wdtk_choice_clear = locals().get('clear') or getattr(_base_Game_Message, 'clear', None)

    def clear(self):
        self._wdtk_choice_clear()
        self._choice_x = self._choice_y = None
        self._choice_row_max = WdTk.ChoiceEX.RowMax
        self._choice_enables = Array([])
        self._choice_help = Hash({})
Game_Message = _reopen_class(Game_Message, _base_Game_Message)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def setup_choices(self, params):
        result = Array([])
        self.add_choices(params, self._index, result)
        g.game_message.choice_enables = g.game_message.choices().collect()
        if not _ruby_truthy(g.game_message.choices().empty_is()):
            m = result.index(g.game_message.choice_cancel_type() - 1)
            g.game_message.choice_enables() << (not m or g.game_message.choice_enables()[m])
            result << g.game_message.choice_cancel_type() - 1
            g.game_message.choice_proc = Proc()

    def add_choices(self, params, i, result, d=0):

        def _block_1329(s, n):
            choice = s.dup()
            if _ruby_truthy(choice.slice_bang('\\\\s*if\\\\(([^\\\\)]+)\\\\)') and (not self.choice_eval(g.group_1))):
                raise NextFromBlock()
            g.game_message.choices() << choice
            return result << n + d
        params[0].each_with_index(_block_1329)
        if _ruby_truthy(params[1] == 5 or (params[1] > 0 and result.include_is(params[1] + d - 1))):
            g.game_message.choice_cancel_type = params[1] + d
        indent = self._list[i].indent()

        def _block_1330():
            i += 1
            if _ruby_truthy(self._list[i].indent() == indent):
                if self._list[i].code() == 402:
                    m = result.index(self._list[i].parameters()[0] + d)
                    if _ruby_truthy(m):
                        return self.get_help_texts(m, i + 1)
                elif self._list[i].code() == 404:
                    raise BreakFromBlock()
        loop(_block_1330)
        i += 1
        if _ruby_truthy(self._list[i].code() == 102):
            return self.add_choices(self._list[i].parameters(), i, result, d + 5)

    def choice_eval(self, formula):
        s, v = (g.game_switches, g.game_variables)
        try:
            Kernel.eval(formula)
        except Exception:
            msgbox(RubyString('以下の条件判定でエラーが出ました。'), formula)

    def get_help_texts(self, b, i):
        if _ruby_truthy(self._list[i].code() == 108 and self._list[i].parameters()[0] == WdTk.ChoiceEX.Help):
            _aset(g.game_message.choice_help(), b, Array([]))

            def _block_1331():
                i += 1
                if _ruby_truthy(self._list[i].code() != 408):
                    raise BreakFromBlock()
                return g.game_message.choice_help()[b] << self._list[i].parameters()[0]
            return loop(_block_1331)
    _wdtk_choice_command_108 = locals().get('command_108') or getattr(_base_Game_Interpreter, 'command_108', None)

    def command_108(self):
        self._wdtk_choice_command_108()

        def _block_1332(comment):
            if _ruby_truthy(RE_MATCH(comment, '選択肢位置\\\\((\\\\d+),\\\\s*(\\\\d+),?\\\\s*(\\\\d*)\\\\)')):
                g.game_message.choice_x = int(g.group_1)
                g.game_message.choice_y = int(g.group_2)
                g.game_message.choice_row_max = 99 if _ruby_truthy(g.group_3.empty_is()) else int(g.group_3)
        return _RGSS.each(self._comments, _block_1332)

    def command_404(self):
        if _ruby_truthy(self.next_event_code() == 102):
            if _ruby_truthy(self._branch.include_is(self._indent)):
                self._branch[self._indent] -= 5
            self._index += 1
            return self.command_skip()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_ChoiceList = globals().get('Window_ChoiceList', RubyObject)

class Window_ChoiceList(_base_Window_ChoiceList):

    def start(self):
        if not _ruby_truthy(self.close_is()):
            return
        last_choices = self._list.collect()
        self.update_placement()
        self.refresh()
        if not _ruby_truthy(WdTk.ChoiceEX.Store and last_choices == g.game_message.choices()):
            self.select(0)
        self.open()
        return self.activate()
    _wdtk_choice_update_placement = locals().get('update_placement') or getattr(_base_Window_ChoiceList, 'update_placement', None)

    def update_placement(self):
        self._wdtk_choice_update_placement()
        self.height = Array([self.height(), self.fitting_height(g.game_message.choice_row_max())]).min()
        if _ruby_truthy(self._message_window.y() >= Graphics.height() / 2):
            self.y = self._message_window.y() - self.height()
        else:
            self.y = self._message_window.y() + self._message_window.height()
        if _ruby_truthy(g.game_message.choice_x()):
            self.x = g.game_message.choice_x()
        if _ruby_truthy(g.game_message.choice_y()):
            self.y = g.game_message.choice_y()

    def make_command_list(self):

        def _block_1333(choice, i):
            return self.add_command(choice, 'choice', g.game_message.choice_enables()[i])
        return g.game_message.choices().each_with_index(_block_1333)
    _wdtk_choice_draw_item = locals().get('draw_item') or getattr(_base_Window_ChoiceList, 'draw_item', None)

    def draw_item(self, index):
        self._choice_enabled = self.command_enabled_is(index)
        return self._wdtk_choice_draw_item(index)

    def change_color(self, color, enabled=True):
        return super().change_color(color, enabled and self._choice_enabled)

    def process_cancel(self):
        if _ruby_truthy(g.game_message.choice_enables()[self.item_max()]):
            return super().process_cancel()
        else:
            return Sound.play_buzzer()

    def call_cancel_handler(self):
        g.game_message.choice_proc().call(self.item_max())
        return self.close()

    def close(self):
        if not _ruby_truthy(g.game_message.choice_help().empty_is()):
            self._message_window.on_show_fast()
        return super().close()

    def call_update_help(self):
        if _ruby_truthy(self.active() and (not g.game_message.choice_help().empty_is())):
            return self.update_help()

    def update_help(self):
        self._message_window.force_clear()
        if _ruby_truthy(g.game_message.choice_help().include_is(self.index())):
            return g.game_message.texts().replace(g.game_message.choice_help()[self.index()])
        else:
            return g.game_message.texts().clear()
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)
_base_Window_Message = globals().get('Window_Message', RubyObject)

class Window_Message(_base_Window_Message):

    def force_clear(self):
        self._gold_window.close()
        self._fiber = None
        self.close()
        if _ruby_truthy(WdTk.include_is('MesEff')):

            def _block_1334(sprite, params):
                if _ruby_truthy(params.empty_is()):
                    raise NextFromBlock()
                sprite.bitmap().clear()
                sprite.visible = False
                return params.clear()
            return _RGSS.each(self._character_sprites, _block_1334)

    def on_show_fast(self):
        self._show_fast = True
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
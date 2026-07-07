# Transpiled by SnakeOil
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):
    MAX_LINE = 4
    CHARPOP_HEIGHT = 40
    NAME_WINDOW_OFFSET_X = 0
    NAME_WINDOW_OFFSET_Y = -24
    NAME_WINDOW_OFFSET_WIDTH = 0
    NAME_WINDOW_OFFSET_HIGHT = 5
    MINAS_TWE_X_POS = 100
    MINAS_THREE_X_POS = 444
    POP_DIRECTION = False
    THINK_TAIL = 999
    SYSTEM_LINE = 1000
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def process_escape_hukidasi(self):
        g.now_escape = True
        return self.process_escape_hukidasi_default()
    process_escape_hukidasi_default = locals().get('process_escape') or getattr(_base_BattleManager, 'process_escape', None)
    process_escape = locals().get('process_escape_hukidasi') or getattr(_base_BattleManager, 'process_escape_hukidasi', None)
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('last_gain_material')
    attr_accessor('last_gain_holder')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    attr_reader('event')
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def new_page(self, text, pos):
        self.contents().clear()
        self.draw_face(g.game_message.face_name(), g.game_message.face_index(), 0, 0)
        self.reset_font_settings()
        _aset(pos, 'x', self.new_line_x())
        if _ruby_truthy(g.system_line != True and g.game_switches[self.SYSTEM_LINE] != True):
            _aset(pos, 'y', 0)
        elif _ruby_truthy(not g.game_party.in_battle() or g.svhuki):
            if _ruby_truthy(g.now_escape):
                _aset(pos, 'y', 0)
                g.now_escape = False
            else:
                _aset(pos, 'y', 0 - self.line_height())
        else:
            _aset(pos, 'y', 0)
        _aset(pos, 'new_x', self.new_line_x())
        _aset(pos, 'height', self.calc_line_height(text))
        return self.clear_flags()
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):
    attr_accessor('tail')
    xrxsv2_convert_escape_characters = locals().get('convert_escape_characters') or getattr(_base_Window_Message, 'convert_escape_characters', None)

    def convert_escape_characters(self, text):
        self._all_texts = Array([])
        str = text.gsub('\\\\\\\\')
        self._all_texts = str.split(RubyString(''))
        text = self.convert_escape_characters_easy(text)
        self.contents().font().size = Font.default_size()
        self.contents().font().bold = Font.default_italic()
        self.contents().font().italic = Font.default_bold()
        self.contents().font().shadow = Font.default_shadow()
        self._type_wait = 0
        self._line_widths = Array([])
        self._line_aligns = Array([])
        self.pop_character = None
        self._window_hold = text.gsub_bang('\\\\\\\\hold') != None
        self._info_mode = text.gsub_bang('\\\\\\\\info') != None
        if _ruby_truthy('\\\\\\\\_(.*?)\\\\x00'.match(self._text) != None):
            g.game_message.choice_start -= 1

            def _block_1351():
                return str(g.group_1)
            text.gsub_bang('\\\\\\\\_(.*?)\\\\x00', _block_1351)
        if _ruby_truthy(text.sub_bang('\\\\\\\\[Nn]ame\\\\[(.*?)\\\\]')):
            name = g.group_1
            bitmap = self._name_sprite.bitmap()
            w = Array([bitmap.text_size(name).width(), 1]).max() + self.NAME_WINDOW_OFFSET_WIDTH
            bitmap.dispose()
            self._name_sprite.bitmap = Bitmap(w, 32)
            bitmap = self._name_sprite.bitmap()
            bitmap.draw_text(0, 0, bitmap.width(), bitmap.height(), name)
            self._name_window.width = w + 16
            self._name_window.height = bitmap.height() + self.NAME_WINDOW_OFFSET_HIGHT
            self._name_window.create_contents()
            if _ruby_truthy(self._name_window.openness() == 0):
                self._name_window.open()
            if _ruby_truthy(self.visible()):
                self._name_window.visible = True
                self._name_sprite.visible = True
            else:
                self._name_window.visible = False
                self._name_sprite.visible = False
        else:
            self._name_window.visible = False
            self._name_sprite.visible = False
            self._name_sprite.bitmap().dispose()
            self._name_sprite.bitmap = Bitmap(32, 32)
        g.name = g.group_1
        if _ruby_truthy(text.sub_bang('\\\\\\\\[Ss]kin\\\\[(.*?)\\\\]')):
            skin = g.group_1
            self.windowskin = Cache.system(skin)
            self._name_window.windowskin = Cache.system(skin)
        if _ruby_truthy(text.sub_bang('\\\\\\\\[Tt]one\\\\[(\\\\-?\\\\d+),(\\\\-?\\\\d+),(\\\\-?\\\\d+),(\\\\-?\\\\d+)\\\\]')):
            g.game_system.window_tone().red = float(g.group_1)
            g.game_system.window_tone().green = float(g.group_2)
            g.game_system.window_tone().blue = float(g.group_3)
            g.game_system.window_tone().gray = float(g.group_4)
        if _ruby_truthy(text.gsub_bang('\\\\\\\\[Hh]\\\\[-1\\\\]')):
            self.pop_character = -1
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Hh]\\\\[([0-9]+)\\\\]')):
            self.pop_character = int(g.group_1)
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Hh]\\\\[(.*?)\\\\]')):
            self.pop_character = 0
            if _ruby_truthy(g.game_party.in_battle()):
                members = g.game_party.members() + g.game_troop.members()

                def _block_1352(member, index):
                    if _ruby_truthy(member.name() == g.group_1):
                        self.pop_character = index + 1
                        raise BreakFromBlock()
                members.each_with_index(_block_1352)
            else:
                members = g.game_map.events()

                def _block_1353(member, index):
                    if _ruby_truthy(member[1].event().name() == g.group_1):
                        self.pop_character = index + 1
                        raise BreakFromBlock()
                members.each_with_index(_block_1353)
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Hh]')):
            self.pop_character = 0
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Tt]\\\\[-1\\\\]')):
            self.tail_character = -1
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Tt]\\\\[-2\\\\]')):
            self.tail_character = -2
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Tt]\\\\[-3\\\\]')):
            self.tail_character = -3
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Tt]\\\\[([0-9]+)\\\\]')):
            self.tail_character = int(g.group_1)
        elif _ruby_truthy(text.gsub_bang('\\\\\\\\[Tt]')):
            self.tail_character = 0
        else:
            self.pop_character = None
        text = self.xrxsv2_convert_escape_characters(text)

        def _block_1354():
            pass
        text.gsub_bang('\\\\\\\\[Ss]\\\\[([0-9]+)\\\\]', _block_1354)

        def _block_1355():
            pass
        text.gsub_bang('\\\\\\\\[Oo]\\\\[([0-9]+)\\\\]', _block_1355)

        def _block_1356():
            pass
        text.gsub_bang('\\\\\\\\last_holder', _block_1356)

        def _block_1357():
            pass
        text.gsub_bang('\\\\\\\\last_material', _block_1357)

        def _block_1358():
            pass
        text.gsub_bang('\\\\\\\\B', _block_1358)

        def _block_1359():
            pass
        text.gsub_bang('\\\\\\\\D', _block_1359)
        rxs = Array([RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), '\\\\[([0-9]+)\\\\]', RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString(''), RubyString('')])
        lines = text.split(RubyString(''))
        self._lines_max = len(lines)
        for i in range(0, self._lines_max):
            line = lines[i]
            for rx in rxs:

                def _block_1360():
                    pass
                line.gsub_bang(rx, _block_1360)
            _aset(self._line_aligns, i, self.CENTER if _ruby_truthy(line.sub_bang('\\\\\\\\center')) else self.RIGHT if _ruby_truthy(line.sub_bang('\\\\\\\\right')) else self.AUTO)
            cx = self.text_width_no_escape(line, text)
            _aset(self._line_widths, i, cx)

        def _block_1361():
            pass
        text.gsub_bang('\\\\\\\\center', _block_1361)

        def _block_1362():
            pass
        text.gsub_bang('\\\\\\\\right', _block_1362)
        self.reszie_window_for_pop()
        self.del_tail()
        if _ruby_truthy('expression'):
            if _ruby_truthy(g.game_system.show_stand_picture() == True):
                g.mes_id = -1
        if _ruby_truthy(g.mes_id != None and (not g.game_party.in_battle() or g.svhuki)):
            skin = RubyString('Window')
            if _ruby_truthy(self._background == 0):
                self._tail = Sprite()
                self._tail.visible = False
                tale_pos = self.get_tale_pos()
                if _ruby_truthy(g.win_x != None):
                    if _ruby_truthy(g.win_x > 0):
                        self._tail.bitmap = Cache.system(skin + RubyString('-right'))
                        self._tail.x = tale_pos[0]
                        self._tail.y = tale_pos[1]
                        self._tail.z = self.z() + 1
                    elif _ruby_truthy(g.win_x < 0):
                        self._tail.bitmap = Cache.system(skin + RubyString('-left'))
                        self._tail.x = tale_pos[0]
                        self._tail.y = tale_pos[1]
                        self._tail.z = self.z() + 1
                    else:
                        self.create_tail_up_under()
                else:
                    self.create_tail_up_under()
                if _ruby_truthy(self._extra_sprites is None):
                    self._extra_sprites = Array([])
                if _ruby_truthy(self._tail != None):
                    self._extra_sprites.push(self._tail)
                self.update_tail()
        self.open_and_wait()
        return text

    def convert_escape_characters_easy(self, text):
        result = str(text).clone()

        def _block_1363():
            pass
        result.gsub_bang('\\\\\\\\[vV]\\\\[', _block_1363)

        def _block_1364():
            pass
        result.gsub_bang('\\\\\\\\[nN]\\\\[', _block_1364)

        def _block_1365():
            pass
        result.gsub_bang('\\\\\\\\[pP]\\\\[', _block_1365)

        def _block_1366():
            pass
        result.gsub_bang('\\\\\\\\[gG]', _block_1366)

        def _block_1367():
            return g.game_variables[int(g.group_1)]
        result.gsub_bang('\\\\eV\\\\[(\\\\d+)\\\\]', _block_1367)

        def _block_1368():
            return g.game_variables[int(g.group_1)]
        result.gsub_bang('\\\\eV\\\\[(\\\\d+)\\\\]', _block_1368)

        def _block_1369():
            return self.actor_name(int(g.group_1))
        result.gsub_bang('\\\\eN\\\\[(\\\\d+)\\\\]', _block_1369)

        def _block_1370():
            return self.party_member_name(int(g.group_1))
        result.gsub_bang('\\\\eP\\\\[(\\\\d+)\\\\]', _block_1370)

        def _block_1371():
            return Vocab.currency_unit()
        result.gsub_bang('\\\\eG', _block_1371)
        return result

    def text_width_no_escape(self, line, text_o):
        add = 5
        text = Marshal.load(Marshal.dump(text_o))

        def _block_1372():
            pass
        text.gsub_bang('\\\\ehold', _block_1372)

        def _block_1373():
            pass
        text.gsub_bang('\\\\einfo', _block_1373)
        if _ruby_truthy('\\\\\\\\_(.*?)\\\\x00'.match(self._text) != None):
            g.game_message.choice_start -= 1

            def _block_1374():
                pass
            text.gsub_bang('\\\\\\\\_(.*?)\\\\x00', _block_1374)

        def _block_1375():
            pass
        text.sub_bang('\\\\e[Nn]ame\\\\[(.*?)\\\\]', _block_1375)

        def _block_1376():
            pass
        text.gsub_bang('\\\\e[Hh]\\\\[-1\\\\]', _block_1376)

        def _block_1377():
            pass
        text.gsub_bang('\\\\e[Hh]\\\\[([0-9]+)\\\\]', _block_1377)

        def _block_1378():
            pass
        text.gsub_bang('\\\\e[Hh]', _block_1378)

        def _block_1379():
            pass
        text.gsub_bang('\\\\e[Tt]\\\\[-1\\\\]', _block_1379)

        def _block_1380():
            pass
        text.gsub_bang('\\\\e[Tt]\\\\[-2\\\\]', _block_1380)

        def _block_1381():
            pass
        text.gsub_bang('\\\\e[Tt]\\\\[-3\\\\]', _block_1381)

        def _block_1382():
            pass
        text.gsub_bang('\\\\e[Tt]\\\\[([0-9]+)\\\\]', _block_1382)

        def _block_1383():
            pass
        text.gsub_bang('\\\\e[Tt]', _block_1383)

        def _block_1384():
            pass
        text.gsub_bang('\\\\e[Ss]\\\\[([0-9]+)\\\\]', _block_1384)

        def _block_1385():
            pass
        text.gsub_bang('\\\\e[Oo]\\\\[([0-9]+)\\\\]', _block_1385)

        def _block_1386():
            pass
        text.gsub_bang('\\\\elast_holder', _block_1386)

        def _block_1387():
            pass
        text.gsub_bang('\\\\elast_material', _block_1387)

        def _block_1388():
            pass
        text.gsub_bang('\\\\eC\\\\[([0-9]+)\\\\]', _block_1388)

        def _block_1389():
            pass
        text.gsub_bang('\\\\eB', _block_1389)

        def _block_1390():
            pass
        text.gsub_bang('\\\\eD', _block_1390)
        if _ruby_truthy(RE_MATCH(text, '\\\\eI')):

            def _block_1391():
                if ((str := text.sub_bang('\\\\eI\\\\[(\\\\d+)\\\\]')), str is not None and str is not False)[1]:
                    add += 24
                else:
                    raise BreakFromBlock()
            loop(_block_1391)

        def _block_1392():
            pass
        text.sub_bang('\\\\ecenter', _block_1392)

        def _block_1393():
            pass
        text.sub_bang('\\\\eright', _block_1393)

        def _block_1394():
            pass
        text.gsub_bang('\\\\ecenter', _block_1394)

        def _block_1395():
            pass
        text.gsub_bang('\\\\eright', _block_1395)
        text = self.xrxsv2_convert_escape_characters(text)
        basic_width = self.text_size(text).width() + add
        esc = text.scan('\\\\e(\\\\S)')
        return basic_width - len(esc) * (len(self.contents().font()) - 4)

    def max_width(self):
        text_size = Array([])
        for i in range(0, len(self._all_texts)):
            text_size.push(self.text_width_no_escape(self._all_texts[i], self._all_texts[i]) + 20)
        return text_size.max()

    def create_tail_up_under(self):
        skin = RubyString('Window')
        tale_pos = self.get_tale_pos()
        if self._position == 0:
            self._tail.bitmap = Cache.system(skin + RubyString('-top'))
            self._tail.x = tale_pos[0]
            self._tail.y = tale_pos[1]
            self._tail.z = self.z() + 1
        elif self._position == 1:
            self._tail.dispose()
            self._tail = None
        elif self._position == 2:
            self._tail.bitmap = Cache.system(skin + RubyString('-under'))
            self._tail.x = tale_pos[0]
            self._tail.y = tale_pos[1]
            self._tail.z = self.z() + 1

    def process_all_text(self):
        text = self.convert_escape_characters(g.game_message.all_text())
        pos = Hash({})
        self.new_page(text, pos)
        while not _ruby_truthy(text.empty_is()):
            self.process_character(text.slice_bang(0, 1), text, pos)

    def update_message(self):
        self._wait_count = self._type_wait

        def _block_1396():
            c = self._text.slice_bang('.')
            if self.update_message_type(c) == 1:
                raise BreakFromBlock()
            elif self.update_message_type(c) == 2:
                raise NextFromBlock()
            if not _ruby_truthy(self._show_fast or self._line_show_fast):
                raise BreakFromBlock()
        return loop(_block_1396)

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
        elif code.upcase() == RubyString('O'):
            text.sub_bang('\\\\[([0-9]+)\\\\]', RubyString(''))
            self.contents().font().color().alpha = int(g.group_1)
        elif code.upcase() == RubyString('D'):
            self.contents().font().shadow ^= True
        else:
            return super().process_escape_character(code, text, pos)
    xrxsv2_new_page = locals().get('new_page') or getattr(_base_Window_Message, 'new_page', None)

    def new_page(self, text, pos):
        self.xrxsv2_new_page(text, pos)
        return self.update_charpop_window()
    xrxsv2_new_line_x = locals().get('new_line_x') or getattr(_base_Window_Message, 'new_line_x', None)

    def new_line(self):
        self.xrxsv2_new_line()
        return self.set_align()

    def set_align(self):
        w = int(self._line_widths[self._line_count])
        a = self._line_aligns[self._line_count]
        if isinstance(a, self.CENTER):
            self._contents_x = self._contents_x + (self.contents().width() - self._contents_x - w) / 2
        elif isinstance(a, self.RIGHT):
            self._contents_x = self.contents().width() - w

    def fiber_main(self):
        g.game_message.visible = True
        self.update_background()
        self.update_placement()

        def _block_1397():
            if _ruby_truthy(g.game_message.has_text_is()):
                self.process_all_text()
            self.process_input()
            g.game_message.clear()
            self._gold_window.close()
            self.process_hold()
            Fiber.yield_()
            if not _ruby_truthy(self.text_continue_is()):
                raise BreakFromBlock()
        loop(_block_1397)
        self.close_and_wait()
        g.game_message.visible = False
        self._fiber = None
    AUTO = 0
    LEFT = 1
    CENTER = 2
    RIGHT = 3
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    attr_reader('event_id')
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def update_cursor(self):
        if _ruby_truthy(self._index >= 0):
            x = 0 if _ruby_truthy(g.game_message.face_name().empty_is()) else 112
            y = (g.game_message.choice_start() + self._index) * WLH - 1
            w = self.contents().width() - x
            if _ruby_truthy(self.pop_character() != None):
                x += 28
                w -= 20
            return self.cursor_rect().set(x, y, w, WLH)
        else:
            return self.cursor_rect().empty()

    def get_character(self, parameter):
        if parameter == -1:
            return g.game_player
        elif parameter == 0:
            id = g.game_map.interpreter().event_id()
            events = g.game_map.events()
            return None if _ruby_truthy(events == None) else events[id]
        elif _ruby_truthy(g.game_party.in_battle() and g.svhuki):
            battle_chara = Array([None]) + g.game_party.members() + g.game_troop.members()
            return battle_chara[parameter]
        else:
            events = g.game_map.events()
            return None if _ruby_truthy(events == None) else events[parameter]

    def process_hold(self):
        if _ruby_truthy(self._window_hold):
            self._held_windows.push(Window_Copy(self))
            self._held_windows.push(Window_Copy(self._name_window))
            self._held_windows.push(Sprite_Copy(self._name_sprite))
            self._held_windows.push(Sprite_Copy(self._back_sprite))
            for sprite in self._extra_sprites:
                if _ruby_truthy(sprite.disposed_is()):
                    continue
                self._held_windows.push(Sprite_Copy(sprite))
            self._extra_sprites.clear()
            self.openness = 0
            self._back_sprite.visible = False
        else:

            def _block_1398(object):
                return object.dispose()
            _RGSS.each(self._held_windows, _block_1398)
            return self._held_windows.clear()

    def set_pop_character(self, character_id):
        self._pop_character = character_id

    def pop_character(self):
        return self._pop_character

    def reszie_window_for_pop(self):
        if _ruby_truthy(self.pop_character() != None):
            n = 0
            n += 0 if _ruby_truthy(g.game_message.face_name().empty_is()) else 122
            m = 0 if _ruby_truthy(g.game_message.face_name().empty_is()) else 96
            w = self._name_sprite.bitmap().width()
            self.width = self.max_width() + n
            self.height = Array([len(self._all_texts) * self.line_height(), m]).max() + 32
            if _ruby_truthy(g.system_line or g.game_switches[self.SYSTEM_LINE]):
                if _ruby_truthy(not g.game_party.in_battle() or g.svhuki):
                    self.height -= self.line_height()
            self.create_contents()
            return self.update_charpop_window()
        elif _ruby_truthy(self._info_mode):
            _aset(self._line_aligns, 0, self.CENTER)
            self.x = -8
            self.width = Graphics.width() + 16
            self.height = 56
            return self.create_contents()
        else:
            self.x = 0
            self.width = Graphics.width()
            self.height = self.MAX_LINE * self.line_height() + 32
            self.update_placement()
            return self.create_contents()
    xrxsv2_create_back_sprite = locals().get('create_back_sprite') or getattr(_base_Window_Message, 'create_back_sprite', None)

    def create_back_sprite(self):
        self.xrxsv2_create_back_sprite()
        self._back_sprite.zoom_x = 1.0 * Graphics.width() / self._back_sprite.bitmap().width()
        self._name_window = Window_Base(0, 0, 112, 36)
        self._name_window.visible = False
        self._name_sprite = Sprite()
        self._name_sprite.bitmap = Bitmap(32, 32)
        self._name_sprite.visible = False
        self.x = self.x()
        self.y = self.y()
        self.z = self.z()
        self._held_windows = Array([])
        self._extra_sprites = Array([])
    xrxsv2_dispose_back_sprite = locals().get('dispose_back_sprite') or getattr(_base_Window_Message, 'dispose_back_sprite', None)

    def dispose_back_sprite(self):
        self.xrxsv2_dispose_back_sprite()
        if _ruby_truthy(self._name_window != None):
            self._name_window.dispose()
        if _ruby_truthy(self._name_sprite != None):
            self._name_sprite.dispose()
        for window in self._held_windows:
            window.dispose()
    xrxsv2_update_back_sprite = locals().get('update_back_sprite') or getattr(_base_Window_Message, 'update_back_sprite', None)

    def update_back_sprite(self):
        self._name_window.update()
        self.xrxsv2_update_back_sprite()
        return self.update_charpop_window()

    def update_charpop_window(self):
        if _ruby_truthy(self.pop_character()):
            character = self.get_character(self.pop_character())
            if _ruby_truthy(character == None):
                return
            if _ruby_truthy('expression' and g.svhuki):
                chara_x = character.sv().x() / 100
                chara_y = character.sv().y() / 100
            else:
                chara_x = character.screen_x()
                chara_y = character.screen_y()
            n = self.width() / 2
            if _ruby_truthy(self._current_name != None):
                n = Array([n, self._name_skin.width() + 16]).max()
            w = self._name_sprite.bitmap().width()
            x = chara_x - Array([Array([n, w]).max(), self.width() - 32]).min()
            if _ruby_truthy(self.pop_character() == 0 and self.POP_DIRECTION):
                if _ruby_truthy(character.direction() == 2):
                    self._position = 0
                elif _ruby_truthy(character.direction() == 8):
                    self._position = 2
                elif True:
                    pass
            if self._position == 0:
                y = chara_y - self.CHARPOP_HEIGHT - self.height()
            else:
                y = chara_y + 16
            x_max = Graphics.width() - 4 - self.width()
            x_min = 4
            y_max = Graphics.height() - self.height()
            y_min = 4
            self.x = Array([Array([x, x_max]).min(), x_min]).max()
            self.y = Array([Array([y, y_max]).min(), y_min]).max()

    def set_x(self, n):
        super().set_x(n)
        if _ruby_truthy(self._name_window):
            if _ruby_truthy(g.name_right):
                self._name_window.x = n + self.width() - self._name_window.width() - self.NAME_WINDOW_OFFSET_X
                self._name_sprite.x = self._name_window.x() + 8 + self.NAME_WINDOW_OFFSET_WIDTH / 2
            else:
                self._name_window.x = n + self.NAME_WINDOW_OFFSET_X
                self._name_sprite.x = self._name_window.x() + 8 + self.NAME_WINDOW_OFFSET_WIDTH / 2

    def set_y(self, n):
        super().set_y(n)
        if _ruby_truthy(self._name_window):
            self._name_window.y = n + self.NAME_WINDOW_OFFSET_Y
            self._name_sprite.y = n + self.NAME_WINDOW_OFFSET_Y + 2 + self.NAME_WINDOW_OFFSET_HIGHT / 2

    def set_z(self, n):
        super().set_z(n)
        if _ruby_truthy(self._name_window):
            self._name_window.z = n + 11
            self._name_sprite.z = n + 12

    def fiber_main_namewin(self):
        self.fiber_main_namewin_default()
        self._name_window.openness = 0
        self._name_sprite.bitmap().clear()
        g.name = RubyString('')
    fiber_main_namewin_default = locals().get('fiber_main') or getattr(_base_Window_Message, 'fiber_main', None)
    fiber_main = locals().get('fiber_main_namewin') or getattr(_base_Window_Message, 'fiber_main_namewin', None)
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def reset_window(self):
        self._background = g.game_message.background()
        self._position = g.game_message.position()
        if _ruby_truthy(self._background == 0):
            self.opacity = 255
        else:
            self.opacity = 0
        if self._position == 0:
            self.y = 0
            self._gold_window.y = 360
        elif self._position == 1:
            self.y = (Graphics.height() - self.height()) / 2
            self._gold_window.y = 0
        elif self._position == 2:
            self.y = Graphics.height() - self.height()
            self._gold_window.y = 0
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_Copy = globals().get('Window_Copy', Window_Base)

class Window_Copy(_base_Window_Copy):

    def __init__(self, window):
        super().__init__(window.x(), window.y(), window.width(), window.height())
        if not _ruby_truthy(window.contents() is None):
            self.contents = window.contents().dup()
        self.opacity = window.opacity()
        self.back_opacity = window.back_opacity()
        self.z = window.z() - 3
        self.visible = window.visible()
Window_Copy = _reopen_class(Window_Copy, _base_Window_Copy)
_base_Sprite_Copy = globals().get('Sprite_Copy', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Copy(_base_Sprite_Copy):

    def __init__(self, sprite):
        super().__init__()
        if not _ruby_truthy(sprite.bitmap() is None):
            self.bitmap = sprite.bitmap().dup()
        self.opacity = sprite.opacity()
        self.x = sprite.x()
        self.y = sprite.y()
        self.z = sprite.z() - 3
        self.ox = sprite.ox()
        self.oy = sprite.oy()
        self.zoom_x = sprite.zoom_x()
        self.visible = sprite.visible()
Sprite_Copy = _reopen_class(Sprite_Copy, _base_Sprite_Copy)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):
    parashelf_update_all_windows = locals().get('update_all_windows') or getattr(_base_Window_Message, 'update_all_windows', None)

    def update_all_windows(self):
        self.parashelf_update_all_windows()
        return self.update_tail()

    def close(self):
        super().close()
        self.del_tail()
        if _ruby_truthy(self._name_window != None):
            return self._name_window.close()
    parashelf_update_back_sprite = locals().get('update_back_sprite') or getattr(_base_Window_Message, 'update_back_sprite', None)

    def update_back_sprite(self):
        self.parashelf_update_back_sprite()
        return self.update_tail()

    def update_tail(self):
        if _ruby_truthy(g.mes_id != None and self._tail != None):
            tale_pos = self.get_tale_pos()
            self._tail.x = tale_pos[0]
            self._tail.y = tale_pos[1]
            return self.update_tail_bitmap()

    def update_tail_bitmap(self):
        skin = RubyString('Window')
        if _ruby_truthy(g.game_switches[self.THINK_TAIL]):
            skin = RubyString('Think')
        if _ruby_truthy(g.win_x != None):
            if _ruby_truthy(g.win_x > 0):
                self._tail.bitmap = Cache.system(skin + RubyString('-right'))
            elif _ruby_truthy(g.win_x < 0):
                self._tail.bitmap = Cache.system(skin + RubyString('-left'))
            elif self._position == 0:
                self._tail.bitmap = Cache.system(skin + RubyString('-top'))
            elif self._position == 2:
                self._tail.bitmap = Cache.system(skin + RubyString('-under'))
        elif self._position == 0:
            self._tail.bitmap = Cache.system(skin + RubyString('-top'))
        elif self._position == 2:
            self._tail.bitmap = Cache.system(skin + RubyString('-under'))
        if _ruby_truthy(self.visible() == True):
            self._tail.visible = self.openness() == 255
        else:
            self._tail.visible = False

    def get_tale_pos(self):
        if _ruby_truthy('expression'):
            if _ruby_truthy(g.game_system.show_stand_picture()):
                pos = self.get_tale_pos_stand_pic()
            else:
                pos = self.get_tale_pos_normal()
        else:
            pos = self.get_tale_pos_normal()
        return pos

    def get_tale_pos_stand_pic(self):
        if _ruby_truthy(g.game_message.face_name() != RubyString('') and self._tail != None):
            target_name = g.game_message.face_name() + RubyString('_') + str(g.game_message.face_index())
            name = A1_System.StandPicture.NAME_CHANGE[target_name]
            if _ruby_truthy(name != None):
                chara = name[0]
            if _ruby_truthy(self._stand_pic[chara] != None):
                x = self._stand_pic[chara].pic_sprite().x() + self._stand_pic[chara].pic_sprite().width() / 2
                y = self.get_tale_pos_normal_updown()
                self.update_tail_bitmap()
            else:
                return self.get_tale_pos_normal()
        else:
            return self.get_tale_pos_normal()
        return Array([x, y])

    def get_tale_pos_normal(self):
        if _ruby_truthy(g.mes_id == -2):
            if _ruby_truthy(g.win_x != None):
                if _ruby_truthy(g.win_x > 0):
                    x = g.win_x - self._tail.width() / 2
                    y = self.y() + self.height() / 2 - self._tail.height() / 2
                elif _ruby_truthy(g.win_x < 0):
                    x = self.width() - self._tail.width() / 2
                    y = self.y() + self.height() / 2 - self._tail.height() / 2
                else:
                    x = self.MINAS_TWE_X_POS
                    y = self.get_tale_pos_normal_updown()
            else:
                x = self.MINAS_TWE_X_POS
                y = self.get_tale_pos_normal_updown()
        elif _ruby_truthy(g.mes_id <= -3):
            if _ruby_truthy(g.win_x != None):
                if _ruby_truthy(g.win_x > 0):
                    x = g.win_x - self._tail.width() / 2
                    y = self.y() + self.height() / 2
                elif _ruby_truthy(g.win_x < 0):
                    x = self.width() - self._tail.width() / 2
                    y = self.y() + self.height() / 2
                else:
                    x = self.MINAS_THREE_X_POS
                    y = self.get_tale_pos_normal_updown()
            else:
                x = self.MINAS_THREE_X_POS
                y = self.get_tale_pos_normal_updown()
        else:
            character = self.get_character(g.mes_id)
            if _ruby_truthy('expression' and g.svhuki):
                if _ruby_truthy(g.sv_camera.mirror()):
                    chara_x = character.sv().x() / 100 - g.sv_camera.x()
                else:
                    chara_x = character.sv().x() / 100 - g.sv_camera.x() * 2
                chara_y = character.sv().y() / 100 - g.sv_camera.y()
            else:
                chara_x = character.screen_x()
                chara_y = character.screen_y()
            x = Array([Array([chara_x - 16, self.x()]).max(), self.x() + self.width() - 32]).min()
            if _ruby_truthy(g.win_x != None):
                if _ruby_truthy(g.win_x > 0):
                    x = g.win_x - self._tail.width() / 2
                    y = chara_y
                elif _ruby_truthy(g.win_x < 0):
                    x = self.width()
                    y = chara_y
                else:
                    y = self.get_tale_pos_normal_updown()
            else:
                y = self.get_tale_pos_normal_updown()
        return Array([x, y])

    def get_tale_pos_normal_updown(self):
        if self._position == 0:
            y = self.y() + self.height() - self._tail.height() / 2
        else:
            y = self.y() - self._tail.height() / 2
        return y

    def del_tail(self):
        if _ruby_truthy(self._tail != None):
            self._tail.dispose()
            self._tail = None
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def set_pop_character(self, character_id):
        self._pop_character = character_id
        g.mes_id = character_id

    def set_tail_character(self, character_id):
        g.mes_id = character_id
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_ChoiceList = globals().get('Window_ChoiceList', Window_Command)

class Window_ChoiceList(_base_Window_ChoiceList):

    def update_placement_hukidasi(self):
        self.update_placement_hukidasi_default()
        if _ruby_truthy(self.y() + self.height() > Graphics.height()):
            self.y -= self.height() + self.y() - Graphics.height()
            self.z += 100
    update_placement_hukidasi_default = locals().get('update_placement') or getattr(_base_Window_ChoiceList, 'update_placement', None)
    update_placement = locals().get('update_placement_hukidasi') or getattr(_base_Window_ChoiceList, 'update_placement_hukidasi', None)
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def update_winoff(self):
        if not _ruby_truthy(g.game_party.in_battle()):
            if _ruby_truthy(Input.trigger_is(Input.L)):
                if _ruby_truthy(self.visible() == True):
                    self.visible = False
                    if _ruby_truthy(self._back_sprite != None and self._background == 1):
                        self._background = 777
                    if _ruby_truthy(self._tail != None):
                        self._tail.visible = False
                else:
                    self.visible = True
                    if _ruby_truthy(self._back_sprite != None and self._background == 777):
                        self._background = 1
                if _ruby_truthy(self._name_window != None):
                    if _ruby_truthy((self._name_window.visible() == False and g.name != None) and g.name != RubyString('')):
                        self._name_window.visible = True
                        self._name_sprite.visible = True
                    else:
                        self._name_window.visible = False
                        self._name_sprite.visible = False
            elif _ruby_truthy(Input.trigger_is(Input.C) or Input.trigger_is(Input.B)):
                if _ruby_truthy(self.visible() == False):
                    self.visible = True
                    if not _ruby_truthy(self._back_sprite):
                        self._back_sprite.visible = True
                if _ruby_truthy(self._tail != None and self._tail.visible() == False):
                    self._tail.visible = True
                if _ruby_truthy(self._name_window != None and g.name != None):
                    if _ruby_truthy(g.name != RubyString('')):
                        self._name_window.visible = True
                        self._name_sprite.visible = True
            elif True:
                pass
        return self.update_winoff_default()
    update_winoff_default = locals().get('update') or getattr(_base_Window_Message, 'update', None)
    update = locals().get('update_winoff') or getattr(_base_Window_Message, 'update_winoff', None)
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def update_placement_position(self):
        self.update_placement_position_default()
        if _ruby_truthy(g.win_x != None):
            if _ruby_truthy(g.win_x > 0):
                self.x = g.win_x
                self.width -= g.win_x
            else:
                self.x = 0
                self.width += g.win_x
        if _ruby_truthy(g.win_y != None):
            self.y = g.win_y
        if _ruby_truthy(((self.y() == 0 and self._position == 0) and self._name_window != None) and g.name != None):
            self.y += -self.NAME_WINDOW_OFFSET_Y
    alias_method('update_placement_position_default', 'update_placement')
    alias_method('update_placement', 'update_placement_position')
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_SceneManager = globals().get('SceneManager', RubyObject)

class SceneManager(_base_SceneManager):

    @_classmethod
    def call_sceman_hukidasi(self, scene_class):
        if _ruby_truthy('expression'):
            if _ruby_truthy(self.scene().message_window().tail() != None):
                self.scene().message_window().del_tail()
            g.name = RubyString('')
        self._stack.push(self._scene)
        self._scene = scene_class()
    call_sceman_hukidasi_default = locals().get('call') or getattr(_base_SceneManager, 'call', None)
    call = locals().get('call_sceman_hukidasi') or getattr(_base_SceneManager, 'call_sceman_hukidasi', None)
SceneManager = _reopen_class(SceneManager, _base_SceneManager)
_base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Map(_base_Scene_Map):
    attr_accessor('message_window')

    def perform_battle_transition_hukidasi(self):
        self._message_window.del_tail()
        return self.perform_battle_transition_hukidasi_default()
    alias_method('perform_battle_transition_hukidasi_default', 'perform_battle_transition')
    alias_method('perform_battle_transition', 'perform_battle_transition_hukidasi')
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Window_ChoiceList = globals().get('Window_ChoiceList', Window_Command)

class Window_ChoiceList(_base_Window_ChoiceList):

    def __init__(self, message_window):
        self._message_window = message_window
        super().__init__(0, 0)
        self.openness = 0
        self.z = 205

    def update_placement(self):
        if _ruby_truthy(g.game_player.direction() == 2):
            self.width = Array([self.max_choice_width() + 12, 96]).max() + self.padding() * 2
            self.width = Array([self.width(), Graphics.width()]).min()
            self.height = self.fitting_height(len(g.game_message.choices()))
            self.x = Graphics.width() / 2 - self.width() / 2
            self.y = Graphics.height() / 2 - self.height() / 2
        else:
            self.width = Array([self.max_choice_width() + 12, 96]).max() + self.padding() * 2
            self.width = Array([self.width(), Graphics.width()]).min()
            self.height = self.fitting_height(len(g.game_message.choices()))
            self.x = Graphics.width() / 2 - self.width() / 2
            self.y = Graphics.height() / 2 - self.height() / 2 + 15
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)
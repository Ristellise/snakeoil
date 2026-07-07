# Transpiled by SnakeOil
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        if _ruby_truthy(g.game_switches[156] == True):
            self.windowskin = Cache.system(RubyString('Window2'))
        else:
            self.windowskin = Cache.system(RubyString('Window'))
        self.update_padding()
        self.update_tone()
        self.create_contents()
        self._opening = self._closing = False

    def dispose(self):
        if not _ruby_truthy(self.disposed_is()):
            self.contents().dispose()
        return super().dispose()

    def line_height(self):
        return 24

    def standard_padding(self):
        return 12

    def update_padding(self):
        self.padding = self.standard_padding()

    def contents_width(self):
        return self.width() - self.standard_padding() * 2

    def contents_height(self):
        return self.height() - self.standard_padding() * 2

    def fitting_height(self, line_number):
        return line_number * self.line_height() + self.standard_padding() * 2

    def update_tone(self):
        return self.tone().set(g.game_system.window_tone())

    def create_contents(self):
        self.contents().dispose()
        if _ruby_truthy(self.contents_width() > 0 and self.contents_height() > 0):
            self.contents = Bitmap(self.contents_width(), self.contents_height())
        else:
            self.contents = Bitmap(1, 1)

    def update(self):
        super().update()
        self.update_tone()
        if _ruby_truthy(self._opening):
            self.update_open()
        if _ruby_truthy(self._closing):
            return self.update_close()

    def update_open(self):
        self.openness += 48
        if _ruby_truthy(self.open_is()):
            self._opening = False

    def update_close(self):
        self.openness -= 48
        if _ruby_truthy(self.close_is()):
            self._closing = False

    def open(self):
        if not _ruby_truthy(self.open_is()):
            self._opening = True
        self._closing = False
        return self

    def close(self):
        if not _ruby_truthy(self.close_is()):
            self._closing = True
        self._opening = False
        return self

    def show(self):
        self.visible = True
        return self

    def hide(self):
        self.visible = False
        return self

    def activate(self):
        self.active = True
        return self

    def deactivate(self):
        self.active = False
        return self

    def text_color(self, n):
        return self.windowskin().get_pixel(64 + n % 8 * 8, 96 + n / 8 * 8)

    def normal_color(self):
        return self.text_color(0)

    def system_color(self):
        return self.text_color(16)

    def crisis_color(self):
        return self.text_color(17)

    def knockout_color(self):
        return self.text_color(18)

    def gauge_back_color(self):
        return self.text_color(19)

    def hp_gauge_color1(self):
        return self.text_color(20)

    def hp_gauge_color2(self):
        return self.text_color(21)

    def mp_gauge_color1(self):
        return self.text_color(22)

    def mp_gauge_color2(self):
        return self.text_color(23)

    def mp_cost_color(self):
        return self.text_color(14)

    def power_up_color(self):
        return self.text_color(24)

    def power_down_color(self):
        return self.text_color(25)

    def tp_gauge_color1(self):
        return self.text_color(28)

    def tp_gauge_color2(self):
        return self.text_color(29)

    def tp_cost_color(self):
        return self.text_color(29)

    def pending_color(self):
        return self.windowskin().get_pixel(80, 80)

    def translucent_alpha(self):
        return 160

    def change_color(self, color, enabled=True):
        self.contents().font().color().set(color)
        if not _ruby_truthy(enabled):
            self.contents().font().color().alpha = self.translucent_alpha()

    def draw_text(self, *args):
        return self.contents().draw_text(*args)

    def text_size(self, str):
        return self.contents().text_size(str)

    def draw_text_ex(self, x, y, text):
        self.reset_font_settings()
        text = self.convert_escape_characters(text)
        pos = Hash({'x': x, 'y': y, 'new_x': x, 'height': self.calc_line_height(text)})
        while not _ruby_truthy(text.empty_is()):
            self.process_character(text.slice_bang(0, 1), text, pos)

    def reset_font_settings(self):
        self.change_color(self.normal_color())
        self.contents().font().size = Font.default_size()
        self.contents().font().bold = False
        self.contents().font().italic = False

    def convert_escape_characters(self, text):
        result = str(text).clone()

        def _block_1026():
            pass
        result.gsub_bang('\\\\\\\\', _block_1026)

        def _block_1027():
            pass
        result.gsub_bang('\\\\e\\\\e', _block_1027)

        def _block_1028():
            return g.game_variables[int(g.group_1)]
        result.gsub_bang('\\\\eV\\\\[(\\\\d+)\\\\]', _block_1028)

        def _block_1029():
            return g.game_variables[int(g.group_1)]
        result.gsub_bang('\\\\eV\\\\[(\\\\d+)\\\\]', _block_1029)

        def _block_1030():
            return self.actor_name(int(g.group_1))
        result.gsub_bang('\\\\eN\\\\[(\\\\d+)\\\\]', _block_1030)

        def _block_1031():
            return self.party_member_name(int(g.group_1))
        result.gsub_bang('\\\\eP\\\\[(\\\\d+)\\\\]', _block_1031)

        def _block_1032():
            return Vocab.currency_unit()
        result.gsub_bang('\\\\eG', _block_1032)
        return result

    def actor_name(self, n):
        actor = g.game_actors[n] if _ruby_truthy(n >= 1) else None
        actor
        return actor.name()

    def party_member_name(self, n):
        actor = g.game_party.members()[n - 1] if _ruby_truthy(n >= 1) else None
        actor
        return actor.name()

    def process_character(self, c, text, pos):
        if c == RubyString(''):
            return self.process_new_line(text, pos)
        elif c == RubyString(''):
            return self.process_new_page(text, pos)
        elif c == RubyString(''):
            return self.process_escape_character(self.obtain_escape_code(text), text, pos)
        else:
            return self.process_normal_character(c, pos)

    def process_normal_character(self, c, pos):
        text_width = self.text_size(c).width()
        self.draw_text(pos['x'], pos['y'], text_width * 2, pos['height'], c)
        pos['x'] += text_width

    def process_new_line(self, text, pos):
        _aset(pos, 'x', pos['new_x'])
        pos['y'] += pos['height']
        return _aset(pos, 'height', self.calc_line_height(text))

    def process_new_page(self, text, pos):
        pass

    def obtain_escape_code(self, text):
        return text.slice_bang('^[\\\\$\\\\.\\\\|\\\\^!><\\\\{\\\\}\\\\\\\\]|^[A-Z]+')

    def obtain_escape_param(self, text):
        return _rescue(lambda: int(text.slice_bang('^\\\\[\\\\d+\\\\]')['\\\\d+']), 0)

    def process_escape_character(self, code, text, pos):
        if code.upcase() == RubyString('C'):
            return self.change_color(self.text_color(self.obtain_escape_param(text)))
        elif code.upcase() == RubyString('I'):
            return self.process_draw_icon(self.obtain_escape_param(text), pos)
        elif code.upcase() == RubyString('{'):
            return self.make_font_bigger()
        elif code.upcase() == RubyString('}'):
            return self.make_font_smaller()

    def process_draw_icon(self, icon_index, pos):
        self.draw_icon(icon_index, pos['x'], pos['y'])
        pos['x'] += 24

    def make_font_bigger(self):
        if _ruby_truthy(len(self.contents().font()) <= 64):
            self.contents().font().size += 8

    def make_font_smaller(self):
        if _ruby_truthy(len(self.contents().font()) >= 16):
            self.contents().font().size -= 8

    def calc_line_height(self, text, restore_font_size=True):
        result = Array([self.line_height(), len(self.contents().font())]).max()
        last_font_size = len(self.contents().font())

        def _block_1033(esc):
            if _ruby_truthy(esc == RubyString('{')):
                self.make_font_bigger()
            if _ruby_truthy(esc == RubyString('}')):
                self.make_font_smaller()
            result = Array([result, len(self.contents().font())]).max()
        _RGSS.each(text.slice('^.*$').scan('\\\\e[\\\\{\\\\}]'), _block_1033)
        if _ruby_truthy(restore_font_size):
            self.contents().font().size = last_font_size
        return result

    def draw_gauge(self, x, y, width, rate, color1, color2):
        fill_w = int(width * rate)
        gauge_y = y + self.line_height() - 8
        self.contents().fill_rect(x, gauge_y, width, 6, self.gauge_back_color())
        return self.contents().gradient_fill_rect(x, gauge_y, fill_w, 6, color1, color2)

    def draw_icon(self, icon_index, x, y, enabled=True):
        bitmap = Cache.system(RubyString('Iconset'))
        rect = Rect(icon_index % 16 * 24, icon_index / 16 * 24, 24, 24)
        return self.contents().blt(x, y, bitmap, rect, 255 if _ruby_truthy(enabled) else self.translucent_alpha())

    def draw_face(self, face_name, face_index, x, y, enabled=True):
        bitmap = Cache.face(face_name)
        rect = Rect(face_index % 4 * 96, face_index / 4 * 96, 96, 96)
        self.contents().blt(x, y, bitmap, rect, 255 if _ruby_truthy(enabled) else self.translucent_alpha())
        return bitmap.dispose()

    def draw_character(self, character_name, character_index, x, y):
        if not _ruby_truthy(character_name):
            return
        bitmap = Cache.character(character_name)
        sign = character_name['^[\\\\!\\\\$].']
        if _ruby_truthy(sign and sign.include_is(RubyString('$'))):
            cw = bitmap.width() / 3
            ch = bitmap.height() / 4
        else:
            cw = bitmap.width() / 12
            ch = bitmap.height() / 8
        n = character_index
        src_rect = Rect((n % 4 * 3 + 1) * cw, n / 4 * 4 * ch, cw, ch)
        return self.contents().blt(x - cw / 2, y - ch, bitmap, src_rect)

    def hp_color(self, actor):
        if _ruby_truthy(actor.hp() == 0):
            return self.knockout_color()
        if _ruby_truthy(actor.hp() < actor.mhp() / 4):
            return self.crisis_color()
        return self.normal_color()

    def mp_color(self, actor):
        if _ruby_truthy(actor.mp() < actor.mmp() / 4):
            return self.crisis_color()
        return self.normal_color()

    def tp_color(self, actor):
        return self.normal_color()

    def draw_actor_graphic(self, actor, x, y):
        return self.draw_character(actor.character_name(), actor.character_index(), x, y)

    def draw_actor_face(self, actor, x, y, enabled=True):
        return self.draw_face(actor.face_name(), actor.face_index(), x, y, enabled)

    def draw_actor_name(self, actor, x, y, width=112):
        self.change_color(self.hp_color(actor))
        return self.draw_text(x, y, width, self.line_height(), actor.name())

    def draw_actor_class(self, actor, x, y, width=112):
        self.change_color(self.normal_color())
        return self.draw_text(x, y, width, self.line_height(), actor.class_().name())

    def draw_actor_nickname(self, actor, x, y, width=180):
        self.change_color(self.normal_color())
        return self.draw_text(x, y, width, self.line_height(), actor.nickname())

    def draw_actor_level(self, actor, x, y):
        self.change_color(self.system_color())
        self.draw_text(x, y, 32, self.line_height(), Vocab.level_a())
        self.change_color(self.normal_color())
        return self.draw_text(x + 32, y, 24, self.line_height(), actor.level(), 2)

    def draw_actor_icons(self, actor, x, y, width=96):
        icons = (actor.state_icons() + actor.buff_icons())[0, width / 24]

        def _block_1034(n, i):
            return self.draw_icon(n, x + 24 * i, y)
        return icons.each_with_index(_block_1034)

    def draw_current_and_max_values(self, x, y, width, current, max, color1, color2):
        self.change_color(color1)
        xr = x + width
        if _ruby_truthy(width < 96):
            return self.draw_text(xr - 40, y, 42, self.line_height(), current, 2)
        else:
            self.draw_text(xr - 92, y, 42, self.line_height(), current, 2)
            self.change_color(color2)
            self.draw_text(xr - 52, y, 12, self.line_height(), RubyString('/'), 2)
            return self.draw_text(xr - 42, y, 42, self.line_height(), max, 2)

    def draw_actor_hp(self, actor, x, y, width=124):
        self.draw_gauge(x, y, width, actor.hp_rate(), self.hp_gauge_color1(), self.hp_gauge_color2())
        self.change_color(self.system_color())
        self.draw_text(x, y, 30, self.line_height(), Vocab.hp_a())
        return self.draw_current_and_max_values(x, y, width, actor.hp(), actor.mhp(), self.hp_color(actor), self.normal_color())

    def draw_actor_mp(self, actor, x, y, width=124):
        self.draw_gauge(x, y, width, actor.mp_rate(), self.mp_gauge_color1(), self.mp_gauge_color2())
        self.change_color(self.system_color())
        self.draw_text(x, y, 30, self.line_height(), Vocab.mp_a())
        return self.draw_current_and_max_values(x, y, width, actor.mp(), actor.mmp(), self.mp_color(actor), self.normal_color())

    def draw_actor_tp(self, actor, x, y, width=124):
        self.draw_gauge(x, y, width, actor.tp_rate(), self.tp_gauge_color1(), self.tp_gauge_color2())
        self.change_color(self.system_color())
        self.draw_text(x, y, 30, self.line_height(), Vocab.tp_a())
        self.change_color(self.tp_color(actor))
        return self.draw_text(x + width - 42, y, 42, self.line_height(), int(actor.tp()), 2)

    def draw_actor_simple_status(self, actor, x, y):
        self.draw_actor_name(actor, x, y)
        self.draw_actor_level(actor, x, y + self.line_height() * 1)
        self.draw_actor_icons(actor, x, y + self.line_height() * 2)
        self.draw_actor_class(actor, x + 120, y)
        self.draw_actor_hp(actor, x + 120, y + self.line_height() * 1)
        return self.draw_actor_mp(actor, x + 120, y + self.line_height() * 2)

    def draw_actor_param(self, actor, x, y, param_id):
        self.change_color(self.system_color())
        self.draw_text(x, y, 120, self.line_height(), Vocab.param(param_id))
        self.change_color(self.normal_color())
        return self.draw_text(x + 120, y, 36, self.line_height(), actor.param(param_id), 2)

    def draw_item_name(self, item, x, y, enabled=True, width=172):
        if not _ruby_truthy(item):
            return
        self.draw_icon(item.icon_index(), x, y, enabled)
        self.change_color(self.normal_color(), enabled)
        return self.draw_text(x + 24, y, width, self.line_height(), item.name())

    def draw_currency_value(self, value, unit, x, y, width):
        cx = self.text_size(unit).width()
        self.change_color(self.normal_color())
        self.draw_text(x, y, width - cx - 2, self.line_height(), value, 2)
        self.change_color(self.system_color())
        return self.draw_text(x, y, width, self.line_height(), unit, 2)

    def param_change_color(self, change):
        if _ruby_truthy(change > 0):
            return self.power_up_color()
        if _ruby_truthy(change < 0):
            return self.power_down_color()
        return self.normal_color()
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
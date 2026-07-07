# Transpiled by SnakeOil
ATB.ver('status_window', 1.64)
_base_ATB_STATUS = globals().get('ATB_STATUS', RubyObject)

class ATB_STATUS(_base_ATB_STATUS):

    @_classmethod
    def atbs_ap_gauge_width(self):
        return (90 if _ruby_truthy(g.data_system.opt_display_tp()) else 120) + self.ATBS['apw']
ATB_STATUS = _reopen_class(ATB_STATUS, _base_ATB_STATUS)
if not _ruby_truthy(ATB.xp_style_is()):
    _base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

    class Window_BattleStatus(_base_Window_BattleStatus):
        include(lambda: ATB_STATUS)

        def draw_item(self, index):
            actor = g.game_party.battle_members()[index]
            self.draw_gauge_area(self.gauge_area_rect(index), actor)
            self.draw_basic_area(self.basic_area_rect(index), actor)
            return self.draw_actor_ap(index)

        def draw_basic_area(self, rect, actor):
            icon_w = rect.width() - 104 + self.ATBS['stw'] * 24
            self.draw_actor_icons(actor, rect.x() + 104 + self.ATBS['stx'], rect.y(), icon_w)
            return self.draw_actor_name(actor, rect.x() + 0 + self.ATBS['nax'], rect.y(), 100 + self.ATBS['naw'])

        def draw_gauge_area_with_tp(self, rect, actor):
            self.draw_actor_tp(actor, rect.x() + 180 + self.ATBS['tpx'], rect.y(), 70 + self.ATBS['tpw'])
            self.draw_actor_mp(actor, rect.x() + 100 + self.ATBS['mpx'], rect.y(), 70 + self.ATBS['mpw'])
            return self.draw_actor_hp(actor, rect.x() + 0 + self.ATBS['hpx'], rect.y(), 90 + self.ATBS['hpw'])

        def draw_gauge_area_without_tp(self, rect, actor):
            self.draw_actor_hp(actor, rect.x() + 0 + self.ATBS['hpx'], rect.y(), 134 + self.ATBS['hpw'])
            return self.draw_actor_mp(actor, rect.x() + 144 + self.ATBS['mpx'], rect.y(), 76 + self.ATBS['mpw'])
    Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)
_base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

class Window_BattleStatus(_base_Window_BattleStatus):

    def draw_actor_ap(self, index):
        rect = self.gauge_area_rect(index)
        actor = g.game_party.battle_members()[index]
        dtp = g.data_system.opt_display_tp()
        x = rect.x() + (260 if _ruby_truthy(dtp) else 230) + self.ATBS['apx']
        y = rect.y()
        width = ATB_STATUS.atbs_ap_gauge_width()
        self.contents().clear_rect(x, y, width, self.line_height())
        rate = actor.ap_rate()
        color = actor.ap_gauge_color()
        self.draw_ap_gauge(x, y, width, rate, color)
        gauge_x = 100
        return self.contents().blt(x, y, Cache.ap_number(int(rate * 100)), Rect(0, 0, width, 24))

    def draw_ap_gauge(self, x, y, width, rate, color):
        fill_w = int(width * rate)
        gauge_y = y + self.line_height() - 8
        self.contents().fill_rect(x, gauge_y, width, 6, color[0])
        return self.contents().gradient_fill_rect(x, gauge_y, fill_w, 6, color[1], color[2])

    def refresh_ap(self):

        def _block_1167(i):
            return self.draw_actor_ap(i)
        return _RGSS.times(self.item_max(), _block_1167)
Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def text_color(self, n):
        return Cache.text_color(n)
    if _ruby_truthy(g.atb_ap_gauge_color_new):

        def ap_gauge_color(self):
            return self.ap_gauge_color_new()
    else:

        def ap_gauge_color(self):
            return self.ap_gauge_color_old()

    def ap_gauge_color_old(self):
        if _ruby_truthy(not self.chanting_is()):
            color = self.ap_color_base()

            def _block_1168(state):
                color = self.ap_color_change(color, state.id())
            _RGSS.each(self.states().reverse(), _block_1168)
            return color
        else:
            color = self.chant_color_base()

            def _block_1169(state):
                color = self.chant_color_change(color, state.id())
            _RGSS.each(self.states().reverse(), _block_1169)
            return color

    def ap_gauge_color_new(self):
        if _ruby_truthy(self._chant_type == None):
            method_name = RubyString('ap_gauge_color_nil')
        else:
            method_name = RubyString(f'ap_gauge_color_{self._chant_type}')
        try:
            self.send(method_name)
        except Exception:
            try:
                g.atb_ap_gauge_method_error_check = g.atb_ap_gauge_method_error_check or Hash({})
            except Exception:
                g.atb_ap_gauge_method_error_check = Hash({})
            if not _ruby_truthy(g.atb_ap_gauge_method_error_check[method_name]):
                _aset(g.atb_ap_gauge_method_error_check, method_name, True)
                msgbox(sprintf(RubyString('エラー：ＡＴＢゲージ色設定')))
                msgbox(sprintf(RubyString('メソッド %s が存在しません'), method_name))
            self.send(RubyString('ap_gauge_color_nil'))

    def cst(self, *args):

        def _block_1170(state_id):
            if _ruby_truthy(self.state_is(state_id)):
                return True
        _RGSS.each(Array([*args]), _block_1170)
        return False
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def create_ap_number(self):
        self._ap_number = Array([])
        base_bitmap = Bitmap(100, 24)
        if _ruby_truthy(ATB.AP_GAUGE_NAME):
            base_bitmap.font().color = ATB.AP_GAUGE_NAME_TEXT_COLOR
            base_bitmap.draw_text(base_bitmap.rect(), RubyString('AP'))
        list = Array([])

        def _block_1171(i):
            return list.push(i)
        _RGSS.times(101, _block_1171)
        width = ATB_STATUS.atbs_ap_gauge_width()
        for i in list:
            if _ruby_truthy(ATB.AP_GAUGE_PERCENT):
                bitmap = Bitmap(width, 24)
                bitmap.blt(0, 0, base_bitmap, bitmap.rect())
                bitmap.font().color = ATB.AP_GAUGE_MAIN_TEXT_COLOR
                text = str(i)
                if _ruby_truthy(ATB.AP_GAUGE_SIGN):
                    text += RubyString('%')
                bitmap.draw_text(bitmap.rect(), text, 2)
                _aset(self._ap_number, i, bitmap)
            else:
                _aset(self._ap_number, i, base_bitmap)

    @_classmethod
    def ap_number(self, number):
        return self._ap_number[number]

    @_classmethod
    def text_color(self, n):
        try:
            self._text_color = self._text_color or Array([])
        except Exception:
            self._text_color = Array([])
        if not _ruby_truthy(self._text_color[n]):
            _aset(self._text_color, n, self.system(RubyString('Window')).get_pixel(64 + n % 8 * 8, 96 + n / 8 * 8))
        return self._text_color[n]
Cache = _reopen_class(Cache, _base_Cache)
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):

    @_classmethod
    def load_database(self):
        if _ruby_truthy(g.BTEST):
            self.load_battle_test_database()
        else:
            self.load_normal_database()
            self.check_player_location()
        return Cache.create_ap_number()
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):

    def cancel_enabled_is(self):
        pass
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
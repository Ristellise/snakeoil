# Transpiled by SnakeOil
_base_BattleCommand_Custom = globals().get('BattleCommand_Custom', RubyObject)

class BattleCommand_Custom(_base_BattleCommand_Custom):
    ACTOR_MODE = 2
    ACTOR_WINDOW_POS = Array([40, 296])
    ACTOR_WINDOW_Y_MODE = 1
    ACTOR_ROW = Array([4, 8])
    ACTOR_COL = Array([1, 128])
    ACTOR_COMMAND_LIST = Array(['attack', 'skill', 'guard', 'item', 'equip_change', 'escape'])
    ACTOR_ICON = False
    ACTOR_ICON_SKILL = Array([116, 117, 16, 16, 16, 16, 16, 16])
    ACTOR_ICON_OTHER = Array([116, 160, 260, 467])
    ACTOR_ICON_ATTACK_WEAPON = False
    PARTY_MODE = 3
    PARTY_WINDOW_POS = Array([0, 0])
    PARTY_WIDTH = 128
    PARTY_ROW = 4
    PARTY_ICON = False
    PARTY_ICON_LIST = Array([147, 467, 16, 16, 16, 16])
    PARTY_USE_MODE = 2
    PARTY_ON_ACTOR_BUTTON = Array([])
    PARTY_ON_ACTOR_CLOSE_BY_OPEN_BUTTON = True
    STATUS_MODE = 1
    STATUS_X = Array([128, 128, 128])
BattleCommand_Custom = _reopen_class(BattleCommand_Custom, _base_BattleCommand_Custom)
_base_BattleCommand_Custom = globals().get('BattleCommand_Custom', RubyObject)

class BattleCommand_Custom(_base_BattleCommand_Custom):

    @_classmethod
    def sideview_is(self):
        try:
            N03.ACTOR_POSITION
            return True
        except Exception:
            return False

    @_classmethod
    def xp_style_is(self):
        return g.lnx_include != None and g.lnx_include['lnx11a'] != None

    @_classmethod
    def renne_xp_huu_is(self):
        return g.renne_rgss3 != None and g.renne_rgss3['xp_style_battle_a'] != None

    @_classmethod
    def no_layout_script_is(self):
        if _ruby_truthy(self.xp_style_is()):
            return False
        if _ruby_truthy(self.renne_xp_huu_is()):
            return False
        return True
    if _ruby_truthy(renne_xp_huu_is()):
        STRRGSS2.PCOMMAND_W = False

    @_classmethod
    def renne_member_change_in_battle_is(self):
        return g.renne_rgss3 != None and g.renne_rgss3['member_change_in_battle'] != None

    @_classmethod
    def ex_DA_party_is(self):
        return False

    @_classmethod
    def default_under_viewport_is(self):
        if _ruby_truthy(self.xp_style_is()):
            return False
        if _ruby_truthy(self.renne_xp_huu_is()):
            return False
        return True

    @_classmethod
    def default_actor_command_window_is(self):
        if _ruby_truthy(self.xp_style_is()):
            return False
        if _ruby_truthy(self.renne_xp_huu_is()):
            return False
        if _ruby_truthy(self.ACTOR_MODE == 2):
            return False
        return True
BattleCommand_Custom = _reopen_class(BattleCommand_Custom, _base_BattleCommand_Custom)
g.cwinter_script_battle_command_custom = True
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def update_info_viewport(self):
        if _ruby_truthy(BattleCommand_Custom.default_under_viewport_is()):
            if _ruby_truthy(self._party_command_window.active()):
                self.move_info_viewport(BattleCommand_Custom.STATUS_X[0])
            if _ruby_truthy(self._actor_command_window.active()):
                self.move_info_viewport(BattleCommand_Custom.STATUS_X[1])
            if _ruby_truthy(BattleManager.in_turn_is()):
                self.move_info_viewport(BattleCommand_Custom.STATUS_X[2])
        if _ruby_truthy(self.sideview_actor_pos_command_is()):
            return self._actor_command_window.set_position()

    def sideview_actor_pos_command_is(self):
        return False
    battle_command_custom_create_all_windows = locals().get('create_all_windows') or getattr(_base_Scene_Battle, 'create_all_windows', None)

    def create_all_windows(self):
        self.battle_command_custom_create_all_windows()
        if _ruby_truthy(BattleCommand_Custom.no_layout_script_is()):
            self.default_create_all_windows()
        if _ruby_truthy(BattleCommand_Custom.xp_style_is()):
            self.xp_style_create_all_windows()
        if _ruby_truthy(BattleCommand_Custom.renne_xp_huu_is()):
            self.renne_xp_huu_create_all_windows()
        return self.set_ex_handler()

    def default_create_all_windows(self):
        self._actor_command_window.z = 5
        if _ruby_truthy(BattleCommand_Custom.ACTOR_MODE >= 2):
            self._actor_command_window.viewport = None
        if _ruby_truthy(BattleCommand_Custom.PARTY_MODE >= 2):
            self._party_command_window.viewport = None
        if _ruby_truthy(BattleCommand_Custom.ACTOR_MODE == 1):
            self._actor_command_window.x = 0
        if BattleCommand_Custom.PARTY_MODE == 1:
            self._party_command_window.x = Graphics.width()
        elif BattleCommand_Custom.PARTY_MODE == 2:
            self._party_command_window.x = BattleCommand_Custom.PARTY_WINDOW_POS[0]
            self._party_command_window.y = BattleCommand_Custom.PARTY_WINDOW_POS[1]
        if _ruby_truthy(BattleCommand_Custom.PARTY_USE_MODE == 1):
            self._info_viewport.ox = BattleCommand_Custom.STATUS_X[0]
        else:
            self._info_viewport.ox = BattleCommand_Custom.STATUS_X[1]

    def xp_style_create_all_windows(self):
        pass

    def renne_xp_huu_create_all_windows(self):
        pass

    def set_ex_handler(self):
        if _ruby_truthy(BattleCommand_Custom.PARTY_USE_MODE == 3):
            self._party_command_window.set_handler('fight_on_actor', self.method('command_fight_on_actor'))
            self._party_command_window.set_handler('cancel', self.method('command_fight_on_actor'))
        self._actor_command_window.set_handler('party_on_actor', self.method('open_party_command_on_actor'))
        self._actor_command_window.set_handler('escape', self.method('command_escape'))
        if _ruby_truthy('expression'):
            return self._actor_command_window.set_handler('CW_party', self.method('command_CW_formation'))

    def sv_re_create_actor_sprites(self):
        self._spriteset.dispose_actors()
        self._spriteset.create_actors()
        self.refresh_status()
        return Graphics.frame_reset()

    def cw_status_window_reset(self):
        if _ruby_truthy(BattleCommand_Custom.xp_style_is()):
            return self.refresh_actors()
        elif _ruby_truthy(BattleCommand_Custom.sideview_is()):
            return self.sv_re_create_actor_sprites()
        elif _ruby_truthy(BattleCommand_Custom.renne_xp_huu_is()):
            self.process_event()
            return self.refresh_status()
        elif True:
            pass
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
if _ruby_truthy(BattleCommand_Custom.renne_member_change_in_battle_is()):
    _base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

    class Scene_Battle(_base_Scene_Battle):
        battle_command_custom_member_change_end = locals().get('member_change_end') or getattr(_base_Scene_Battle, 'member_change_end', None)

        def member_change_end(self):
            self.cw_status_window_reset()
            return self.battle_command_custom_member_change_end()
    Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):

    def col_max(self):
        if _ruby_truthy(BattleCommand_Custom.ACTOR_COL[0] == None):
            return 1 if _ruby_truthy(len(self._list) == 0) else len(self._list)
        else:
            return BattleCommand_Custom.ACTOR_COL[0]

    def cursor_down(self, wrap=False):
        if _ruby_truthy(self.item_max() <= 1):
            return
        if _ruby_truthy((self.item_max() - 1) / self.col_max() <= 0):
            return
        if _ruby_truthy(wrap or self.index() / self.col_max() != (self.item_max() - 1) / self.col_max()):
            i = self.index() + self.col_max()
            if _ruby_truthy(i >= self.item_max()):
                if _ruby_truthy(self.index() / self.col_max() == (self.item_max() - 1) / self.col_max()):
                    i = self.index() % self.col_max()
                else:
                    i = self.item_max() - 1
            return self.select(i)

    def cursor_up(self, wrap=False):
        if _ruby_truthy(self.item_max() <= 1):
            return
        if _ruby_truthy((self.item_max() - 1) / self.col_max() <= 0):
            return
        if _ruby_truthy(wrap or self.index() / self.col_max() != 0):
            i = self.index() - self.col_max()
            if _ruby_truthy(i < 0):
                if _ruby_truthy(self.index() % self.col_max() <= (self.item_max() - 1) % self.col_max()):
                    i = self.index() + (self.item_max() - 1) / self.col_max() * self.col_max()
                else:
                    i = self.item_max() - 1
            return self.select(i)

    def cursor_right(self, wrap=False):
        if _ruby_truthy(self.item_max() <= 1):
            return
        if _ruby_truthy(self.col_max() <= 1):
            return
        if _ruby_truthy(wrap or self.index() % self.col_max() != self.col_max() - 1):
            i = self.index() + 1
            if _ruby_truthy(i >= self.item_max() or self.index() / self.col_max() != i / self.col_max()):
                i -= self.col_max()
                i = Array([i, 0]).max()
            return self.select(i)

    def cursor_left(self, wrap=False):
        if _ruby_truthy(self.item_max() <= 1):
            return
        if _ruby_truthy(self.col_max() <= 1):
            return
        if _ruby_truthy(wrap or self.index() % self.col_max() != 0):
            i = self.index() - 1
            if _ruby_truthy(self.index() / self.col_max() != i / self.col_max()):
                if _ruby_truthy(i + self.col_max() < self.item_max()):
                    i += self.col_max()
            return self.select(i)

    def original_window_width(self):
        return BattleCommand_Custom.ACTOR_COL[1]

    def window_width(self):
        return self.original_window_width()

    def original_window_height(self):
        if _ruby_truthy(BattleCommand_Custom.default_actor_command_window_is()):
            return 120
        else:
            return self.fitting_height(self.visible_line_number())

    def window_height(self):
        return self.original_window_height()

    def visible_line_number(self):
        if _ruby_truthy(not BattleCommand_Custom.default_actor_command_window_is()):
            return self.custom_visible_line_number()
        else:
            return self.default_visible_line_number()

    def default_visible_line_number(self):
        return 4

    def custom_visible_line_number(self):
        n = len(self._list) / self.col_max() + (1 if _ruby_truthy(len(self._list) % self.col_max() > 0) else 0)
        n = Array([BattleCommand_Custom.ACTOR_ROW[0], n]).max()
        n = Array([BattleCommand_Custom.ACTOR_ROW[1], n]).min()
        return n

    def spacing(self):
        return 0
    battle_command_custom_setup = locals().get('setup') or getattr(_base_Window_ActorCommand, 'setup', None)

    def setup(self, actor):
        self.battle_command_custom_setup(actor)
        self.show()
        self.open()
        self.arrows_visible = True

    def make_command_list(self):
        if not _ruby_truthy(self._actor):
            return
        for symbol in BattleCommand_Custom.ACTOR_COMMAND_LIST:
            self.make_command_list_by_symbol(symbol)
        if _ruby_truthy(BattleCommand_Custom.ACTOR_MODE >= 2):
            return self.set_position()

    def make_command_list_by_symbol(self, symbol):
        if symbol == 'attack':
            return self.add_attack_command()
        elif symbol == 'skill':
            return self.add_skill_commands()
        elif symbol == 'guard':
            return self.add_guard_command()
        elif symbol == 'item':
            return self.add_item_command()
        elif symbol == 'escape':
            return self.add_escape_command()
        elif symbol == 'CW_party':
            return self.add_CW_party_command()
        elif symbol == 'DA_party':
            return self.add_DA_party_command()

    def add_CW_party_command(self):
        if not _ruby_truthy(g.cwinter_script_battle_formation):
            text = RubyString('エラー「戦闘コマンドカスタム」nn')
            text += RubyString('元スクリプト「CW戦闘中パーティ編成」が導入されていませんnn')
            text += RubyString('元スクリプト「CW戦闘中パーティ編成」を導入するかn')
            text += RubyString('設定項目 ACTOR_COMMAND_LIST から :CW_party を消してください')
            msgbox(text)
        name = BATTLE_FORMATION.BATTLE_COMMAND_NAME
        icon = BATTLE_FORMATION.ACTOR_ICON_CW_MEMBER_CHANGE
        flag = BATTLE_FORMATION.can_CW_formation_is()
        return self.add_command(Array([name, icon]), 'CW_party', flag)

    def add_DA_party_command(self):
        if not _ruby_truthy(BattleCommand_Custom.ex_DA_party_is()):
            text = RubyString('エラー「戦闘コマンドカスタム」nn')
            text += RubyString('拡張スクリプト「DAアクターコマンドPT編成」が導入されていませんnn')
            text += RubyString('拡張スクリプト「DAアクターコマンドPT編成」を導入するかn')
            text += RubyString('設定項目 ACTOR_COMMAND_LIST から :DA_party を消してください')
            msgbox(text)
        name = RENNE.Member_Change.NAME
        icon = BattleCommand_Custom.ACTOR_ICON_MEMBER_CHANGE
        flag = True
        return self.add_command(Array([name, icon]), 'DA_party', flag)

    def draw_item(self, index):
        self.change_color(self.normal_color(), self.command_enabled_is(index))
        par = self.command_name(index)
        rect = self.item_rect_for_text(index)
        if _ruby_truthy(BattleCommand_Custom.ACTOR_ICON):
            self.draw_icon(par[1], rect.x(), rect.y())
            rect.x += 24
            rect.width -= 24
            return self.draw_text(rect, par[0], self.alignment())
        else:
            return self.draw_text(rect, par[0], self.alignment())

    def set_position(self):
        self.height = self.window_height()
        pos = self.window_pos()
        if _ruby_truthy(g.cwinter_script_actor_command_reform_ex_image):
            l_space = self.left_space()
            t_space = self.top_space()
            u_space = self.under_space()
        else:
            l_space = 0
            t_space = 0
            u_space = 0
        self.x = pos[0] + l_space
        if _ruby_truthy(BattleCommand_Custom.ACTOR_WINDOW_Y_MODE == 0):
            self.y = pos[1] + t_space
        else:
            self.y = pos[1] - self.height() - u_space

    def window_pos(self):
        return BattleCommand_Custom.ACTOR_WINDOW_POS

    def actor_x(self, actor):
        if _ruby_truthy(g.cwinter_script_actor_command_reform_ex_image):
            l_space = self.left_space()
        else:
            l_space = 0
        left_width = self.width() - l_space
        right_width = self.width()
        ax = g.game_party.members_screen_x_nooffset()[actor.index()] - left_width / 2
        left_pad = LNX11.STATUS_SIDE_PADDING / 2 + l_space
        right_pad = LNX11.STATUS_SIDE_PADDING / 2
        self.x = Array([Array([ax, left_pad]).max(), Graphics.width() - right_pad - right_width]).min()
        self.x += LNX11.ACTOR_COMMAND_OFFSET['x']

    def actor_y(self, actor):
        if _ruby_truthy(g.cwinter_script_actor_command_reform_ex_image):
            u_space = self.under_space()
        else:
            u_space = 0
        self_height = self.height() + u_space
        self.y = actor.screen_y_top() - self_height
        self.y += LNX11.ACTOR_COMMAND_OFFSET['y']

    def screen_y(self):
        if _ruby_truthy(g.cwinter_script_actor_command_reform_ex_image):
            u_space = self.under_space()
        else:
            u_space = 0
        if _ruby_truthy(LNX11.ACTOR_COMMAND_Y_POSITION == 0):
            self_height = self.height() + u_space
            self.y = Graphics.height() - self_height + LNX11.ACTOR_COMMAND_OFFSET['y']
        else:
            self.y = LNX11.ACTOR_COMMAND_OFFSET['y']

    def add_attack_command(self):
        if _ruby_truthy(BattleCommand_Custom.ACTOR_ICON_ATTACK_WEAPON and self._actor.weapons()[0]):
            par = Array([Vocab.attack(), self._actor.weapons()[0].icon_index()])
        else:
            par = Array([Vocab.attack(), BattleCommand_Custom.ACTOR_ICON_OTHER[0]])
        return self.add_command(par, 'attack', self._actor.attack_usable_is())

    def add_skill_commands(self):

        def _block_1166(stype_id):
            name = g.data_system.skill_types()[stype_id]
            par = Array([name, BattleCommand_Custom.ACTOR_ICON_SKILL[stype_id - 1]])
            return self.add_command(par, 'skill', True, stype_id)
        return _RGSS.each(self._actor.added_skill_types().sort(), _block_1166)

    def add_guard_command(self):
        par = Array([Vocab.guard(), BattleCommand_Custom.ACTOR_ICON_OTHER[1]])
        return self.add_command(par, 'guard', self._actor.guard_usable_is())

    def add_item_command(self):
        par = Array([Vocab.item(), BattleCommand_Custom.ACTOR_ICON_OTHER[2]])
        return self.add_command(par, 'item')

    def add_escape_command(self):
        par = Array([Vocab.escape(), BattleCommand_Custom.ACTOR_ICON_OTHER[3]])
        return self.add_command(par, 'escape', BattleManager.can_escape_is())
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
_base_Window_SkillList = globals().get('Window_SkillList', Window_Selectable)

class Window_SkillList(_base_Window_SkillList):

    def draw_item_name(self, item, x, y, enabled=True, width=172):
        if not _ruby_truthy(item):
            return
        if _ruby_truthy((item.id() == 1 and BattleCommand_Custom.ACTOR_ICON_ATTACK_WEAPON) and self._actor.weapons()[0]):
            icon = self._actor.weapons()[0].icon_index()
        else:
            icon = item.icon_index()
        self.draw_icon(icon, x, y, enabled)
        self.change_color(self.normal_color(), enabled)
        return self.draw_text(x + 24, y, width, self.line_height(), item.name())
Window_SkillList = _reopen_class(Window_SkillList, _base_Window_SkillList)
if _ruby_truthy(Array([2, 3, 4]).include_is(BattleCommand_Custom.PARTY_MODE)):
    _base_Window_PartyCommand = globals().get('Window_PartyCommand', Window_Command)

    class Window_PartyCommand(_base_Window_PartyCommand):

        def window_width(self):
            if BattleCommand_Custom.PARTY_MODE == 2:
                return BattleCommand_Custom.PARTY_WIDTH
            elif BattleCommand_Custom.PARTY_MODE == 3:
                return Graphics.width()
            elif BattleCommand_Custom.PARTY_MODE == 4:
                return Graphics.width()

        def visible_line_number(self):
            if BattleCommand_Custom.PARTY_MODE == 2:
                return BattleCommand_Custom.PARTY_ROW
            elif BattleCommand_Custom.PARTY_MODE == 3:
                return 1
            elif BattleCommand_Custom.PARTY_MODE == 4:
                return len(self._list)

        def col_max(self):
            if BattleCommand_Custom.PARTY_MODE == 2:
                return 1
            elif BattleCommand_Custom.PARTY_MODE == 3:
                return len(self._list)
            elif BattleCommand_Custom.PARTY_MODE == 4:
                return 1

        def spacing(self):
            return 16

        def draw_item(self, index):
            if BattleCommand_Custom.PARTY_MODE == 2:
                return self.draw_item_alignment_0(index)
            elif BattleCommand_Custom.PARTY_MODE == 3:
                return self.draw_item_alignment_1(index)
            elif BattleCommand_Custom.PARTY_MODE == 4:
                return self.draw_item_alignment_1(index)

        def draw_item_alignment_0(self, index):
            rect = self.item_rect_for_text(index)
            enable = self.command_enabled_is(index)
            if _ruby_truthy(BattleCommand_Custom.PARTY_ICON):
                x = rect.x()
                y = rect.y()
                self.draw_icon(BattleCommand_Custom.PARTY_ICON_LIST[index], x, y, enable)
                rect.x += 24
            self.change_color(self.normal_color(), enable)
            return self.draw_text(rect, self.command_name(index), 0)

        def draw_item_alignment_1(self, index):
            rect = self.item_rect_for_text(index)
            enable = self.command_enabled_is(index)
            if _ruby_truthy(BattleCommand_Custom.PARTY_ICON):
                t_rect = self.contents().text_size(self.command_name(index))
                x = rect.x() + (rect.width() / 2 - t_rect.width() / 2) - 25
                y = rect.y()
                self.draw_icon(BattleCommand_Custom.PARTY_ICON_LIST[index], x, y, enable)
            rect = self.item_rect_for_text(index)
            self.change_color(self.normal_color(), enable)
            return self.draw_text(rect, self.command_name(index), 1)
    Window_PartyCommand = _reopen_class(Window_PartyCommand, _base_Window_PartyCommand)
_base_Window_PartyCommand = globals().get('Window_PartyCommand', Window_Command)

class Window_PartyCommand(_base_Window_PartyCommand):
    setup_on_actor = locals().get('setup') or getattr(_base_Window_PartyCommand, 'setup', None)

    def setup(self):
        if _ruby_truthy(BattleCommand_Custom.PARTY_USE_MODE == 1):
            return self.setup_on_actor()
        else:
            return self.call_handler('fight')
Window_PartyCommand = _reopen_class(Window_PartyCommand, _base_Window_PartyCommand)
_base_Window_PartyCommand = globals().get('Window_PartyCommand', Window_Command)

class Window_PartyCommand(_base_Window_PartyCommand):
    battle_command_custom_make_command_list = locals().get('make_command_list') or getattr(_base_Window_PartyCommand, 'make_command_list', None)

    def make_command_list(self):
        self.battle_command_custom_make_command_list()
        if _ruby_truthy(BattleCommand_Custom.PARTY_USE_MODE == 3):
            return _aset(self._list[0], 'symbol', 'fight_on_actor')

    def process_handling(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(self.ok_enabled_is() and Input.trigger_is('C')):
            return self.process_ok()
        if _ruby_truthy(self.cancel_enabled_is() and Input.trigger_is('B')):
            return self.process_cancel()
        if _ruby_truthy(BattleCommand_Custom.PARTY_ON_ACTOR_CLOSE_BY_OPEN_BUTTON):
            for symbol in BattleCommand_Custom.PARTY_ON_ACTOR_BUTTON:
                if _ruby_truthy(self.cancel_enabled_is() and Input.trigger_is(symbol)):
                    return self.process_cancel()
        if _ruby_truthy(self.handle_is('pagedown') and Input.trigger_is('R')):
            return self.process_pagedown()
        if _ruby_truthy(self.handle_is('pageup') and Input.trigger_is('L')):
            return self.process_pageup()
Window_PartyCommand = _reopen_class(Window_PartyCommand, _base_Window_PartyCommand)
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):

    def process_handling(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(self.ok_enabled_is() and Input.trigger_is('C')):
            return self.process_ok()
        if _ruby_truthy(self.cancel_enabled_is() and Input.trigger_is('B')):
            return self.process_cancel()
        if _ruby_truthy(BattleCommand_Custom.PARTY_USE_MODE == 3):
            for symbol in BattleCommand_Custom.PARTY_ON_ACTOR_BUTTON:
                if _ruby_truthy(self.handle_is('party_on_actor') and Input.trigger_is(symbol)):
                    return self.process_party_on_actor()
        if _ruby_truthy(self.handle_is('pagedown') and Input.trigger_is('R')):
            return self.process_pagedown()
        if _ruby_truthy(self.handle_is('pageup') and Input.trigger_is('L')):
            return self.process_pageup()

    def process_party_on_actor(self):
        Sound.play_ok()
        Input.update()
        self.active = False
        return self.call_handler('party_on_actor')
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def open_party_command_on_actor(self):
        self._actor_command_window.close()
        self._actor_command_window.deactivate()
        return self._party_command_window.setup_on_actor()

    def command_fight_on_actor(self):
        return self.start_actor_command_selection()
    battle_command_custom_start_actor_command_selection = locals().get('start_actor_command_selection') or getattr(_base_Scene_Battle, 'start_actor_command_selection', None)

    def start_actor_command_selection(self):
        if _ruby_truthy(BattleManager.actor() == None):
            return self.next_command()
        else:
            return self.battle_command_custom_start_actor_command_selection()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
if _ruby_truthy(BattleCommand_Custom.no_layout_script_is() and BattleCommand_Custom.STATUS_MODE == 1):
    _base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

    class Window_BattleStatus(_base_Window_BattleStatus):

        def window_width(self):
            return Graphics.width()

        def gauge_area_width(self):
            return 348

        def draw_gauge_area_with_tp(self, rect, actor):
            self.draw_actor_hp(actor, rect.x() + 128 - 60 + 0, rect.y(), 72 + 20)
            self.draw_actor_mp(actor, rect.x() + 128 - 40 + 82, rect.y(), 64 + 20)
            return self.draw_actor_tp(actor, rect.x() + 128 - 20 + 156, rect.y(), 64 + 20)

        def draw_gauge_area_without_tp(self, rect, actor):
            self.draw_actor_hp(actor, rect.x() + 128 - 60 + 0, rect.y(), 134 + 30)
            return self.draw_actor_mp(actor, rect.x() + 128 - 30 + 144, rect.y(), 76 + 30)
    Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)
    _base_Window_BattleActor = globals().get('Window_BattleActor', Window_BattleStatus)

    class Window_BattleActor(_base_Window_BattleActor):

        def window_width(self):
            return Graphics.width() - 128

        def gauge_area_width(self):
            return 220

        def draw_gauge_area_with_tp(self, rect, actor):
            self.draw_actor_hp(actor, rect.x() + 0, rect.y(), 72)
            self.draw_actor_mp(actor, rect.x() + 82, rect.y(), 64)
            return self.draw_actor_tp(actor, rect.x() + 156, rect.y(), 64)

        def draw_gauge_area_without_tp(self, rect, actor):
            self.draw_actor_hp(actor, rect.x() + 0, rect.y(), 134)
            return self.draw_actor_mp(actor, rect.x() + 144, rect.y(), 76)
    Window_BattleActor = _reopen_class(Window_BattleActor, _base_Window_BattleActor)
# Transpiled by SnakeOil
_base_MOG_CHAIN_ACTIONS = globals().get('MOG_CHAIN_ACTIONS', RubyObject)

class MOG_CHAIN_ACTIONS(_base_MOG_CHAIN_ACTIONS):
    CHAIN_ACTIONS = Hash({9: Array([RubyString('Z')]), 10: Array([RubyString('Z')]), 11: Array([RubyString('Z')]), 12: Array([RubyString('Z')]), 13: Array([RubyString('Z')]), 14: Array([RubyString('Z')]), 15: Array([RubyString('Z')]), 16: Array([RubyString('Z')]), 17: Array([RubyString('Z')]), 18: Array([RubyString('Z')]), 400: Array([RubyString('Z')]), 401: Array([RubyString('Z')]), 402: Array([RubyString('Z')]), 403: Array([RubyString('Z')]), 405: Array([RubyString('Z')]), 406: Array([RubyString('Z')]), 407: Array([RubyString('Z')]), 408: Array([RubyString('Z')]), 410: Array([RubyString('Z')]), 411: Array([RubyString('Z')]), 412: Array([RubyString('Z')]), 414: Array([RubyString('Z')]), 415: Array([RubyString('Z')]), 416: Array([RubyString('Z')]), 418: Array([RubyString('Z')]), 419: Array([RubyString('Z')]), 420: Array([RubyString('Z')]), 422: Array([RubyString('Z')]), 423: Array([RubyString('Z')]), 424: Array([RubyString('Z')]), 426: Array([RubyString('Z')]), 427: Array([RubyString('Z')]), 428: Array([RubyString('Z')]), 430: Array([RubyString('Z')]), 431: Array([RubyString('Z')]), 432: Array([RubyString('Z')]), 434: Array([RubyString('Z')]), 435: Array([RubyString('Z')]), 436: Array([RubyString('Z')]), 438: Array([RubyString('Z')]), 439: Array([RubyString('Z')]), 440: Array([RubyString('Z')]), 442: Array([RubyString('Z')]), 445: Array([RubyString('Z')]), 446: Array([RubyString('Z')]), 447: Array([RubyString('Z')]), 448: Array([RubyString('Z')]), 450: Array([RubyString('Z')]), 451: Array([RubyString('Z')]), 453: Array([RubyString('Z')]), 454: Array([RubyString('Z')]), 456: Array([RubyString('Z')]), 457: Array([RubyString('Z')]), 459: Array([RubyString('Z')]), 460: Array([RubyString('Z')]), 462: Array([RubyString('Z')]), 463: Array([RubyString('Z')]), 462: Array([RubyString('Z')]), 463: Array([RubyString('Z')]), 465: Array([RubyString('Z')]), 466: Array([RubyString('Z')]), 468: Array([RubyString('Z')]), 469: Array([RubyString('Z')]), 471: Array([RubyString('Z')]), 472: Array([RubyString('Z')]), 474: Array([RubyString('Z')]), 475: Array([RubyString('Z')]), 477: Array([RubyString('Z')]), 478: Array([RubyString('Z')]), 480: Array([RubyString('Z')]), 481: Array([RubyString('Z')]), 489: Array([RubyString('Z')]), 490: Array([RubyString('Z')]), 491: Array([RubyString('Z')]), 492: Array([RubyString('Z')]), 493: Array([RubyString('Z')]), 494: Array([RubyString('Z')]), 495: Array([RubyString('Z')]), 496: Array([RubyString('Z')]), 497: Array([RubyString('Z')]), 498: Array([RubyString('Z')]), 499: Array([RubyString('Z')]), 500: Array([RubyString('Z')]), 501: Array([RubyString('Z')]), 502: Array([RubyString('Z')]), 503: Array([RubyString('Z')]), 504: Array([RubyString('Z')]), 505: Array([RubyString('Z')]), 506: Array([RubyString('Z')]), 507: Array([RubyString('Z')]), 508: Array([RubyString('Z')]), 509: Array([RubyString('Z')]), 510: Array([RubyString('Z')]), 511: Array([RubyString('Z')]), 512: Array([RubyString('Z')]), 513: Array([RubyString('Z')]), 514: Array([RubyString('Z')]), 515: Array([RubyString('Z')]), 516: Array([RubyString('Z')]), 517: Array([RubyString('Z')]), 518: Array([RubyString('Z')]), 519: Array([RubyString('Z')]), 999: Array([RubyString('Left'), RubyString('Right'), RubyString('Left'), RubyString('Right'), RubyString('Left'), RubyString('Right'), RubyString('Q'), RubyString('Z'), RubyString('Up'), RubyString('A'), RubyString('S'), RubyString('Down'), RubyString('D'), RubyString('Z'), RubyString('Right'), RubyString('Up'), RubyString('Up'), RubyString('Z'), RubyString('W'), RubyString('Left'), RubyString('Down'), RubyString('D'), RubyString('A'), RubyString('W')])})
    CHAIN_DEFAULT_INPUT_DURATION = 25
    CHAIN_INPUT_DURATION = Hash({})
    CHAIN_RIGHT_SE = RubyString('Chime1')
    CHAIN_WRONG_SE = RubyString('Buzzer1')
    CHAIN_START_SE = RubyString('Open1')
    CHAIN_SPRITE_POSITION = Array([0, -60])
    CHAIN_LAYOUT_POSITION = Array([-999, -999])
    CHAIN_METER_POSITION = Array([-999, -999])
    CHAIN_ICON_POSITION = Array([-999, -999])
    CHAIN_COMMAND_WORD = RubyString('')
    CHAIN_MISSED_WORDS = Array([RubyString(''), RubyString('')])
    CHAIN_COMMAND_WORD_POSITION = Array([0, 0])
    CHAIN_WORD_FONT_NAME = RubyString('VL-PGothic-Regular')
    CHAIN_WORD_FONT_SIZE = 15
    CHAIN_WORD_FONT_COLOR = Color(255, 255, 255)
    CHAIN_SPRITE_Z = 150
MOG_CHAIN_ACTIONS = _reopen_class(MOG_CHAIN_ACTIONS, _base_MOG_CHAIN_ACTIONS)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_active_chain', True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('chain_actions')
    attr_accessor('active_chain')
    attr_accessor('chain_ot')
    mog_chain_actions_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._chain_actions = Array([0, 0, 0, False])
        self._active_chain = False
        self.mog_chain_actions_initialize()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_chain_actions_use_item = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        self.check_chain_targets()
        self.mog_chain_actions_use_item()
        return self.execute_chain_actions()

    def check_chain_command_position(self):
        scx = _rescue(lambda: g.game_temp.chain_ot().screen_x(), None)
        if _ruby_truthy(scx == None):
            return
        if _ruby_truthy(g.game_temp.chain_ot() != None and (not g.game_temp.chain_ot().dead_is())):
            g.game_temp.chain_actions = Array([g.game_temp.chain_ot().screen_x(), g.game_temp.chain_ot().screen_y(), True])

    def check_chain_targets(self):
        if _ruby_truthy(self._subject == None or g.game_temp.chain_ot() == None):
            return
        if _ruby_truthy(Array([1, 7, 9, 10, 11]).include_is(self._subject.current_action().item().scope())):
            self._pre_target = g.game_temp.chain_ot()
            self._pre_target_hp = g.game_temp.chain_ot().hp()
        else:
            self._pre_target = None
            self._pre_target_hp = None

    def execute_chain_actions(self):
        g.game_temp.active_chain = False
        if _ruby_truthy(not self.can_execute_chain_actions_base_is()):
            return
        self.check_chain_command_position()
        action_id = int(g.group_1) if _ruby_truthy(RE_MATCH(self._subject.current_action().item().note(), '<Chain Action = (\\\\d+)>')) else None
        if _ruby_truthy(action_id == None or action_id < 1):
            return
        chain_command_sequence = MOG_CHAIN_ACTIONS.CHAIN_ACTIONS[action_id]
        _aset(g.game_temp.chain_actions(), 2, action_id)
        if _ruby_truthy(self.can_execute_chain_sequence_is(chain_command_sequence, action_id)):
            chain_sq = Chain_Actions(chain_command_sequence, g.game_temp.chain_actions())

            def _block_1182():
                if not _ruby_truthy(self._spriteset.animation_is()):
                    chain_sq.update()
                    Input.update()
                g.game_temp.active_chain = True
                chain_sq.update_skill_name()
                self._spriteset.update()
                Graphics.update()
                if _ruby_truthy(chain_sq.phase() == 9):
                    raise BreakFromBlock()
            loop(_block_1182)
            if _ruby_truthy(not chain_sq.success() or g.game_temp.chain_ot().dead_is()):
                action_id = None
            chain_sq.dispose()
            if _ruby_truthy(action_id != None):
                self.set_chain_skill(action_id)
        g.game_temp.active_chain = False
        g.game_temp.chain_ot = None

    def set_chain_skill(self, action_id):
        if _ruby_truthy(action_id == None):
            return
        self._subject.input().set_skill(action_id)
        g.game_temp.chain_actions = Array([0, 0, 0, False])
        return self.execute_action()

    def can_execute_chain_sequence_is(self, chain_command_sequence=None, action_id=None):
        if _ruby_truthy(chain_command_sequence == None):
            return False
        skill = _rescue(lambda: g.data_skills[action_id], None)
        if _ruby_truthy(skill == None):
            return False
        if _ruby_truthy(g.game_temp.chain_ot() == None or g.game_temp.chain_ot().dead_is()):
            return False
        if _ruby_truthy(Array([9, 10]).include_is(skill.scope())):

            def _block_1183(i):
                if _ruby_truthy(i.dead_is()):
                    return True
            _RGSS.each(g.game_party.battle_members(), _block_1183)
            return False
        return True

    def can_execute_chain_actions_base_is(self):
        if _ruby_truthy(self._subject == None or self._subject.dead_is()):
            return False
        if _ruby_truthy(g.game_temp.chain_ot() == None or g.game_temp.chain_ot().dead_is()):
            return False
        if _ruby_truthy(isinstance(self._subject, Game_Enemy)):
            return False
        if _ruby_truthy(self._subject.current_action() == None):
            return False

        def _block_1184(i):
            if _ruby_truthy(i.restriction() > 0):
                return False
        _RGSS.each(self._subject.states(), _block_1184)
        if _ruby_truthy(g.game_party.members().empty_is()):
            return False
        if _ruby_truthy(g.game_party.all_dead_is()):
            return False
        if _ruby_truthy(g.game_troop.all_dead_is()):
            return False
        if _ruby_truthy(self._pre_target != None and g.game_temp.chain_ot().hp() == self._pre_target_hp):
            if _ruby_truthy(g.game_temp.chain_ot().result().missed()):
                return False
            if _ruby_truthy(g.game_temp.chain_ot().result().evaded()):
                return False
        return True
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('cache_active_chain')
    mog_active_chain_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.mog_active_chain_initialize()
        self.cache_act_chain()

    def cache_act_chain(self):
        self._cache_active_chain = Array([])
        self._cache_active_chain.push(Cache.system(RubyString('IconSet')))
        self._cache_active_chain.push(Cache.system(RubyString('Chain_Battle_Layout')))
        self._cache_active_chain.push(Cache.system(RubyString('Chain_Battle_Meter')))
        return self._cache_active_chain.push(Cache.system(RubyString('Chain_Battle_Command')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    mog_active_chain_commands_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        g.game_temp.cache_act_chain()
        g.game_temp.active_chain = False
        g.game_temp.chain_ot = None
        self.mog_active_chain_commands_initialize()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Chain_Actions = globals().get('Chain_Actions', RubyObject)

class Chain_Actions(_base_Chain_Actions):
    include(lambda: MOG_CHAIN_ACTIONS)
    attr_accessor('phase')
    attr_accessor('success')

    def __init__(self, sequence, chain_temp):
        _aset(g.game_temp.chain_actions(), 3, True)
        self._chain_command = sequence
        self._x = chain_temp[0] + self.CHAIN_SPRITE_POSITION[0]
        self._y = chain_temp[1] + self.CHAIN_SPRITE_POSITION[1]
        if _ruby_truthy(self._y > Graphics.height() - 36):
            self._y = Graphics.height() - 36
        if _ruby_truthy(self._y < 0):
            self._y = 0
        self._skill = g.data_skills[chain_temp[2]]
        self._skillname = self._skill.name()
        if _ruby_truthy(self.CHAIN_INPUT_DURATION[chain_temp[2]] != None):
            self._duration = Array([self.CHAIN_INPUT_DURATION[chain_temp[2]], self.CHAIN_INPUT_DURATION[chain_temp[2]]])
        else:
            self._duration = Array([self.CHAIN_DEFAULT_INPUT_DURATION, self.CHAIN_DEFAULT_INPUT_DURATION])
        self._phase = 0
        self._success = False
        self._com = 0
        self._com_index = 0
        self._initial_wait = 1
        self._wrong_commnad = Array([False, 0, 0])
        _rescue(lambda: Audio.se_play(RubyString('Audio/SE/') + self.CHAIN_START_SE, 100, 100), None)
        self.create_button_sprite()
        self.create_skill_name()
        self.create_icon()
        self.create_meter()

    def create_icon(self):
        self._icon_image = g.game_temp.cache_active_chain()[0]
        self._icon_sprite = Sprite()
        self._icon_sprite.bitmap = Bitmap(24, 24)
        self._icon_sprite.z = self.CHAIN_SPRITE_Z + 1
        self._org_x2 = self._x - 12 + self.CHAIN_ICON_POSITION[0] - self._center
        self._icon_sprite.x = self._org_x2 - 50
        self._icon_sprite.y = self._y + self.CHAIN_ICON_POSITION[1]
        icon_rect = Rect(self._skill.icon_index() % 16 * 24, self._skill.icon_index() / 16 * 24, 24, 24)
        return self._icon_sprite.bitmap().blt(0, 0, self._icon_image, icon_rect)

    def create_meter(self):
        self._meter_layout = Sprite()
        self._meter_layout.bitmap = g.game_temp.cache_active_chain()[1]
        self._meter_layout.z = self.CHAIN_SPRITE_Z
        self._meter_layout.x = self._x - self._meter_layout.width() / 2 + self.CHAIN_LAYOUT_POSITION[0]
        self._meter_layout.y = self._y + self.CHAIN_LAYOUT_POSITION[1]
        self._meter_image = g.game_temp.cache_active_chain()[2]
        self._meter_cw = self._meter_image.width()
        self._meter_ch = self._meter_image.height()
        self._meter = Sprite()
        self._meter.bitmap = Bitmap(self._meter_image.width(), self._meter_image.height())
        self._meter.z = self.CHAIN_SPRITE_Z + 1
        self._meter.x = self._x - self._meter_image.width() / 2 + self.CHAIN_METER_POSITION[0]
        self._meter.y = self._y + self.CHAIN_METER_POSITION[1]
        self._meter.visible = False
        self._meter_layout.visible = False
        return self.update_meter()

    def update_meter(self):
        if _ruby_truthy(self._meter == None):
            return
        self._meter.bitmap().clear()
        range = self._meter_cw * self._duration[0] / self._duration[1]
        m_scr = Rect(0, 0, range, self._meter_ch)
        return self._meter.bitmap().blt(0, 0, self._meter_image, m_scr)

    def create_skill_name(self):
        self._skill_name = Sprite()
        self._skill_name.bitmap = Bitmap(200, 32)
        self._skill_name.bitmap().font().name = self.CHAIN_WORD_FONT_NAME
        self._skill_name.bitmap().font().size = self.CHAIN_WORD_FONT_SIZE
        self._skill_name.bitmap().font().color = self.CHAIN_WORD_FONT_COLOR
        self._skill_name.z = self.CHAIN_SPRITE_Z
        self._skill_name.y = self._y - 32 + self.CHAIN_COMMAND_WORD_POSITION[1]
        return self.refresh_skill_name()

    def refresh_skill_name(self):
        cm = len(str(self._skillname).split(''))
        self._center = 200 / len(self._skill_name.bitmap().font()) * cm / 2 + 5
        self._org_x = self._x - self._button_cw / 2 - 85 + self.CHAIN_COMMAND_WORD_POSITION[0]
        self._skill_name.x = self._org_x - 50
        return self._skill_name.bitmap().draw_text(0, 0, 200, 32, RubyString(''), 1)

    def create_button_sprite(self):
        self._button_image = g.game_temp.cache_active_chain()[3]
        self._button_cw = self._button_image.width() / 13
        self._button_ch = self._button_image.height()
        self._button_sprite = Sprite()
        self._button_sprite.bitmap = Bitmap(self._button_cw, self._button_ch)
        self._button_sprite.z = self.CHAIN_SPRITE_Z + 1
        self._button_sprite.ox = self._button_cw / 2
        self._button_sprite.oy = self._button_ch / 2
        self._button_sprite.x = self._x + self._button_sprite.ox() - self._button_cw / 2
        self._button_sprite.y = self._y + self._button_sprite.oy()

    def refresh_button_command(self):
        if _ruby_truthy(self._button_sprite == None):
            return
        _aset(self._duration, 0, self._duration[1])
        self.command_list_check(self._chain_command[self._com_index])
        self._button_sprite.bitmap().clear()
        button_scr = Rect(self._com * self._button_cw, 0, self._button_cw, self._button_ch)
        self._button_sprite.bitmap().blt(0, 0, self._button_image, button_scr)
        self._button_sprite.zoom_x = 2
        self._button_sprite.zoom_y = 2
        self._button_sprite.opacity = 255

    def dispose(self):
        self.dispose_button()
        self.dispose_meter()
        self.dispose_name()
        self.dispose_icon_sprite()
        _aset(g.game_temp.chain_actions(), 3, False)
        g.game_temp.active_chain = False

    def dispose_icon_sprite(self):
        if _ruby_truthy(self._icon_sprite == None):
            return
        self._icon_sprite.bitmap().dispose()
        self._icon_sprite.dispose()
        self._icon_sprite = None

    def dispose_name(self):
        if _ruby_truthy(self._skill_name == None):
            return
        self._skill_name.bitmap().dispose()
        self._skill_name.dispose()
        self._skill_name = None

    def dispose_button(self):
        if _ruby_truthy(self._button_sprite == None):
            return
        self._button_sprite.bitmap().dispose()
        self._button_sprite.dispose()
        self._button_sprite = None

    def dispose_meter(self):
        if _ruby_truthy(self._meter_layout == None):
            return
        self._meter_layout.dispose()
        self._meter_layout = None
        self._meter.bitmap().dispose()
        return self._meter.dispose()

    def update(self):
        if _ruby_truthy(self._initial_wait > 0):
            self._initial_wait -= 1
            if _ruby_truthy(self._initial_wait == 0):
                self.refresh_button_command()
                self._meter.visible = True
                self._meter_layout.visible = True
            return
        if _ruby_truthy(self._wrong_commnad[0]):
            self.update_fade_command()
            return
        self.update_command()
        self.update_sprite_button()
        self.update_time()
        return self.update_meter()

    def update_fade_command(self):
        fade_speed = 6
        self._skill_name.opacity -= fade_speed
        self._meter.opacity -= fade_speed
        self._meter_layout.opacity -= fade_speed
        self._icon_sprite.opacity -= fade_speed
        self._button_sprite.opacity -= fade_speed * 2
        if _ruby_truthy(self._meter.opacity() == 0):
            return self.missed()

    def update_skill_name(self):
        if _ruby_truthy(self._skill_name == None):
            return
        if _ruby_truthy(self._skill_name.x() < self._org_x):
            self._skill_name.x += 3
            self._icon_sprite.x += 3
            if _ruby_truthy(self._skill_name.x() > self._org_x):
                self._skill_name.x = self._org_x
                self._icon_sprite.x = self._org_x2

    def update_time(self):
        if _ruby_truthy(self._button_sprite == None):
            return
        if _ruby_truthy(self._duration[0] > 0):
            self._duration[0] -= 1
        if _ruby_truthy(self._duration[0] == 0):
            return self.wrong_command(1)

    def update_sprite_button(self):
        if _ruby_truthy(self._button_sprite == None):
            return
        if _ruby_truthy(self._button_sprite.zoom_x() > 1.0):
            self._button_sprite.zoom_x -= 0.05
            if _ruby_truthy(self._button_sprite.zoom_x() < 1.0):
                self._button_sprite.zoom_x = 1.0
        self._button_sprite.zoom_y = self._button_sprite.zoom_x()

    def update_command(self):
        if _ruby_truthy(Input.trigger_is('X')):
            return self.check_command(0)
        elif _ruby_truthy(Input.trigger_is('Z')):
            return self.check_command(1)
        elif _ruby_truthy(Input.trigger_is('Y')):
            return self.check_command(2)
        elif _ruby_truthy(Input.trigger_is('A')):
            return self.check_command(3)
        elif _ruby_truthy(Input.trigger_is('C')):
            return self.check_command(4)
        elif _ruby_truthy(Input.trigger_is('B')):
            return self.check_command(5)
        elif _ruby_truthy(Input.trigger_is('L')):
            return self.check_command(6)
        elif _ruby_truthy(Input.trigger_is('R')):
            return self.check_command(7)
        elif _ruby_truthy(Input.trigger_is('RIGHT')):
            return self.check_command(8)
        elif _ruby_truthy(Input.trigger_is('LEFT')):
            return self.check_command(9)
        elif _ruby_truthy(Input.trigger_is('DOWN')):
            return self.check_command(10)
        elif _ruby_truthy(Input.trigger_is('UP')):
            return self.check_command(11)
        elif True:
            pass

    def command_list_check(self, command):
        if command == RubyString('A'):
            self._com = 0
        elif command == RubyString('D'):
            self._com = 1
        elif command == RubyString('S'):
            self._com = 2
        elif command == RubyString('Shift'):
            self._com = 3
        elif command == RubyString('Z'):
            self._com = 4
        elif command == RubyString('X'):
            self._com = 5
        elif command == RubyString('Q'):
            self._com = 6
        elif command == RubyString('W'):
            self._com = 7
        elif command == RubyString('Right'):
            self._com = 8
        elif command == RubyString('Left'):
            self._com = 9
        elif command == RubyString('Down'):
            self._com = 10
        elif command == RubyString('Up'):
            self._com = 11
        else:
            self._com = 12

    def check_command(self, com):
        if _ruby_truthy(com != -1):
            right_input = False

            def _block_1185(i, index):
                if _ruby_truthy(index == self._com_index):
                    self.command_list_check(i)
                    if _ruby_truthy(self._com == com):
                        right_input = True
            self._chain_command.each_with_index(_block_1185)
        else:
            self.command_list_check(self._com_index)
            right_input = True
        if _ruby_truthy(right_input):
            return self.next_command()
        else:
            return self.wrong_command(0)

    def next_command(self):
        self._com_index += 1
        Audio.se_play(RubyString('Audio/SE/') + self.CHAIN_RIGHT_SE, 100, 100)
        if _ruby_truthy(self._com_index == len(self._chain_command)):
            self._phase = 9
            self._success = True
            return
        return self.refresh_button_command()

    def wrong_command(self, type=0):
        _aset(self._wrong_commnad, 0, True)
        _aset(self._wrong_commnad, 1, type)
        self._skill_name.bitmap().clear()
        wname = self.CHAIN_MISSED_WORDS[0] if _ruby_truthy(type == 0) else self.CHAIN_MISSED_WORDS[1]
        return self._skill_name.bitmap().draw_text(0, 0, 200, 32, str(wname), 1)

    def missed(self):
        self._success = False
        self._phase = 9
Chain_Actions = _reopen_class(Chain_Actions, _base_Chain_Actions)
_base_Window_BattleActor = globals().get('Window_BattleActor', Window_BattleStatus)

class Window_BattleActor(_base_Window_BattleActor):
    mog_active_chain_update = locals().get('update') or getattr(_base_Window_BattleActor, 'update', None)

    def update(self):
        pre_index = self.index()
        self.mog_active_chain_update()
        if _ruby_truthy(self.index() != pre_index):
            return self.set_chain_target()

    def set_chain_target(self):
        if _ruby_truthy(not self.active()):
            return
        g.game_temp.chain_ot = g.game_party.battle_members()[self.index()]
    mog_acitve_chain_show = locals().get('show') or getattr(_base_Window_BattleActor, 'show', None)

    def show(self):
        g.game_temp.chain_ot = g.game_party.battle_members()[0]
        return self.mog_acitve_chain_show()
Window_BattleActor = _reopen_class(Window_BattleActor, _base_Window_BattleActor)
_base_Window_BattleEnemy = globals().get('Window_BattleEnemy', Window_Selectable)

class Window_BattleEnemy(_base_Window_BattleEnemy):
    mog_active_chain_update = locals().get('update') or getattr(_base_Window_BattleEnemy, 'update', None)

    def update(self):
        pre_index = self.index()
        self.mog_active_chain_update()
        if _ruby_truthy(self.index() != pre_index):
            return self.set_chain_target()

    def set_chain_target(self):
        if _ruby_truthy(not self.active()):
            return
        g.game_temp.chain_ot = g.game_troop.alive_members()[self.index()]
    mog_acitve_chain_show = locals().get('show') or getattr(_base_Window_BattleEnemy, 'show', None)

    def show(self):
        g.game_temp.chain_ot = g.game_troop.alive_members()[0]
        return self.mog_acitve_chain_show()
Window_BattleEnemy = _reopen_class(Window_BattleEnemy, _base_Window_BattleEnemy)
# Transpiled by SnakeOil
_base_MOG_MENU = globals().get('MOG_MENU', RubyObject)

class MOG_MENU(_base_MOG_MENU):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([1, 0])
    COMMAND_POSITION = Array([32, 84])
    COMMAND_POSITION_2 = Array([10, 100])
    COMMAND_SPACE = 20
    COMMAND_NAME_POSITION = Array([0, 0])
    COMMAND_NAME_POSITION_2 = Array([220, 48])
    ACTOR_SPACE = 100
    ACTOR_POSITION = Array([240, 0])
    ACTOR_LAYOUT_POSITON = Array([0, 315])
    ACTOR_HP1_POSITON = Array([28, 355])
    ACTOR_HP2_POSITON = Array([50, 370])
    ACTOR_MP1_POSITON = Array([28, 386])
    ACTOR_MP2_POSITON = Array([50, 401])
    ACTOR_HP_METER_POSITON = Array([29, 369])
    ACTOR_MP_METER_POSITON = Array([29, 400])
    ACTOR_LEVEL_POSITON = Array([33, 325])
    ACTOR_STATES_POSITION = Array([63, 323])
    MEMBERS_FACE_POSITION = Array([150, 55])
    MEMBERS_FACE_SPACE = 64
    MEMBERS_ARROW_LAYOUT_POSITION = Array([217, 40])
    MEMBERS_ARROW_1_POSITION = Array([180, 40])
    MEMBERS_ARROW_2_POSITION = Array([300, 40])
    TIME_NUMBER_POS = Array([510, 10])
    GOLD_NUMBER_POS = Array([170, 450])
    LOCATION_POS = Array([430, 440])
MOG_MENU = _reopen_class(MOG_MENU, _base_MOG_MENU)
_base_MOG_MENU_ITEM = globals().get('MOG_MENU_ITEM', RubyObject)

class MOG_MENU_ITEM(_base_MOG_MENU_ITEM):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([0, 0])
    COMMAND_POSITION = Array([0, 69])
    BUTTON_POSITION = Array([210, 30])
    BUTTON_SPACE = 90
MOG_MENU_ITEM = _reopen_class(MOG_MENU_ITEM, _base_MOG_MENU_ITEM)
_base_MOG_MENU_SKILL = globals().get('MOG_MENU_SKILL', RubyObject)

class MOG_MENU_SKILL(_base_MOG_MENU_SKILL):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([0, 0])
MOG_MENU_SKILL = _reopen_class(MOG_MENU_SKILL, _base_MOG_MENU_SKILL)
_base_MOG_ACTOR_SKILL_STATUS = globals().get('MOG_ACTOR_SKILL_STATUS', RubyObject)

class MOG_ACTOR_SKILL_STATUS(_base_MOG_ACTOR_SKILL_STATUS):
    MEMBERS_SPACE = 80
    LAYOUT_POSITION = Array([155, 0])
    PAR_POSITION = Array([0, 0])
    FACE_POSITION = Array([-13, -3])
    HP_METER_POSITION = Array([158, 15])
    MP_METER_POSITION = Array([177, 35])
    STATES_POSITION = Array([71, 36])
    STATES_SCROLLING_ANIMATION = False
    NAME_POSITION = Array([105, 34])
    FONT_SIZE = 18
    FONT_BOLD = True
MOG_ACTOR_SKILL_STATUS = _reopen_class(MOG_ACTOR_SKILL_STATUS, _base_MOG_ACTOR_SKILL_STATUS)
_base_MOG_MENU_EQUIP = globals().get('MOG_MENU_EQUIP', RubyObject)

class MOG_MENU_EQUIP(_base_MOG_MENU_EQUIP):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([0, 0])
    FONT_SIZE = 18
    FONT_BOLD = True
    FONT_ITALIC = False
MOG_MENU_EQUIP = _reopen_class(MOG_MENU_EQUIP, _base_MOG_MENU_EQUIP)
_base_MOG_EQUIP_STATUS = globals().get('MOG_EQUIP_STATUS', RubyObject)

class MOG_EQUIP_STATUS(_base_MOG_EQUIP_STATUS):
    LAYOUT_POSITION = Array([0, 80])
    FACE_POSITION = Array([120, -45])
    PAR_POSITION = Array([5, 32])
    NAME_POSITION = Array([15, -5])
    FONT_SIZE = 18
    FONT_BOLD = True
MOG_EQUIP_STATUS = _reopen_class(MOG_EQUIP_STATUS, _base_MOG_EQUIP_STATUS)
_base_MOG_MENU_STATUS = globals().get('MOG_MENU_STATUS', RubyObject)

class MOG_MENU_STATUS(_base_MOG_MENU_STATUS):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([1, 0])
MOG_MENU_STATUS = _reopen_class(MOG_MENU_STATUS, _base_MOG_MENU_STATUS)
_base_MOG_MENU_PARTY = globals().get('MOG_MENU_PARTY', RubyObject)

class MOG_MENU_PARTY(_base_MOG_MENU_PARTY):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([0, 0])
MOG_MENU_PARTY = _reopen_class(MOG_MENU_PARTY, _base_MOG_MENU_PARTY)
_base_MOG_MENU_SAVE = globals().get('MOG_MENU_SAVE', RubyObject)

class MOG_MENU_SAVE(_base_MOG_MENU_SAVE):
    FILES_MAX = 15
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([1, 0])
MOG_MENU_SAVE = _reopen_class(MOG_MENU_SAVE, _base_MOG_MENU_SAVE)
_base_MOG_MENU_END = globals().get('MOG_MENU_END', RubyObject)

class MOG_MENU_END(_base_MOG_MENU_END):
    NUMBER_OF_PARTICLES = 20
    BACKGROUND_SCROLL_SPEED = Array([0, 0])
MOG_MENU_END = _reopen_class(MOG_MENU_END, _base_MOG_MENU_END)
_base_MOG_ACTOR_MENU_STATUS = globals().get('MOG_ACTOR_MENU_STATUS', RubyObject)

class MOG_ACTOR_MENU_STATUS(_base_MOG_ACTOR_MENU_STATUS):
    LAYOUT_POSITION = Array([475, 115])
    FACE_POSITION = Array([48, -32])
    PAR_POSITION = Array([5, 64])
    STATES_POSITION = Array([15, 25])
    STATES_SCROLLING_ANIMATION = False
    NAME_POSITION = Array([10, 60])
    FONT_SIZE = 18
    FONT_BOLD = True
MOG_ACTOR_MENU_STATUS = _reopen_class(MOG_ACTOR_MENU_STATUS, _base_MOG_ACTOR_MENU_STATUS)
_base_MOG_MEMBERS_LAYOUT = globals().get('MOG_MEMBERS_LAYOUT', RubyObject)

class MOG_MEMBERS_LAYOUT(_base_MOG_MEMBERS_LAYOUT):
    MEMBERS_SPACE = 80
    LAYOUT_POSITION = Array([3, 160])
    PAR_POSITION = Array([0, 0])
    FACE_POSITION = Array([0, -2])
    HP_METER_POSITION = Array([12, 37])
    MP_METER_POSITION = Array([86, 37])
    SCOPE_TEXT_POSITION = Array([0, 170])
    ARROW_1_POSITION = Array([50, 55])
    ARROW_2_POSITION = Array([50, 4])
    NAME_POSITION = Array([42, 38])
    FONT_SIZE = 18
    FONT_BOLD = True
MOG_MEMBERS_LAYOUT = _reopen_class(MOG_MEMBERS_LAYOUT, _base_MOG_MEMBERS_LAYOUT)
_base_MOG_ACTOR_MENU_PARTY = globals().get('MOG_ACTOR_MENU_PARTY', RubyObject)

class MOG_ACTOR_MENU_PARTY(_base_MOG_ACTOR_MENU_PARTY):
    FACE_POSITION = Array([390, 96])
    NAME_POSITION = Array([390, 73])
    FONT_SIZE = 16
    FONT_BOLD = True
MOG_ACTOR_MENU_PARTY = _reopen_class(MOG_ACTOR_MENU_PARTY, _base_MOG_ACTOR_MENU_PARTY)
_base_MOG_MENU_BASE = globals().get('MOG_MENU_BASE', RubyObject)

class MOG_MENU_BASE(_base_MOG_MENU_BASE):
    pass
MOG_MENU_BASE = _reopen_class(MOG_MENU_BASE, _base_MOG_MENU_BASE)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_monogatari', True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('menu_index')
    attr_accessor('actor_menu_temp')
    attr_accessor('item_scope')
    attr_accessor('temp_actor_equip')
    mog_menu_index_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._menu_index = 0
        self._actor_menu_temp = -1
        self._item_scope = 0
        self._temp_actor_equip = None
        self.mog_menu_index_initialize()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Map(_base_Scene_Map):
    mog_menu_monogatari_update_call_menu = locals().get('update_call_menu') or getattr(_base_Scene_Map, 'update_call_menu', None)

    def update_call_menu(self):
        if _ruby_truthy(len(g.game_party.members()) == 0):
            self._call_menu = False
            return
        return self.mog_menu_monogatari_update_call_menu()
    mog_menu_monogatari_call_menu = locals().get('call_menu') or getattr(_base_Scene_Map, 'call_menu', None)

    def call_menu(self):
        g.game_temp.menu_index = 0
        return self.mog_menu_monogatari_call_menu()
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Window_Command = globals().get('Window_Command', Window_Selectable)

class Window_Command(_base_Window_Command):
    attr_reader('list')
Window_Command = _reopen_class(Window_Command, _base_Window_Command)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):
    attr_accessor('menu_actor_id')
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def gain_tp(self, actor_id, value):
        if _ruby_truthy(g.game_party.members()[actor_id] == None):
            return
        g.game_party.members()[actor_id].tp += value.truncate()

    def lose_tp(self, actor_id, value):
        if _ruby_truthy(g.game_party.members()[actor_id] == None):
            return
        g.game_party.members()[actor_id].tp -= value.truncate()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def menu(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/'), filename)

    @_classmethod
    def menu_main(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Main/'), filename)

    @_classmethod
    def menu_item(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Item/'), filename)

    @_classmethod
    def menu_skill(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Skill/'), filename)

    @_classmethod
    def menu_equip(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Equip/'), filename)

    @_classmethod
    def menu_status(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Status/'), filename)

    @_classmethod
    def menu_save(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Save/'), filename)

    @_classmethod
    def menu_party(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/Party/'), filename)

    @_classmethod
    def menu_end(self, filename):
        return self.load_bitmap(RubyString('Graphics/Menus/End/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('pre_cache_main_menu')
    attr_accessor('pre_cache_actor_menu')
    attr_accessor('pre_cache_item_menu')
    attr_accessor('pre_cache_skill_menu')
    attr_accessor('pre_cache_equip_menu')
    attr_accessor('pre_cache_status_menu')
    attr_accessor('pre_cache_party_menu')
    attr_accessor('pre_cache_file_menu')
    attr_accessor('pre_cache_end_menu')
    attr_accessor('pre_cache_icon')
    attr_accessor('pre_symbol')

    def pre_cache_atelier_menu(self):
        self._pre_cache_main_menu = Array([])
        self._pre_cache_item_menu = Array([])
        self._pre_cache_skill_menu = Array([])
        self._pre_cache_equip_menu = Array([])
        self._pre_cache_status_menu = Array([])
        self._pre_cache_party_menu = Array([])
        self._pre_cache_file_menu = Array([])
        self._pre_cache_end_menu = Array([])
        self._pre_symbol = RubyString('')
        if _ruby_truthy(self.can_pre_cache_icon_is()):
            self.execute_pre_cache_icon()
        self.execute_pre_cache_actor()
        self.execute_pre_cache_main_menu()
        self.execute_pre_cache_item_menu()
        self.execute_pre_cache_skill_menu()
        self.execute_pre_cache_equip_menu()
        self.execute_pre_cache_status_menu()
        self.execute_pre_cache_file_menu()
        self.execute_pre_cache_party_menu()
        return self.execute_pre_cache_end_menu()

    def execute_pre_cache_icon(self):
        self._pre_cache_icon = Cache.system(RubyString('Iconset'))

    def can_pre_cache_icon_is(self):
        if _ruby_truthy(self._pre_cache_icon == None):
            return True
        return _rescue(lambda: True if _ruby_truthy(self._pre_cache_icon.disposed_is()) else None, False)
        return False
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    mog_atelier_menu_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

    def __init__(self):
        if _ruby_truthy(g.game_temp.can_pre_cache_icon_is()):
            g.game_temp.pre_cache_atelier_menu()
        self.mog_atelier_menu_initialize()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
_base_Particles_Menu = globals().get('Particles_Menu', globals().get('Sprite', _RGSS.Sprite))

class Particles_Menu(_base_Particles_Menu):

    def __init__(self, viewport=None):
        super().__init__(viewport)
        self._speed_x = 0
        self._speed_y = 0
        self._speed_a = 0
        self.bitmap = Cache.menu(RubyString('Particles'))
        self.blend_type = 0
        self.z = 1
        self.reset_setting(True)

    def reset_setting(self, initial=False):
        zoom = (50 + rand(100)) / 100.1
        self.zoom_x = zoom
        self.zoom_y = zoom
        self.x = rand(576) - 160
        self.y = rand(480) if _ruby_truthy(initial == True) else 512
        self.opacity = 0
        self._speed_y = -(1 + rand(3))
        self._speed_x = 1 + rand(2)
        self._speed_a = 1 + rand(2)

    def dispose(self):
        super().dispose()
        if _ruby_truthy(self.bitmap() != None):
            return self.bitmap().dispose()

    def update(self):
        super().update()
        self.x += self._speed_x
        self.y += self._speed_y
        self.opacity += 5
        if _ruby_truthy(self.can_reset_setting_is()):
            return self.reset_setting()

    def can_reset_setting_is(self):
        if _ruby_truthy(self.y() < -50):
            return True
        if _ruby_truthy(self.x() > 576):
            return True
        return False
Particles_Menu = _reopen_class(Particles_Menu, _base_Particles_Menu)
_base_Members_Windows_Status = globals().get('Members_Windows_Status', Window_Selectable)

class Members_Windows_Status(_base_Members_Windows_Status):
    attr_reader('pending_index')

    def __init__(self, x=0, y=0):
        super().__init__(x, y, self.window_width(), self.window_height())
        self.windowskin = Cache.menu(RubyString(''))
        self.opacity = 0
        self.contents_opacity = 0
        self.visible = False
        self._input_lag = 0
        self._old_index = -1
        self._pending_index = -1
        self.refresh()

    def window_width(self):
        pass

    def window_height(self):
        pass

    def cursor_movable_is(self):
        return ((((self.active() and self.open_is()) and (not self._cursor_fix)) and (not self._cursor_all)) and self.item_max() > 0) and self._input_lag == 0

    def item_max(self):
        return len(g.game_party.members())

    def item_height(self):
        return (self.height() - self.standard_padding() * 2) / 4

    def draw_item_background(self, index):
        pass

    def set_pending_index(self, index):
        last_pending_index = self._pending_index
        self._pending_index = index

    def process_ok(self):
        if not _ruby_truthy(self._cursor_all):
            g.game_party.target_actor = g.game_party.members()[self.index()]
        return self.call_ok_handler()

    def select_last(self):
        return self.select(g.game_party.target_actor().index() or 0)

    def select_for_item(self, item):
        self._cursor_fix = item.for_user_is()
        self._cursor_all = item.for_all_is()
        if _ruby_truthy(self._cursor_fix):
            return self.select(g.game_party.menu_actor().index())
        elif _ruby_truthy(self._cursor_all):
            return self.select(0)
        else:
            self._index = 0 if _ruby_truthy(self._index < 0) else self._index

    def draw_item(self, index):
        pass

    def process_cursor_move2(self):
        if not _ruby_truthy(self.cursor_movable_is()):
            return
        last_index = self._index
        if _ruby_truthy(Input.repeat_is('RIGHT')):
            self.cursor_down(Input.trigger_is('RIGHT'))
        if _ruby_truthy(Input.repeat_is('LEFT')):
            self.cursor_up(Input.trigger_is('LEFT'))
        if _ruby_truthy(self._index != last_index):
            return Sound.play_cursor()

    def update(self):
        super().update()
        if _ruby_truthy(self._input_lag > 0):
            self._input_lag -= 1
        if _ruby_truthy(self._old_index != self._index):
            self._old_index = self._index
            self._input_lag = 5
Members_Windows_Status = _reopen_class(Members_Windows_Status, _base_Members_Windows_Status)
_base_Members_Menu = globals().get('Members_Menu', RubyObject)

class Members_Menu(_base_Members_Menu):
    include(lambda: MOG_MEMBERS_LAYOUT)
    attr_accessor('actor')

    def __init__(self, actor, index):
        self._actor = actor
        self._index = index
        self._index_old = -1
        self._com_index = 0
        self._max_index = len(g.game_party.members()) - 1
        self._active = False
        self._active_old = False
        self._opac = 0
        self._opac_active = Array([0, 0])
        self._par = Array([])
        self._float = Array([0, 0, 0])
        self.set_old_parameter()
        self.create_sprites()
        if _ruby_truthy(self._index == 0):
            self.create_sprites_support()

    def create_sprites(self):
        self._meter_image = g.game_temp.pre_cache_actor_menu()[6]
        self._meter_cw = self._meter_image.width()
        self._meter_ch = self._meter_image.height() / 2
        self._parameter_number = g.game_temp.pre_cache_actor_menu()[2]
        self._parameter_cw = self._parameter_number.width() / 10
        self._parameter_ch = self._parameter_number.height()
        self._visible = False
        self.create_layout()
        self.create_parameter()
        self.create_face()
        self.create_name()
        self.create_hp_meter()
        self.create_mp_meter()
        self._next_pos = Array([-self._layout.width() - 64, 0])
        self._now_index = Array([-self._layout.width() - 64, 0, 0])
        self._before_index = Array([-self._layout.width() - 64, 0, 0])
        self._next_index = Array([-self._layout.width() - 64, 0, 0])
        self.set_position(-self._layout.width() - 64, 0)
        return self.set_opacity(0)

    def create_sprites_support(self):
        self.create_scope_all()
        return self.create_arrow()

    def create_scope_all(self):
        self._scope = Sprite()
        self._scope.bitmap = g.game_temp.pre_cache_actor_menu()[4]
        self._scope_cw = self._scope.bitmap().width()
        self._org_pos_scope = Array([self.SCOPE_TEXT_POSITION[0], self.SCOPE_TEXT_POSITION[1], self.SCOPE_TEXT_POSITION[0] - self._scope_cw])
        self._scope.x = self._org_pos_scope[2]
        self._scope.y = self._org_pos_scope[1]
        self._scope.z = 15

    def update_scope(self):
        if _ruby_truthy(self._active and self.all_targets()):
            if _ruby_truthy(self._scope.x() < self._org_pos_scope[0]):
                self._scope.x += 15
                if _ruby_truthy(self._scope.x() >= self._org_pos_scope[0]):
                    self._scope.x = self._org_pos_scope[0]
        elif _ruby_truthy(self._scope.x() > self._org_pos_scope[2]):
            self._scope.x -= 15
            if _ruby_truthy(self._scope.x() <= self._org_pos_scope[2]):
                self._scope.x = self._org_pos_scope[2]

    def create_arrow(self):
        self._arrow_float = Array([0, 0, 0])
        self._arrow_np_1 = Array([0, 0])
        self._arrow_np_2 = Array([0, 0])
        self._arrow_image = g.game_temp.pre_cache_actor_menu()[5]
        self._arrow_image_cw = self._arrow_image.width()
        self._arrow_image_ch = self._arrow_image.height()
        self._arrow_1 = Sprite()
        self._arrow_1.bitmap = Bitmap(self._arrow_image_cw, self._arrow_image_ch)
        self._arrow_cw = self._arrow_1.bitmap().width()
        self._org_pos_arrow_1 = Array([self.ARROW_1_POSITION[0], self.ARROW_1_POSITION[1]])
        self._arrow_1.x = self._org_pos_arrow_1[0]
        self._arrow_1.y = self._org_pos_arrow_1[1]
        self._arrow_1.z = 15
        self._arrow_1.opacity = 0
        self._arrow_2 = Sprite()
        self._arrow_2.bitmap = Bitmap(self._arrow_image_cw, self._arrow_image_ch)
        self._arrow_2.ox = self._arrow_2.bitmap().width() / 2
        self._arrow_2.oy = self._arrow_2.bitmap().height() / 2
        self._arrow_2.angle = 180
        ar_y = self.MEMBERS_SPACE * 4 + self.ARROW_2_POSITION[1]
        self._org_pos_arrow_2 = Array([self.ARROW_2_POSITION[0] + self._arrow_2.ox(), ar_y])
        self._arrow_2.x = self._org_pos_arrow_2[0]
        self._arrow_2.y = self._org_pos_arrow_2[1]
        self._arrow_2.z = 15
        self._arrow_2.opacity = 0
        self._arrow_time_1 = 0
        self._arrow_time_2 = 0
        self.refresh_arrow(0, self._arrow_1, 0)
        return self.refresh_arrow(1, self._arrow_2, 0)

    def refresh_arrow(self, arrow, sprite, type):
        sprite.bitmap().clear()
        h = self._arrow_image_ch * type
        a_rect = Rect(0, h, self._arrow_image_cw, self._arrow_image_ch)
        sprite.bitmap().blt(0, 0, self._arrow_image, a_rect)
        if _ruby_truthy(arrow == 0):
            self._arrow_time_1 = 20
        if _ruby_truthy(arrow == 1):
            self._arrow_time_2 = 20

    def update_arrow(self):
        self.update_arrow_visible()
        return self.update_arrow_float_animation()

    def update_arrow_type(self):
        if _ruby_truthy(self._arrow_time_1 > 0):
            self._arrow_time_1 -= 1
            if _ruby_truthy(self._arrow_time_1 == 0):
                self.refresh_arrow(0, self._arrow_1, 0)
        if _ruby_truthy(self._arrow_time_2 > 0):
            self._arrow_time_2 -= 1
            if _ruby_truthy(self._arrow_time_2 == 0):
                return self.refresh_arrow(1, self._arrow_2, 0)

    def refresh_arrow_type(self):
        return
        if _ruby_truthy(self._index_old > self._com_index):
            self.refresh_arrow(0, self._arrow_1, 1)
        else:
            self.refresh_arrow(1, self._arrow_2, 1)

    def update_arrow_visible(self):
        if _ruby_truthy(self.can_arrow_visible_is()):
            self._arrow_1.opacity += 15
            self._arrow_2.opacity += 15
            self._arrow_np_1 = Array([self._org_pos_arrow_1[0], self._org_pos_arrow_1[1]])
            self._arrow_np_2 = Array([self._org_pos_arrow_2[0], self._org_pos_arrow_2[1]])
        else:
            self._arrow_1.opacity -= 10
            self._arrow_2.opacity -= 10
            self._arrow_np_1 = Array([-self._arrow_cw, self._org_pos[1]])
            self._arrow_np_2 = Array([-self._arrow_cw + self._arrow_2.ox(), self._org_pos[1] + self._arrow_2.oy()])

    def update_slide_arrow(self, type, sprite, cp, np):
        if _ruby_truthy(type == 1):
            cp -= self._arrow_float[1]
        sp = 2 + abs(cp - np) / 20
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp + self._arrow_float[1]

    def can_arrow_visible_is(self):
        if _ruby_truthy(not self._active):
            return False
        if _ruby_truthy(self.all_targets()):
            return False
        if _ruby_truthy(len(g.game_party.members()) < 2):
            return False
        return True

    def update_arrow_float_animation(self):
        self._arrow_float[2] += 1
        if _ruby_truthy(self._arrow_float[2] > 2):
            _aset(self._arrow_float, 2, 0)
            self._arrow_float[0] += 1
            if self._arrow_float[0] in range(1, 11 + 1):
                self._arrow_float[1] += 1
            elif self._arrow_float[0] in range(12, 22 + 1):
                self._arrow_float[1] -= 1
            else:
                _aset(self._arrow_float, 0, 0)
                _aset(self._arrow_float, 1, 0)
        self.update_slide_arrow(0, self._arrow_1, self._arrow_1.x(), self._arrow_np_1[0])
        self.update_slide_arrow(1, self._arrow_1, self._arrow_1.y(), self._arrow_np_1[1])
        self.update_slide_arrow(0, self._arrow_2, self._arrow_2.x(), self._arrow_np_2[0])
        return self.update_slide_arrow(1, self._arrow_2, self._arrow_2.y(), self._arrow_np_2[1])

    def update_support(self):
        self.update_scope()
        return self.update_arrow()

    def set_old_parameter(self):
        self._par.clear()
        self._par = Array([self._actor.hp(), self._actor.mhp(), self._actor.mp(), self._actor.mmp(), self._actor.level()])

    def members_space(self):
        return self.LAYOUT_POSITION[1] + self._index * self.MEMBERS_SPACE

    def dispose(self):
        self.dispose_layout()
        self.dispose_parameter()
        self.dispose_face()
        self.dispose_name()
        self.dispose_hp_meter()
        self.dispose_mp_meter()
        if _ruby_truthy(self._index == 0):
            return self.dispose_support()

    def dispose_support(self):
        self.dispose_scope()
        return self.dispose_arrow()

    def dispose_layout(self):
        return self._layout.dispose()

    def dispose_scope(self):
        return self._scope.dispose()

    def dispose_arrow(self):
        self._arrow_1.bitmap().dispose()
        self._arrow_1.dispose()
        self._arrow_2.bitmap().dispose()
        return self._arrow_2.dispose()

    def dispose_parameter(self):
        self._parameter.bitmap().dispose()
        return self._parameter.dispose()

    def dispose_face(self):
        return self._face.dispose()

    def dispose_hp_meter(self):
        self._hp_meter.bitmap().dispose()
        return self._hp_meter.dispose()

    def dispose_mp_meter(self):
        self._mp_meter.bitmap().dispose()
        return self._mp_meter.dispose()

    def dispose_name(self):
        self._name.bitmap().dispose()
        return self._name.dispose()

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = Cache.menu(RubyString('Actor_Layout_1'))
        self._org_pos = Array([self.LAYOUT_POSITION[0], self.LAYOUT_POSITION[1]])
        self._layout.x = self._org_pos[0]
        self._layout.y = self._org_pos[1]
        self._layout.z = 10

    def create_parameter(self):
        self._parameter = Sprite()
        self._parameter.bitmap = Bitmap(self._layout.bitmap().width(), self._layout.bitmap().height())
        self._org_pos_par = Array([self._org_pos[0] + self.PAR_POSITION[0], self._org_pos[1] + self.PAR_POSITION[1]])
        self._parameter.x = self._org_pos_par[0]
        self._parameter.y = self._org_pos_par[1]
        self._parameter.z = 12
        return self.refresh_parameter()

    def create_hp_meter(self):
        self._hp_meter_old = Array([-1, -1])
        self._hp_meter = Sprite()
        self._hp_meter.bitmap = Bitmap(self._meter_cw, self._meter_ch)
        self._org_pos_hp = Array([self._org_pos[0] + self.HP_METER_POSITION[0], self._org_pos[1] + self.HP_METER_POSITION[1]])
        self._hp_meter.x = self._org_pos_hp[0]
        self._hp_meter.y = self._org_pos_hp[1]
        self._hp_meter.z = 11

    def refresh_hp_meter(self):
        _aset(self._hp_meter_old, 0, self._actor.hp())
        _aset(self._hp_meter_old, 1, self._actor.mhp())
        self._hp_meter.bitmap().clear()
        width_range = self._meter_cw * self._actor.hp() / self._actor.mhp()
        m_rect = Rect(0, 0, width_range, self._meter_ch)
        return self._hp_meter.bitmap().blt(0, 0, self._meter_image, m_rect)

    def create_mp_meter(self):
        self._mp_meter_old = Array([-1, -1])
        self._mp_meter = Sprite()
        self._mp_meter.bitmap = Bitmap(self._meter_cw, self._meter_ch)
        self._org_pos_mp = Array([self._org_pos[0] + self.MP_METER_POSITION[0], self._org_pos[1] + self.MP_METER_POSITION[1]])
        self._mp_meter.x = self._org_pos_mp[0]
        self._mp_meter.y = self._org_pos_mp[1]
        self._mp_meter.z = 11

    def refresh_mp_meter(self):
        _aset(self._mp_meter_old, 0, self._actor.mp())
        _aset(self._mp_meter_old, 1, self._actor.mmp())
        self._mp_meter.bitmap().clear()
        width_range = _rescue(lambda: self._meter_cw * self._actor.mp() / self._actor.mmp(), None)
        if _ruby_truthy(width_range == None):
            width_range = 0
        m_rect = Rect(0, self._meter_ch, width_range, self._meter_ch)
        return self._mp_meter.bitmap().blt(0, 0, self._meter_image, m_rect)

    def refresh_parameter(self):
        self.set_old_parameter()
        self._parameter.bitmap().clear()
        value = self._actor.level()
        x = 146
        y = 8
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.hp()
        x = 72
        y = 24
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mp()
        x = 146
        y = 24
        return self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)

    def refresh_number(self, sprite, image, value, number_cw, number_ch, x, y):
        number = str(abs(value)).split('')
        x2 = -number_cw * len(number)
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            sprite.bitmap().blt(x + x2 + number_cw * i, y, image, nsrc_rect)

    def create_face(self):
        self._face = Sprite()
        self._org_pos_face = Array([self._org_pos[0] + self.FACE_POSITION[0], self._org_pos[1] + self.FACE_POSITION[1]])
        self._face.x = self._org_pos_face[0]
        self._face.y = self._org_pos_face[1]
        self._face.z = 11
        return self.refresh_face()

    def refresh_face(self):
        face_name = RubyString('Face_B') + str(self._actor.id())
        self._face.bitmap = Cache.menu(str(face_name))

    def create_name(self):
        self._name = Sprite()
        self._name.bitmap = Bitmap(140, 32)
        self._name.bitmap().font().size = self.FONT_SIZE
        self._name.bitmap().font().bold = self.FONT_BOLD
        self._org_pos_name = Array([self._org_pos[0] + self.NAME_POSITION[0], self._org_pos[1] + self.NAME_POSITION[1]])
        self._name.x = self._org_pos_name[0]
        self._name.y = self._org_pos_name[1]
        self._name.z = 11
        return self.refresh_name()

    def refresh_name(self):
        self._name.bitmap().clear()
        return self._name.bitmap().draw_text(0, 0, 140, 32, str(self._actor.name()), 0)

    def set_actor(self, actor):
        self._actor = actor

    def can_refresh_hp_meter_is(self):
        if _ruby_truthy(self._hp_meter_old[0] != self._actor.hp()):
            return True
        if _ruby_truthy(self._hp_meter_old[1] != self._actor.mhp()):
            return True
        return False

    def can_refresh_mp_meter_is(self):
        if _ruby_truthy(self._mp_meter_old[0] != self._actor.mp()):
            return True
        if _ruby_truthy(self._mp_meter_old[1] != self._actor.mmp()):
            return True
        return False

    def can_refresh_parameter_is(self):
        if _ruby_truthy(self._par[0] != self._actor.hp()):
            return True
        if _ruby_truthy(self._par[1] != self._actor.mhp()):
            return True
        if _ruby_truthy(self._par[2] != self._actor.mp()):
            return True
        if _ruby_truthy(self._par[3] != self._actor.mmp()):
            return True
        if _ruby_truthy(self._par[4] != self._actor.level()):
            return True
        return False

    def refresh_visible(self):
        if _ruby_truthy(self.can_visible_is()):
            return self.set_visible(True)
        else:
            return self.set_visible(False)

    def set_index(self):
        _aset(self._now_index, 0, self._com_index)
        _aset(self._before_index, 0, self._com_index - 1)
        _aset(self._next_index, 0, self._com_index + 1)
        if _ruby_truthy(self._before_index[0] < 0):
            _aset(self._before_index, 0, self._max_index)
        if _ruby_truthy(self._next_index[0] > self._max_index):
            return _aset(self._next_index, 0, 0)

    def can_visible_is(self):
        if _ruby_truthy(self._index == self._now_index[0]):
            return True
        if _ruby_truthy(self._index == self._next_index[0]):
            return True
        if _ruby_truthy(self._index == self._before_index[0]):
            return True
        return False

    def set_visible(self, value):
        self._visible = value
        return
        self._layout.visible = self._visible
        self._parameter.visible = self._visible
        self._hp_meter.visible = self._visible
        self._mp_meter.visible = self._visible
        self._face.visible = self._visible
        self._name.visible = self._visible

    def update_position(self):
        self.update_slide(0, self._layout, self._layout.x(), self._next_pos[0] + self._org_pos[0])
        self.update_slide(1, self._layout, self._layout.y(), self._next_pos[1] + self._org_pos[1])
        self.update_slide(0, self._parameter, self._parameter.x(), self._next_pos[0] + self._org_pos_par[0])
        self.update_slide(1, self._parameter, self._parameter.y(), self._next_pos[1] + self._org_pos_par[1])
        self.update_slide(0, self._hp_meter, self._hp_meter.x(), self._next_pos[0] + self._org_pos_hp[0])
        self.update_slide(1, self._hp_meter, self._hp_meter.y(), self._next_pos[1] + self._org_pos_hp[1])
        self.update_slide(0, self._mp_meter, self._mp_meter.x(), self._next_pos[0] + self._org_pos_mp[0])
        self.update_slide(1, self._mp_meter, self._mp_meter.y(), self._next_pos[1] + self._org_pos_mp[1])
        self.update_slide(0, self._face, self._face.x(), self._next_pos[0] + self._org_pos_face[0])
        self.update_slide(1, self._face, self._face.y(), self._next_pos[1] + self._org_pos_face[1])
        self.update_slide(0, self._name, self._name.x(), self._next_pos[0] + self._org_pos_name[0])
        return self.update_slide(1, self._name, self._name.y(), self._next_pos[1] + self._org_pos_name[1])

    def update_float(self):
        self._float[2] += 1
        if _ruby_truthy(self._float[2] > 5):
            _aset(self._float, 2, 0)
            self._float[0] += 1
            if self._float[0] in range(1, 5 + 1):
                self._float[1] -= 1
            elif self._float[0] in range(6, 15 + 1):
                self._float[1] += 1
            elif self._float[0] in range(16, 20 + 1):
                self._float[1] -= 1
            else:
                self._float = Array([0, 0, 0])

    def update_slide(self, type, sprite, cp, np):
        if _ruby_truthy(type == 1):
            cp -= self._float[1]
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp + self._float[1]

    def all_targets(self):
        if _ruby_truthy(g.game_temp.item_scope() == 8):
            return True
        if _ruby_truthy(g.game_temp.item_scope() == 10):
            return True
        return False

    def update_opacity(self):
        if _ruby_truthy(self._visible):
            if _ruby_truthy(self.all_targets()):
                if _ruby_truthy(self._max_index == 0):
                    self._next_pos = Array([0, 0])
                elif _ruby_truthy(self._index == self._before_index[0]):
                    self._next_pos = Array([0, -self.MEMBERS_SPACE])
                elif _ruby_truthy(self._index == self._next_index[0]):
                    self._next_pos = Array([0, self.MEMBERS_SPACE])
                else:
                    self._next_pos = Array([0, 0])
                self.update_opacity_active()
                self.update_float()
            elif _ruby_truthy((self._index == self._before_index[0] or self._index == self._next_index[0]) and self._max_index != 0):
                opac_limit = 170
                if _ruby_truthy(self._opac > opac_limit):
                    self._opac -= 10
                    if _ruby_truthy(self._opac < opac_limit):
                        self._opac = opac_limit
                elif _ruby_truthy(self._opac < opac_limit):
                    self._opac += 10
                    if _ruby_truthy(self._opac > opac_limit):
                        self._opac = opac_limit
                elif True:
                    pass
                self._float = Array([0, 0, 0])
            else:
                self.update_opacity_active()
                self.update_float()
        else:
            if _ruby_truthy(self._opac > 0):
                self._opac -= 10
            if _ruby_truthy(self._opac < 0):
                self._opac = 0
            self._float = Array([0, 0, 0])
        return self.set_opacity(self._opac)

    def update_opacity_active(self):
        self._opac_active[0] += 1
        if self._opac_active[0] in range(1, 30 + 1):
            self._opac_active[1] += 4
        elif self._opac_active[0] in range(31, 60 + 1):
            self._opac_active[1] -= 4
        else:
            _aset(self._opac_active, 1, 0)
            _aset(self._opac_active, 0, 0)
        self._opac = 160 + self._opac_active[1]

    def set_opacity(self, opac):
        self._layout.opacity = opac
        self._layout.opacity = opac
        self._parameter.opacity = opac
        self._parameter.opacity = opac
        self._hp_meter.opacity = opac
        self._hp_meter.opacity = opac
        self._mp_meter.opacity = opac
        self._mp_meter.opacity = opac
        self._face.opacity = opac
        self._face.opacity = opac
        self._name.opacity = opac
        self._name.opacity = opac

    def refresh_index(self):
        if _ruby_truthy(self._index == 0):
            self.refresh_arrow_type()
        self._index_old = self._com_index
        self.set_index()
        self.refresh_visible()
        return self.set_next_position()

    def set_next_position(self):
        if _ruby_truthy(self._max_index == 0):
            self._next_pos = Array([0, 0])
            return
        if _ruby_truthy(self._visible):
            if _ruby_truthy(self._index == self._before_index[0]):
                self._next_pos = Array([-32, -self.MEMBERS_SPACE])
                if _ruby_truthy(self._layout.opacity() < 150):
                    self.set_position(self._next_pos[0], -self.MEMBERS_SPACE * 2)
                    return self.set_opacity(0)
            elif _ruby_truthy(self._index == self._next_index[0]):
                self._next_pos = Array([-32, self.MEMBERS_SPACE])
                if _ruby_truthy(self._layout.opacity() < 150):
                    self.set_position(self._next_pos[0], self.MEMBERS_SPACE * 2)
                    return self.set_opacity(0)
            else:
                self._next_pos = Array([0, 0])
        else:
            self._next_pos = Array([-64, 0])

    def set_position(self, pos_x, pos_y):
        self._layout.x = self._org_pos[0] + pos_x
        self._layout.y = self._org_pos[1] + pos_y
        self._parameter.x = self._org_pos_par[0] + pos_x
        self._parameter.y = self._org_pos_par[1] + pos_y
        self._hp_meter.x = self._org_pos_hp[0] + pos_x
        self._hp_meter.y = self._org_pos_hp[1] + pos_y
        self._mp_meter.x = self._org_pos_mp[0] + pos_x
        self._mp_meter.y = self._org_pos_mp[1] + pos_y
        self._face.x = self._org_pos_face[0] + pos_x
        self._face.y = self._org_pos_face[1] + pos_y
        self._name.x = self._org_pos_name[0] + pos_x
        self._name.y = self._org_pos_name[1] + pos_y

    def refresh_active(self):
        self._active_old = self._active
        self._visible = self._active
        self.refresh_index()
        if _ruby_truthy(not self._active):
            self._visible = self._active
            self._next_pos = Array([-self._layout.width() - 64, 0])
        else:
            return self.set_position(-self._layout.width() - 64, 0)

    def update(self, active, com_index):
        self._active = active
        self._com_index = com_index
        if _ruby_truthy(self._active != self._active_old):
            self.refresh_active()
        self.update_opacity()
        self.update_position()
        if _ruby_truthy(self._index == 0):
            self.update_support()
        if _ruby_truthy(not self._active):
            return
        if _ruby_truthy(self._index_old != self._com_index):
            self.refresh_index()
        if _ruby_truthy(not self._active or not self._visible):
            return
        if _ruby_truthy(self.can_refresh_hp_meter_is()):
            self.refresh_hp_meter()
        if _ruby_truthy(self.can_refresh_mp_meter_is()):
            self.refresh_mp_meter()
        if _ruby_truthy(self.can_refresh_parameter_is()):
            return self.refresh_parameter()

    def current_actor(self):
        if _ruby_truthy(self._com_index == self._index):
            return True
        return False
Members_Menu = _reopen_class(Members_Menu, _base_Members_Menu)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_actor(self):
        self._pre_cache_actor_menu = Array([])
        self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Layout_1')))
        self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Layout_2')))
        self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Number_1')))
        self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Number_2')))
        self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Scope_All')))
        self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Members_Arrow')))
        return self._pre_cache_actor_menu.push(Cache.menu(RubyString('Actor_Meter')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Actor_Menu_Status = globals().get('Actor_Menu_Status', RubyObject)

class Actor_Menu_Status(_base_Actor_Menu_Status):
    include(lambda: MOG_ACTOR_MENU_STATUS)

    def __init__(self, actor):
        self._actor = actor
        self._active = False
        self.set_old_parameter()
        self.create_sprites()

    def create_sprites(self):
        self._parameter_number = g.game_temp.pre_cache_actor_menu()[3]
        self._parameter_cw = self._parameter_number.width() / 10
        self._parameter_ch = self._parameter_number.height()
        self.create_layout()
        self.create_face()
        self.create_parameter()
        self.create_name()
        return self.create_states()

    def dispose(self):
        self.dispose_layout()
        self.dispose_face()
        self.dispose_parameter()
        self.dispose_name()
        return self.dispose_states()

    def dispose_layout(self):
        return self._layout.dispose()

    def dispose_face(self):
        if _ruby_truthy(self._face.bitmap() != None):
            self._face.bitmap().dispose()
        return self._face.dispose()

    def dispose_parameter(self):
        self._parameter.bitmap().dispose()
        return self._parameter.dispose()

    def dispose_name(self):
        self._name.bitmap().dispose()
        return self._name.dispose()

    def dispose_states(self):
        if _ruby_truthy(self._status == None):
            return
        self._status.bitmap().dispose()
        self._status.dispose()
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
            self._actor_status = None

    def set_old_parameter(self):
        if _ruby_truthy(self._par == None):
            self._par = Array([])
        self._par.clear()
        self._par = Array([self._actor.hp(), self._actor.mhp(), self._actor.mp(), self._actor.mmp(), self._actor.atk(), self._actor.def_(), self._actor.mat(), self._actor.mdf(), self._actor.agi(), self._actor.luk(), self._actor.level(), self._actor.tp()])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_actor_menu()[1]
        self._org_pos = Array([self.LAYOUT_POSITION[0], self.LAYOUT_POSITION[1]])
        self._layout.x = self._org_pos[0] + 150
        self._layout.y = self._org_pos[1]
        self._layout.z = 10
        self._layout.opacity = 0

    def create_parameter(self):
        self._parameter = Sprite()
        self._parameter.bitmap = Bitmap(self._layout.bitmap().width(), self._layout.bitmap().height())
        self._org_pos_par = Array([self._org_pos[0] + self.PAR_POSITION[0], self._org_pos[1] + self.PAR_POSITION[1]])
        self._parameter.x = self._org_pos_par[0] + 150
        self._parameter.y = self._org_pos_par[1]
        self._parameter.z = 11
        self._parameter.opacity = 0
        return self.refresh_parameter()

    def create_face(self):
        self._face = Sprite()
        self._face.bitmap = Bitmap(96, 96)
        self._org_pos_face = Array([self._org_pos[0] + self.FACE_POSITION[0], self._org_pos[1] + self.FACE_POSITION[1]])
        self._face.x = self._org_pos_face[0] + 150
        self._face.y = self._org_pos_face[1]
        self._face.z = 11
        self._face.opacity = 0
        return self.refresh_face()

    def create_name(self):
        self._name = Sprite()
        self._name.bitmap = Bitmap(140, 32)
        self._name.bitmap().font().size = self.FONT_SIZE
        self._name.bitmap().font().bold = self.FONT_BOLD
        self._org_pos_name = Array([self._org_pos[0] + self.NAME_POSITION[0], self._org_pos[1] + self.NAME_POSITION[1]])
        self._name.x = self._org_pos_name[0] + 150
        self._name.y = self._org_pos_name[1]
        self._name.z = 11
        self._name.opacity = 0
        return self.refresh_name()

    def create_states(self):
        self._status_old = None
        self._status_flow = Array([-24, 0])
        self._status = Sprite()
        self._status.bitmap = Bitmap(24, 24)
        self._org_pos_states = Array([self._org_pos[0] + self.STATES_POSITION[0], self._org_pos[1] + self.STATES_POSITION[1]])
        self._status.x = self._org_pos_states[0] + 150
        self._status.y = self._org_pos_states[1]
        self._status.z = 11

    def refresh_states(self):
        self.check_icon_image()
        self._status_old = self._actor.states()
        self._status_flow = Array([0, 0])
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
        self._states_size = 26 * len(self._actor.states()) if _ruby_truthy(len(self._actor.states()) > 0) else 24
        self._actor_status = Bitmap(self._states_size, 24)
        index = 0
        for i in self._actor.states():
            rect = Rect(i.icon_index() % 16 * 24, i.icon_index() / 16 * 24, 24, 24)
            self._actor_status.blt(26 * index, 0, self._icon_image, rect)
            index += 1

    def flow_states(self):
        if _ruby_truthy(self._actor_status == None):
            return
        self._status.bitmap().clear()
        if _ruby_truthy(len(self._actor.states()) == 0):
            return
        st_src_rect = Rect(self._status_flow[0], 0, 24, 24)
        self._status.bitmap().blt(0, 0, self._actor_status, st_src_rect)
        if _ruby_truthy(self.STATES_SCROLLING_ANIMATION):
            self._status_flow[0] += 1
            if _ruby_truthy(self._status_flow[0] >= self._states_size + 2):
                return _aset(self._status_flow, 0, -24)
        else:
            if not _ruby_truthy(len(self._actor.states()) <= 1):
                self._status_flow[1] += 1
            if _ruby_truthy(self._status_flow[1] > 30):
                _aset(self._status_flow, 1, 0)
                self._status_flow[0] += 26
                if _ruby_truthy(self._status_flow[0] >= self._states_size - 0):
                    return _aset(self._status_flow, 0, 0)

    def check_icon_image(self):
        if _ruby_truthy(self._icon_image == None or self._icon_image.disposed_is()):
            self._icon_image = Cache.system(RubyString('Iconset'))

    def can_refresh_parameter_is(self):
        if _ruby_truthy(not self._active):
            return False
        if _ruby_truthy(self._par[0] != self._actor.hp()):
            return True
        if _ruby_truthy(self._par[1] != self._actor.mhp()):
            return True
        if _ruby_truthy(self._par[2] != self._actor.mp()):
            return True
        if _ruby_truthy(self._par[3] != self._actor.mmp()):
            return True
        if _ruby_truthy(self._par[4] != self._actor.atk()):
            return True
        if _ruby_truthy(self._par[5] != self._actor.def_()):
            return True
        if _ruby_truthy(self._par[6] != self._actor.mat()):
            return True
        if _ruby_truthy(self._par[7] != self._actor.mdf()):
            return True
        if _ruby_truthy(self._par[8] != self._actor.agi()):
            return True
        if _ruby_truthy(self._par[9] != self._actor.luk()):
            return True
        if _ruby_truthy(self._par[10] != self._actor.level()):
            return True
        if _ruby_truthy(self._par[11] != self._actor.tp()):
            return True
        return False

    def refresh_all(self, actor):
        self._actor = actor
        self.refresh_parameter()
        self.refresh_face()
        return self.refresh_name()

    def refresh_name(self):
        self._name.bitmap().clear()
        return self._name.bitmap().draw_text(0, 0, 140, 32, str(self._actor.name()), 0)

    def refresh_parameter(self):
        self.set_old_parameter()
        self._parameter.bitmap().clear()
        value = self._actor.level()
        x = 67
        y = 24
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.tp()
        x = 140
        y = 24
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.hp()
        x = 70
        y = 46
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mhp()
        x = 140
        y = 46
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mp()
        x = 70
        y = 46 + 22 * 1
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mmp()
        x = 140
        y = 46 + 22 * 1
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.atk()
        x = 70
        y = 46 + 22 * 2
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.def_()
        x = 70
        y = 46 + 22 * 3
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.agi()
        x = 70
        y = 46 + 22 * 4
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mat()
        x = 140
        y = 46 + 22 * 2
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mdf()
        x = 140
        y = 46 + 22 * 3
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.luk()
        x = 140
        y = 46 + 22 * 4
        return self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)

    def refresh_number(self, sprite, image, value, number_cw, number_ch, x, y):
        number = str(abs(value.truncate())).split('')
        x2 = -number_cw * len(number)
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            sprite.bitmap().blt(x + x2 + number_cw * i, y, image, nsrc_rect)

    def refresh_face(self):
        self._face.bitmap().clear()
        face_image = Cache.face(self._actor.face_name())
        arect = Rect(self._actor.face_index() % 4 * 96, self._actor.face_index() / 4 * 96, 96, 96)
        return self._face.bitmap().blt(0, 0, face_image, arect)

    def update_slide(self):
        slide_speed = 10
        opac_speed = 23
        self._slide_range = self._org_pos[0] + 150
        if _ruby_truthy(self._active):
            if _ruby_truthy(self._layout.x() > self._org_pos[0]):
                self._layout.x -= slide_speed
                self._parameter.x -= slide_speed
                self._face.x -= slide_speed
                self._name.x -= slide_speed
                self._status.x -= slide_speed
                self._layout.opacity += opac_speed
                self._parameter.opacity += opac_speed
                self._face.opacity += opac_speed
                self._name.opacity += opac_speed
                self._status.opacity += opac_speed
                if _ruby_truthy(self._layout.x() <= self._org_pos[0]):
                    self._layout.x = self._org_pos[0]
                    self._parameter.x = self._org_pos_par[0]
                    self._face.x = self._org_pos_face[0]
                    self._name.x = self._org_pos_name[0]
                    self._status.x = self._org_pos_states[0]
                    self._layout.opacity = 255
                    self._parameter.opacity = 255
                    self._face.opacity = 255
                    self._name.opacity = 255
                    self._status.opacity = 255
        elif _ruby_truthy(self._layout.x() < self._slide_range):
            self._layout.x += slide_speed
            self._parameter.x += slide_speed
            self._face.x += slide_speed
            self._name.x += slide_speed
            self._status.x += slide_speed
            self._layout.opacity -= opac_speed
            self._parameter.opacity -= opac_speed
            self._face.opacity -= opac_speed
            self._name.opacity -= opac_speed
            self._status.opacity -= opac_speed
            if _ruby_truthy(self._layout.x() >= self._slide_range):
                self._layout.x = self._slide_range
                self._parameter.x = self._org_pos_par[0] + 150
                self._face.x = self._org_pos_face[0] + 150
                self._name.x = self._org_pos_name[0] + 150
                self._status.x = self._org_pos_states[0] + 150
                self._layout.opacity = 0
                self._parameter.opacity = 0
                self._face.opacity = 0
                self._name.opacity = 0
                self._status.opacity = 0

    def update(self, active, actor):
        self._active = active
        self.update_slide()
        if _ruby_truthy(not self._active):
            return
        if _ruby_truthy(actor != self._actor):
            self.refresh_all(actor)
        if _ruby_truthy(self.can_refresh_parameter_is()):
            self.refresh_parameter()
        if _ruby_truthy(self._status_old != self._actor.states()):
            self.refresh_states()
        return self.flow_states()
Actor_Menu_Status = _reopen_class(Actor_Menu_Status, _base_Actor_Menu_Status)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_main_menu(self):
        self._pre_cache_main_menu = Array([])
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Background')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Layout')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Time_Number')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Gold_Number')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Members_Layout')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Members_Arrow')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Par_Number_1')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Par_Number_2')))
        self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Par_Meter')))
        return self._pre_cache_main_menu.push(Cache.menu_main(RubyString('Par_Layout')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):
    include(lambda: MOG_MENU)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        if _ruby_truthy(g.game_temp.can_pre_cache_icon_is()):
            g.game_temp.execute_pre_cache_icon()
        self._phase = 0
        self._members_windows_active = False
        self._members_index = 0
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1452():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1452)
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Face_Members_Sprite = globals().get('Face_Members_Sprite', globals().get('Sprite', _RGSS.Sprite))

class Face_Members_Sprite(_base_Face_Members_Sprite):
    include(lambda: MOG_MENU)
    attr_accessor('index')
    attr_accessor('active')
    attr_accessor('actor_id')

    def __init__(self, viewport, index, actor_id=None):
        super().__init__(viewport)
        self._active = False
        self._index = index
        self._actor_id = actor_id
        self._active = False
        self.bitmap = Cache.menu(RubyString('Face') + str(self._actor_id))
        self.z = 12
        self.ox = self.bitmap().width() / 2
        self.oy = self.bitmap().height() / 2
        members_size = len(g.game_party.members()) - 1
        if _ruby_truthy(members_size > 3):
            members_size = 3
        space_base = self.MEMBERS_FACE_SPACE * self._index
        space = space_base - self.ACTOR_SPACE * members_size / 2 + self.MEMBERS_FACE_POSITION[0]
        self._org_pos = Array([space + self.ox(), self.oy()])
        self._ny = 0
        self._zoom_duration = Array([0, 0, False])
        self.x = self._org_pos[0]
        self.y = self._org_pos[1]

    def dispose(self):
        super().dispose()
        return self.bitmap().dispose()

    def update_command(self, index, ny):
        self._active = True if _ruby_truthy(index == self._index) else False
        self._ny = ny
        self.update_slide(index)
        self.update_opacity()
        return self.update_zoom()

    def update_opacity(self):
        if _ruby_truthy(self._active):
            self.opacity += 12
        elif _ruby_truthy(self.opacity() > 120):
            self.opacity -= 6

    def update_zoom(self):
        if _ruby_truthy(self._active):
            if _ruby_truthy(not self._zoom_duration[2]):
                self.update_zoom_out()
                if _ruby_truthy(self.zoom_x() == 1.0):
                    self._zoom_duration = Array([0, 0, True])
            else:
                return self.update_zoom_effect()
        else:
            _aset(self._zoom_duration, 2, False)
            return self.update_zoom_in()

    def update_zoom_out(self):
        if _ruby_truthy(self.zoom_x() == 1.0):
            return
        self.zoom_x += 0.03
        self.zoom_y += 0.03
        if _ruby_truthy(self.zoom_x() >= 1.0):
            self.zoom_x = 1.0
            self.zoom_y = 1.0

    def update_zoom_in(self):
        if _ruby_truthy(self.zoom_x() == 0.8):
            return
        self.zoom_x -= 0.03
        self.zoom_y -= 0.03
        if _ruby_truthy(self.zoom_x() <= 0.8):
            self.zoom_x = 0.8
            self.zoom_y = 0.8

    def update_zoom_effect(self):
        self._zoom_duration[0] += 1
        if _ruby_truthy(self._zoom_duration[0] < 1):
            return
        _aset(self._zoom_duration, 0, 0)
        self._zoom_duration[1] += 1
        if self._zoom_duration[1] in range(1, 30 + 1):
            self.zoom_x -= 0.005
            self.zoom_y -= 0.005
        elif self._zoom_duration[1] in range(31, 60 + 1):
            self.zoom_x += 0.005
            self.zoom_y += 0.005
        elif self._zoom_duration[1] in range(61, 999 + 1):
            _aset(self._zoom_duration, 1, 0)
            self.zoom_x = 1.0
            self.zoom_y = 1.0

    def update_slide(self, index):
        np = self._org_pos[0] - index * self.MEMBERS_FACE_SPACE + self._ny
        cp = self.x()
        sp = 5 + abs(cp - np) / 5
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        self.x = cp

    def active(self, value):
        self._active = value
Face_Members_Sprite = _reopen_class(Face_Members_Sprite, _base_Face_Members_Sprite)
_base_Members_Arrow_Sprite = globals().get('Members_Arrow_Sprite', RubyObject)

class Members_Arrow_Sprite(_base_Members_Arrow_Sprite):
    include(lambda: MOG_MENU)
    attr_accessor('active')

    def __init__(self):
        self._active = False
        self.create_members_layout()
        self.create_arrows()

    def create_members_layout(self):
        self._layout_members = Sprite()
        self._layout_members.bitmap = g.game_temp.pre_cache_main_menu()[4]
        self._layout_members.z = 13
        self._layout_members_pos = Array([self.MEMBERS_ARROW_LAYOUT_POSITION[0], self.MEMBERS_ARROW_LAYOUT_POSITION[1]])
        self._layout_members.x = self._layout_members_pos[0]
        self._layout_members.y = self._layout_members_pos[1]
        self._layout_members.opacity = 0

    def create_arrows(self):
        self._arrow_animation_duration = Array([0, 0])
        self._arrow_1 = Sprite()
        self._arrow_1.bitmap = g.game_temp.pre_cache_main_menu()[5]
        self._arrow_1.z = 13
        self._arrow1_pos = Array([self.MEMBERS_ARROW_1_POSITION[0], self.MEMBERS_ARROW_1_POSITION[1]])
        self._arrow_1.x = self._arrow1_pos[0]
        self._arrow_1.y = self._arrow1_pos[1]
        self._arrow_1.opacity = 0
        self._arrow_2 = Sprite()
        self._arrow_2.bitmap = g.game_temp.pre_cache_main_menu()[5]
        self._arrow_2.z = 13
        self._arrow_2.mirror = True
        self._arrow2_pos = Array([self.MEMBERS_ARROW_2_POSITION[0], self.MEMBERS_ARROW_2_POSITION[1]])
        self._arrow_2.x = self._arrow2_pos[0]
        self._arrow_2.y = self._arrow2_pos[1]
        self._arrow_2.opacity = 0
        self._nx = 0
        self._nx2 = 0

    def dispose(self):
        self.dispose_members_layout()
        return self.dispose_arrows()

    def dispose_arrows(self):
        if _ruby_truthy(self._arrow_1 == None):
            return
        self._arrow_1.dispose()
        self._arrow_2.dispose()
        self._arrow_1 = None

    def dispose_members_layout(self):
        if _ruby_truthy(self._layout_members == None):
            return
        self._layout_members.dispose()
        self._layout_members = None

    def update(self):
        self.update_arrow_animation()
        self.update_position()
        self._layout_members.opacity += 15
        self._arrow_1.opacity += 15
        self._arrow_2.opacity += 15

    def update_position(self):
        self._arrow_1.x = self._arrow1_pos[0] + self._nx + self._nx2
        self._arrow_2.x = self._arrow2_pos[0] + self._nx - self._nx2
        self._layout_members.x = self._layout_members_pos[0] + self._nx

    def update_arrow_animation(self):
        self._arrow_animation_duration[0] += 1
        if _ruby_truthy(self._arrow_animation_duration[0] < 2):
            return
        _aset(self._arrow_animation_duration, 0, 0)
        self._arrow_animation_duration[1] += 1
        if self._arrow_animation_duration[1] in range(1, 20 + 1):
            self._nx2 -= 1
        elif self._arrow_animation_duration[1] in range(21, 40 + 1):
            self._nx2 += 1
        elif self._arrow_animation_duration[1] in range(41, 999 + 1):
            self._nx2 = 0
            return _aset(self._arrow_animation_duration, 1, 0)

    def nx(self, value):
        self._nx = value
Members_Arrow_Sprite = _reopen_class(Members_Arrow_Sprite, _base_Members_Arrow_Sprite)
_base_Command_Menu_Sprite = globals().get('Command_Menu_Sprite', globals().get('Sprite', _RGSS.Sprite))

class Command_Menu_Sprite(_base_Command_Menu_Sprite):
    include(lambda: MOG_MENU)
    attr_accessor('index')

    def __init__(self, viewport, index, command_name=None):
        super().__init__(viewport)
        self._index = index
        self._command_name = command_name
        self.bitmap = Cache.menu_main(RubyString('CM_') + str(self._command_name))
        self._cw = self.bitmap().width()
        self._ch = self.bitmap().height()
        cw1 = self.bitmap().height() / 2
        cw2 = (self.bitmap().width() + self.COMMAND_SPACE) * index
        self.ox = self.bitmap().width() / 2
        self.oy = self.bitmap().height() / 2
        self._org_pos = Array([self.COMMAND_POSITION[0] + cw2 + self.ox(), self.COMMAND_POSITION[1] + self.oy()])
        self._slide_max = self._org_pos[1] + cw1
        self._zoom_duration = Array([0, 0, False])
        self._zoom_limit = Array([1.0, 1.2])
        self.x = -self._cw
        self.y = -self._ch
        self.z = 10
        self._active = False
        self._visible_old = True
        self._np = Array([-self._cw, -self._ch])
        self._sprite_name = Sprite()
        self._sprite_name.bitmap = Bitmap(100, 32)
        self._sprite_name.bitmap().draw_text(0, 0, 100, 32, str(self._command_name), 0)
        self._sprite_name.z = 11
        self._np_name = Array([-self._cw, -self._ch])
        self._cw_name_pos = Array([self._cw - self.ox() + 4, -self.oy() + 4])

    def dispose_command(self):
        self.bitmap().dispose()
        self._sprite_name.bitmap().dispose()
        return self._sprite_name.dispose()

    def update_command(self, index, visible):
        self._active = True if _ruby_truthy(index == self._index) else False
        if _ruby_truthy(self._visible_old != visible):
            self.refresh_active(visible)
        self.update_position()
        if _ruby_truthy(not visible):
            if _ruby_truthy(self._active):
                self.opacity += 15
            else:
                self.opacity -= 15
            return
        self.update_zoom()
        return self.update_opacity()

    def update_slide(self, type, cp, np):
        sp = 2 + abs(cp - np) / 15
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            self.x = cp
        if _ruby_truthy(type == 1):
            self.y = cp
        if _ruby_truthy(type == 2):
            self._sprite_name.x = cp
        if _ruby_truthy(type == 3):
            self._sprite_name.y = cp

    def update_position(self):
        if not _ruby_truthy(not self._visible_old):
            if _ruby_truthy(self._active):
                _aset(self._np, 0, self._org_pos[0])
                _aset(self._np, 1, self._slide_max)
            else:
                _aset(self._np, 0, self._org_pos[0])
                _aset(self._np, 1, self._org_pos[1])
        self.update_slide(0, self.x(), self._np[0])
        self.update_slide(1, self.y(), self._np[1])
        return self.update_sprite_name_position()

    def update_sprite_name_position(self):
        if _ruby_truthy(self._active and (not self._visible_old) or not self._active):
            _aset(self._np_name, 0, self.x() + self._cw_name_pos[0] + self.COMMAND_NAME_POSITION[0])
            _aset(self._np_name, 1, self.y() + self._cw_name_pos[1] + self.COMMAND_NAME_POSITION[1])
        else:
            _aset(self._np_name, 0, self.COMMAND_NAME_POSITION_2[0])
            _aset(self._np_name, 1, self.COMMAND_NAME_POSITION_2[1])
        self.update_slide(2, self._sprite_name.x(), self._np_name[0])
        self.update_slide(3, self._sprite_name.y(), self._np_name[1])
        self._sprite_name.visible = True if _ruby_truthy(self._active) else False

    def refresh_active(self, visible):
        if _ruby_truthy(self._active and (not visible)):
            _aset(self._np, 0, self.COMMAND_POSITION_2[0] + self._cw / 2)
            _aset(self._np, 1, self.COMMAND_POSITION_2[1])
            self.zoom_x = self._zoom_limit[0]
            self.zoom_y = self._zoom_limit[0]
        else:
            _aset(self._np, 0, self._org_pos[0])
            _aset(self._np, 1, self._org_pos[1])
        self._visible_old = visible

    def update_opacity(self):
        if _ruby_truthy(self._active):
            self.opacity += 15
        else:
            if _ruby_truthy(self.opacity() > 160):
                self.opacity -= 15
            if _ruby_truthy(self.opacity() < 160):
                self.opacity += 15
                if _ruby_truthy(self.opacity() > 160):
                    self.opacity = 160

    def update_zoom(self):
        if _ruby_truthy(self._active):
            if _ruby_truthy(not self._zoom_duration[2]):
                self.update_zoom_out()
                if _ruby_truthy(self.zoom_x() == self._zoom_limit[1]):
                    self._zoom_duration = Array([0, 0, True])
            else:
                return self.update_zoom_effect()
        else:
            _aset(self._zoom_duration, 2, False)
            return self.update_zoom_in()

    def update_zoom_out(self):
        if _ruby_truthy(self.zoom_x() == self._zoom_limit[1]):
            return
        self.zoom_x += 0.03
        self.zoom_y += 0.03
        if _ruby_truthy(self.zoom_x() >= self._zoom_limit[1]):
            self.zoom_x = self._zoom_limit[1]
            self.zoom_y = self._zoom_limit[1]

    def update_zoom_in(self):
        if _ruby_truthy(self.zoom_x() == self._zoom_limit[0]):
            return
        self.zoom_x -= 0.03
        self.zoom_y -= 0.03
        if _ruby_truthy(self.zoom_x() <= self._zoom_limit[0]):
            self.zoom_x = self._zoom_limit[0]
            self.zoom_y = self._zoom_limit[0]

    def update_zoom_effect(self):
        self._zoom_duration[0] += 1
        if _ruby_truthy(self._zoom_duration[0] < 1):
            return
        _aset(self._zoom_duration, 0, 0)
        self._zoom_duration[1] += 1
        if self._zoom_duration[1] in range(1, 30 + 1):
            self.zoom_x -= 0.005
            self.zoom_y -= 0.005
        elif self._zoom_duration[1] in range(31, 60 + 1):
            self.zoom_x += 0.005
            self.zoom_y += 0.005
        elif self._zoom_duration[1] in range(61, 999 + 1):
            _aset(self._zoom_duration, 1, 0)
            self.zoom_x = self._zoom_limit[1]
            self.zoom_y = self._zoom_limit[1]
Command_Menu_Sprite = _reopen_class(Command_Menu_Sprite, _base_Command_Menu_Sprite)
_base_Actor_Menu_Pictures = globals().get('Actor_Menu_Pictures', globals().get('Sprite', _RGSS.Sprite))

class Actor_Menu_Pictures(_base_Actor_Menu_Pictures):
    include(lambda: MOG_MENU)
    attr_accessor('index')

    def __init__(self, viewport, index, actor_id=None):
        super().__init__(viewport)
        self._index = index
        self._actor_id = actor_id
        self.bitmap = Cache.menu(RubyString('Actor') + str(self._actor_id))
        self.z = 2
        self.set_position()
        self._slide_max = self._org_pos[0] + 24
        auto_y = Graphics.height() - self.bitmap().height()
        self.ox = self.bitmap().width() / 2
        self.x = self._org_pos[0] - 15
        self.y = auto_y
        self.opacity = 0
        self._op_time = 10 * self._index

    def set_position(self):
        members_size = len(g.game_party.members())
        if _ruby_truthy(members_size > g.game_party.max_battle_members()):
            members_size = g.game_party.max_battle_members()
        space_members = Graphics.width() / members_size
        space_members_2 = space_members * self._index
        space_members_3 = space_members / 2 * (members_size - 1)
        center = Graphics.width() / 2
        space = center + space_members_2 - space_members_3
        self._org_pos = Array([space, self.ACTOR_POSITION[1]])

    def dispose_picture(self):
        return self.bitmap().dispose()

    def update_picture(self):
        if _ruby_truthy(self._op_time > 0):
            self._op_time -= 1
        if _ruby_truthy(self._op_time > 0):
            return
        self.opacity += 15
        if _ruby_truthy(self.x() < self._org_pos[0]):
            self.x += 1
Actor_Menu_Pictures = _reopen_class(Actor_Menu_Pictures, _base_Actor_Menu_Pictures)
_base_Actor_Menu_Parameter = globals().get('Actor_Menu_Parameter', RubyObject)

class Actor_Menu_Parameter(_base_Actor_Menu_Parameter):
    include(lambda: MOG_MENU)
    attr_accessor('index')

    def __init__(self, index, actor):
        self.setup(index, actor)
        self.create_layout_par()
        self.create_hp_number()
        self.create_hp2_number()
        self.create_mp_number()
        self.create_mp2_number()
        self.create_hp_meter()
        self.create_mp_meter()
        self.create_level()
        self.create_states()
        self.create_name()

    def setup(self, index, actor):
        self._actor = actor
        self._index = index
        self.set_position()
        self._number_image_1 = g.game_temp.pre_cache_main_menu()[6]
        self._number_image_1_cw = self._number_image_1.width() / 10
        self._number_image_1_ch = self._number_image_1.height() / 3
        self._number_image_2 = g.game_temp.pre_cache_main_menu()[7]
        self._number_image_2_cw = self._number_image_2.width() / 10
        self._number_image_2_ch = self._number_image_2.height()
        self._par_meter_image = g.game_temp.pre_cache_main_menu()[8]
        self._par_meter_cw = self._par_meter_image.width() / 3
        self._par_meter_ch = self._par_meter_image.height() / 2
        self._par_meter_flow = 0
        self._par_meter_flow_max = self._par_meter_image.width() - self._par_meter_cw
        self._icon_image = g.game_temp.pre_cache_icon()

    def set_position(self):
        members_size = len(g.game_party.members())
        if _ruby_truthy(members_size >= g.game_party.max_battle_members()):
            members_size = g.game_party.max_battle_members()
        space_members = Graphics.width() / members_size
        space_members_2 = space_members * self._index
        space_members_3 = space_members / 2 * (members_size - 1)
        center = Graphics.width() / 2
        layout_ox = g.game_temp.pre_cache_main_menu()[9].width() / 2
        self._base_x = center - layout_ox + space_members_2 - space_members_3

    def create_layout_par(self):
        self._layout_par = Sprite()
        self._layout_par.bitmap = g.game_temp.pre_cache_main_menu()[9]
        self._layout_par.z = 10
        self._layout_par.x = self._base_x + self.ACTOR_LAYOUT_POSITON[0]
        self._layout_par.y = self.ACTOR_LAYOUT_POSITON[1]

    def create_name(self):
        self._actor_name = Sprite()
        self._actor_name.bitmap = Bitmap(160, 32)
        self._actor_name.bitmap().font().size = 18
        self._actor_name.bitmap().font().bold = True
        self._actor_name.bitmap().font().italic = True
        actor_name = self._actor.name()
        self._actor_name.bitmap().font().color = Color(0, 0, 0)
        self._actor_name.bitmap().draw_text(1, 1, 140, 32, actor_name, 1)
        self._actor_name.bitmap().font().color = Color(255, 255, 255)
        self._actor_name.bitmap().draw_text(0, 0, 140, 32, actor_name, 1)
        self._actor_name.z = 12
        self._actor_name.x = self._base_x - 20
        self._actor_name.y = 250

    def create_hp_number(self):
        self._hp_number = Sprite()
        self._hp_number.bitmap = Bitmap(self._number_image_1_cw * 6, self._number_image_1_ch)
        self._hp_number.z = 12
        self._hp_number.x = self._base_x + self.ACTOR_HP1_POSITON[0]
        self._hp_number.y = self.ACTOR_HP1_POSITON[1]
        return self.refresh_hp()

    def refresh_hp(self):
        self._hp_number.bitmap().clear()
        number = str(abs(self._actor.hp())).split('')
        number_cw = self._number_image_1_cw
        number_ch = self._number_image_1_ch
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            self._hp_number.bitmap().blt(number_cw * i, 0, self._number_image_1, nsrc_rect)

    def create_hp2_number(self):
        self._hp2_number = Sprite()
        self._hp2_number.bitmap = Bitmap(self._number_image_2_cw * 6, self._number_image_2_ch)
        self._hp2_number.z = 12
        self._hp2_number.x = self._base_x + self.ACTOR_HP2_POSITON[0]
        self._hp2_number.y = self.ACTOR_HP2_POSITON[1]
        return self.refresh_hp2()

    def refresh_hp2(self):
        self._hp2_number.bitmap().clear()
        number = str(abs(self._actor.mhp())).split('')
        number_cw = self._number_image_2_cw
        number_ch = self._number_image_2_ch
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            self._hp2_number.bitmap().blt(number_cw * i, 0, self._number_image_2, nsrc_rect)

    def create_mp_number(self):
        self._mp_number = Sprite()
        self._mp_number.bitmap = Bitmap(self._number_image_1_cw * 6, self._number_image_1_ch)
        self._mp_number.z = 12
        self._mp_number.x = self._base_x + self.ACTOR_MP1_POSITON[0]
        self._mp_number.y = self.ACTOR_MP1_POSITON[1]
        return self.refresh_mp()

    def refresh_mp(self):
        self._mp_number.bitmap().clear()
        number = str(abs(self._actor.mp())).split('')
        number_cw = self._number_image_1_cw
        number_ch = self._number_image_1_ch
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            self._mp_number.bitmap().blt(number_cw * i, 0, self._number_image_1, nsrc_rect)

    def create_mp2_number(self):
        self._mp2_number = Sprite()
        self._mp2_number.bitmap = Bitmap(self._number_image_2_cw * 6, self._number_image_2_ch)
        self._mp2_number.z = 12
        self._mp2_number.x = self._base_x + self.ACTOR_MP2_POSITON[0]
        self._mp2_number.y = self.ACTOR_MP2_POSITON[1]
        return self.refresh_mp2()

    def refresh_mp2(self):
        self._mp2_number.bitmap().clear()
        number = str(abs(self._actor.mmp())).split('')
        number_cw = self._number_image_2_cw
        number_ch = self._number_image_2_ch
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            self._mp2_number.bitmap().blt(number_cw * i, 0, self._number_image_2, nsrc_rect)

    def create_level(self):
        self._level = Sprite()
        self._level.bitmap = Bitmap(self._number_image_1_cw * 2, self._number_image_1_ch)
        self._level.z = 12
        self._level.x = self._base_x + self.ACTOR_LEVEL_POSITON[0]
        self._level.y = self.ACTOR_LEVEL_POSITON[1]
        return self.refresh_level()

    def refresh_level(self):
        self._level.bitmap().clear()
        number = str(abs(self._actor.level())).split('')
        number_cw = self._number_image_1_cw
        number_ch = self._number_image_1_ch
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, number_ch * 2, number_cw, number_ch)
            self._level.bitmap().blt(number_cw * i, 0, self._number_image_1, nsrc_rect)

    def create_hp_meter(self):
        self._hp_meter = Sprite()
        self._hp_meter.bitmap = Bitmap(self._par_meter_cw, self._par_meter_ch)
        self._hp_meter.z = 11
        self._hp_meter.x = self._base_x + self.ACTOR_HP_METER_POSITON[0]
        self._hp_meter.y = self.ACTOR_HP_METER_POSITON[1]
        return self.update_flow_hp()

    def update_flow_hp(self):
        self._hp_meter.bitmap().clear()
        par_width = self._par_meter_cw * self._actor.hp() / self._actor.mhp()
        m_scr = Rect(self._par_meter_flow, 0, par_width, self._par_meter_ch)
        return self._hp_meter.bitmap().blt(0, 0, self._par_meter_image, m_scr)

    def create_mp_meter(self):
        self._mp_meter = Sprite()
        self._mp_meter.bitmap = Bitmap(self._par_meter_cw, self._par_meter_ch)
        self._mp_meter.z = 11
        self._mp_meter.x = self._base_x + self.ACTOR_MP_METER_POSITON[0]
        self._mp_meter.y = self.ACTOR_MP_METER_POSITON[1]
        return self.update_flow_mp()

    def update_flow_mp(self):
        self._mp_meter.bitmap().clear()
        par_width = _rescue(lambda: self._par_meter_cw * self._actor.mp() / self._actor.mmp(), None)
        if _ruby_truthy(par_width == None):
            par_width = 0
        m_scr = Rect(self._par_meter_flow, self._par_meter_ch, par_width, self._par_meter_ch)
        self._mp_meter.bitmap().blt(0, 0, self._par_meter_image, m_scr)
        self._par_meter_flow += 3
        if _ruby_truthy(self._par_meter_flow > self._par_meter_flow_max):
            self._par_meter_flow = 0

    def create_states(self):
        self.refresh_states()
        self._status = Sprite()
        self._status.bitmap = Bitmap(24, 24)
        self._status.x = self._base_x + self.ACTOR_STATES_POSITION[0]
        self._status.y = self.ACTOR_STATES_POSITION[1]
        self._status_flow = -24
        self._states_speed = 50
        self._status.z = 503
        self._old_states = self._actor.states()
        self.refresh_states()
        return self.update_flow_states()

    def update_flow_states(self):
        if _ruby_truthy(len(self._actor.states()) == 0 and (not self._status.visible())):
            return
        self._states_speed = 0
        self._status.bitmap().clear()
        src_rect = Rect(self._status_flow, 0, 24, 24)
        self._status.bitmap().blt(0, 0, self._actor_status, src_rect)
        self._status.visible = False if _ruby_truthy(len(self._actor.states()) == 0) else True
        self._status_flow += 1
        if _ruby_truthy(self._status_flow >= self._states_size - 24):
            self._status_flow = -24

    def refresh_states(self):
        self._old_states = self._actor.states()
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
            self._actor_status = None
        self._states_size = 48 * len(self._actor.states()) if _ruby_truthy(len(self._actor.states()) > 0) else 24
        self._actor_status = Bitmap(self._states_size, 24)
        index = 0
        for i in self._actor.states():
            rect = Rect(i.icon_index() % 16 * 24, i.icon_index() / 16 * 24, 24, 24)
            self._actor_status.blt(48 * index, 0, self._icon_image, rect)
            index += 1

    def update(self):
        self.update_flow_hp()
        self.update_flow_mp()
        return self.update_flow_states()
Actor_Menu_Parameter = _reopen_class(Actor_Menu_Parameter, _base_Actor_Menu_Parameter)
_base_Actor_Menu_Parameter = globals().get('Actor_Menu_Parameter', RubyObject)

class Actor_Menu_Parameter(_base_Actor_Menu_Parameter):

    def dispose(self):
        self.dispose_actor_layout_par()
        self.dispose_name()
        self.dispose_hp_number()
        self.dispose_mp_number()
        self.dispose_hp_meter()
        self.dispose_mp_meter()
        self.dispose_states()
        return self.dispose_level()

    def dispose_actor_layout_par(self):
        if _ruby_truthy(self._layout_par == None):
            return
        self._layout_par.dispose()
        self._layout_par = None

    def dispose_name(self):
        if _ruby_truthy(self._actor_name == None):
            return
        self._actor_name.bitmap().dispose()
        self._actor_name.dispose()
        self._actor_name = None

    def dispose_hp_number(self):
        if _ruby_truthy(self._hp_number == None):
            return
        self._hp_number.bitmap().dispose()
        self._hp_number.dispose()
        self._hp_number = None
        self._hp2_number.bitmap().dispose()
        self._hp2_number.dispose()
        self._hp2_number = None

    def dispose_mp_number(self):
        if _ruby_truthy(self._mp_number == None):
            return
        self._mp_number.bitmap().dispose()
        self._mp_number.dispose()
        self._mp_number = None
        self._mp2_number.bitmap().dispose()
        self._mp2_number.dispose()
        self._mp2_number = None

    def dispose_states(self):
        if _ruby_truthy(self._status == None):
            return
        self._status.bitmap().dispose()
        self._status.dispose()
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
            self._actor_status = None

    def dispose_mp_meter(self):
        if _ruby_truthy(self._mp_meter == None):
            return
        self._mp_meter.bitmap().dispose()
        self._mp_meter.dispose()
        self._mp_meter = None

    def dispose_hp_meter(self):
        if _ruby_truthy(self._hp_meter == None):
            return
        self._hp_meter.bitmap().dispose()
        self._hp_meter.dispose()
        self._hp_meter = None

    def dispose_level(self):
        if _ruby_truthy(self._level == None):
            return
        self._level.bitmap().dispose()
        self._level.dispose()
        self._level = None
Actor_Menu_Parameter = _reopen_class(Actor_Menu_Parameter, _base_Actor_Menu_Parameter)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        self.create_command()
        self.create_actor_pictures()
        self.create_timer_sprite()
        self.create_gold_number()
        self.create_location()
        self.create_actor_parameter()
        self.create_members()
        self.create_members_layout()
        return self.update_members_face()

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_main_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_main_menu()[1]
        self._layout.z = 3

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))

    def create_command(self):
        self.create_command_window()
        self._command_window.visible = False
        self._command_window.x -= 640
        self._command_max = len(self._command_window.list())
        self._commnad_name = Array([])
        index = 0
        for i in self._command_window.list():
            self._commnad_name.push(i['name'])
            index += 1
        self._command_scroll_max = 6 if _ruby_truthy(self._command_max > 6) else self._command_max
        self._command_ny = 0
        self._command_sprites = Array([])
        index = 0
        for i in range(0, self._command_max):
            self._command_sprites.push(Command_Menu_Sprite(None, index, self._commnad_name[index]))
            index += 1

    def create_command_window(self):
        self._command_window = Window_MenuCommand()
        self._command_window.set_handler('item', self.method('command_item'))
        self._command_window.set_handler('skill', self.method('command_personal'))
        self._command_window.set_handler('equip', self.method('command_personal'))
        self._command_window.set_handler('status', self.method('command_personal'))
        self._command_window.set_handler('formation', self.method('command_formation'))
        self._command_window.set_handler('save', self.method('command_save'))
        self._command_window.set_handler('game_end', self.method('command_game_end'))
        self._command_window.set_handler('cancel', self.method('return_scene'))
        self._command_window.index = g.game_temp.menu_index()

    def create_actor_pictures(self):
        self._actor_pictures = Array([])
        members_size = len(g.game_party.members())
        if _ruby_truthy(members_size >= g.game_party.max_battle_members()):
            members_size = g.game_party.max_battle_members()
        for i in range(0, members_size):
            self._actor_pictures.push(Actor_Menu_Pictures(None, i, g.game_party.members()[i].id()))

    def create_timer_sprite(self):
        self.update_timer()
        self._min_old = self._min
        self._timer_image = g.game_temp.pre_cache_main_menu()[2]
        self._timer_cw = self._timer_image.width() / 10
        self._timer_ch = self._timer_image.height()
        self._timer_sprite = Sprite()
        self._timer_sprite.bitmap = Bitmap(self._timer_image.width(), self._timer_image.height())
        self._timer_sprite.z = 11
        self._timer_sprite.x = self.TIME_NUMBER_POS[0]
        self._timer_sprite.y = self.TIME_NUMBER_POS[1]
        return self.refresh_timer()

    def create_gold_number(self):
        self._gold = g.game_party.gold()
        self._gold_image = g.game_temp.pre_cache_main_menu()[3]
        self._gold_cw = self._gold_image.width() / 10
        self._gold_ch = self._gold_image.height()
        self._gold_sprite = Sprite()
        self._gold_sprite.bitmap = Bitmap(self._gold_image.width(), self._gold_image.height())
        self._gold_sprite.z = 11
        self._gold_sprite.x = self.GOLD_NUMBER_POS[0]
        self._gold_sprite.y = self.GOLD_NUMBER_POS[1]
        return self.refresh_gold()

    def create_location(self):
        self._location = Sprite()
        self._location.bitmap = Bitmap(200, 40)
        self._location.bitmap().font().size = 20
        self._location.bitmap().font().bold = True
        self._location.bitmap().font().italic = True
        self._location.z = 12
        self._location.x = self.LOCATION_POS[0]
        self._location.y = self.LOCATION_POS[1]
        return self.refresh_location()

    def refresh_location(self):
        location_name = g.game_actors[27].name()
        self._location.bitmap().clear()
        self._location.bitmap().font().color = Color(120, 120, 120, 120)
        self._location.bitmap().draw_text(6, 4, 190, 32, str(location_name), 2)
        self._location.bitmap().font().color = Color(255, 255, 255)
        return self._location.bitmap().draw_text(0, 0, 190, 32, str(location_name), 2)

    def create_actor_parameter(self):
        self._actor_par = Array([])
        members_size = len(g.game_party.members())
        if _ruby_truthy(members_size >= g.game_party.max_battle_members()):
            members_size = g.game_party.max_battle_members()
        for i in range(0, members_size):
            self._actor_par.push(Actor_Menu_Parameter(i, g.game_party.members()[i]))

    def create_members(self):
        self._members_viewport = Viewport(self.MEMBERS_FACE_POSITION[0], self.MEMBERS_FACE_POSITION[1], 400, 96)
        self._members_viewport.z = 12
        self._members_viewport.ox = -544
        self._members_slide_max = self.MEMBERS_FACE_POSITION[0] - 544
        self._members = Array([])
        for i in range(0, len(g.game_party.members())):
            self._members.push(Face_Members_Sprite(self._members_viewport, i, g.game_party.members()[i].id()))

    def create_members_layout(self):
        self._members_layout = Members_Arrow_Sprite()
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_particles()
        self.dispose_command_sprites()
        self.dispose_actor_sprites()
        self.dispose_actor_parameter()
        self.dispose_timer_sprite()
        self.dispose_gold_number()
        self.dispose_location()
        return self.dispose_members()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1453(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1453)

    def dispose_command_sprites(self):
        if _ruby_truthy(self._command_sprites == None):
            return

        def _block_1454(sprite):
            return sprite.dispose_command()
        _RGSS.each(self._command_sprites, _block_1454)
        self._command_sprites = None
        return self._command_window.dispose()

    def dispose_actor_sprites(self):
        if _ruby_truthy(self._actor_pictures == None):
            return

        def _block_1455(sprite):
            return sprite.dispose_picture()
        _RGSS.each(self._actor_pictures, _block_1455)
        self._actor_pictures = None

    def dispose_timer_sprite(self):
        if _ruby_truthy(self._timer_sprite == None):
            return
        return self._timer_sprite.dispose()

    def dispose_gold_number(self):
        if _ruby_truthy(self._gold_image == None):
            return
        self._gold_sprite.dispose()
        self._gold_sprite = None

    def dispose_location(self):
        if _ruby_truthy(self._location == None):
            return
        self._location.bitmap().dispose()
        self._location.dispose()
        self._location = None

    def dispose_actor_parameter(self):
        if _ruby_truthy(self._actor_par == None):
            return

        def _block_1456(sprite):
            return sprite.dispose()
        _RGSS.each(self._actor_par, _block_1456)
        self._actor_par = None

    def dispose_members(self):
        if _ruby_truthy(self._members == None):
            return

        def _block_1457(sprite):
            return sprite.dispose()
        _RGSS.each(self._members, _block_1457)
        self._members = None
        self._members_layout.dispose()
        return self._members_viewport.dispose()
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):

    def update_sprites(self):
        self.update_background()
        self.update_particles()
        self.update_command_sprites()
        self.update_actor_parameter()
        self.update_actor_sprites()
        self.update_members_face()
        if _ruby_truthy(self._min_old != self._min):
            self.refresh_timer()
        if _ruby_truthy(self._gold != g.game_party.gold()):
            return self.refresh_gold()

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1458(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1458)

    def update_command_sprites(self):
        if _ruby_truthy(self._command_window == None):
            return
        visible = True if _ruby_truthy(self._phase == 0) else False

        def _block_1459(sprite):
            return sprite.update_command(self._command_window.index(), visible)
        return _RGSS.each(self._command_sprites, _block_1459)

    def refresh_timer(self):
        self._min_old = self._min
        self._timer_sprite.bitmap().clear()
        if _ruby_truthy(self._hour < 10):
            self.draw_number(self._timer_cw * 1, 0, 0)
        self.draw_number(self._timer_cw * 2, 0, self._hour)
        if _ruby_truthy(self._min < 10):
            self.draw_number(self._timer_cw * 4, 0, 0)
        return self.draw_number(self._timer_cw * 5, 0, self._min)

    def draw_number(self, x, y, value):
        self._number_text = str(abs(value)).split('')
        plus_x = -self._timer_cw * len(self._number_text)
        for r in range(0, len(self._number_text) - 1 + 1):
            self._number_abs = int(self._number_text[r])
            nsrc_rect = Rect(self._timer_cw * self._number_abs, 0, self._timer_cw, self._timer_ch)
            self._timer_sprite.bitmap().blt(plus_x + x + self._timer_cw * r, y, self._timer_image, nsrc_rect)

    def update_timer(self):
        time = g.game_system.playtime()
        self._hour = time / 60 / 60
        self._min = time / 60 % 60
        self._sec = time % 60

    def refresh_gold(self):
        self._gold = g.game_party.gold()
        self._gold_sprite.bitmap().clear()
        value_text = str(abs(self._gold)).split('')
        index = 0
        for i in range(0, len(value_text) - 1 + 1):
            value_abs = int(value_text[i])
            nsrc_rect = Rect(self._gold_cw * value_abs, 0, self._gold_cw, self._gold_ch)
            self._gold_sprite.bitmap().blt(self._gold_cw * i, 0, self._gold_image, nsrc_rect)
            index += 1
        ey = index * self._gold_cw
        self._gold_sprite.x = self.GOLD_NUMBER_POS[0] - ey

    def update_actor_parameter(self):
        if _ruby_truthy(self._actor_par == None):
            return

        def _block_1460(sprite):
            return sprite.update()
        return _RGSS.each(self._actor_par, _block_1460)

    def update_actor_sprites(self):
        if _ruby_truthy(self._actor_pictures == None):
            return

        def _block_1461(sprite):
            return sprite.update_picture()
        return _RGSS.each(self._actor_pictures, _block_1461)

    def update_members_face(self):
        if _ruby_truthy(self._members == None or self._members == 0):
            return
        if _ruby_truthy(self._members_index > 4):
            ny = 5 * 64
        else:
            ny = 64 * self._members_index

        def _block_1462(sprite):
            return sprite.update_command(self._members_index, ny)
        _RGSS.each(self._members, _block_1462)
        self._members_layout.update()
        if _ruby_truthy(self._members_windows_active):
            if _ruby_truthy(self._members_viewport.ox() < 0):
                self._members_viewport.ox += 25
        elif _ruby_truthy(self._members_viewport.ox() > -544):
            self._members_viewport.ox -= 25
        return self._members_layout.nx(self._members_viewport.ox())
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):

    def update(self):
        self.update_timer()
        self.update_sprites()
        self.update_command()
        self._members_windows_active = True if _ruby_truthy(self._phase == 100) else False
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Scene_Menu = globals().get('Scene_Menu', RubyObject)

class Scene_Menu(_base_Scene_Menu):

    def update_command(self):
        if self._phase == 0:
            return self.update_main_command()
        elif self._phase == 100:
            return self.update_select_members()

    def update_main_command(self):
        if _ruby_truthy(Input.press_is('UP') or Input.trigger_is('LEFT')):
            return self.move_command_index(-1)
        elif _ruby_truthy(Input.press_is('DOWN') or Input.trigger_is('RIGHT')):
            return self.move_command_index(1)
        elif _ruby_truthy(Input.trigger_is('C')):
            return self.execute_select()
        elif _ruby_truthy(Input.trigger_is('B')):
            return self.return_to_map()
        elif True:
            pass

    def move_command_index(self, value):
        Sound.play_cursor()
        self._command_window.index += value
        if _ruby_truthy(self._command_window.index() >= self._command_max):
            self._command_window.index = 0
        if _ruby_truthy(self._command_window.index() < 0):
            self._command_window.index = self._command_max - 1

    def execute_select(self):
        if _ruby_truthy(self._command_window.current_symbol() == 'save' and g.game_system.save_disabled()):
            Sound.play_buzzer()
            return
        self._phase = self._command_window.index()
        g.game_temp.menu_index = self._phase
        Sound.play_ok()
        g.game_temp.pre_symbol = self._command_window.current_symbol()
        return self._command_window.call_handler(self._command_window.current_symbol())

    def update_select_members(self):
        if _ruby_truthy(len(g.game_party.members()) == 0):
            self.execute_cancel()
            return
        if _ruby_truthy(Input.trigger_is('LEFT') or Input.press_is('UP')):
            return self.move_members_index(-1)
        elif _ruby_truthy(Input.trigger_is('RIGHT') or Input.press_is('DOWN')):
            return self.move_members_index(1)
        elif _ruby_truthy(Input.trigger_is('C')):
            return self.execute_select_members()
        elif _ruby_truthy(Input.trigger_is('B')):
            return self.execute_cancel()
        elif True:
            pass

    def execute_cancel(self):
        Sound.play_cancel()
        self._phase = 0
        self._members_index = 0

    def move_members_index(self, value):
        Sound.play_cursor()
        self._members_index += value
        if _ruby_truthy(self._members_index >= len(g.game_party.members())):
            self._members_index = 0
        if _ruby_truthy(self._members_index < 0):
            self._members_index = len(g.game_party.members()) - 1

    def command_formation(self):
        return SceneManager.call(Scene_Party)

    def can_access_scene_is(self):
        if _ruby_truthy(len(g.game_party.members()) == 0):
            self.execute_cancel()
            return False
        return True

    def execute_select_members(self):
        self._phase = self._command_window.index()
        g.game_temp.menu_index = self._phase
        Sound.play_ok()
        return self.on_personal_ok()
    mog_monogatari_on_personal_ok = locals().get('on_personal_ok') or getattr(_base_Scene_Menu, 'on_personal_ok', None)

    def on_personal_ok(self):
        g.game_temp.actor_menu_temp = g.game_party.members()[self._members_index]
        g.game_party.menu_actor = g.game_party.members()[self._members_index]
        return self.mog_monogatari_on_personal_ok()

    def return_to_map(self):
        g.game_temp.menu_index = 0
        Sound.play_cancel()
        return SceneManager.return_()

    def command_personal(self):
        self._phase = 100
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_item_menu(self):
        self._pre_cache_item_menu = Array([])
        self._pre_cache_item_menu.push(Cache.menu_item(RubyString('Background')))
        return self._pre_cache_item_menu.push(Cache.menu_item(RubyString('Layout')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Item = globals().get('Scene_Item', RubyObject)

class Scene_Item(_base_Scene_Item):
    include(lambda: MOG_MENU_ITEM)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        self._phase = 0
        self._command_index = 0
        self._actor = g.game_party.members()[0]
        self._wait_time = 0
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1463():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1463)
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
_base_Window_ItemList_Z = globals().get('Window_ItemList_Z', Window_Selectable)

class Window_ItemList_Z(_base_Window_ItemList_Z):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._category = 'none'
        self._data = Array([])

    def set_category(self, category):
        if _ruby_truthy(self._category == category):
            return
        self._category = category
        self.oy = 0

    def col_max(self):
        return 1

    def item_max(self):
        self._data
        return len(self._data)

    def item(self):
        self._data and self.index() >= 0
        return self._data[self.index()]

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def include_is(self, item):
        if self._category == 'item':
            return isinstance(item, RPG.Item) and (not item.key_item_is())
        elif self._category == 'weapon':
            return isinstance(item, RPG.Weapon)
        elif self._category == 'armor':
            return isinstance(item, RPG.Armor)
        elif self._category == 'key_item':
            return isinstance(item, RPG.Item) and item.key_item_is()
        else:
            pass

    def enable_is(self, item):
        return g.game_party.usable_is(item)

    def make_item_list(self):
        self._data = g.game_party.all_items().select()
        if _ruby_truthy(self.include_is(None)):
            return self._data.push(None)

    def select_last(self):
        return self.select(self._data.index(g.game_party.last_item().object()) or 0)

    def draw_item(self, index):
        item = self._data[index]
        if _ruby_truthy(item):
            rect = self.item_rect(index)
            rect.width -= 4
            self.draw_item_name(item, rect.x(), rect.y(), self.enable_is(item))
            return self.draw_item_number(rect, item)

    def draw_item_number(self, rect, item):
        return self.draw_text(rect, sprintf(RubyString(':%2d'), g.game_party.item_number(item)), 2)

    def update_help(self):
        return self._help_window.set_item(self.item())

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_ItemList_Z = _reopen_class(Window_ItemList_Z, _base_Window_ItemList_Z)
_base_Window_ItemList_Item_1 = globals().get('Window_ItemList_Item_1', Window_Selectable)

class Window_ItemList_Item_1(_base_Window_ItemList_Item_1):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._category = 'none'
        self._data = Array([])

    def set_category(self, category):
        if _ruby_truthy(self._category == category):
            return
        self._category = category
        self.oy = 0

    def col_max(self):
        return 1

    def item_max(self):
        self._data
        return len(self._data)

    def item(self):
        self._data and self.index() >= 0
        return self._data[self.index()]

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def include_is(self, item):
        if self._category == 'item':
            return isinstance(item, RPG.Item) and (not item.key_item_is())
        else:
            pass

    def enable_is(self, item):
        return g.game_party.usable_is(item)

    def make_item_list(self):
        self._data = g.game_party.all_items().select()
        if _ruby_truthy(self.include_is(None)):
            return self._data.push(None)

    def select_last(self):
        return self.select(self._data.index(g.game_party.last_item().object()) or 0)

    def draw_item(self, index):
        item = self._data[index]
        if _ruby_truthy(item):
            rect = self.item_rect(index)
            rect.width -= 4
            return self.draw_item_number(rect, item)

    def draw_item_number(self, rect, item):
        return self.draw_text(rect, sprintf(RubyString(':%2d'), g.game_party.item_number(item)), 2)

    def update_help(self):
        return self._help_window.set_item(self.item())

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_ItemList_Item_1 = _reopen_class(Window_ItemList_Item_1, _base_Window_ItemList_Item_1)
_base_Window_ItemList_Item_2 = globals().get('Window_ItemList_Item_2', Window_Selectable)

class Window_ItemList_Item_2(_base_Window_ItemList_Item_2):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._category = 'none'
        self._data = Array([])

    def set_category(self, category):
        if _ruby_truthy(self._category == category):
            return
        self._category = category
        self.oy = 0

    def col_max(self):
        return 1

    def item_max(self):
        self._data
        return len(self._data)

    def item(self):
        self._data and self.index() >= 0
        return self._data[self.index()]

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def include_is(self, item):
        if self._category == 'item':
            return isinstance(item, RPG.Item) and (not item.key_item_is())
        else:
            pass

    def enable_is(self, item):
        return g.game_party.usable_is(item)

    def make_item_list(self):
        self._data = g.game_party.all_items().select()
        if _ruby_truthy(self.include_is(None)):
            return self._data.push(None)

    def select_last(self):
        return self.select(self._data.index(g.game_party.last_item().object()) or 0)

    def draw_item(self, index):
        item = self._data[index]
        if _ruby_truthy(item):
            rect = self.item_rect(index)
            rect.width -= 4
            return self.draw_item_name(item, rect.x(), rect.y(), self.enable_is(item))

    def draw_item_number(self, rect, item):
        return self.draw_text(rect, sprintf(RubyString(':%2d'), g.game_party.item_number(item)), 2)

    def update_help(self):
        pass

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_ItemList_Item_2 = _reopen_class(Window_ItemList_Item_2, _base_Window_ItemList_Item_2)
_base_Scene_Item = globals().get('Scene_Item', RubyObject)

class Scene_Item(_base_Scene_Item):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        self.create_command()
        self.create_button()
        self.create_help_window()
        self.create_item_window()
        self.create_weapon_window()
        self.create_armor_window()
        self.create_key_window()
        self.create_actor_window()
        return self.set_initial_visible()

    def create_actor_window(self):
        self._actor_window = Members_Windows_Status()
        self._actor_window.set_handler('ok', self.method('on_actor_ok'))
        self._actor_window.set_handler('cancel', self.method('on_actor_cancel'))
        self._actor_window.opacity = 0
        self._actor_window.x = -10
        self._actor_window.y = 36
        self._actor_window_slide_range = Array([self._actor_window.x(), -self._actor_window.width()])
        self._actor_window.x = self._actor_window_slide_range[1]
        self._actor_window.visible = True
        self._actor_window_index_old = self._actor_window.index()
        self.create_members_window()
        self.create_actor_status()
        self.update_active_window()
        return self.update_command_sprites()

    def create_members_window(self):
        index = 0
        self._members_status = Array([])
        for actor in g.game_party.members():
            self._members_status.push(Members_Menu(actor, index))
            index += 1

    def create_actor_status(self):
        self._actor_status = Actor_Menu_Status(self._actor)

    def create_item_window(self):
        self._item_window = Window_ItemList_Item_1(162, 82, 300, 270)
        self._item_window.help_window = self._help_window
        self._item_window.set_handler('ok', self.method('on_item_ok'))
        self._item_window.set_handler('cancel', self.method('on_item_cancel'))
        self._item_window.category = 'item'
        self._item_window.active = True
        self._item_window.refresh()
        self._item_window.index = 0
        self._item_window.opacity = 0
        self._item_window_2 = Window_ItemList_Item_2(162, 82, 300, 270)
        self._item_window_2.help_window = self._help_window
        self._item_window_2.set_handler('ok', self.method('on_item_ok'))
        self._item_window_2.set_handler('cancel', self.method('on_item_cancel'))
        self._item_window_2.category = 'item'
        self._item_window_2.active = True
        self._item_window_2.refresh()
        self._item_window_2.index = 0
        self._item_window_2.opacity = 0

    def create_weapon_window(self):
        self._weapon_window = Window_ItemList_Z(162, 82, 300, 270)
        self._weapon_window.help_window = self._help_window
        self._weapon_window.set_handler('ok', self.method('on_item_ok'))
        self._weapon_window.set_handler('cancel', self.method('on_item_cancel'))
        self._weapon_window.category = 'weapon'
        self._weapon_window.active = True
        self._weapon_window.refresh()
        self._weapon_window.index = 0
        self._weapon_window.opacity = 0

    def create_armor_window(self):
        self._armor_window = Window_ItemList_Z(162, 82, 300, 270)
        self._armor_window.help_window = self._help_window
        self._armor_window.set_handler('ok', self.method('on_item_ok'))
        self._armor_window.set_handler('cancel', self.method('on_item_cancel'))
        self._armor_window.category = 'armor'
        self._armor_window.active = True
        self._armor_window.refresh()
        self._armor_window.index = 0
        self._armor_window.opacity = 0

    def create_key_window(self):
        self._key_window = Window_ItemList_Z(162, 82, 300, 270)
        self._key_window.help_window = self._help_window
        self._key_window.set_handler('ok', self.method('on_item_ok'))
        self._key_window.set_handler('cancel', self.method('on_item_cancel'))
        self._key_window.category = 'key_item'
        self._key_window.active = True
        self._key_window.refresh()
        self._key_window.index = 0
        self._key_window.opacity = 0

    def create_help_window(self):
        self._help_window = Window_Help()
        self._help_window.x = 0
        self._help_window.y = Graphics.height() - self._help_window.height()
        self._help_window.opacity = 0

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_item_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_item_menu()[1]
        self._layout.z = 3

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))

    def create_command(self):
        self._command_sprites = Array([])
        index = 0
        for i in range(0, 4):
            self._command_sprites.push(Layout_Window_Sprite(None, index))
            index += 1

    def create_button(self):
        self._button_sprites = Array([])
        index = 0
        for i in range(0, 4):
            self._button_sprites.push(Item_Button_Sprite(None, index))
            index += 1

    def set_initial_visible(self):
        self._item_window.visible = False
        self._item_window_2.visible = False
        self._weapon_window.visible = False
        self._armor_window.visible = False
        self._key_window.visible = False
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
_base_Layout_Window_Sprite = globals().get('Layout_Window_Sprite', globals().get('Sprite', _RGSS.Sprite))

class Layout_Window_Sprite(_base_Layout_Window_Sprite):
    include(lambda: MOG_MENU_ITEM)
    attr_accessor('index')
    attr_accessor('position')

    def __init__(self, viewport, index=None):
        super().__init__(viewport)
        self._index = index
        self.bitmap = Cache.menu_item(RubyString('Item_Window') + str(self._index))
        self.z = 10
        self._org_pos = Array([self.COMMAND_POSITION[0], self.COMMAND_POSITION[1]])
        self._slide_max = self._org_pos[0] + 24
        self._slide_max = self._org_pos[0] + 24
        self._center = 640 - self.bitmap().width() - 640 / 2 + self.bitmap().width() / 2
        self._left = -self.bitmap().width()
        self._right = 640
        self._position = 0
        self._direction = 0
        self._org_pos = Array([self._left, self.COMMAND_POSITION[1]])
        self.x = self._org_pos[0]
        self.y = self._org_pos[1]
        if _ruby_truthy(self._index > 0):
            self.visible = False

    def dispose_sprite(self):
        return self.bitmap().dispose()

    def update_command(self, index):
        slide_speed = 30
        if _ruby_truthy(self._index == index):
            if _ruby_truthy(self.x() < self._center):
                self.x += slide_speed
                if _ruby_truthy(self.x() >= self._center):
                    self.x = self._center
            elif _ruby_truthy(self.x() > self._center):
                self.x -= slide_speed
                if _ruby_truthy(self.x() <= self._center):
                    self.x = self._center
            elif True:
                pass
        elif _ruby_truthy(self._direction == -1):
            if _ruby_truthy(self.x() > self._left):
                self.x -= slide_speed
        elif _ruby_truthy(self.x() < self._right):
            self.x += slide_speed

    def newp(self, index, direction):
        now_command = index
        if _ruby_truthy(direction == -1):
            pre_command = index + 1
            if _ruby_truthy(pre_command > 3):
                pre_command = 0
        else:
            pre_command = index - 1
            if _ruby_truthy(pre_command < 0):
                pre_command = 3
        if _ruby_truthy(index == self._index):
            self.visible = True
            if _ruby_truthy(direction == -1):
                self.x = self._right
            if _ruby_truthy(direction == 1):
                self.x = self._left
        elif _ruby_truthy(pre_command == self._index):
            self.visible = True
        else:
            self.visible = False
        self._direction = direction
Layout_Window_Sprite = _reopen_class(Layout_Window_Sprite, _base_Layout_Window_Sprite)
_base_Item_Button_Sprite = globals().get('Item_Button_Sprite', globals().get('Sprite', _RGSS.Sprite))

class Item_Button_Sprite(_base_Item_Button_Sprite):
    include(lambda: MOG_MENU_ITEM)
    attr_accessor('index')

    def __init__(self, viewport, index=None):
        super().__init__(viewport)
        self._index = index
        self.bitmap = Cache.menu_item(RubyString('Button') + str(self._index))
        self.z = 12
        self.ox = self.bitmap().width() / 2
        self.oy = self.bitmap().height() / 2
        self._org_pos = Array([self.BUTTON_SPACE * self._index + self.BUTTON_POSITION[0], self.BUTTON_POSITION[1]])
        self._slide_max = self._org_pos[1] + 24
        self._next_pos = Array([self._org_pos[0], self._org_pos[1]])
        self.x = self._org_pos[0]
        self.y = self._org_pos[1] - 128 - 128 * self._index
        self._zoom_duration = Array([0, 0, False])
        self._active = False

    def dispose_sprite(self):
        return self.bitmap().dispose()

    def update_command(self, index):
        if _ruby_truthy(self._index == index):
            _aset(self._next_pos, 1, self._slide_max)
            self.opacity += 15
            self._active = True
        else:
            _aset(self._next_pos, 1, self._org_pos[1])
            if _ruby_truthy(self.opacity() > 160):
                self.opacity -= 15
            self._active = False
        self.update_slide(1, self.y(), self._next_pos[1])
        return self.update_zoom()

    def update_slide(self, type, cp, np):
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            self.x = cp
        if _ruby_truthy(type == 1):
            self.y = cp

    def update_zoom(self):
        if _ruby_truthy(self._active):
            if _ruby_truthy(not self._zoom_duration[2]):
                self.update_zoom_in()
                if _ruby_truthy(self.zoom_x() == 1.0):
                    self._zoom_duration = Array([0, 0, True])
            else:
                return self.update_zoom_effect()
        else:
            _aset(self._zoom_duration, 2, False)
            return self.update_zoom_in()

    def update_zoom_out(self):
        if _ruby_truthy(self.zoom_x() == 1.0):
            return
        self.zoom_x += 0.03
        self.zoom_y += 0.03
        if _ruby_truthy(self.zoom_x() >= 1.0):
            self.zoom_x = 1.0
            self.zoom_y = 1.0

    def update_zoom_in(self):
        if _ruby_truthy(self.zoom_x() == 1.0):
            return
        self.zoom_x -= 0.03
        self.zoom_y -= 0.03
        if _ruby_truthy(self.zoom_x() <= 1.0):
            self.zoom_x = 1.0
            self.zoom_y = 1.0

    def update_zoom_effect(self):
        self._zoom_duration[0] += 1
        if _ruby_truthy(self._zoom_duration[0] < 1):
            return
        _aset(self._zoom_duration, 0, 0)
        self._zoom_duration[1] += 1
        if self._zoom_duration[1] in range(1, 30 + 1):
            self.zoom_x += 0.005
            self.zoom_y += 0.005
        elif self._zoom_duration[1] in range(31, 60 + 1):
            self.zoom_x -= 0.005
            self.zoom_y -= 0.005
        elif self._zoom_duration[1] in range(61, 999 + 1):
            _aset(self._zoom_duration, 1, 0)
            self.zoom_x = 1.0
            self.zoom_y = 1.0
Item_Button_Sprite = _reopen_class(Item_Button_Sprite, _base_Item_Button_Sprite)
_base_Scene_Item = globals().get('Scene_Item', RubyObject)

class Scene_Item(_base_Scene_Item):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_particles()
        self.dispose_command_sprites()
        self.dispose_button_sprites()
        self.dispose_windows()
        return self.dispose_members_status()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1464(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1464)

    def dispose_command_sprites(self):
        if _ruby_truthy(self._command_sprites == None):
            return

        def _block_1465(sprite):
            return sprite.dispose_sprite()
        _RGSS.each(self._command_sprites, _block_1465)
        self._command_sprites = None

    def dispose_button_sprites(self):
        if _ruby_truthy(self._button_sprites == None):
            return

        def _block_1466(sprite):
            return sprite.dispose_sprite()
        _RGSS.each(self._button_sprites, _block_1466)
        self._button_sprites = None

    def dispose_members_status(self):
        if _ruby_truthy(self._members_status == None):
            return

        def _block_1467(sprite):
            return sprite.dispose()
        return _RGSS.each(self._members_status, _block_1467)

    def dispose_windows(self):
        if _ruby_truthy(self._item_window == None):
            return
        self._item_window.dispose()
        self._item_window_2.dispose()
        self._weapon_window.dispose()
        self._armor_window.dispose()
        self._key_window.dispose()
        self._actor_window.dispose()
        self._actor_status.dispose()
        return self._help_window.dispose()
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
_base_Scene_Item = globals().get('Scene_Item', RubyObject)

class Scene_Item(_base_Scene_Item):

    def update_sprites(self):
        self.update_background()
        self.update_particles()
        self.update_command_sprites()
        self.update_button_sprites()
        self.update_windows()
        return self.update_members_status()

    def update_members_status(self):

        def _block_1468(sprite):
            return sprite.update(self._actor_window.active(), self._actor_window.index())
        return _RGSS.each(self._members_status, _block_1468)

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1469(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1469)

    def update_command_sprites(self):
        if _ruby_truthy(self._command_sprites == None):
            return
        for i in self._command_sprites:
            i.update_command(self._command_index)
            if _ruby_truthy(i.index() == 0):
                self._item_window.x = i.x()
                self._item_window.visible = i.visible()
                self._item_window_2.x = i.x()
                self._item_window_2.visible = i.visible()
            elif _ruby_truthy(i.index() == 1):
                self._weapon_window.x = i.x()
                self._weapon_window.visible = i.visible()
            elif _ruby_truthy(i.index() == 2):
                self._armor_window.x = i.x()
                self._armor_window.visible = i.visible()
            elif _ruby_truthy(i.index() == 3):
                self._key_window.x = i.x()
                self._key_window.visible = i.visible()
            elif True:
                pass

    def update_button_sprites(self):
        if _ruby_truthy(self._button_sprites == None):
            return

        def _block_1470(sprite):
            return sprite.update_command(self._command_index)
        return _RGSS.each(self._button_sprites, _block_1470)

    def update_windows(self):
        if _ruby_truthy(self._item_window == None):
            return
        self._item_window_2.index = self._item_window.index()
        self._item_window.update()
        self._weapon_window.update()
        self._armor_window.update()
        self._key_window.update()
        self._actor_window.update()
        self.update_actor_window_slide()
        return self.update_actor_window2_slide()

    def update_actor_window_slide(self):
        if _ruby_truthy(self._actor_window.active()):
            if _ruby_truthy(self._actor_window.x() < self._actor_window_slide_range[0]):
                self._actor_window.x += 15
                self._actor_window.contents_opacity += 23
                if _ruby_truthy(self._actor_window.x() >= self._actor_window_slide_range[0]):
                    self._actor_window.x = self._actor_window_slide_range[0]
                    self._actor_window.contents_opacity = 255
        elif _ruby_truthy(self._actor_window.x() >= self._actor_window_slide_range[1]):
            self._actor_window.x -= 15
            self._actor_window.contents_opacity -= 3
            if _ruby_truthy(self._actor_window.x() <= self._actor_window_slide_range[1]):
                self._actor_window.x = self._actor_window_slide_range[1]
                self._actor_window.contents_opacity = 0

    def update_actor_window2_slide(self):
        return self._actor_status.update(self._actor_window.active(), self._actor)
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
_base_Scene_Item = globals().get('Scene_Item', RubyObject)

class Scene_Item(_base_Scene_Item):

    def update(self):
        self.update_command()
        return self.update_sprites()
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
_base_Scene_Item = globals().get('Scene_Item', RubyObject)

class Scene_Item(_base_Scene_Item):

    def update_command(self):
        if _ruby_truthy(self._actor_window.active()):
            return self.update_target_select()
        else:
            self.update_main_command()
            return self.update_active_window()

    def update_active_window(self):
        self._item_window_2.active = False
        if _ruby_truthy(self._command_index == 0):
            self._item_window.active = True
            self._weapon_window.active = False
            self._armor_window.active = False
            self._key_window.active = False
        elif _ruby_truthy(self._command_index == 1):
            self._item_window.active = False
            self._weapon_window.active = True
            self._armor_window.active = False
            self._key_window.active = False
        elif _ruby_truthy(self._command_index == 2):
            self._item_window.active = False
            self._weapon_window.active = False
            self._armor_window.active = True
            self._key_window.active = False
        elif _ruby_truthy(self._command_index == 3):
            self._item_window.active = False
            self._weapon_window.active = False
            self._armor_window.active = False
            self._key_window.active = True
        elif True:
            pass

    def update_main_command(self):
        if _ruby_truthy(self._wait_time > 0):
            self._wait_time -= 1
        if _ruby_truthy(Input.trigger_is('LEFT') or Input.trigger_is('L')):
            return self.move_command_index(-1)
        elif _ruby_truthy(Input.trigger_is('RIGHT') or Input.trigger_is('R')):
            return self.move_command_index(1)
        elif _ruby_truthy(Input.trigger_is('B')):
            return self.return_scene()
        elif True:
            pass

    def return_scene(self):
        Sound.play_cancel()
        return SceneManager.return_()

    def cancel_selection(self):
        Sound.play_cancel()
        self._phase = 0

    def move_command_index(self, value):
        if _ruby_truthy(self._wait_time > 0):
            return
        self._wait_time = 7
        pre_index = self._command_index
        self._command_index += value
        if _ruby_truthy(self._command_index > 3):
            self._command_index = 0
        if _ruby_truthy(self._command_index < 0):
            self._command_index = 3
        for i in self._command_sprites:
            i.newp(self._command_index, value)
        return Sound.play_cursor()

    def on_category_ok(self):
        if _ruby_truthy(self._command_index == 0):
            self._item_window.activate()
            self._item_window.select_last()
        elif _ruby_truthy(self._command_index == 1):
            self._weapon_window.activate()
            self._weapon_window.select_last()
        elif _ruby_truthy(self._command_index == 2):
            self._armor_window.activate()
            self._armor_window.select_last()
        elif _ruby_truthy(self._command_index == 3):
            self._key_window.activate()
            self._key_window.select_last()
        elif True:
            pass
        return self.refresh_actor_status()

    def on_item_ok(self):
        g.game_party.last_item().object = self.item()
        return self.determine_item()

    def on_item_cancel(self):
        return self._item_window.unselect()

    def play_se_for_item(self):
        return Sound.play_use_item()

    def item(self):
        if _ruby_truthy(self._command_index == 0):
            return self._item_window.item()
        elif _ruby_truthy(self._command_index == 1):
            return self._weapon_window.item()
        elif _ruby_truthy(self._command_index == 2):
            return self._armor_window.item()
        elif _ruby_truthy(self._command_index == 3):
            return self._key_window.item()
        elif True:
            pass

    def user(self):

        def _block_1471(member):
            return member.pha()
        return g.game_party.movable_members().max_by(_block_1471)

    def cursor_left_is(self):
        return self._item_window.index() % 2 == 0

    def show_sub_window(self, window):
        return window.show().activate()

    def hide_sub_window(self, window):
        window.deactivate()
        return self.activate_item_window()

    def on_actor_ok(self):
        if _ruby_truthy(self.item_usable_is()):
            self.use_item()
            return self.refresh_window()
        else:
            return Sound.play_buzzer()

    def refresh_window(self):
        if _ruby_truthy(self._command_index == 0):
            old_item = self._item_window.item()
            self._item_window.refresh()
            if _ruby_truthy(self._item_window.item() == None):
                self._item_window.index -= 1
                if _ruby_truthy(self._item_window.index() < 0):
                    self._item_window.index = 0
                self._item_window.update()
            if _ruby_truthy(old_item != self._item_window.item()):
                self.on_actor_cancel()
                self.cancel_selection()
                self._item_window_2.refresh()
                return self._item_window.update_help()
        elif _ruby_truthy(self._command_index == 1):
            return self._weapon_window.refresh()
        elif _ruby_truthy(self._command_index == 2):
            return self._armor_window.refresh()
        elif _ruby_truthy(self._command_index == 3):
            return self._key_window.refresh()
        elif True:
            pass

    def set_actor_for_members_menu(self):
        index = 0
        for actor in g.game_party.members():
            self._members_status[index].set_actor(actor)
            index += 1

    def on_actor_cancel(self):
        return self.hide_sub_window(self._actor_window)

    def determine_item(self):
        if _ruby_truthy(self.item().for_friend_is()):
            self.show_sub_window(self._actor_window)
            self._actor_window.select_for_item(self.item())
            g.game_temp.item_scope = _rescue(lambda: self._item_window.item().scope(), None)
        else:
            self.use_item()
            return self.activate_item_window()

    def activate_item_window(self):
        if _ruby_truthy(self._command_index == 0):
            self._item_window.refresh()
            return self._item_window.activate()
        elif _ruby_truthy(self._command_index == 1):
            self._weapon_window.refresh()
            return self._weapon_window.activate()
        elif _ruby_truthy(self._command_index == 2):
            self._armor_window.refresh()
            return self._armor_window.activate()
        elif _ruby_truthy(self._command_index == 3):
            self._key_window.refresh()
            return self._key_window.activate()
        elif True:
            pass

    def item_target_actors(self):
        if _ruby_truthy(not self.item().for_friend_is()):
            pass
        elif _ruby_truthy(self.item().for_all_is()):
            return g.game_party.members()
        else:
            return g.game_party.members()[self._actor_window.index()]

    def item_usable_is(self):
        return self.user().usable_is(self.item()) and self.item_effects_valid_is()

    def item_effects_valid_is(self):

        def _block_1472(target):
            return target.item_test(self.user(), self.item())
        return self.item_target_actors().any_is(_block_1472)

    def use_item_to_actors(self):

        def _block_1473(target):

            def _block_1474():
                return target.item_apply(self.user(), self.item())
            return _RGSS.times(self.item().repeats(), _block_1474)
        return _RGSS.each(self.item_target_actors(), _block_1473)

    def use_item(self):
        self.play_se_for_item()
        self.user().use_item(self.item())
        self.use_item_to_actors()
        self.check_common_event()
        self.check_gameover()
        return self._actor_window.refresh()

    def check_common_event(self):
        if _ruby_truthy(g.game_temp.common_event_reserved_is()):
            return SceneManager.goto(Scene_Map)

    def update_target_select(self):
        self._actor = g.game_party.members()[self._actor_window.index()]
        if _ruby_truthy(Input.trigger_is('B')):
            return self.cancel_selection()
Scene_Item = _reopen_class(Scene_Item, _base_Scene_Item)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_skill_menu(self):
        self._pre_cache_skill_menu = Array([])
        self._pre_cache_skill_menu.push(Cache.menu_skill(RubyString('Background')))
        self._pre_cache_skill_menu.push(Cache.menu_skill(RubyString('Layout')))
        self._pre_cache_skill_menu.push(Cache.menu_skill(RubyString('Type_Layout')))
        self._pre_cache_skill_menu.push(Cache.menu_skill(RubyString('List_Layout')))
        return self._pre_cache_skill_menu.push(Cache.menu_skill(RubyString('Actor_Layout')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):
    include(lambda: MOG_MENU_SKILL)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        self._actor = g.game_temp.actor_menu_temp()
        self._index_max = len(self._actor.added_skill_types()) - 1
        if _ruby_truthy(self._index_max < 0):
            self._index_max = 0
        self._phase = 0
        self._press_time = 0
        self._press_lag = 0
        self._scene_active = True if _ruby_truthy(len(self._actor.added_skill_types()) > 0) else False
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1475():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1475)
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Actor_Skill_Status = globals().get('Actor_Skill_Status', RubyObject)

class Actor_Skill_Status(_base_Actor_Skill_Status):
    include(lambda: MOG_ACTOR_SKILL_STATUS)

    def __init__(self, actor):
        self._actor = actor
        self.set_old_parameter()
        self.create_sprites()

    def create_sprites(self):
        self._meter_image = g.game_temp.pre_cache_actor_menu()[6]
        self._meter_cw = self._meter_image.width()
        self._meter_ch = self._meter_image.height() / 2
        self._parameter_number = g.game_temp.pre_cache_actor_menu()[2]
        self._parameter_cw = self._parameter_number.width() / 10
        self._parameter_ch = self._parameter_number.height()
        self._opac = 0
        self.create_layout()
        self.create_parameter()
        self.create_face()
        self.create_name()
        self.create_hp_meter()
        self.create_mp_meter()
        self.create_states()
        return self.set_position(0, -self._layout.bitmap().height() - 48)

    def set_old_parameter(self):
        if _ruby_truthy(self._par == None):
            self._par = Array([])
        self._par.clear()
        self._par = Array([self._actor.hp(), self._actor.mhp(), self._actor.mp(), self._actor.mmp(), self._actor.level()])

    def dispose(self):
        self.dispose_layout()
        self.dispose_parameter()
        self.dispose_face()
        self.dispose_name()
        self.dispose_hp_meter()
        self.dispose_mp_meter()
        return self.dispose_states()

    def dispose_layout(self):
        return self._layout.dispose()

    def dispose_parameter(self):
        self._parameter.bitmap().dispose()
        return self._parameter.dispose()

    def dispose_face(self):
        if _ruby_truthy(self._face.bitmap() != None):
            self._face.bitmap().dispose()
        return self._face.dispose()

    def dispose_hp_meter(self):
        self._hp_meter.bitmap().dispose()
        return self._hp_meter.dispose()

    def dispose_mp_meter(self):
        self._mp_meter.bitmap().dispose()
        return self._mp_meter.dispose()

    def dispose_name(self):
        self._name.bitmap().dispose()
        return self._name.dispose()

    def dispose_states(self):
        if _ruby_truthy(self._status == None):
            return
        self._status.bitmap().dispose()
        self._status.dispose()
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
            self._actor_status = None

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_skill_menu()[4]
        self._org_pos = Array([self.LAYOUT_POSITION[0], self.LAYOUT_POSITION[1]])
        self._layout.x = self._org_pos[0]
        self._layout.y = self._org_pos[1]
        self._layout.z = 10

    def create_parameter(self):
        self._parameter = Sprite()
        self._parameter.bitmap = Bitmap(self._layout.bitmap().width(), self._layout.bitmap().height())
        self._org_pos_par = Array([self._org_pos[0] + self.PAR_POSITION[0], self._org_pos[1] + self.PAR_POSITION[1]])
        self._parameter.x = self._org_pos_par[0]
        self._parameter.y = self._org_pos_par[1]
        self._parameter.z = 12
        return self.refresh_parameter()

    def create_hp_meter(self):
        self._hp_meter_old = Array([-1, -1])
        self._hp_meter = Sprite()
        self._hp_meter.bitmap = Bitmap(self._meter_cw, self._meter_ch)
        self._org_pos_hp = Array([self._org_pos[0] + self.HP_METER_POSITION[0], self._org_pos[1] + self.HP_METER_POSITION[1]])
        self._hp_meter.x = self._org_pos_hp[0]
        self._hp_meter.y = self._org_pos_hp[1]
        self._hp_meter.z = 11

    def refresh_hp_meter(self):
        _aset(self._hp_meter_old, 0, self._actor.hp())
        _aset(self._hp_meter_old, 1, self._actor.mhp())
        self._hp_meter.bitmap().clear()
        width_range = self._meter_cw * self._actor.hp() / self._actor.mhp()
        m_rect = Rect(0, 0, width_range, self._meter_ch)
        return self._hp_meter.bitmap().blt(0, 0, self._meter_image, m_rect)

    def create_mp_meter(self):
        self._mp_meter_old = Array([-1, -1])
        self._mp_meter = Sprite()
        self._mp_meter.bitmap = Bitmap(self._meter_cw, self._meter_ch)
        self._org_pos_mp = Array([self._org_pos[0] + self.MP_METER_POSITION[0], self._org_pos[1] + self.MP_METER_POSITION[1]])
        self._mp_meter.x = self._org_pos_mp[0]
        self._mp_meter.y = self._org_pos_mp[1]
        self._mp_meter.z = 11

    def create_states(self):
        self._status_old = None
        self._status_flow = Array([-24, 0])
        self._status = Sprite()
        self._status.bitmap = Bitmap(24, 24)
        self._org_pos_states = Array([self._org_pos[0] + self.STATES_POSITION[0], self._org_pos[1] + self.STATES_POSITION[1]])
        self._status.x = self._org_pos_states[0] + 1
        self._status.y = self._org_pos_states[1]
        self._status.z = 11

    def refresh_states(self):
        self.check_icon_image()
        self._status_old = self._actor.states()
        self._status_flow = Array([0, 0])
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
        self._states_size = 26 * len(self._actor.states()) if _ruby_truthy(len(self._actor.states()) > 0) else 24
        self._actor_status = Bitmap(self._states_size, 24)
        index = 0
        for i in self._actor.states():
            rect = Rect(i.icon_index() % 16 * 24, i.icon_index() / 16 * 24, 24, 24)
            self._actor_status.blt(26 * index, 0, self._icon_image, rect)
            index += 1

    def flow_states(self):
        if _ruby_truthy(self._actor_status == None):
            return
        self._status.bitmap().clear()
        if _ruby_truthy(len(self._actor.states()) == 0):
            return
        st_src_rect = Rect(self._status_flow[0], 0, 24, 24)
        self._status.bitmap().blt(0, 0, self._actor_status, st_src_rect)
        if _ruby_truthy(self.STATES_SCROLLING_ANIMATION):
            self._status_flow[0] += 1
            if _ruby_truthy(self._status_flow[0] >= self._states_size + 2):
                return _aset(self._status_flow, 0, -24)
        else:
            if not _ruby_truthy(len(self._actor.states()) <= 1):
                self._status_flow[1] += 1
            if _ruby_truthy(self._status_flow[1] > 30):
                _aset(self._status_flow, 1, 0)
                self._status_flow[0] += 26
                if _ruby_truthy(self._status_flow[0] >= self._states_size - 0):
                    return _aset(self._status_flow, 0, 0)

    def check_icon_image(self):
        if _ruby_truthy(self._icon_image == None or self._icon_image.disposed_is()):
            self._icon_image = Cache.system(RubyString('Iconset'))

    def refresh_mp_meter(self):
        _aset(self._mp_meter_old, 0, self._actor.mp())
        _aset(self._mp_meter_old, 1, self._actor.mmp())
        self._mp_meter.bitmap().clear()
        width_range = _rescue(lambda: self._meter_cw * self._actor.mp() / self._actor.mmp(), None)
        if _ruby_truthy(width_range == None):
            width_range = 0
        m_rect = Rect(0, self._meter_ch, width_range, self._meter_ch)
        return self._mp_meter.bitmap().blt(0, 0, self._meter_image, m_rect)

    def refresh_parameter(self):
        self.set_old_parameter()
        self._parameter.bitmap().clear()
        value = self._actor.level()
        x = 112
        y = 8
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.hp()
        x = 218
        y = 2
        self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)
        value = self._actor.mp()
        x = 238
        y = 22
        return self.refresh_number(self._parameter, self._parameter_number, value, self._parameter_cw, self._parameter_ch, x, y)

    def refresh_number(self, sprite, image, value, number_cw, number_ch, x, y):
        number = str(abs(value)).split('')
        x2 = -number_cw * len(number)
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, 0, number_cw, number_ch)
            sprite.bitmap().blt(x + x2 + number_cw * i, y, image, nsrc_rect)

    def create_face(self):
        self._face = Sprite()
        self._org_pos_face = Array([self._org_pos[0] + self.FACE_POSITION[0], self._org_pos[1] + self.FACE_POSITION[1]])
        self._face.x = self._org_pos_face[0]
        self._face.y = self._org_pos_face[1]
        self._face.z = 11
        return self.refresh_face()

    def refresh_face(self):
        face_name = RubyString('Face') + str(self._actor.id())
        self._face.bitmap = Cache.menu(str(face_name))

    def create_name(self):
        self._name = Sprite()
        self._name.bitmap = Bitmap(140, 32)
        self._name.bitmap().font().size = self.FONT_SIZE
        self._name.bitmap().font().bold = self.FONT_BOLD
        self._org_pos_name = Array([self._org_pos[0] + self.NAME_POSITION[0], self._org_pos[1] + self.NAME_POSITION[1]])
        self._name.x = self._org_pos_name[0]
        self._name.y = self._org_pos_name[1]
        self._name.z = 11
        return self.refresh_name()

    def refresh_name(self):
        self._name.bitmap().clear()
        return self._name.bitmap().draw_text(0, 0, 140, 32, str(self._actor.name()), 0)

    def set_actor(self, actor):
        self._actor = actor

    def can_refresh_hp_meter_is(self):
        if _ruby_truthy(self._hp_meter_old[0] != self._actor.hp()):
            return True
        if _ruby_truthy(self._hp_meter_old[1] != self._actor.mhp()):
            return True
        return False

    def can_refresh_mp_meter_is(self):
        if _ruby_truthy(self._mp_meter_old[0] != self._actor.mp()):
            return True
        if _ruby_truthy(self._mp_meter_old[1] != self._actor.mmp()):
            return True
        return False

    def can_refresh_parameter_is(self):
        if _ruby_truthy(self._par[0] != self._actor.hp()):
            return True
        if _ruby_truthy(self._par[1] != self._actor.mhp()):
            return True
        if _ruby_truthy(self._par[2] != self._actor.mp()):
            return True
        if _ruby_truthy(self._par[3] != self._actor.mmp()):
            return True
        return False

    def update_position(self):
        self.update_slide(0, self._layout, self._layout.x(), self._org_pos[0])
        self.update_slide(1, self._layout, self._layout.y(), self._org_pos[1])
        self.update_slide(0, self._parameter, self._parameter.x(), self._org_pos_par[0])
        self.update_slide(1, self._parameter, self._parameter.y(), self._org_pos_par[1])
        self.update_slide(0, self._hp_meter, self._hp_meter.x(), self._org_pos_hp[0])
        self.update_slide(1, self._hp_meter, self._hp_meter.y(), self._org_pos_hp[1])
        self.update_slide(0, self._mp_meter, self._mp_meter.x(), self._org_pos_mp[0])
        self.update_slide(1, self._mp_meter, self._mp_meter.y(), self._org_pos_mp[1])
        self.update_slide(0, self._face, self._face.x(), self._org_pos_face[0])
        self.update_slide(1, self._face, self._face.y(), self._org_pos_face[1])
        self.update_slide(0, self._name, self._name.x(), self._org_pos_name[0])
        self.update_slide(1, self._name, self._name.y(), self._org_pos_name[1])
        self.update_slide(0, self._status, self._status.x(), self._org_pos_states[0])
        return self.update_slide(1, self._status, self._status.y(), self._org_pos_states[1])

    def update_slide(self, type, sprite, cp, np):
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp

    def update_opacity(self):
        self._opac += 10
        if _ruby_truthy(self._opac > 255):
            self._opac = 255
        return self.set_opacity(self._opac)

    def set_opacity(self, opac):
        self._layout.opacity = opac
        self._layout.opacity = opac
        self._parameter.opacity = opac
        self._parameter.opacity = opac
        self._hp_meter.opacity = opac
        self._hp_meter.opacity = opac
        self._mp_meter.opacity = opac
        self._mp_meter.opacity = opac
        self._face.opacity = opac
        self._face.opacity = opac
        self._name.opacity = opac
        self._name.opacity = opac
        self._status.opacity = opac

    def set_position(self, pos_x, pos_y):
        self._layout.x = self._org_pos[0] + pos_x
        self._layout.y = self._org_pos[1] + pos_y
        self._parameter.x = self._org_pos_par[0] + pos_x
        self._parameter.y = self._org_pos_par[1] + pos_y
        self._hp_meter.x = self._org_pos_hp[0] + pos_x
        self._hp_meter.y = self._org_pos_hp[1] + pos_y
        self._mp_meter.x = self._org_pos_mp[0] + pos_x
        self._mp_meter.y = self._org_pos_mp[1] + pos_y
        self._face.x = self._org_pos_face[0] + pos_x
        self._face.y = self._org_pos_face[1] + pos_y
        self._name.x = self._org_pos_name[0] + pos_x
        self._name.y = self._org_pos_name[1] + pos_y
        self._status.x = self._org_pos_states[0] + pos_x
        self._status.y = self._org_pos_states[1] + pos_y

    def update(self):
        if _ruby_truthy(self.can_refresh_hp_meter_is()):
            self.refresh_hp_meter()
        if _ruby_truthy(self.can_refresh_mp_meter_is()):
            self.refresh_mp_meter()
        if _ruby_truthy(self.can_refresh_parameter_is()):
            self.refresh_parameter()
        if _ruby_truthy(self._status_old != self._actor.states()):
            self.refresh_states()
        self.update_opacity()
        self.update_position()
        return self.flow_states()
Actor_Skill_Status = _reopen_class(Actor_Skill_Status, _base_Actor_Skill_Status)
_base_Window_SkillCommand_2 = globals().get('Window_SkillCommand_2', Window_Command)

class Window_SkillCommand_2(_base_Window_SkillCommand_2):
    attr_reader('skill_window')

    def __init__(self, x, y):
        super().__init__(x, y)
        self._actor = None
        self._index_max = 0

    def window_width(self):
        return 140

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        self._index_max = len(self._actor.added_skill_types()) - 1
        if _ruby_truthy(self._index_max < 0):
            self._index_max = 0
        self.refresh()
        return self.select_last()

    def visible_line_number(self):
        return 4

    def make_command_list(self):
        if not _ruby_truthy(self._actor):
            return

        def _block_1476(stype_id):
            name = g.data_system.skill_types()[stype_id]
            return self.add_command(name, 'skill', True, stype_id)
        return _RGSS.each(self._actor.added_skill_types().sort(), _block_1476)

    def update(self):
        super().update()
        if _ruby_truthy(self._skill_window):
            self._skill_window.stype_id = self.current_ext()

    def update_index(self):
        if _ruby_truthy(self._index_max <= 0):
            return
        if _ruby_truthy(Input.trigger_is('RIGHT')):
            return self.add_index(1)
        elif _ruby_truthy(Input.trigger_is('LEFT')):
            return self.add_index(-1)
        elif True:
            pass

    def add_index(self, value):
        Sound.play_cursor()
        self._index += value
        if _ruby_truthy(self._index > self._index_max):
            self._index = 0
        if _ruby_truthy(self._index < 0):
            self._index = self._index_max

    def set_skill_window(self, skill_window):
        self._skill_window = skill_window
        return self.update()

    def select_last(self):
        skill = self._actor.last_skill().object()
        if _ruby_truthy(skill):
            return self.select_ext(skill.stype_id())
        else:
            return self.select(0)
Window_SkillCommand_2 = _reopen_class(Window_SkillCommand_2, _base_Window_SkillCommand_2)
_base_Window_SkillList_Menu = globals().get('Window_SkillList_Menu', Window_Selectable)

class Window_SkillList_Menu(_base_Window_SkillList_Menu):
    attr_accessor('windows_index')

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._stype_id = 0
        self._data = Array([])
        self._windows_index = 0
        self.opacity = 0
        self._actor = None

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        self.oy = 0

    def setup(self, actor, skill_type, index):
        self._actor = actor
        self._stype_id = skill_type
        self._windows_index = index
        return self.refresh()

    def set_stype_id(self, stype_id):
        pass

    def col_max(self):
        return 1

    def item_max(self):
        self._data
        return len(self._data)

    def item(self):
        self._data and self.index() >= 0
        return self._data[self.index()]

    def current_item_enabled_is(self):
        return self.enable_is(self._data[self.index()])

    def include_is(self, item):
        return item and item.stype_id() == self._stype_id

    def enable_is(self, item):
        return self._actor and self._actor.usable_is(item)

    def make_item_list(self):
        self._data = self._actor.skills().select() if _ruby_truthy(self._actor) else Array([])

    def select_last(self):
        return self.select(self._data.index(self._actor.last_skill().object()) or 0)

    def draw_item(self, index):
        self.contents().font().size = 18
        self.contents().font().bold = True
        skill = self._data[index]
        if _ruby_truthy(skill):
            rect = self.item_rect(index)
            rect.width -= 4
            self.draw_item_name(skill, rect.x(), rect.y(), self.enable_is(skill), 110)
            return self.draw_skill_cost(rect, skill)

    def draw_skill_cost(self, rect, skill):
        if _ruby_truthy(self._actor.skill_tp_cost(skill) > 0):
            self.change_color(self.tp_cost_color(), self.enable_is(skill))
            return self.draw_text(rect, self._actor.skill_tp_cost(skill), 2)
        elif _ruby_truthy(self._actor.skill_mp_cost(skill) > 0):
            self.change_color(self.mp_cost_color(), self.enable_is(skill))
            return self.draw_text(rect, self._actor.skill_mp_cost(skill), 2)
        elif True:
            pass

    def update_help(self):
        return self._help_window.set_item(self.item())

    def refresh(self):
        self.make_item_list()
        self.create_contents()
        return self.draw_all_items()
Window_SkillList_Menu = _reopen_class(Window_SkillList_Menu, _base_Window_SkillList_Menu)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        self.create_actor_status()
        self.create_help_window()
        self.create_command_window()
        self.create_type_layout()
        self.create_item_window()
        self.create_list_layout()
        self.create_actor_window()
        self.create_type_name()
        self._command_window.active = True

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_skill_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_skill_menu()[1]
        self._layout.z = 3

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))

    def create_actor_status(self):
        self._actor_skill_status = Actor_Skill_Status(self._actor)

    def create_help_window(self):
        self._help_window = Window_Help()
        self._help_window.x = 0
        self._help_window.y = Graphics.height() - self._help_window.height()
        self._help_window.opacity = 0

    def create_command_window(self):
        self._command_window = Window_SkillCommand_2(0, 84)
        self._command_window.help_window = self._help_window
        self._command_window.actor = self._actor
        self._command_window.set_handler('skill', self.method('command_skill'))
        self._command_window.set_handler('pagedown', self.method('next_actor'))
        self._command_window.set_handler('pageup', self.method('prev_actor'))
        self._command_window.active = False
        self._command_window.opacity = 0
        self._command_window.index = 0
        self._command_window.visible = self._scene_active
        self._skill_list_slide_range = Array([self._command_window.x(), -(self._command_window.x() + self._command_window.width())])
        self._command_window.x = self._skill_list_slide_range[1] - 80
        self._command_window.opacity = 0

    def create_type_layout(self):
        self._type_layout = Sprite()
        self._type_layout.bitmap = g.game_temp.pre_cache_skill_menu()[2]
        self._type_layout.z = self._command_window.z() - 1
        self._type_layout.x = self._command_window.x()
        self._type_layout.y = self._command_window.y() - 30
        self._type_layout.opacity = 0

    def create_item_window(self):
        self._skill_window = Array([])
        index = 0
        window_max = len(self._actor.added_skill_types())
        if _ruby_truthy(window_max == 0):
            window_max = 1
        for item in range(0, window_max):
            self._skill_window.push(Window_SkillList_Menu(190, 95, 205, 240))
            self._skill_window[index].setup(self._actor, self._actor.added_skill_types()[index], index)
            self._skill_window[index].help_window = self._help_window
            self._skill_window[index].set_handler('ok', self.method('on_item_ok'))
            self._skill_window[index].set_handler('cancel', self.method('on_item_cancel'))
            self._skill_window[index].active = False
            self._skill_window[index].index = -1
            self._skill_window[index].opacity = 0
            self._skill_window[index].contents_opacity = 0
            self._item_slide_range = Array([self._skill_window[index].x(), self._skill_window[index].x() + 50])
            self._skill_window[index].x = self._item_slide_range[1]
            index += 1
        self._item_pre_index = self._skill_window[self._command_window.index()].index()
        self._old_command_index = self._skill_window[self._command_window.index()].index()

    def create_list_layout(self):
        self._list_layout = Sprite()
        self._list_layout.bitmap = g.game_temp.pre_cache_skill_menu()[3]
        self._list_layout.z = self._skill_window[self._command_window.index()].z() - 1
        self._list_layout.x = self._item_slide_range[0] - 4
        self._list_layout.y = self._skill_window[self._command_window.index()].y() - 20
        self._list_layout.opacity = 0
        self._list_layout_slide_range = Array([self._list_layout.x(), self._list_layout.x() + 50])
        self._list_layout.x = self._list_layout_slide_range[1]

    def create_actor_window(self):
        self._actor_window = Members_Windows_Status()
        self._actor_window.set_handler('ok', self.method('on_actor_ok'))
        self._actor_window.set_handler('cancel', self.method('on_actor_cancel'))
        self._actor_window.opacity = 0
        self._actor_window.x = -10
        self._actor_window.y = 36
        self._actor_window_slide_range = Array([self._actor_window.x(), -self._actor_window.width()])
        self._actor_window.x = self._actor_window_slide_range[1]
        self._actor_window.visible = True
        self._actor_window_index_old = self._actor_window.index()
        self.create_members_window()
        return self.update_active()

    def create_members_window(self):
        self._actor_status = Actor_Menu_Status(self._actor)
        index = 0
        self._members_status = Array([])
        for actor in g.game_party.members():
            self._members_status.push(Members_Menu(actor, index))
            index += 1

    def create_type_name(self):
        self._type_name = Sprite()
        self._type_name.x = 260
        self._type_name.y = 60
        self._type_name.z = self._list_layout.z() + 2
        self._type_name.bitmap = Bitmap(100, 32)
        self._type_name.bitmap().font().size = 18
        self._type_name.bitmap().font().bold = True
        self._type_name.opacity = 0
        return self.refresh_type_name()

    def refresh_type_name(self):
        self._type_name.bitmap().clear()
        if _ruby_truthy(not self._scene_active):
            return
        stype_id = self._actor.added_skill_types()[self._command_window.index()]
        type_name = g.data_system.skill_types()[stype_id]
        return self._type_name.bitmap().draw_text(0, 0, 100, 32, type_name, 2)
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_list_layout()
        self.dispose_particles()
        self.dispose_windows()
        self.dispose_members_status()
        return self.dispose_type_name()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1477(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1477)

    def dispose_windows(self):
        if _ruby_truthy(self._command_window == None):
            return

        def _block_1478(sprite):
            return sprite.dispose()
        _RGSS.each(self._skill_window, _block_1478)
        self._command_window.dispose()
        self._actor_window.dispose()
        return self._help_window.dispose()

    def dispose_list_layout(self):
        if _ruby_truthy(self._list_layout == None):
            return
        self._list_layout.dispose()
        self._type_layout.dispose()
        self._list_layout = None

    def dispose_members_status(self):
        if _ruby_truthy(self._members_status == None):
            return
        self._actor_status.dispose()
        self._actor_skill_status.dispose()

        def _block_1479(sprite):
            return sprite.dispose()
        return _RGSS.each(self._members_status, _block_1479)

    def dispose_type_name(self):
        self._type_name.bitmap().dispose()
        return self._type_name.dispose()
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def update_sprites(self):
        self.update_background()
        self.update_particles()
        self.update_actor_status()
        self.update_slide_item()
        self.update_members_status()
        return self.update_windows()

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1480(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1480)

    def update_windows(self):
        if _ruby_truthy(self._press_lag > 0):
            self._press_lag -= 1
        if _ruby_truthy(self._command_window == None):
            return
        for skw in self._skill_window:
            if not _ruby_truthy(self._press_lag > 0):
                skw.update()
            if _ruby_truthy(skw.windows_index() == self._command_window.index()):
                skw.active = True
                if _ruby_truthy(self._phase == 0):
                    if _ruby_truthy(skw.index() < 0 or skw.index() >= skw.item_max()):
                        skw.index = 0
                skw.visible = True
            else:
                skw.visible = False
                skw.active = False
        self._command_window.update()
        self._actor_window.update()
        self.update_actor_window_slide()
        return self.update_skill_list_slide()

    def update_skill_list_slide(self):
        if _ruby_truthy(self._phase == 999):
            return
        if _ruby_truthy(self._actor_window.active() or not self._command_window.active()):
            if _ruby_truthy(self._command_window.x() > self._skill_list_slide_range[1]):
                self._command_window.x -= 15
                if _ruby_truthy(self._command_window.x() < self._skill_list_slide_range[1]):
                    self._command_window.x = self._skill_list_slide_range[1]
        elif _ruby_truthy(self._command_window.x() < self._skill_list_slide_range[0]):
            self._command_window.x += 15
            if _ruby_truthy(self._command_window.x() > self._skill_list_slide_range[0]):
                self._command_window.x = self._skill_list_slide_range[0]
        self._type_layout.x = self._command_window.x()

    def update_actor_window_slide(self):
        if _ruby_truthy(self._actor_window.active()):
            if _ruby_truthy(self._actor_window.x() < self._actor_window_slide_range[0]):
                self._actor_window.x += 15
                self._actor_window.contents_opacity += 23
                if _ruby_truthy(self._actor_window.x() >= self._actor_window_slide_range[0]):
                    self._actor_window.x = self._actor_window_slide_range[0]
                    self._actor_window.contents_opacity = 255
        elif _ruby_truthy(self._actor_window.x() >= self._actor_window_slide_range[1]):
            self._actor_window.x -= 15
            self._actor_window.contents_opacity -= 3
            if _ruby_truthy(self._actor_window.x() <= self._actor_window_slide_range[1]):
                self._actor_window.x = self._actor_window_slide_range[1]
                self._actor_window.contents_opacity = 0

    def update_actor_status(self):
        if _ruby_truthy(self._actor_window_index_old != self._actor_window.index()):
            return self.refresh_actor_status(True)

    def refresh_actor_status(self, reset=False):
        pass

    def update_slide_item(self):
        if _ruby_truthy(self._phase == 0):
            self._command_window.contents_opacity += 10
        elif _ruby_truthy(self._command_window.contents_opacity() > 160):
            self._command_window.contents_opacity -= 10
        self._type_layout.opacity = self._command_window.contents_opacity()
        self._type_name.opacity = self._skill_window[self._command_window.index()].contents_opacity()
        if _ruby_truthy(self._phase == 1):
            self._skill_window[self._command_window.index()].contents_opacity += 5
            self._list_layout.opacity += 5
        else:
            if _ruby_truthy(self._skill_window[self._command_window.index()].contents_opacity() > 165):
                self._skill_window[self._command_window.index()].contents_opacity -= 10
            if _ruby_truthy(self._list_layout.opacity() > 160):
                self._list_layout.opacity -= 10
        if _ruby_truthy(self._skill_window[self._command_window.index()].x() > self._item_slide_range[0]):
            self._skill_window[self._command_window.index()].x -= 3
            self._list_layout.x -= 3
            if _ruby_truthy(self._skill_window[self._command_window.index()].x() <= self._item_slide_range[0]):
                self._skill_window[self._command_window.index()].x = self._item_slide_range[0]
                self._list_layout.x = self._list_layout_slide_range[0]

    def update_members_status(self):
        for members in self._members_status:
            members.update(self._actor_window.active(), self._actor_window.index())
            if _ruby_truthy(members.current_actor()):
                self._actor_2 = members.actor()
        if _ruby_truthy(self._actor_2 == None):
            self._actor_2 = self._actor
        self._actor_skill_status.update()
        return self._actor_status.update(self._actor_window.active(), self._actor_2)
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def update(self):
        if not _ruby_truthy(self._skill_window[self._command_window.index()].index() < 0):
            self._item_pre_index = self._skill_window[self._command_window.index()].index()
        self.update_command()
        return self.update_sprites()

    def show_sub_window(self, window):
        return window.show().activate()

    def hide_sub_window(self, window):
        window.hide().deactivate()
        return self.activate_item_window()

    def determine_item(self):
        if _ruby_truthy(self.item().for_friend_is()):
            self._phase = 2
            self.show_sub_window(self._actor_window)
            self._actor_window.select_for_item(self.item())
            g.game_temp.item_scope = _rescue(lambda: self._skill_window[self._command_window.index()].item().scope(), None)
        else:
            self.use_item()
            return self.activate_item_window()

    def on_item_ok(self):
        if _ruby_truthy(self._press_time > 1):
            return
        self._actor.last_skill().object = self.item()
        return self.determine_item()

    def item(self):
        return self._skill_window[self._command_window.index()].item()

    def use_item(self):
        super().use_item()
        if _ruby_truthy(self.can_refresh_item_window_is()):
            return self._skill_window[self._command_window.index()].refresh()

    def activate_item_window(self):
        if _ruby_truthy(self.can_refresh_item_window_is()):
            self._skill_window[self._command_window.index()].refresh()
        return self._skill_window[self._command_window.index()].activate()

    def on_item_cancel(self):
        self._skill_window[self._command_window.index()].unselect()
        return self._command_window.activate()

    def can_refresh_item_window_is(self):
        if _ruby_truthy(self._actor.mp() < self._skill_window[self._command_window.index()].item().mp_cost()):
            return True
        if _ruby_truthy(self._actor.tp() < self._skill_window[self._command_window.index()].item().tp_cost()):
            return True
        return False
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def update_command(self):
        self._skill_window[self._command_window.index()].index = self._item_pre_index
        if _ruby_truthy(self._phase == 0):
            self.update_main_command()
        elif _ruby_truthy(self._phase == 1):
            self.update_item_window()
        elif _ruby_truthy(self._phase == 2):
            self.update_target_window()
        elif True:
            pass
        return self.update_active()

    def command_skill(self):
        self._skill_window[self._command_window.index()].activate()
        return self._skill_window[self._command_window.index()].select_last()

    def update_active(self):
        if _ruby_truthy(self._phase == 0):
            self._skill_window[self._command_window.index()].active = False
            self._command_window.active = True
            self._actor_window.active = False
        elif _ruby_truthy(self._phase == 1):
            self._skill_window[self._command_window.index()].active = True
            self._command_window.active = False
            self._actor_window.active = False
        elif _ruby_truthy(self._phase == 2):
            self._skill_window[self._command_window.index()].active = False
            self._command_window.active = False
            self._actor_window.active = True
        elif True:
            pass

    def update_main_command(self):
        self.reset_item_index()
        if _ruby_truthy(Input.trigger_is('C') and self._scene_active):
            Sound.play_ok()
            self._phase = 1
            self._press_time = 2
            self._press_lag = 2
            if _ruby_truthy(self._skill_window[self._command_window.index()].index() == -1):
                self._skill_window[self._command_window.index()].index = 0
        elif _ruby_truthy(Input.trigger_is('B')):
            return self.return_scene()
        elif True:
            pass

    def return_scene(self):
        Sound.play_cancel()
        return SceneManager.return_()

    def on_actor_change(self):
        self._phase = 999
        g.game_temp.actor_menu_temp = self._actor
        return SceneManager.goto(Scene_Skill)

    def reset_item_index(self):
        if _ruby_truthy(self._old_command_index == self._command_window.index()):
            return
        if _ruby_truthy(self._command_window.index() == -1):
            return
        self._old_command_index = self._command_window.index()
        self.refresh_type_name()
        return self.reset_item_position()

    def reset_item_position(self):
        self._skill_window[self._command_window.index()].x = self._item_slide_range[1]
        self._skill_window[self._command_window.index()].contents_opacity = 160
        self._list_layout.x = self._list_layout_slide_range[1]
        self._list_layout.opacity = 160
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def update_item_window(self):
        if _ruby_truthy(self._press_time > 0):
            self._press_time -= 1
        self.update_item_command()
        return self.update_index_type()

    def update_item_command(self):
        if _ruby_truthy(Input.trigger_is('B')):
            self._phase = 0
            return Sound.play_cancel()

    def update_index_type(self):
        if _ruby_truthy(self._index_max <= 0):
            return
        if _ruby_truthy(self._command_window == None):
            return
        if _ruby_truthy(Input.trigger_is('RIGHT')):
            return self.add_index(1)
        elif _ruby_truthy(Input.trigger_is('LEFT')):
            return self.add_index(-1)
        elif True:
            pass

    def add_index(self, value):
        Sound.play_cursor()
        self._command_window.index += value
        if _ruby_truthy(self._command_window.index() > self._index_max):
            self._command_window.index = 0
        if _ruby_truthy(self._command_window.index() < 0):
            self._command_window.index = self._index_max
        return self.reset_item_index()
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Scene_Skill = globals().get('Scene_Skill', RubyObject)

class Scene_Skill(_base_Scene_Skill):

    def update_target_window(self):
        return self.update_target_command()

    def update_target_command(self):
        if _ruby_truthy(Input.trigger_is('B')):
            self._phase = 1
            self._skill_window[self._command_window.index()].index = self._item_pre_index
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_equip_menu(self):
        self._pre_cache_equip_menu = Array([])
        self._pre_cache_equip_menu.push(Cache.menu_equip(RubyString('Background')))
        self._pre_cache_equip_menu.push(Cache.menu_equip(RubyString('Layout_U')))
        self._pre_cache_equip_menu.push(Cache.menu_equip(RubyString('Layout_R')))
        self._pre_cache_equip_menu.push(Cache.menu_equip(RubyString('Layout_D')))
        self._pre_cache_equip_menu.push(Cache.menu_equip(RubyString('Layout_L')))
        return self._pre_cache_equip_menu.push(Cache.menu_equip(RubyString('Par_Number')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Equip = globals().get('Scene_Equip', RubyObject)

class Scene_Equip(_base_Scene_Equip):
    include(lambda: MOG_MENU_EQUIP)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        self._actor = g.game_temp.actor_menu_temp()
        self._actor_old = self._actor
        self._phase = 0
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1481():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1481)
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
_base_Window_EquipStatus = globals().get('Window_EquipStatus', Window_Base)

class Window_EquipStatus(_base_Window_EquipStatus):

    def __init__(self, x, y):
        super().__init__(x, y, self.window_width(), self.window_height())
        self._actor = None
        self._temp_actor = None
        self.visible = False

    def window_width(self):
        return 208

    def window_height(self):
        return 296

    def visible_line_number(self):
        return 1

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor

    def refresh(self):
        return self.contents().clear()

    def set_temp_actor(self, temp_actor):
        if _ruby_truthy(self._temp_actor == temp_actor):
            return
        self._temp_actor = temp_actor
        g.game_temp.temp_actor_equip = self._temp_actor
Window_EquipStatus = _reopen_class(Window_EquipStatus, _base_Window_EquipStatus)
_base_Window_EquipCommand = globals().get('Window_EquipCommand', Window_HorzCommand)

class Window_EquipCommand(_base_Window_EquipCommand):

    def __init__(self, x, y, width):
        self._window_width = width
        super().__init__(x, y)

    def window_width(self):
        return self._window_width

    def col_max(self):
        return 1

    def make_command_list(self):
        self.add_command(Vocab.equip2(), 'equip')
        self.add_command(Vocab.optimize(), 'optimize')
        return self.add_command(Vocab.clear(), 'clear')

    def draw_item(self, index):
        pass
Window_EquipCommand = _reopen_class(Window_EquipCommand, _base_Window_EquipCommand)
_base_Window_EquipSlot = globals().get('Window_EquipSlot', Window_Selectable)

class Window_EquipSlot(_base_Window_EquipSlot):
    attr_reader('status_window')
    attr_reader('item_window')
    include(lambda: MOG_MENU_EQUIP)

    def set_font_equip(self):
        if _ruby_truthy(self.disposed_is()):
            return
        if _ruby_truthy(self.contents() == None):
            return
        self.contents().font().size = self.FONT_SIZE
        self.contents().font().bold = self.FONT_BOLD

    def __init__(self, x, y, width):
        super().__init__(x, y, width, self.window_height())
        self._actor = None
        self.refresh()

    def window_height(self):
        return self.fitting_height(self.visible_line_number())

    def visible_line_number(self):
        return 5

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        return self.refresh()

    def update(self):
        super().update()
        if _ruby_truthy(self._item_window):
            self._item_window.slot_id = self.index()

    def item_max(self):
        self._actor
        return len(self._actor.equip_slots())

    def item(self):
        self._actor
        return self._actor.equips()[self.index()]

    def draw_item(self, index):
        if not _ruby_truthy(self._actor):
            return
        rect = self.item_rect_for_text(index)
        self.change_color(self.system_color(), self.enable_is(index))
        self.set_font_equip()
        return self.draw_item_name(self._actor.equips()[index], rect.x() + 92, rect.y(), self.enable_is(index))

    def slot_name(self, index):
        self._actor
        return Vocab.etype(self._actor.equip_slots()[index])

    def enable_is(self, index):
        self._actor
        return self._actor.equip_change_ok_is(index)

    def current_item_enabled_is(self):
        return self.enable_is(self.index())

    def set_status_window(self, status_window):
        self._status_window = status_window
        return self.call_update_help()

    def set_item_window(self, item_window):
        self._item_window = item_window
        return self.update()

    def update_help(self):
        super().update_help()
        if _ruby_truthy(self._help_window):
            self._help_window.set_item(self.item())
        if _ruby_truthy(self._status_window):
            g.game_temp.temp_actor_equip = None
Window_EquipSlot = _reopen_class(Window_EquipSlot, _base_Window_EquipSlot)
_base_Window_EquipItem_Menu = globals().get('Window_EquipItem_Menu', Window_ItemList)

class Window_EquipItem_Menu(_base_Window_EquipItem_Menu):
    attr_reader('status_window')
    attr_accessor('windows_index')
    include(lambda: MOG_MENU_EQUIP)

    def set_font_equip(self):
        if _ruby_truthy(self.disposed_is()):
            return
        if _ruby_truthy(self.contents() == None):
            return
        self.contents().font().size = self.FONT_SIZE
        self.contents().font().bold = self.FONT_BOLD

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self._actor = None
        self._slot_id = 0
        self._windows_index = 0
        self.visible = False
        self.opacity = 0

    def col_max(self):
        return 1

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        self.oy = 0

    def setup(self, actor, equip_type, index):
        self._actor = actor
        self._slot_id = equip_type
        self._windows_index = index
        return self.refresh()

    def set_slot_id(self, slot_id):
        pass

    def include_is(self, item):
        if _ruby_truthy(item == None):
            return True
        if not _ruby_truthy(isinstance(item, RPG.EquipItem)):
            return False
        if _ruby_truthy(self._slot_id < 0):
            return False
        if _ruby_truthy(item.etype_id() != self._actor.equip_slots()[self._slot_id]):
            return False
        return self._actor.equippable_is(item)

    def enable_is(self, item):
        return True

    def select_last(self):
        pass

    def set_status_window(self, status_window):
        self._status_window = status_window
        return self.call_update_help()

    def update_help(self):
        super().update_help()
        if _ruby_truthy(self._actor and self._status_window):
            temp_actor = Marshal.load(Marshal.dump(self._actor))
            temp_actor.force_change_equip(self._slot_id, self.item())
            g.game_temp.temp_actor_equip = temp_actor

    def draw_item(self, index):
        item = self._data[index]
        if _ruby_truthy(item):
            self.set_font_equip()
            rect = self.item_rect(index)
            rect.width -= 4
            self.draw_item_name(item, rect.x(), rect.y(), self.enable_is(item))
            return self.draw_item_number(rect, item)

    def draw_item_number(self, rect, item):
        return self.draw_text(rect, sprintf(RubyString(': %2d'), g.game_party.item_number(item)), 2)
Window_EquipItem_Menu = _reopen_class(Window_EquipItem_Menu, _base_Window_EquipItem_Menu)
_base_Actor_Equip_Status = globals().get('Actor_Equip_Status', RubyObject)

class Actor_Equip_Status(_base_Actor_Equip_Status):
    include(lambda: MOG_EQUIP_STATUS)

    def __init__(self, actor):
        self._actor = actor
        self._actor_old = self._actor
        g.game_temp.temp_actor_equip = None
        self._old_temp_actor = g.game_temp.temp_actor_equip()
        self.set_old_parameter()
        self.create_sprites()

    def create_sprites(self):
        self._parameter_number = g.game_temp.pre_cache_equip_menu()[5]
        self._parameter_cw = self._parameter_number.width() / 11
        self._parameter_ch = self._parameter_number.height() / 3
        self.create_layout()
        self.create_face()
        self.create_parameter()
        return self.create_name()

    def dispose(self):
        self.dispose_layout()
        self.dispose_face()
        self.dispose_parameter()
        return self.dispose_name()

    def dispose_layout(self):
        return self._layout.dispose()

    def dispose_face(self):
        return self._face.dispose()

    def dispose_parameter(self):
        self._parameter.bitmap().dispose()
        return self._parameter.dispose()

    def dispose_name(self):
        self._name.bitmap().dispose()
        return self._name.dispose()

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_equip_menu()[4]
        self._org_pos = Array([self.LAYOUT_POSITION[0], self.LAYOUT_POSITION[1]])
        self._layout.x = self._org_pos[0] - 150
        self._layout.y = self._org_pos[1]
        self._layout.z = 10
        self._layout.opacity = 0
        self._slide_range = self._org_pos[0] - 150

    def create_parameter(self):
        self._parameter = Sprite()
        self._parameter.bitmap = Bitmap(self._layout.bitmap().width(), self._layout.bitmap().height())
        self._org_pos_par = Array([self._org_pos[0] + self.PAR_POSITION[0], self._org_pos[1] + self.PAR_POSITION[1]])
        self._parameter.x = self._org_pos_par[0] - 150
        self._parameter.y = self._org_pos_par[1]
        self._parameter.z = 11
        self._parameter.opacity = 0
        return self.refresh_parameter()

    def create_face(self):
        self._face = Sprite()
        self._org_pos_face = Array([self._org_pos[0] + self.FACE_POSITION[0], self._org_pos[1] + self.FACE_POSITION[1]])
        self._face.x = self._org_pos_face[0] - 150
        self._face.y = self._org_pos_face[1]
        self._face.z = 11
        self._face.opacity = 0
        return self.refresh_face()

    def create_name(self):
        self._name = Sprite()
        self._name.bitmap = Bitmap(140, 32)
        self._name.bitmap().font().size = self.FONT_SIZE
        self._name.bitmap().font().bold = self.FONT_BOLD
        self._org_pos_name = Array([self._org_pos[0] + self.NAME_POSITION[0], self._org_pos[1] + self.NAME_POSITION[1]])
        self._name.x = self._org_pos_name[0] - 150
        self._name.y = self._org_pos_name[1]
        self._name.z = 11
        self._name.opacity = 0
        return self.refresh_name()

    def set_old_parameter(self):
        if _ruby_truthy(self._par == None):
            self._par = Array([])
        self._par.clear()
        self._par = Array([self._actor.param(0), self._actor.param(1), self._actor.param(2), self._actor.param(3), self._actor.param(4), self._actor.param(5), self._actor.param(6), self._actor.param(7), self._old_temp_actor])

    def can_refresh_parameter_is(self):
        if _ruby_truthy(self._par[0] != self._actor.param(0)):
            return True
        if _ruby_truthy(self._par[1] != self._actor.param(1)):
            return True
        if _ruby_truthy(self._par[2] != self._actor.param(2)):
            return True
        if _ruby_truthy(self._par[3] != self._actor.param(3)):
            return True
        if _ruby_truthy(self._par[4] != self._actor.param(4)):
            return True
        if _ruby_truthy(self._par[5] != self._actor.param(5)):
            return True
        if _ruby_truthy(self._par[6] != self._actor.param(6)):
            return True
        if _ruby_truthy(self._par[7] != self._actor.param(7)):
            return True
        if _ruby_truthy(self._old_temp_actor != g.game_temp.temp_actor_equip()):
            return True
        return False

    def refresh_name(self):
        self._name.bitmap().clear()
        return self._name.bitmap().draw_text(0, 0, 140, 32, str(self._actor.name()), 0)

    def refresh_parameter(self):
        self.set_old_parameter()
        self._parameter.bitmap().clear()
        self._old_temp_actor = g.game_temp.temp_actor_equip()
        x = 180
        for p in range(0, 8):
            y = 24 * p
            self.refresh_number(self._parameter, self._parameter_number, p, self._parameter_cw, self._parameter_ch, x, y, 0)
        if _ruby_truthy(g.game_temp.temp_actor_equip() != None):
            x = 180 - self._parameter_cw * 7
            for p in range(0, 8):
                y = 24 * p
                self.refresh_number(self._parameter, self._parameter_number, p, self._parameter_cw, self._parameter_ch, x, y, 1)

    def refresh_number(self, sprite, image, p, number_cw, number_ch, x, y, type):
        value = self._actor.param(p)
        new_value = 0
        ch = 0
        if _ruby_truthy(type == 1):
            if _ruby_truthy(g.game_temp.temp_actor_equip() != None):
                new_value = g.game_temp.temp_actor_equip().param(p)
            d_value = new_value - value
            if _ruby_truthy(d_value < 0):
                ch = 2
            elif _ruby_truthy(d_value > 0):
                ch = 1
            else:
                ch = 0
            value = new_value
        self.draw_arrow(sprite, image, number_cw, number_ch, x, y, ch)
        return self.draw_number(sprite, image, value, number_cw, number_ch, x, y, ch)

    def draw_arrow(self, sprite, image, number_cw, number_ch, x, y, ch):
        nsrc_rect = Rect(number_cw * 10, number_ch * ch, number_cw, number_ch)
        return sprite.bitmap().blt(x + number_cw, y, image, nsrc_rect)

    def draw_number(self, sprite, image, value, number_cw, number_ch, x, y, ch):
        number = str(abs(value.truncate())).split('')
        x2 = -number_cw * len(number)
        for i in range(0, len(number) - 1 + 1):
            number_abs = int(number[i])
            nsrc_rect = Rect(number_cw * number_abs, number_ch * ch, number_cw, number_ch)
            sprite.bitmap().blt(x + x2 + number_cw * i, y, image, nsrc_rect)

    def refresh_face(self):
        face_name = RubyString('Face') + str(self._actor.id())
        self._face.bitmap = Cache.menu(str(face_name))

    def update_move(self):
        self.update_slide(0, self._layout, self._layout.x(), self._org_pos[0])
        self.update_slide(1, self._layout, self._layout.y(), self._org_pos[1])
        self.update_slide(0, self._parameter, self._parameter.x(), self._org_pos_par[0])
        self.update_slide(1, self._parameter, self._parameter.y(), self._org_pos_par[1])
        self.update_slide(0, self._face, self._face.x(), self._org_pos_face[0])
        self.update_slide(1, self._face, self._face.y(), self._org_pos_face[1])
        self.update_slide(0, self._name, self._name.x(), self._org_pos_name[0])
        return self.update_slide(1, self._name, self._name.y(), self._org_pos_name[1])

    def update_slide(self, type, sprite, cp, np):
        sprite.opacity += 5
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp

    def refresh_all(self, actor):
        self._actor = actor
        self.refresh_parameter()
        self.refresh_face()
        return self.refresh_name()

    def update(self, actor):
        self.update_move()
        if _ruby_truthy(actor != self._actor):
            self.refresh_all(actor)
        if _ruby_truthy(self.can_refresh_parameter_is()):
            return self.refresh_parameter()
Actor_Equip_Status = _reopen_class(Actor_Equip_Status, _base_Actor_Equip_Status)
_base_Scene_Equip = globals().get('Scene_Equip', RubyObject)

class Scene_Equip(_base_Scene_Equip):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        self.create_help_window()
        self.create_status_window()
        self.create_command_window()
        self.create_slot_window()
        self.create_item_window()
        self.create_actor_status()
        return self.set_sprite_position()

    def set_sprite_position(self):
        self._status_window.opacity = 0
        self._command_window.opacity = 0
        self._slot_window.opacity = 0
        self._help_window.opacity = 0
        self._status_window.contents_opacity = 0
        self._command_window.contents_opacity = 0
        self._slot_window.contents_opacity = 0
        self._help_window.contents_opacity = 0
        self._layout2.opacity = 0
        self._layout3.opacity = 0
        self._layout4.opacity = 0
        self._org_pos_help = Array([self._help_window.x(), self._help_window.y()])
        self._help_window.x = self._org_pos_help[0]
        self._help_window.y = self._org_pos_help[1] + 150
        self._org_pos_com = Array([self._command_window.x(), self._command_window.y()])
        self._command_window.x = self._org_pos_com[0]
        self._command_window.y = self._org_pos_com[1] - 150
        self._org_pos_slot = Array([self._slot_window.x(), self._slot_window.y()])
        self._slot_window.x = self._org_pos_slot[0] + 150
        self._slot_window.y = self._org_pos_slot[1]
        self._layout2.y = -150
        self._layout3.x = 150
        self._layout4.y = 150

    def create_actor_status(self):
        self._actor_status = Actor_Equip_Status(self._actor)

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_equip_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout2 = Sprite()
        self._layout2.bitmap = g.game_temp.pre_cache_equip_menu()[1]
        self._layout2.z = 3
        self._layout3 = Sprite()
        self._layout3.bitmap = g.game_temp.pre_cache_equip_menu()[2]
        self._layout3.z = 3
        self._layout4 = Sprite()
        self._layout4.bitmap = g.game_temp.pre_cache_equip_menu()[3]
        self._layout4.z = 3

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))

    def create_help_window(self):
        self._help_window = Window_Help()
        self._help_window.x = 0
        self._help_window.y = Graphics.height() - self._help_window.height()

    def create_status_window(self):
        self._status_window = Window_EquipStatus(0, self._help_window.height())
        self._status_window.viewport = self._viewport
        self._status_window.actor = self._actor
        self._status_window.y = 48

    def create_command_window(self):
        self._command_window = Window_EquipCommand(208, 0, 336)
        self._command_window.help_window = self._help_window
        self._command_window.set_handler('equip', self.method('command_equip'))
        self._command_window.set_handler('optimize', self.method('command_optimize'))
        self._command_window.set_handler('clear', self.method('command_clear'))
        self._command_window.set_handler('cancel', self.method('return_scene'))
        self._command_window.set_handler('pagedown', self.method('next_actor'))
        return self._command_window.set_handler('pageup', self.method('prev_actor'))

    def create_slot_window(self):
        wx = self._status_window.width()
        wy = self._command_window.y() + self._command_window.height() + 5
        ww = Graphics.width() - self._status_window.width()
        self._slot_window = Window_EquipSlot(wx, wy, ww)
        self._slot_window.help_window = self._help_window
        self._slot_window.status_window = self._status_window
        self._slot_window.actor = self._actor
        self._slot_window.set_handler('ok', self.method('on_slot_ok'))
        self._slot_window.set_handler('cancel', self.method('on_slot_cancel'))
        self._slot_window.set_handler('pagedown', self.method('next_actor'))
        return self._slot_window.set_handler('pageup', self.method('prev_actor'))

    def create_item_window(self):
        self._equip_window = Array([])
        index = 0
        window_max = 5
        for item in range(0, window_max):
            wx = self._slot_window.x()
            wy = self._slot_window.y() + self._slot_window.height() + 5
            ww = self._slot_window.width()
            wh = self._slot_window.height() - 5 + 70
            self._equip_window.push(Window_EquipItem_Menu(wx, wy, ww, wh))
            self._equip_window[item].setup(self._actor, item, index)
            self._equip_window[item].visible = False
            self._equip_window[item].help_window = self._help_window
            self._equip_window[item].status_window = self._status_window
            self._equip_window[item].actor = self._actor
            self._equip_window[item].set_handler('ok', self.method('on_item_ok'))
            self._equip_window[item].set_handler('cancel', self.method('on_item_cancel'))
            self._equip_window[item].opacity = 0
            self._org_pos_equip = Array([self._equip_window[item].x(), self._equip_window[item].y()])
            index += 1
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
_base_Scene_Equip = globals().get('Scene_Equip', RubyObject)

class Scene_Equip(_base_Scene_Equip):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_particles()
        self.dispose_window()
        return self.dispose_actor_status()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout2 == None):
            return
        self._layout2.dispose()
        self._layout3.dispose()
        self._layout4.dispose()
        self._layout2 = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1482(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1482)

    def dispose_window(self):
        self._status_window.dispose()
        self._command_window.dispose()
        self._slot_window.dispose()

        def _block_1483(sprite):
            return sprite.dispose()
        _RGSS.each(self._equip_window, _block_1483)
        return self._help_window.dispose()

    def dispose_actor_status(self):
        if _ruby_truthy(self._actor_status == None):
            return
        return self._actor_status.dispose()
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
_base_Scene_Equip = globals().get('Scene_Equip', RubyObject)

class Scene_Equip(_base_Scene_Equip):

    def update_sprites(self):
        self.update_actor_status()
        self.update_background()
        self.update_particles()
        self.update_window()
        return self.update_move()

    def update_move(self):
        self.update_slide(0, self._command_window, self._org_pos_com[0], 0)
        self.update_slide(1, self._command_window, self._org_pos_com[1], 0)
        self.update_slide(0, self._help_window, self._org_pos_help[0], 0)
        self.update_slide(1, self._help_window, self._org_pos_help[1], 0)
        self.update_slide(0, self._slot_window, self._org_pos_slot[0], 0)
        self.update_slide(1, self._slot_window, self._org_pos_slot[1], 0)
        self.update_slide(0, self._layout2, 0, 1)
        self.update_slide(1, self._layout2, 0, 1)
        self.update_slide(0, self._layout3, 0, 1)
        self.update_slide(1, self._layout3, 0, 1)
        self.update_slide(0, self._layout4, 0, 1)
        return self.update_slide(1, self._layout4, 0, 1)

    def update_slide(self, type, sprite, np, op_type):
        if _ruby_truthy(op_type == 0):
            sprite.contents_opacity += 5
        else:
            sprite.opacity += 5
        cp = sprite.x() if _ruby_truthy(type == 0) else sprite.y()
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp

    def update_actor_status(self):
        if _ruby_truthy(self._actor_status == None):
            return
        return self._actor_status.update(self._actor)

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1484(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1484)

    def update_window(self):
        self._status_window.update()
        self._command_window.update()
        self._slot_window.update()
        for equip in self._equip_window:
            self.update_slide(0, equip, self._org_pos_equip[0], 0)
            self.update_slide(1, equip, self._org_pos_equip[1], 0)
            if _ruby_truthy(equip.windows_index() == self._slot_window.index()):
                equip.visible = True
                equip.update()
            else:
                equip.visible = False
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
_base_Scene_Equip = globals().get('Scene_Equip', RubyObject)

class Scene_Equip(_base_Scene_Equip):

    def update(self):
        self.update_sprites()
        return self.update_command()

    def command_equip(self):
        self._slot_window.activate()
        return self._slot_window.select(0)

    def command_optimize(self):
        Sound.play_equip()
        self._actor.optimize_equipments()
        self._status_window.refresh()
        self._slot_window.refresh()
        return self._command_window.activate()

    def command_clear(self):
        Sound.play_equip()
        self._actor.clear_equipments()
        self._status_window.refresh()
        self._slot_window.refresh()
        return self._command_window.activate()

    def on_slot_ok(self):
        self._equip_window[self._slot_window.index()].activate()
        return self._equip_window[self._slot_window.index()].select(0)

    def on_slot_cancel(self):
        self._slot_window.unselect()
        return self._command_window.activate()

    def on_item_ok(self):
        Sound.play_equip()
        self._actor.change_equip(self._slot_window.index(), self._equip_window[self._slot_window.index()].item())
        self._slot_window.activate()
        self._slot_window.refresh()

        def _block_1485(i):
            i.refresh()
            i.index = 0
            return i.unselect()
        return _RGSS.each(self._equip_window, _block_1485)

    def on_item_cancel(self):
        self._slot_window.activate()
        return self._equip_window[self._slot_window.index()].unselect()

    def return_scene(self):
        Sound.play_cancel()
        return SceneManager.return_()

    def on_actor_change(self):
        g.game_temp.actor_menu_temp = self._actor
        return SceneManager.goto(Scene_Equip)
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
_base_Scene_Equip = globals().get('Scene_Equip', RubyObject)

class Scene_Equip(_base_Scene_Equip):

    def update_command(self):
        pass
Scene_Equip = _reopen_class(Scene_Equip, _base_Scene_Equip)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_status_menu(self):
        self._pre_cache_status_menu = Array([])
        self._pre_cache_status_menu.push(Cache.menu_status(RubyString('Background')))
        return self._pre_cache_status_menu.push(Cache.menu_status(RubyString('Layout')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Status = globals().get('Scene_Status', RubyObject)

class Scene_Status(_base_Scene_Status):
    include(lambda: MOG_MENU_STATUS)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        self._actor = g.game_temp.actor_menu_temp()
        self._actor_old = self._actor
        self._phase = 0
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1486():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1486)
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
_base_Window_Status = globals().get('Window_Status', Window_Selectable)

class Window_Status(_base_Window_Status):
    include(lambda: MOG_MENU_STATUS)

    def __init__(self, actor):
        super().__init__(-16, -16, Graphics.width() + 32, Graphics.height() + 32)
        self._actor = actor
        self.z = 10
        self.refresh()
        self.activate()

    def set_actor(self, actor):
        if _ruby_truthy(self._actor == actor):
            return
        self._actor = actor
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        self.draw_description()
        self.contents().font().size = 18
        self.contents().font().bold = True
        self.draw_actor_name()
        self.draw_equipments()
        self.draw_exp_info()
        self.draw_parameters()
        return self.draw_actor_hp_mp_tp()

    def draw_actor_name(self):
        self.contents().font().size = 16
        text = self._actor.class_().name()
        self.draw_text(240, 185, 100, 32, str(text), 1)
        self.contents().font().size = 20
        text = self._actor.name()
        return self.draw_text(125, 50, 120, 32, str(text), 1)

    def draw_parameters(self):
        par = self._actor.atk()
        self.draw_text(43, 112, 80, 32, str(par), 2)
        par = self._actor.def_()
        self.draw_text(43, 146, 80, 32, str(par), 2)
        par = self._actor.mat()
        self.draw_text(162, 112, 80, 32, str(par), 2)
        par = self._actor.mdf()
        self.draw_text(162, 146, 80, 32, str(par), 2)
        par = self._actor.agi()
        self.draw_text(282, 112, 80, 32, str(par), 2)
        par = self._actor.luk()
        return self.draw_text(282, 146, 80, 32, str(par), 2)

    def draw_actor_hp_mp_tp(self):
        self.contents().font().size = 16
        par = self._actor.hp().truncate()
        self.draw_text(5, 80, 80, 32, str(par), 2)
        par = self._actor.mhp().truncate()
        self.draw_text(50, 80, 80, 32, str(par), 2)
        par = self._actor.mp().truncate()
        self.draw_text(123, 80, 80, 32, str(par), 2)
        par = self._actor.mmp().truncate()
        self.draw_text(168, 80, 80, 32, str(par), 2)
        par = self._actor.tp().truncate()
        self.draw_text(244, 80, 80, 32, str(par), 2)
        par = self._actor.max_tp().truncate()
        return self.draw_text(282, 80, 80, 32, str(par), 2)

    def draw_exp_info(self):
        self.draw_text(200, 10, 64, 32, str(self._actor.level()), 1)
        s1 = RubyString('----------') if _ruby_truthy(self._actor.max_level_is()) else self._actor.exp()
        s2 = RubyString('----------') if _ruby_truthy(self._actor.max_level_is()) else self._actor.next_level_exp() - self._actor.exp()
        self.draw_text(300, 10, 80, 32, str(s1), 1)
        return self.draw_text(460, 10, 80, 32, str(s2), 1)

    def draw_equipments(self):
        self.contents().font().size = 16
        item = self._actor.equips()[0]
        self.draw_item_name(item, 20, 220, True, 140)
        item = self._actor.equips()[1]
        self.draw_item_name(item, 20, 220 + 43, True, 140)
        item = self._actor.equips()[2]
        self.draw_item_name(item, 20, 220 + 86, True, 140)
        item = self._actor.equips()[3]
        self.draw_item_name(item, 196, 242, True, 140)
        item = self._actor.equips()[4]
        return self.draw_item_name(item, 196, 242 + 43, True, 140)

    def draw_description(self):
        return self.draw_text_ex(20, self.height() - 96, self._actor.description())

    def next_actor(self):
        g.game_temp.actor_menu_temp = g.game_party.menu_actor_next()
        return self.on_actor_change()

    def prev_actor(self):
        g.game_temp.actor_menu_temp = g.game_party.menu_actor_prev()
        return self.on_actor_change()

    def on_actor_change(self):
        Sound.play_cursor()
        return SceneManager.goto(Scene_Status)
Window_Status = _reopen_class(Window_Status, _base_Window_Status)
_base_MOG_STATUS_PARAMETER = globals().get('MOG_STATUS_PARAMETER', RubyObject)

class MOG_STATUS_PARAMETER(_base_MOG_STATUS_PARAMETER):
    PICTURE_POS = Array([-105, 0])
    METER_POSITION = Array([53, 101])
    STATES_POSITION = Array([21, 46])
    STATES_SCROLLING_ANIMATION = False
    MAX_PARAMETER_VALUE = 999
MOG_STATUS_PARAMETER = _reopen_class(MOG_STATUS_PARAMETER, _base_MOG_STATUS_PARAMETER)
_base_Status_Parameter = globals().get('Status_Parameter', RubyObject)

class Status_Parameter(_base_Status_Parameter):
    include(lambda: MOG_STATUS_PARAMETER)

    def __init__(self, actor):
        self._actor = actor
        self.create_picture()
        self.create_states()
        self.create_meter()

    def create_picture(self):
        self._picture = Sprite()
        pic_name = RubyString('Actor_S') + str(self._actor.id())
        self._picture.bitmap = Cache.menu_status(str(pic_name))
        self._picture.ox = self._picture.bitmap().width() / 2
        pos = Array([Graphics.width(), Graphics.height() - self._picture.bitmap().height()])
        self._pos_org_pic = Array([self.PICTURE_POS[0] + pos[0], self.PICTURE_POS[1] + pos[1]])
        self._picture.x = self._pos_org_pic[0]
        self._picture.y = self._pos_org_pic[1] + 150
        self._picture.opacity = 0
        self._picture.z = 3

    def create_states(self):
        self._status_old = None
        self._status_flow = Array([-24, 0])
        self._status = Sprite()
        self._status.bitmap = Bitmap(24, 24)
        self._org_pos_states = Array([self.STATES_POSITION[0], self.STATES_POSITION[1]])
        self._status.x = self._org_pos_states[0] + 150
        self._status.y = self._org_pos_states[1]
        self._status.z = 11
        self._status.opacity = 0

    def refresh_states(self):
        self.check_icon_image()
        self._status_old = self._actor.states()
        self._status_flow = Array([0, 0])
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
        self._states_size = 26 * len(self._actor.states()) if _ruby_truthy(len(self._actor.states()) > 0) else 24
        self._actor_status = Bitmap(self._states_size, 24)
        index = 0
        for i in self._actor.states():
            rect = Rect(i.icon_index() % 16 * 24, i.icon_index() / 16 * 24, 24, 24)
            self._actor_status.blt(26 * index, 0, self._icon_image, rect)
            index += 1

    def flow_states(self):
        if _ruby_truthy(self._actor_status == None):
            return
        self._status.bitmap().clear()
        if _ruby_truthy(len(self._actor.states()) == 0):
            return
        st_src_rect = Rect(self._status_flow[0], 0, 24, 24)
        self._status.bitmap().blt(0, 0, self._actor_status, st_src_rect)
        if _ruby_truthy(self.STATES_SCROLLING_ANIMATION):
            self._status_flow[0] += 1
            if _ruby_truthy(self._status_flow[0] >= self._states_size + 2):
                return _aset(self._status_flow, 0, -24)
        else:
            if not _ruby_truthy(len(self._actor.states()) <= 1):
                self._status_flow[1] += 1
            if _ruby_truthy(self._status_flow[1] > 30):
                _aset(self._status_flow, 1, 0)
                self._status_flow[0] += 26
                if _ruby_truthy(self._status_flow[0] >= self._states_size - 0):
                    return _aset(self._status_flow, 0, 0)

    def check_icon_image(self):
        if _ruby_truthy(self._icon_image == None or self._icon_image.disposed_is()):
            self._icon_image = Cache.system(RubyString('Iconset'))

    def create_meter(self):
        self._meter_image = Cache.menu_status(RubyString('Par_Meter'))
        self._meter_cw = self._meter_image.width() / 3
        self._meter_ch = self._meter_image.height() / 4
        self._meter = Sprite()
        self._meter.bitmap = Bitmap(380, 140)
        self._org_pos_meter = Array([self.METER_POSITION[0], self.METER_POSITION[1]])
        self._meter.x = self._org_pos_meter[0] + 150
        self._meter.y = self._org_pos_meter[1]
        self._meter.z = 11
        self._meter.opacity = 0
        self._meter_flow = Array([0, self._meter_cw * 2])
        return self.refresh_meter()

    def refresh_meter(self):
        self._meter.bitmap().clear()
        max_par = self.MAX_PARAMETER_VALUE
        value = self._actor.hp()
        value_max = self._actor.mhp()
        pos = Array([0, 0])
        self.draw_meter(value, value_max, 0, pos[0], pos[1])
        value = self._actor.mp()
        value_max = self._actor.mmp()
        pos = Array([120, 0])
        self.draw_meter(value, value_max, 1, pos[0], pos[1])
        value = self._actor.tp()
        value_max = self._actor.max_tp()
        pos = Array([240, 0])
        self.draw_meter(value, value_max, 2, pos[0], pos[1])
        value = self._actor.atk()
        value_max = max_par
        pos = Array([0, 34])
        self.draw_meter(value, value_max, 3, pos[0], pos[1])
        value = self._actor.mat()
        value_max = max_par
        pos = Array([120, 34])
        self.draw_meter(value, value_max, 3, pos[0], pos[1])
        value = self._actor.agi()
        value_max = max_par
        pos = Array([240, 34])
        self.draw_meter(value, value_max, 3, pos[0], pos[1])
        value = self._actor.def_()
        value_max = max_par
        pos = Array([0, 68])
        self.draw_meter(value, value_max, 3, pos[0], pos[1])
        value = self._actor.mdf()
        value_max = max_par
        pos = Array([120, 68])
        self.draw_meter(value, value_max, 3, pos[0], pos[1])
        value = self._actor.luk()
        value_max = max_par
        pos = Array([240, 68])
        self.draw_meter(value, value_max, 3, pos[0], pos[1])
        self._meter_flow[0] += 5
        if _ruby_truthy(self._meter_flow[0] > self._meter_flow[1]):
            return _aset(self._meter_flow, 0, 0)

    def draw_meter(self, value, value_max, type, x, y):
        if _ruby_truthy(value_max <= 0):
            value_max = 1
        range = self._meter_cw * value.truncate() / value_max.truncate()
        ch = self._meter_ch * type
        meter_scr = Rect(self._meter_flow[0], ch, range, self._meter_ch)
        return self._meter.bitmap().blt(x, y, self._meter_image, meter_scr)

    def dispose(self):
        self.dispose_picture()
        self.dispose_states()
        return self.dispose_meter()

    def dispose_picture(self):
        self._picture.bitmap().dispose()
        return self._picture.dispose()

    def dispose_states(self):
        if _ruby_truthy(self._status == None):
            return
        self._status.bitmap().dispose()
        self._status.dispose()
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
            self._actor_status = None

    def dispose_meter(self):
        if _ruby_truthy(self._meter == None):
            return
        self._meter.bitmap().dispose()
        return self._meter.dispose()

    def update(self):
        self.update_slide(0, self._picture, self._pos_org_pic[0])
        self.update_slide(1, self._picture, self._pos_org_pic[1])
        self.update_slide(0, self._status, self._org_pos_states[0])
        self.update_slide(1, self._status, self._org_pos_states[1])
        self.update_slide(0, self._meter, self._org_pos_meter[0])
        self.update_slide(1, self._meter, self._org_pos_meter[1])
        if _ruby_truthy(self._status_old != self._actor.states()):
            self.refresh_states()
        self.refresh_meter()
        return self.flow_states()

    def update_slide(self, type, sprite, np):
        sprite.opacity += 5
        cp = sprite.x() if _ruby_truthy(type == 0) else sprite.y()
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp
Status_Parameter = _reopen_class(Status_Parameter, _base_Status_Parameter)
_base_Scene_Status = globals().get('Scene_Status', RubyObject)

class Scene_Status(_base_Scene_Status):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        self.create_status_window()
        return self.create_parameter()

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_status_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_status_menu()[1]
        self._layout.z = 9
        self._layout.x = -150
        self._layout.opacity = 0

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))

    def create_status_window(self):
        self._status_window = Window_Status(self._actor)
        self._status_window.set_handler('cancel', self.method('return_scene'))
        self._status_window.set_handler('pagedown', self.method('next_actor'))
        self._status_window.set_handler('pageup', self.method('prev_actor'))
        self._org_pos_win = Array([self._status_window.x(), self._status_window.y()])
        self._status_window.x += 150
        self._status_window.opacity = 0
        self._status_window.contents_opacity = 0

    def create_parameter(self):
        self._parameter = Status_Parameter(self._actor)
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
_base_Scene_Status = globals().get('Scene_Status', RubyObject)

class Scene_Status(_base_Scene_Status):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_particles()
        self.dispose_status_window()
        return self.dispose_parameter()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1487(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1487)

    def dispose_status_window(self):
        if _ruby_truthy(self._status_window == None):
            return
        return self._status_window.dispose()

    def dispose_parameter(self):
        if _ruby_truthy(self._parameter == None):
            return
        return self._parameter.dispose()
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
_base_Scene_Status = globals().get('Scene_Status', RubyObject)

class Scene_Status(_base_Scene_Status):

    def update_sprites(self):
        self.update_background()
        self.update_particles()
        self.update_status_window()
        self.update_parameter()
        return self.update_move()

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1488(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1488)

    def update_status_window(self):
        if _ruby_truthy(self._status_window == None):
            return
        return self._status_window.update()

    def update_move(self):
        self.update_slide(0, self._status_window, self._org_pos_win[0], 0)
        self.update_slide(1, self._status_window, self._org_pos_win[1], 0)
        self.update_slide(0, self._layout, 0, 1)
        return self.update_slide(1, self._layout, 0, 1)

    def update_slide(self, type, sprite, np, opa):
        if _ruby_truthy(opa == 0):
            sprite.contents_opacity += 5
        else:
            sprite.opacity += 5
        cp = sprite.x() if _ruby_truthy(type == 0) else sprite.y()
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp

    def update_parameter(self):
        if _ruby_truthy(self._parameter == None):
            return
        return self._parameter.update()
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
_base_Scene_Status = globals().get('Scene_Status', RubyObject)

class Scene_Status(_base_Scene_Status):

    def update(self):
        self.update_sprites()
        return self.update_command()

    def return_scene(self):
        Sound.play_cancel()
        return SceneManager.return_()

    def on_actor_change(self):
        Sound.play_cursor()
        g.game_temp.actor_menu_temp = self._actor
        return SceneManager.goto(Scene_Status)
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
_base_Scene_Status = globals().get('Scene_Status', RubyObject)

class Scene_Status(_base_Scene_Status):

    def update_command(self):
        return self.update_next_actor()

    def update_next_actor(self):
        if _ruby_truthy(Input.trigger_is('RIGHT')):
            return self._status_window.next_actor()
        elif _ruby_truthy(Input.trigger_is('LEFT')):
            return self._status_window.prev_actor()
        elif True:
            pass
Scene_Status = _reopen_class(Scene_Status, _base_Scene_Status)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_party_menu(self):
        self._pre_cache_party_menu = Array([])
        self._pre_cache_party_menu.push(Cache.menu_party(RubyString('Background')))
        return self._pre_cache_party_menu.push(Cache.menu_party(RubyString('Layout')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Party = globals().get('Scene_Party', RubyObject)

class Scene_Party(_base_Scene_Party):
    include(lambda: MOG_MENU_PARTY)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        self._phase = 0
        self._actor = g.game_party.members()[0]
        self._actor_old = self._actor
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1489():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1489)
Scene_Party = _reopen_class(Scene_Party, _base_Scene_Party)
_base_Actor_Menu_Status_Party = globals().get('Actor_Menu_Status_Party', RubyObject)

class Actor_Menu_Status_Party(_base_Actor_Menu_Status_Party):
    include(lambda: MOG_ACTOR_MENU_PARTY)

    def __init__(self):
        self._active = False
        self._max_members = g.game_party.max_battle_members()
        if _ruby_truthy(self._max_members > len(g.game_party.members())):
            self._max_members = len(g.game_party.members())
        self.create_sprites()

    def create_sprites(self):
        self._face = Array([])
        self._face_org = Array([])
        self._name = Array([])
        self._name_org = Array([])
        self._actor_id = Array([])
        space = 70
        index = 0
        for actor in g.game_party.members():
            self._face.push(Sprite())
            _aset(self._face_org, index, Array([self.FACE_POSITION[0], self.FACE_POSITION[1] + space * index]))
            self._face[index].x = self._face_org[index][0] + 150 + 150 * index
            self._face[index].y = self._face_org[index][1]
            self._face[index].z = 10
            self._name.push(Sprite())
            self._name[index].bitmap = Bitmap(200, 120)
            self._name[index].bitmap().font().size = self.FONT_SIZE
            self._name[index].bitmap().font().bold = self.FONT_BOLD
            _aset(self._name_org, index, Array([self.NAME_POSITION[0], self.NAME_POSITION[1] + space * index]))
            self._name[index].x = self._name_org[index][0] + 150 + 150 * index
            self._name[index].y = self._name_org[index][1]
            self._name[index].z = 11
            _aset(self._actor_id, index, actor.id())
            index += 1
            if _ruby_truthy(index >= self._max_members):
                break
        return self.refresh()

    def refresh_position(self, actor, index):
        _aset(self._actor_id, index, actor.id())
        self._face[index].x = self._face_org[index][0] + 150 + 150 * index
        self._name[index].x = self._name_org[index][0] + 150 + 150 * index

    def dispose(self):

        def _block_1490(sprite):
            return sprite.dispose()
        _RGSS.each(self._face, _block_1490)

        def _block_1491(sprite):
            return sprite.bitmap().dispose()
        _RGSS.each(self._name, _block_1491)

        def _block_1492(sprite):
            return sprite.dispose()
        return _RGSS.each(self._name, _block_1492)

    def refresh(self):
        index = 0
        for actor in g.game_party.members():
            face_name = RubyString('Face_B') + str(actor.id())
            self._face[index].bitmap = Cache.menu(str(face_name))
            self._name[index].bitmap().clear()
            self._name[index].bitmap().draw_text(100, 28, 64, 32, RubyString('LV ') + str(actor.level()), 0)
            aname = actor.name()
            self._name[index].bitmap().draw_text(0, 0, 100, 32, str(aname), 0)
            if _ruby_truthy(self._actor_id[index] != actor.id()):
                self.refresh_position(actor, index)
            index += 1
            if _ruby_truthy(index >= self._max_members):
                break

    def update_slide(self, type, sprite, np):
        sprite.opacity += 5
        cp = sprite.x() if _ruby_truthy(type == 0) else sprite.y()
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp

    def update(self, actor):
        for index in range(0, len(self._name)):
            self.update_slide(0, self._face[index], self._face_org[index][0])
            self.update_slide(1, self._face[index], self._face_org[index][1])
            self.update_slide(0, self._name[index], self._name_org[index][0])
            self.update_slide(1, self._name[index], self._name_org[index][1])
Actor_Menu_Status_Party = _reopen_class(Actor_Menu_Status_Party, _base_Actor_Menu_Status_Party)
_base_Window_MenuStatus_Party = globals().get('Window_MenuStatus_Party', Window_Selectable)

class Window_MenuStatus_Party(_base_Window_MenuStatus_Party):
    attr_reader('pending_index')

    def __init__(self, x, y):
        super().__init__(x, y, self.window_width(), self.window_height())
        self._pending_index = -1
        self.opacity = 0
        self.contents().font().bold = True
        self.contents().font().size = 18
        self.refresh()

    def window_width(self):
        return Graphics.width() - 160

    def window_height(self):
        return Graphics.height()

    def item_max(self):
        return len(g.game_party.members())

    def item_height(self):
        return (self.height() - self.standard_padding() * 2) / 4

    def draw_item(self, index):
        actor = g.game_party.members()[index]
        enabled = g.game_party.battle_members().include_is(actor)
        rect = self.item_rect(index)
        self.draw_item_background(index)
        self.draw_actor_face(actor, rect.x() + 1, rect.y() + 1, enabled)
        self.contents().font().color = Color(255, 155, 55, 255)
        self.draw_text(rect.x() + 60, rect.y() + 23, 64, 32, RubyString('LV'), 2)
        self.draw_text(rect.x() + 60, rect.y() + 43, 64, 32, RubyString('HP'), 2)
        self.draw_text(rect.x() + 60, rect.y() + 63, 64, 32, RubyString('MP'), 2)
        self.draw_text(rect.x() + 140, rect.y() + 23, 64, 32, RubyString('Atk'), 2)
        self.draw_text(rect.x() + 140, rect.y() + 43, 64, 32, RubyString('Def'), 2)
        self.draw_text(rect.x() + 140, rect.y() + 63, 64, 32, RubyString('Agi'), 2)
        self.draw_text(rect.x() + 220, rect.y() + 23, 64, 32, RubyString('Mag'), 2)
        self.draw_text(rect.x() + 220, rect.y() + 43, 64, 32, RubyString('Mdf'), 2)
        self.draw_text(rect.x() + 220, rect.y() + 63, 64, 32, RubyString('Luk'), 2)
        self.contents().font().color = Color(255, 255, 255, 255)
        self.draw_text(rect.x() + 105, rect.y(), 105, 32, actor.name(), 0)
        self.draw_text(rect.x() + 105, rect.y() + 23, 64, 32, actor.level(), 2)
        self.draw_text(rect.x() + 105, rect.y() + 43, 64, 32, actor.mhp(), 2)
        self.draw_text(rect.x() + 105, rect.y() + 63, 64, 32, actor.mmp(), 2)
        self.draw_text(rect.x() + 185, rect.y() + 23, 64, 32, actor.atk(), 2)
        self.draw_text(rect.x() + 185, rect.y() + 43, 64, 32, actor.def_(), 2)
        self.draw_text(rect.x() + 185, rect.y() + 63, 64, 32, actor.agi(), 2)
        self.draw_text(rect.x() + 265, rect.y() + 23, 64, 32, actor.mat(), 2)
        self.draw_text(rect.x() + 265, rect.y() + 43, 64, 32, actor.mdf(), 2)
        return self.draw_text(rect.x() + 265, rect.y() + 63, 64, 32, actor.luk(), 2)

    def draw_item_background(self, index):
        if _ruby_truthy(index == self._pending_index):
            return self.contents().fill_rect(self.item_rect(index), self.pending_color())

    def process_ok(self):
        if _ruby_truthy(self._pending_index >= 0 and (self.index() == 0 or self._pending_index == 0)):
            return Sound.play_buzzer()
        else:
            super().process_ok()
            g.game_party.menu_actor = g.game_party.members()[self.index()]

    def select_last(self):
        return self.select(g.game_party.menu_actor().index() or 0)

    def set_pending_index(self, index):
        last_pending_index = self._pending_index
        self._pending_index = index
        self.redraw_item(self._pending_index)
        return self.redraw_item(last_pending_index)
Window_MenuStatus_Party = _reopen_class(Window_MenuStatus_Party, _base_Window_MenuStatus_Party)
_base_Scene_Party = globals().get('Scene_Party', RubyObject)

class Scene_Party(_base_Scene_Party):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        self.create_status_window()
        return self.create_actor_menu()

    def create_status_window(self):
        self._status_window = Window_MenuStatus_Party(0, 0)
        return self.command_formation()

    def create_actor_menu(self):
        self._actor_status = Actor_Menu_Status_Party()

    def command_personal(self):
        self._status_window.select_last()
        self._status_window.activate()
        self._status_window.set_handler('ok', self.method('on_personal_ok'))
        return self._status_window.set_handler('cancel', self.method('on_personal_cancel'))

    def command_formation(self):
        self._status_window.index = 0
        self._old_index = self._status_window.index()
        self._status_window.activate()
        self._status_window.set_handler('ok', self.method('on_formation_ok'))
        return self._status_window.set_handler('cancel', self.method('on_formation_cancel'))

    def on_personal_cancel(self):
        return self._status_window.unselect()

    def on_formation_ok(self):
        if _ruby_truthy(self._status_window.pending_index() >= 0):
            g.game_party.swap_order(self._status_window.index(), self._status_window.pending_index())
            self._status_window.pending_index = -1
            self._status_window.redraw_item(self._status_window.index())
            self._actor_status.refresh()
        else:
            self._status_window.pending_index = self._status_window.index()
        return self._status_window.activate()

    def on_formation_cancel(self):
        if _ruby_truthy(self._status_window.pending_index() >= 0):
            self._status_window.pending_index = -1
            return self._status_window.activate()
        else:
            return self.return_scene()

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_party_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_party_menu()[1]
        self._layout.z = 3

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))
Scene_Party = _reopen_class(Scene_Party, _base_Scene_Party)
_base_Scene_Party = globals().get('Scene_Party', RubyObject)

class Scene_Party(_base_Scene_Party):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_particles()
        self.dispose_status_window()
        return self.dispose_actor_menu()

    def dispose_status_window(self):
        return self._status_window.dispose()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1493(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1493)

    def dispose_actor_menu(self):
        if _ruby_truthy(self._actor_status == None):
            return
        return self._actor_status.dispose()
Scene_Party = _reopen_class(Scene_Party, _base_Scene_Party)
_base_Scene_Party = globals().get('Scene_Party', RubyObject)

class Scene_Party(_base_Scene_Party):

    def update_sprites(self):
        self.update_background()
        self.update_particles()
        return self.update_status_window()

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1494(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1494)

    def update_status_window(self):
        if _ruby_truthy(self._status_window == None):
            return
        self._status_window.update()
        self.update_slide(0, self._status_window, 0)
        self.update_slide(1, self._status_window, 0)
        self._actor = g.game_party.members()[self._status_window.index()]
        return self._actor_status.update(self._actor)

    def update_slide(self, type, sprite, np):
        sprite.contents_opacity += 5
        cp = sprite.x() if _ruby_truthy(type == 0) else sprite.y()
        sp = 3 + abs(cp - np) / 10
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            sprite.x = cp
        if _ruby_truthy(type == 1):
            sprite.y = cp
Scene_Party = _reopen_class(Scene_Party, _base_Scene_Party)
_base_Scene_Party = globals().get('Scene_Party', RubyObject)

class Scene_Party(_base_Scene_Party):

    def update(self):
        self.update_sprites()
        return self.update_command()

    def return_scene(self):
        Sound.play_cancel()
        return SceneManager.return_()

    def on_actor_change(self):
        g.game_temp.actor_menu_temp = self._actor
        return SceneManager.goto(Scene_Status)
Scene_Party = _reopen_class(Scene_Party, _base_Scene_Party)
_base_Scene_Party = globals().get('Scene_Party', RubyObject)

class Scene_Party(_base_Scene_Party):

    def update_command(self):
        pass
Scene_Party = _reopen_class(Scene_Party, _base_Scene_Party)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_file_menu(self):
        self._pre_cache_file_menu = Array([])
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('Background')))
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('Layout')))
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('File_Mode')))
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('File_layout_1')))
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('File_layout_2')))
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('File_layout_3')))
        self._pre_cache_file_menu.push(Cache.menu_save(RubyString('Character_Floor')))
        return self._pre_cache_file_menu.push(Cache.menu_save(RubyString('File_Number')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('scene_save')
    mog_scene_file_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.mog_scene_file_initialize()
        self._scene_save = False
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):

    def draw_picture_number_file(self, x, y, value, file_name, align=0, space=0, frame_max=1, frame_index=0):
        number_image = g.game_temp.pre_cache_file_menu()[7]
        if _ruby_truthy(frame_max < 1):
            frame_max = 1
        if _ruby_truthy(frame_index > frame_max - 1):
            frame_index = self.frame_max(-1)
        if _ruby_truthy(align > 2):
            align = 2
        cw = number_image.width() / 10
        ch = number_image.height() / frame_max
        h = ch * frame_index
        number = str(abs(value)).split('')
        if align == 0:
            plus_x = (-cw + space) * len(number)
        elif align == 1:
            plus_x = (-cw + space) * len(number)
            plus_x /= 2
        elif align == 2:
            plus_x = 0
        for r in range(0, len(number) - 1 + 1):
            number_abs = int(number[r])
            number_rect = Rect(cw * number_abs, h, cw, ch)
            self.contents().blt(plus_x + x + (cw - space) * r, y, number_image, number_rect)

    def draw_face_save(self, name, x, y, type):
        if _ruby_truthy(type == 0):
            image_name = name + RubyString('_0')
        elif _ruby_truthy(type == 1):
            image_name = name + RubyString('_1')
        else:
            image_name = name + RubyString('_2')
        image = Cache.face(image_name)
        cw = image.width()
        ch = image.height()
        src_rect = Rect(0, 0, cw, ch)
        self.contents().blt(x, y, image, src_rect)
        return image.dispose()

    def draw_parameter_layout(self, x, y):
        image = g.game_temp.pre_cache_file_menu()[3]
        cw = image.width()
        ch = image.height()
        src_rect = Rect(0, 0, cw, ch)
        return self.contents().blt(x, y, image, src_rect)

    def draw_parameter_layout2(self, x, y, type):
        if _ruby_truthy(type == 0):
            image = g.game_temp.pre_cache_file_menu()[4]
        else:
            image = g.game_temp.pre_cache_file_menu()[5]
        cw = image.width()
        ch = image.height()
        src_rect = Rect(0, 0, cw, ch)
        return self.contents().blt(x, y, image, src_rect)

    def draw_character_floor(self, x, y):
        image = g.game_temp.pre_cache_file_menu()[6]
        cw = image.width()
        ch = image.height()
        src_rect = Rect(0, 0, cw, ch)
        return self.contents().blt(x, y, image, src_rect)
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):

    @_classmethod
    def make_save_header(self):
        header = Hash({})
        _aset(header, 'characters', g.game_party.characters_for_savefile())
        _aset(header, 'playtime_s', g.game_system.playtime_s())
        _aset(header, 'playtime', g.game_system.playtime())
        _aset(header, 'map_name', g.game_map.display_name())
        _aset(header, 'members', g.game_party.members())
        return header
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_Scene_Save = globals().get('Scene_Save', Scene_File)

class Scene_Save(_base_Scene_Save):

    def __init__(self):
        g.game_temp.scene_save = True
        super().__init__()
Scene_Save = _reopen_class(Scene_Save, _base_Scene_Save)
_base_Scene_Load = globals().get('Scene_Load', Scene_File)

class Scene_Load(_base_Scene_Load):

    def __init__(self):
        g.game_temp.scene_save = False
        super().__init__()
Scene_Load = _reopen_class(Scene_Load, _base_Scene_Load)
_base_Scene_File = globals().get('Scene_File', RubyObject)

class Scene_File(_base_Scene_File):
    include(lambda: MOG_MENU_SAVE)

    def main(self):
        g.game_temp.execute_pre_cache_file_menu()
        self.create_sprites()
        Graphics.transition(10)
        self.execute_loop()
        return self.execute_dispose()

    def execute_loop(self):

        def _block_1495():
            Graphics.update()
            Input.update()
            self.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1495)
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
_base_Window_SaveFile_A = globals().get('Window_SaveFile_A', Window_Base)

class Window_SaveFile_A(_base_Window_SaveFile_A):
    attr_reader('filename')
    attr_reader('file_exist')
    attr_reader('time_stamp')
    attr_reader('selected')
    attr_reader('file_index')

    def __init__(self, file_index, filename):
        super().__init__(0, 0, 720, 140)
        self.opacity = 0
        self._file_index = file_index
        self._filename = filename
        self.load_gamedata()
        self.refresh()
        self._selected = False

    def load_gamedata(self):
        self._time_stamp = Time.at(0)
        self._file_exist = FileTest.exist_is(self._filename)
        if _ruby_truthy(self._file_exist):
            header = DataManager.load_header(self._file_index)
            if _ruby_truthy(header == None):
                self._file_exist = False
                return
            self._characters = header['characters']
            self._total_sec = header['playtime']
            self._mapname = header['map_name']
            self._members = header['members']

    def refresh(self):
        self.contents().clear()
        self.contents().font().color = self.normal_color()
        xp = 96
        ex = 60
        if _ruby_truthy(self._file_exist):
            if _ruby_truthy(self._total_sec == None):
                self.draw_parameter_layout2(0, 50, 0)
                self.draw_parameter_layout(-10 + xp, 0)
                value = self._file_index + 1
                self.draw_picture_number_file(13 + xp, 32, value, RubyString('File_Number_01'), 1, 0, 3, 0)
                self.contents().draw_text(140, 50, 450, 32, RubyString("Error! - Please, dont't use your old Save Files..."), 0)
                return
            self.draw_parameter_layout2(0, 50, 0)
            self.draw_parameter_layout(-10 + xp, 0)
            value = self._file_index + 1
            self.draw_picture_number_file(13 + xp, 32, value, RubyString('File_Number_01'), 1, 0, 3, 0)
            self.draw_party_characters(180 + xp, 75, ex)
            self.draw_playtime(495, 20, self.contents().width() - 4, 2)
            self.draw_map_location(400 + xp, 64)
            self.draw_level(185 + xp, 85, ex)
            return self.draw_face_save(40 + xp, 0)
        else:
            self.draw_parameter_layout2(0, 50, 1)
            self.draw_parameter_layout(-10 + xp, 0)
            value = self._file_index + 1
            self.draw_picture_number_file(13 + xp, 32, value, RubyString('File_Number_01'), 1, 0, 3, 0)
            return self.contents().draw_text(260, 50, 120, 32, RubyString('No Data'), 1)

    def draw_face_save(self, x, y):
        return self.draw_actor_face(self._members[0], x, y)

    def draw_level(self, x, y, ex):
        self.contents().font().color = self.normal_color()
        for i in range(0, len(self._members)):
            if _ruby_truthy(i > 3):
                break
            level = self._members[i].level()
            self.draw_picture_number_file(x + ex * i, y, level, RubyString('File_Number_01'), 1, 0, 3, 1)

    def draw_map_location(self, x, y):
        self.contents().font().bold = True
        self.contents().font().size = 20
        self.contents().font().italic = True
        return self.contents().draw_text(x, y, 125, 32, str(self._mapname), 0)

    def draw_party_characters(self, x, y, ex):
        for i in range(0, len(self._characters)):
            if _ruby_truthy(i > 3):
                break
            name = self._characters[i][0]
            index = self._characters[i][1]
            self.draw_character_floor(-35 + x + i * ex, y - 20)
            self.draw_character(name, index, x + i * ex, y)

    def draw_playtime(self, x, y, width, align):
        hour = self._total_sec / 60 / 60
        min = self._total_sec / 60 % 60
        sec = self._total_sec % 60
        time_string = sprintf(RubyString('%02d:%02d:%02d'), hour, min, sec)
        if _ruby_truthy(hour < 10):
            self.draw_picture_number_file(x + 18 * 0, y, 0, RubyString('File_Number_01'), 0, 0, 3, 0)
        self.draw_picture_number_file(x + 18 * 1, y, hour, RubyString('File_Number_01'), 0, 0, 3, 0)
        if _ruby_truthy(min < 10):
            self.draw_picture_number_file(x + 18 * 3, y, 0, RubyString('File_Number_01'), 0, 0, 3, 0)
        self.draw_picture_number_file(x + 18 * 4, y, min, RubyString('File_Number_01'), 0, 0, 3, 0)
        if _ruby_truthy(sec < 10):
            self.draw_picture_number_file(x + 18 * 6, y, 0, RubyString('File_Number_01'), 0, 0, 3, 0)
        return self.draw_picture_number_file(x + 18 * 7, y, sec, RubyString('File_Number_01'), 0, 0, 3, 0)

    def set_selected(self, selected):
        self._selected = selected
Window_SaveFile_A = _reopen_class(Window_SaveFile_A, _base_Window_SaveFile_A)
_base_Scene_File = globals().get('Scene_File', RubyObject)

class Scene_File(_base_Scene_File):

    def create_sprites(self):
        self._saving = g.game_temp.scene_save()
        self._file_max = self.FILES_MAX
        if _ruby_truthy(self.FILES_MAX < 1):
            self._file_max = 1
        self.create_background()
        self.create_layout()
        self.create_savefile_windows()
        self.create_particles()
        self._index = DataManager.last_savefile_index()
        self._check_prev_index = True
        self._savefile_windows[self._index].selected = True

    def create_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_file_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout_01 = Sprite()
        self._layout_01.bitmap = g.game_temp.pre_cache_file_menu()[1]
        self._layout_01.z = 1
        self._layout_01.blend_type = 1
        self._save_image = g.game_temp.pre_cache_file_menu()[2]
        self._layout_02 = Sprite()
        self._layout_02.bitmap = Bitmap(self._save_image.width(), self._save_image.height())
        cw = self._save_image.width()
        ch = self._save_image.height() / 2
        if _ruby_truthy(self._saving):
            h = 0
        else:
            h = ch
        src_rect = Rect(0, h, cw, ch)
        self._layout_02.bitmap().blt(0, 0, self._save_image, src_rect)
        self._layout_02.z = 3
        self._layout_02.y = 370

    def create_savefile_windows(self):
        self._pw_pos = Array([-160, 32])
        self._aw_pos = Array([-96, 160])
        self._nw_pos = Array([-32, 288])
        self._savefile_windows = Array([])
        for i in range(0, self._file_max):
            _aset(self._savefile_windows, i, Window_SaveFile_A(i, DataManager.make_filename(i)))
            self._savefile_windows[i].z = 2
            self._savefile_windows[i].visible = False
            self._savefile_windows[i].x = 400
        self.check_active_window()
        self._item_max = self._file_max

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
_base_Scene_File = globals().get('Scene_File', RubyObject)

class Scene_File(_base_Scene_File):

    def execute_dispose(self):
        if _ruby_truthy(self._background == None):
            return
        Graphics
        self.dispose_background()
        self.dispose_particles()
        self.dispose_layout()
        return self.dispose_item_windows()

    def dispose_layout(self):
        self._layout_01.dispose()
        self._layout_02.bitmap().dispose()
        return self._layout_02.dispose()

    def dispose_background(self):
        self._background.dispose()
        self._background = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1496(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1496)

    def dispose_item_windows(self):
        for window in self._savefile_windows:
            window.dispose()
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
_base_Scene_File = globals().get('Scene_File', RubyObject)

class Scene_File(_base_Scene_File):

    def update_sprites(self):
        self.check_start_index()
        self.update_savefile_windows()
        self.update_background()
        return self.update_particles()

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1497(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1497)

    def check_start_index(self):
        if _ruby_truthy(self._check_prev_index == False):
            return
        self._check_prev_index = False
        return self.check_active_window()

    def check_active_window(self):
        if _ruby_truthy(self._index == None):
            self._index = 0
        for i in range(0, self._file_max):
            self._pw = self._index - 1
            if _ruby_truthy(self._pw > self._file_max - 1):
                self._pw = 0
            if _ruby_truthy(self._pw < 0):
                self._pw = self._file_max - 1
            self._aw = self._index
            self._nw = self._index + 1
            if _ruby_truthy(self._nw > self._file_max - 1):
                self._nw = 0
            if _ruby_truthy(self._nw < 0):
                self._nw = self._file_max - 1
            if self._savefile_windows[i].file_index() == self._pw or self._savefile_windows[i].file_index() == self._nw:
                self._savefile_windows[i].visible = True
                self._savefile_windows[i].contents_opacity = 80
            elif self._savefile_windows[i].file_index() == self._aw:
                self._savefile_windows[i].visible = True
                self._savefile_windows[i].contents_opacity = 255
            else:
                self._savefile_windows[i].visible = False

    def update_savefile_windows(self):
        self.update_slide_window()
        for window in self._savefile_windows:
            window.update()

    def update_slide_window(self):
        self.slide_window_x(self._pw, self._pw_pos[0])
        self.slide_window_x(self._aw, self._aw_pos[0])
        self.slide_window_x(self._nw, self._nw_pos[0])
        self.slide_window_y(self._pw, self._pw_pos[1])
        self.slide_window_y(self._aw, self._aw_pos[1])
        return self.slide_window_y(self._nw, self._nw_pos[1])

    def slide_window_x(self, i, x_pos):
        if _ruby_truthy(self._savefile_windows[i].x() < x_pos):
            self._savefile_windows[i].x += 15
            if _ruby_truthy(self._savefile_windows[i].x() > x_pos):
                self._savefile_windows[i].x = x_pos
        if _ruby_truthy(self._savefile_windows[i].x() > x_pos):
            self._savefile_windows[i].x -= 15
            if _ruby_truthy(self._savefile_windows[i].x() < x_pos):
                self._savefile_windows[i].x = x_pos

    def slide_window_y(self, i, y_pos):
        if _ruby_truthy(self._savefile_windows[i].y() < y_pos):
            self._savefile_windows[i].y += 15
            if _ruby_truthy(self._savefile_windows[i].y() > y_pos):
                self._savefile_windows[i].y = y_pos
        if _ruby_truthy(self._savefile_windows[i].y() > y_pos):
            self._savefile_windows[i].y -= 15
            if _ruby_truthy(self._savefile_windows[i].y() < y_pos):
                self._savefile_windows[i].y = y_pos

    def reset_position(self, diretion):
        self.check_active_window()
        if diretion == 0:
            self._savefile_windows[self._pw].y = -64
            self._savefile_windows[self._pw].x = 0
        elif diretion == 1:
            self._savefile_windows[self._nw].y = 440
            self._savefile_windows[self._nw].x = 0
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
_base_Scene_File = globals().get('Scene_File', RubyObject)

class Scene_File(_base_Scene_File):

    def update(self):
        self.update_sprites()
        return self.update_command()

    def update_command(self):
        if _ruby_truthy(Input.trigger_is(Input.C)):
            return self.on_savefile_ok()
        elif _ruby_truthy(Input.trigger_is(Input.B)):
            Sound.play_cancel()
            return self.return_scene()
        else:
            last_index = self._index
            if _ruby_truthy(Input.press_is(Input.DOWN) or Input.trigger_is('RIGHT')):
                self.execute_index(1)
                if _ruby_truthy(self._file_max > 2):
                    self.reset_position(1)
                else:
                    self.reset_position(0)
            if _ruby_truthy(Input.press_is(Input.UP) or Input.trigger_is('LEFT')):
                self.execute_index(-1)
                self.reset_position(0)
            if _ruby_truthy(self._index != last_index):
                Sound.play_cursor()
                self._savefile_windows[last_index].selected = False
                self._savefile_windows[self._index].selected = True

    def execute_index(self, value):
        self._index += value
        self._index = 0 if _ruby_truthy(self._index >= self._file_max) else self._file_max - 1 if _ruby_truthy(self._index < 0) else self._index
Scene_File = _reopen_class(Scene_File, _base_Scene_File)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):

    def execute_pre_cache_end_menu(self):
        self._pre_cache_end_menu = Array([])
        self._pre_cache_end_menu.push(Cache.menu_end(RubyString('Background')))
        return self._pre_cache_end_menu.push(Cache.menu_end(RubyString('Layout')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_End = globals().get('Scene_End', RubyObject)

class Scene_End(_base_Scene_End):
    include(lambda: MOG_MENU_END)
    include(lambda: MOG_MENU_BASE)

    def main(self):
        self.execute_setup()
        self.execute_loop()
        return self.execute_dispose()

    def execute_setup(self):
        self._phase = 0
        return self.create_sprites()

    def execute_loop(self):
        Graphics.transition(10)

        def _block_1498():
            Input.update()
            self.update()
            Graphics.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1498)
Scene_End = _reopen_class(Scene_End, _base_Scene_End)
_base_Scene_End = globals().get('Scene_End', RubyObject)

class Scene_End(_base_Scene_End):

    def create_sprites(self):
        self.create_menu_background()
        self.create_layout()
        self.create_particles()
        return self.create_command_window()

    def create_menu_background(self):
        self._background = Plane()
        self._background.bitmap = g.game_temp.pre_cache_end_menu()[0]
        self._background.z = 0
        self._background_scroll = Array([self.BACKGROUND_SCROLL_SPEED[0], self.BACKGROUND_SCROLL_SPEED[1]])

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = g.game_temp.pre_cache_end_menu()[1]
        self._layout.z = 3

    def create_particles(self):
        self._particles_sprite = Array([])
        for i in range(0, self.NUMBER_OF_PARTICLES):
            self._particles_sprite.push(Particles_Menu(None))

    def create_command_window(self):
        self._command_window = Window_GameEnd()
        self._command_window.set_handler('to_title', self.method('command_to_title'))
        self._command_window.set_handler('shutdown', self.method('command_shutdown'))
        return self._command_window.set_handler('cancel', self.method('return_scene'))
Scene_End = _reopen_class(Scene_End, _base_Scene_End)
_base_Scene_End = globals().get('Scene_End', RubyObject)

class Scene_End(_base_Scene_End):

    def execute_dispose(self):
        Graphics
        self.dispose_background()
        self.dispose_layout()
        self.dispose_particles()
        return self.dispose_command_window()

    def dispose_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.dispose()
        self._background = None

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1499(sprite):
            return sprite.dispose()
        return _RGSS.each(self._particles_sprite, _block_1499)

    def dispose_command_window(self):
        if _ruby_truthy(self._command_window == None):
            return
        return self._command_window.dispose()
Scene_End = _reopen_class(Scene_End, _base_Scene_End)
_base_Scene_End = globals().get('Scene_End', RubyObject)

class Scene_End(_base_Scene_End):

    def update_sprites(self):
        self.update_background()
        self.update_particles()
        return self.update_command_window()

    def update_background(self):
        if _ruby_truthy(self._background == None):
            return
        self._background.ox += self._background_scroll[0]
        self._background.oy += self._background_scroll[1]

    def update_particles(self):
        if _ruby_truthy(self._particles_sprite == None):
            return

        def _block_1500(sprite):
            return sprite.update()
        return _RGSS.each(self._particles_sprite, _block_1500)

    def update_command_window(self):
        if _ruby_truthy(self._command_window == None):
            return
        return self._command_window.update()
Scene_End = _reopen_class(Scene_End, _base_Scene_End)
_base_Scene_End = globals().get('Scene_End', RubyObject)

class Scene_End(_base_Scene_End):

    def update(self):
        self.update_sprites()
        return self.update_command()

    def return_scene(self):
        Sound.play_cancel()
        return SceneManager.return_()

    def on_actor_change(self):
        g.game_temp.actor_menu_temp = self._actor
        return SceneManager.goto(Scene_Status)

    def update_command(self):
        pass
Scene_End = _reopen_class(Scene_End, _base_Scene_End)
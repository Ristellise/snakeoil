# Transpiled by SnakeOil
_base_MOG_ULTIMA_HUD = globals().get('MOG_ULTIMA_HUD', RubyObject)

class MOG_ULTIMA_HUD(_base_MOG_ULTIMA_HUD):
    INITIAL_VISIBLE = False
    AUTO_HIDE_FOR_INTERPRETER = True
    SMART_FADE_EFFECT = True
    SMART_FADE_RANGE_X = Array([0, 0])
    SMART_FADE_RANGE_Y = Array([0, 0])
    SMART_FADE_LIMIT = 90
    HUD_Z = 305
    HUD_POSITION = Array([-15, 12])
    LOW_PARAMETER_PERCENTAGE = 30
    NAME_VISIBLE = True
    NAME_Z = 5
    NAME_POSITION = Array([87, -10])
    NAME_ALIGN_TYPE = 0
    NAME_FONT_NAME = RubyString('VL-PGothic-Regular')
    NAME_FONT_SIZE = 16
    NAME_FONT_BOLD = False
    NAME_FONT_ITALIC = False
    NAME_FONT_COLOR = Color(255, 255, 255, 255)
    NAME_FONT_SHADOW = True
    NAME_FONT_SHADOW_COLOR = Color(0, 0, 0, 255)
    NAME_FONT_SHADOW_POSITION = Array([2, 2])
    FACE_VISIBLE = False
    FACE_Z = -1
    FACE_POSITION = Array([-7, -25])
    FACE_ANIMATION = False
    FACE_ANIMATION_DURATION = 40
    FACE_SHAKE_EFFECT = True
    HP_NUMBER_VISIBLE = True
    HP_NUMBER_Z = 2
    HP_NUMBER_POSITION = Array([163, 14])
    HP_NUMBER_MAX_VISIBLE = False
    HP_NUMBER_MAX_POSITION = Array([165, 30])
    HP_NUMBER_ALIGN_TYPE = 2
    HP_NUMBER_WAVE_ALIGN_EFFECT = False
    HP_NUMBER_PERCENTAGE = False
    HP_NUMBER_ANIMATION = True
    HP_NUMBER_LOW_COLOR = False
    HP_METER_VISIBLE = True
    HP_METER_Z = 1
    HP_METER_POSITION = Array([57, 27])
    HP_METER_ANGLE = 0
    HP_METER_MIRROR_EFFECT = False
    HP_METER_REDUCTION_ANIMATION = True
    HP_METER_GRADIENT_ANIMATION = False
    HP_ICON_VISIBLE = False
    HP_ICON_Z = 1
    HP_ICON_POSITION = Array([200, 0])
    HP_ICON_EX_VISIBLE = False
    HP_ICON_EX_POSITION = Array([0, 0])
    HP_ICON_EX_ZOOM_EFFECT = True
    HP_ICON_SPACE = Array([-10, -10])
    HP_ICON_COL_MAX = 10
    HP_ICON_ROW_MAX = 2
    HP_ICON_NUMBER_VISIBLE = False
    HP_ICON_NUMBER_Z = 4
    HP_ICON_NUMBER_POSITION = Array([0, 0])
    HP_ICON_NUMBER_ALIGN_TYPE = 0
    MP_NUMBER_VISIBLE = True
    MP_NUMBER_Z = 2
    MP_NUMBER_POSITION = Array([187, 43])
    MP_NUMBER_MAX_VISIBLE = False
    MP_NUMBER_MAX_POSITION = Array([128, 53])
    MP_NUMBER_ALIGN_TYPE = 2
    MP_NUMBER_WAVE_ALIGN_EFFECT = False
    MP_NUMBER_PERCENTAGE = False
    MP_NUMBER_ANIMATION = True
    MP_NUMBER_LOW_COLOR = False
    MP_METER_VISIBLE = True
    MP_METER_Z = 1
    MP_METER_POSITION = Array([80, 42])
    MP_METER_ANGLE = 0
    MP_METER_MIRROR_EFFECT = False
    MP_METER_REDUCTION_ANIMATION = True
    MP_METER_GRADIENT_ANIMATION = False
    MP_ICON_VISIBLE = False
    MP_ICON_Z = 1
    MP_ICON_POSITION = Array([200, 64])
    MP_ICON_EX_VISIBLE = False
    MP_ICON_EX_POSITION = Array([0, 0])
    MP_ICON_EX_ZOOM_EFFECT = True
    MP_ICON_SPACE = Array([-10, -10])
    MP_ICON_COL_MAX = 10
    MP_ICON_ROW_MAX = 2
    MP_ICON_NUMBER_VISIBLE = False
    MP_ICON_NUMBER_Z = 4
    MP_ICON_NUMBER_POSITION = Array([0, 64])
    MP_ICON_NUMBER_ALIGN_TYPE = 0
    TP_NUMBER_VISIBLE = True
    TP_NUMBER_Z = 2
    TP_NUMBER_POSITION = Array([123, 71])
    TP_NUMBER_MAX_VISIBLE = False
    TP_NUMBER_MAX_POSITION = Array([165, 73])
    TP_NUMBER_ALIGN_TYPE = 2
    TP_NUMBER_WAVE_ALIGN_EFFECT = False
    TP_NUMBER_PERCENTAGE = True
    TP_NUMBER_ANIMATION = True
    TP_NUMBER_LOW_COLOR = False
    TP_METER_VISIBLE = True
    TP_METER_Z = 1
    TP_METER_POSITION = Array([75, 65])
    TP_METER_ANGLE = 0
    TP_METER_MIRROR_EFFECT = False
    TP_METER_REDUCTION_ANIMATION = True
    TP_METER_GRADIENT_ANIMATION = False
    TP_ICON_VISIBLE = False
    TP_ICON_Z = 1
    TP_ICON_POSITION = Array([200, 128])
    TP_ICON_EX_VISIBLE = False
    TP_ICON_EX_POSITION = Array([0, 0])
    TP_ICON_EX_ZOOM_EFFECT = True
    TP_ICON_SPACE = Array([-10, -10])
    TP_ICON_COL_MAX = 10
    TP_ICON_ROW_MAX = 2
    TP_ICON_NUMBER_VISIBLE = False
    TP_ICON_NUMBER_Z = 4
    TP_ICON_NUMBER_POSITION = Array([0, 128])
    TP_ICON_NUMBER_ALIGN_TYPE = 0
    LEVEL_NUMBER_VISIBLE = True
    LEVEL_NUMBER_Z = 2
    LEVEL_NUMBER_POSITION = Array([33, 3])
    LEVEL_NUMBER_ALIGN_TYPE = 1
    LEVEL_METER_VISIBLE = True
    LEVEL_METER_Z = 1
    LEVEL_METER_POSITION = Array([1, 57])
    LEVEL_METER_ANGLE = 0
    LEVEL_METER_MIRROR_EFFECT = False
    LEVEL_NUMBER_EXP_VISIBLE = False
    LEVEL_NUMBER_EXP_POSITION = Array([180, 96])
    LEVEL_NUMBER_EXP_ALIGN_TYPE = 2
    LEVEL_NUMBER_EXP_TYPE = 0
    STATES_VISIBLE = False
    STATES_Z = 1
    STATES_POSITION = Array([47, 46])
    STATES_SCROLLING_ANIMATION = False
    STATE_ANGLE = 0
    SECOND_LAYOUT = True
    SECOND_LAYOUT_Z = 10
    SECOND_LAYOUT_POSITION = Array([19, 18])
    GOLD_VISIBLE = False
    GOLD_DETACHED_SMART_FADE = True
    GOLD_SMART_FADE_RANGE_X = Array([-32, 0])
    GOLD_SMART_FADE_RANGE_Y = Array([0, 32])
    GOLD_HUD_Z = 0
    GOLD_POSITION = Array([5, 366])
    GOLD_NUMBER_POSITION = Array([80, 20])
    GOLD_NUMBER_ALIGN_TYPE = 1
    EQUIPMENT_VISIBLE = False
    EQUIPMENT_DETACHED_SMART_FADE = False
    EQUIPMENT_SMART_FADE_RANGE_X = Array([0, 0])
    EQUIPMENT_SMART_FADE_RANGE_Y = Array([0, 32])
    EQUIPMENT_Z = 0
    EQUIPMENT_POSITION = Array([447, 5])
    EQUIPMENT_WEAPON_VISIBLE = False
    EQUIPMENT_WEAPON_POSITION = Array([35, 18])
    EQUIPMENT_SHIELD_VISIBLE = False
    EQUIPMENT_SHIELD_POSITION = Array([2, 2])
    EQUIPMENT_HEAD_VISIBLE = False
    EQUIPMENT_HEAD_POSITION = Array([2, 36])
    EQUIPMENT_BODY_VISIBLE = False
    EQUIPMENT_BODY_POSITION = Array([67, 2])
    EQUIPMENT_ACCESSORY_VISIBLE = False
    EQUIPMENT_ACCESSORY_POSITION = Array([67, 36])
MOG_ULTIMA_HUD = _reopen_class(MOG_ULTIMA_HUD, _base_MOG_ULTIMA_HUD)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('hud_face')
    attr_accessor('hud_visible')
    attr_accessor('hud_position')
    mog_master_hud_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._hud_face = Array([0, 0])
        self._hud_visible = MOG_ULTIMA_HUD.INITIAL_VISIBLE
        self._hud_position = Array([MOG_ULTIMA_HUD.HUD_POSITION[0], MOG_ULTIMA_HUD.HUD_POSITION[1]])
        self.mog_master_hud_initialize()
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def hud_visible(self, value=True):
        g.game_system.hud_visible = value

    def hud_position(self, x=0, y=0):
        g.game_system.hud_position = Array([x, y])
        return SceneManager.goto(Scene_Refresh_Map)

    def refresh_screen(self):
        return SceneManager.goto(Scene_Refresh_Map)

    def testing_hud(self, perc=15, death=False):
        if _ruby_truthy(g.game_actors[30] == None):
            return
        if _ruby_truthy(g.game_actors[30].hp() == 0):
            return
        actor = g.game_actors[30]
        hp_per = actor.mhp() * perc / 100
        mp_per = actor.mmp() * perc / 100
        tp_per = actor.max_tp() * perc / 100
        if _ruby_truthy(hp_per == 0):
            hp_per = 1 if _ruby_truthy(perc > 0) else -1
        if _ruby_truthy(mp_per == 0):
            mp_per = 1 if _ruby_truthy(perc > 0) else -1
        if _ruby_truthy(tp_per == 0):
            tp_per = 1 if _ruby_truthy(perc > 0) else -1
        actor.hp -= hp_per
        if _ruby_truthy(not death and actor.hp() == 0):
            actor.hp = 1
        actor.mp -= mp_per
        actor.tp -= tp_per

    def testing_hud_level(self):
        if _ruby_truthy(g.game_actors[30] == None):
            return
        actor = g.game_actors[30]
        actor.change_level(actor.level() + 1, False)
        return actor.gain_exp_test()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def ultima_hud(self, filename):
        return self.load_bitmap(RubyString('Graphics/Huds/Ultima/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def real_next_level(self):
        return self.next_level_exp() - self.exp_for_level(self.level())

    def remain_exp(self):
        return self.exp() - self.exp_for_level(self.level())

    def gain_exp_test(self):
        exp_r = rand(self.next_level_exp())
        return self.change_exp(self.exp() + int(exp_r * self.final_exp_rate()), False)

    def low_hp_is(self):
        return self.hp() <= self.mhp() * MOG_ULTIMA_HUD.LOW_PARAMETER_PERCENTAGE / 100

    def low_mp_is(self):
        return self.mp() <= self.mmp() * MOG_ULTIMA_HUD.LOW_PARAMETER_PERCENTAGE / 100

    def low_tp_is(self):
        return self.tp() <= self.max_tp() * MOG_ULTIMA_HUD.LOW_PARAMETER_PERCENTAGE / 100
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Scene_Refresh_Map = globals().get('Scene_Refresh_Map', RubyObject)

class Scene_Refresh_Map(_base_Scene_Refresh_Map):

    def main(self):
        Graphics.transition(10)
        SceneManager.goto(Scene_Map)
        return Graphics
Scene_Refresh_Map = _reopen_class(Scene_Refresh_Map, _base_Scene_Refresh_Map)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    mog_ultima_hud_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

    def __init__(self):
        self.create_ultima_hud()
        self.mog_ultima_hud_initialize()
    mog_ultima_hud_dispose = locals().get('dispose') or getattr(_base_Spriteset_Map, 'dispose', None)

    def dispose(self):
        self.mog_ultima_hud_dispose()
        return self.dispose_ultima_hud()
    mog_ultima_hud_update = locals().get('update') or getattr(_base_Spriteset_Map, 'update', None)

    def update(self):
        self.mog_ultima_hud_update()
        return self.update_ultima_hud()

    def create_ultima_hud(self):
        if _ruby_truthy(self._mhud != None):
            return
        self._ultima_hud = Ultima_Hud()

    def dispose_ultima_hud(self):
        if _ruby_truthy(self._ultima_hud == None):
            return
        self._ultima_hud.dispose()
        self._ultima_hud = None

    def update_ultima_hud(self):
        if _ruby_truthy(self._ultima_hud == None):
            return
        return self._ultima_hud.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):
    include(lambda: MOG_ULTIMA_HUD)

    def __init__(self):
        self.pre_cache()
        self.setup()
        self.create_sprites()

    def setup(self):
        self._actor = g.game_actors[30]
        g.game_system.hud_face = Array([1, 0])
        self._hp_icon_max = -1
        self._hp_icon_old = -1
        self._hp_icon_col_max = self.HP_ICON_COL_MAX
        if _ruby_truthy(self._hp_icon_col_max <= 0):
            self._hp_icon_col_max = 1
        self._hp_icon_row_max = self.HP_ICON_ROW_MAX
        if _ruby_truthy(self._hp_icon_row_max <= 0):
            self._hp_icon_row_max = 1
        self._hp_icon_real_max = self._hp_icon_col_max * self._hp_icon_row_max
        self._mp_icon_max = -1
        self._mp_icon_old = -1
        self._mp_icon_col_max = self.MP_ICON_COL_MAX
        if _ruby_truthy(self._mp_icon_col_max <= 0):
            self._mp_icon_col_max = 1
        self._mp_icon_row_max = self.MP_ICON_ROW_MAX
        if _ruby_truthy(self._mp_icon_row_max <= 0):
            self._mp_icon_row_max = 1
        self._mp_icon_real_max = self._mp_icon_col_max * self._mp_icon_row_max
        self._tp_icon_max = -1
        self._tp_icon_old = -1
        self._tp_icon_col_max = self.TP_ICON_COL_MAX
        if _ruby_truthy(self._tp_icon_col_max <= 0):
            self._tp_icon_col_max = 1
        self._tp_icon_row_max = self.TP_ICON_ROW_MAX
        if _ruby_truthy(self._tp_icon_row_max <= 0):
            self._tp_icon_row_max = 1
        self._tp_icon_real_max = self._tp_icon_col_max * self._tp_icon_row_max
        return self.setup_actor()

    def setup_actor(self):
        if _ruby_truthy(self._actor == None):
            return
        self._hp_number_refresh = True
        self._hp_number2_refresh = True
        self._hp_number_old = self._actor.hp()
        self._hp_number2_old = self._actor.mhp()
        self._hp_old_meter = 0
        self._mp_number_refresh = True
        self._mp_number2_refresh = True
        self._mp_number_old = self._actor.mp()
        self._mp_number2_old = self._actor.mmp()
        self._mp_old_meter = 0
        self._tp_number_refresh = True
        self._tp_number2_refresh = True
        self._tp_number_old = self._actor.tp()
        self._tp_number2_old = self._actor.max_tp()
        self._tp_old_meter = 0

    def create_sprites(self):
        self.dispose()
        if _ruby_truthy(self._actor == None):
            return
        self.create_layout()
        self.create_layout_2()
        self.create_name()
        self.create_face()
        self.create_hp_number()
        self.create_hp_number_max()
        self.create_hp_meter()
        self.create_hp_icon()
        self.create_hp_icon_ex()
        self.create_hp_icon_number()
        self.create_mp_number()
        self.create_mp_number_max()
        self.create_mp_meter()
        self.create_mp_icon()
        self.create_mp_icon_ex()
        self.create_mp_icon_number()
        self.create_tp_number()
        self.create_tp_number_max()
        self.create_tp_meter()
        self.create_tp_icon()
        self.create_tp_icon_ex()
        self.create_tp_icon_number()
        self.create_level_number()
        self.create_level_number_exp()
        self.create_level_meter()
        self.create_states()
        self.create_equipment()
        self.create_gold()
        return self.update()
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def pre_cache(self):
        self._force_hide = False
        self._force_hide_time = 0
        self._fade_hud = False
        self._fade_hud_gold = False
        self._fade_hud_equip = False
        if _ruby_truthy(self.HP_NUMBER_VISIBLE):
            self._hp_number_image = Cache.ultima_hud(RubyString('HP_Number'))
            self._hp_number_cw = self._hp_number_image.width() / 10
            if _ruby_truthy(self.HP_NUMBER_LOW_COLOR):
                self._hp_number_ch = self._hp_number_image.height() / 2
            else:
                self._hp_number_ch = self._hp_number_image.height()
            self._hp_wave_number = self.HP_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._hp_wave_number):
                self._hp_number_ch += self._hp_number_ch / 2
        if _ruby_truthy(self.HP_NUMBER_MAX_VISIBLE):
            self._hp_number2_image = Cache.ultima_hud(RubyString('HP_Number_Max'))
            self._hp_number2_cw = self._hp_number2_image.width() / 10
            self._hp_number2_ch = self._hp_number2_image.height()
        if _ruby_truthy(self.HP_METER_VISIBLE):
            self._hp_meter_image = Cache.ultima_hud(RubyString('HP_Meter'))
            if _ruby_truthy(self.HP_METER_GRADIENT_ANIMATION):
                self._hp_meter_cw = self._hp_meter_image.width() / 3
            else:
                self._hp_meter_cw = self._hp_meter_image.width()
            if _ruby_truthy(self.HP_METER_REDUCTION_ANIMATION):
                self._hp_meter_ch = self._hp_meter_image.height() / 2
            else:
                self._hp_meter_ch = self._hp_meter_image.height()
        if _ruby_truthy(self.HP_ICON_VISIBLE):
            self._hp_icon_image = Cache.ultima_hud(RubyString('HP_Icon'))
            self._hp_icon_cw = self._hp_icon_image.width() / 2
            self._hp_icon_ch = self._hp_icon_image.height()
        if _ruby_truthy(self.HP_ICON_EX_VISIBLE):
            self._hp_icon2_image = Cache.ultima_hud(RubyString('HP_Icon_EX'))
            self._hp_icon2_cw = self._hp_icon2_image.width()
            self._hp_icon2_ch = self._hp_icon2_image.height()
        if _ruby_truthy(self.HP_ICON_NUMBER_VISIBLE):
            self._hp_icon_number_image = Cache.ultima_hud(RubyString('HP_Icon_Number'))
            self._hp_icon_number_cw = self._hp_icon_number_image.width() / 10
            self._hp_icon_number_ch = self._hp_icon_number_image.height()
        if _ruby_truthy(self.MP_NUMBER_VISIBLE):
            self._mp_number_image = Cache.ultima_hud(RubyString('MP_Number'))
            self._mp_number_cw = self._mp_number_image.width() / 10
            if _ruby_truthy(self.MP_NUMBER_LOW_COLOR):
                self._mp_number_ch = self._mp_number_image.height() / 2
            else:
                self._mp_number_ch = self._mp_number_image.height()
            self._mp_wave_number = self.MP_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._mp_wave_number):
                self._mp_number_ch += self._mp_number_ch / 2
        if _ruby_truthy(self.MP_NUMBER_MAX_VISIBLE):
            self._mp_number2_image = Cache.ultima_hud(RubyString('MP_Number_Max'))
            self._mp_number2_cw = self._mp_number2_image.width() / 10
            self._mp_number2_ch = self._mp_number2_image.height()
        if _ruby_truthy(self.MP_METER_VISIBLE):
            self._mp_meter_image = Cache.ultima_hud(RubyString('MP_Meter'))
            if _ruby_truthy(self.MP_METER_GRADIENT_ANIMATION):
                self._mp_meter_cw = self._mp_meter_image.width() / 3
            else:
                self._mp_meter_cw = self._mp_meter_image.width()
            if _ruby_truthy(self.MP_METER_REDUCTION_ANIMATION):
                self._mp_meter_ch = self._mp_meter_image.height() / 2
            else:
                self._mp_meter_ch = self._mp_meter_image.height()
        if _ruby_truthy(self.MP_ICON_VISIBLE):
            self._mp_icon_image = Cache.ultima_hud(RubyString('MP_Icon'))
            self._mp_icon_cw = self._mp_icon_image.width() / 2
            self._mp_icon_ch = self._mp_icon_image.height()
        if _ruby_truthy(self.MP_ICON_EX_VISIBLE):
            self._mp_icon2_image = Cache.ultima_hud(RubyString('MP_Icon_EX'))
            self._mp_icon2_cw = self._mp_icon2_image.width()
            self._mp_icon2_ch = self._mp_icon2_image.height()
        if _ruby_truthy(self.MP_ICON_NUMBER_VISIBLE):
            self._mp_icon_number_image = Cache.ultima_hud(RubyString('MP_Icon_Number'))
            self._mp_icon_number_cw = self._mp_icon_number_image.width() / 10
            self._mp_icon_number_ch = self._mp_icon_number_image.height()
        if _ruby_truthy(self.TP_NUMBER_VISIBLE):
            self._tp_number_image = Cache.ultima_hud(RubyString('TP_Number'))
            self._tp_number_cw = self._tp_number_image.width() / 10
            if _ruby_truthy(self.TP_NUMBER_LOW_COLOR):
                self._tp_number_ch = self._tp_number_image.height() / 2
            else:
                self._tp_number_ch = self._tp_number_image.height()
            self._tp_wave_number = self.TP_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._tp_wave_number):
                self._tp_number_ch += self._tp_number_ch / 2
        if _ruby_truthy(self.TP_NUMBER_MAX_VISIBLE):
            self._tp_number2_image = Cache.ultima_hud(RubyString('TP_Number_Max'))
            self._tp_number2_cw = self._tp_number2_image.width() / 10
            self._tp_number2_ch = self._tp_number2_image.height()
        if _ruby_truthy(self.TP_METER_VISIBLE):
            self._tp_meter_image = Cache.ultima_hud(RubyString('TP_Meter'))
            if _ruby_truthy(self.TP_METER_GRADIENT_ANIMATION):
                self._tp_meter_cw = self._tp_meter_image.width() / 3
            else:
                self._tp_meter_cw = self._tp_meter_image.width()
            if _ruby_truthy(self.TP_METER_REDUCTION_ANIMATION):
                self._tp_meter_ch = self._tp_meter_image.height() / 2
            else:
                self._tp_meter_ch = self._tp_meter_image.height()
        if _ruby_truthy(self.TP_ICON_VISIBLE):
            self._tp_icon_image = Cache.ultima_hud(RubyString('TP_Icon'))
            self._tp_icon_cw = self._tp_icon_image.width() / 2
            self._tp_icon_ch = self._tp_icon_image.height()
        if _ruby_truthy(self.TP_ICON_EX_VISIBLE):
            self._tp_icon2_image = Cache.ultima_hud(RubyString('TP_Icon_EX'))
            self._tp_icon2_cw = self._tp_icon2_image.width()
            self._tp_icon2_ch = self._tp_icon2_image.height()
        if _ruby_truthy(self.TP_ICON_NUMBER_VISIBLE):
            self._tp_icon_number_image = Cache.ultima_hud(RubyString('TP_Icon_Number'))
            self._tp_icon_number_cw = self._tp_icon_number_image.width() / 10
            self._tp_icon_number_ch = self._tp_icon_number_image.height()
        if _ruby_truthy(self.LEVEL_NUMBER_VISIBLE):
            self._lv_number_image = Cache.ultima_hud(RubyString('LV_Number'))
            self._lv_number_cw = self._lv_number_image.width() / 10
            self._lv_number_ch = self._lv_number_image.height()
        if _ruby_truthy(self.LEVEL_NUMBER_EXP_VISIBLE):
            self._lv_number2_image = Cache.ultima_hud(RubyString('LV_Number_Exp'))
            self._lv_number2_cw = self._lv_number2_image.width() / 10
            self._lv_number2_ch = self._lv_number2_image.height()
        if _ruby_truthy(self.LEVEL_METER_VISIBLE):
            self._lv_meter_image = Cache.ultima_hud(RubyString('LV_Meter'))
            self._lv_meter_cw = self._lv_meter_image.width()
            self._lv_meter_ch = self._lv_meter_image.height()
        if _ruby_truthy(self.STATES_VISIBLE or self.EQUIPMENT_VISIBLE):
            self._icon_image = Cache.system(RubyString('Iconset'))

    def check_icon_image(self):
        if _ruby_truthy(self._icon_image == None or self._icon_image.disposed_is()):
            self._icon_image = Cache.system(RubyString('Iconset'))
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def update_number(self, type, value):
        if _ruby_truthy(type == 0):
            actor_value = self._actor.hp()
        if _ruby_truthy(type == 1):
            actor_value = self._actor.mp()
        if _ruby_truthy(type == 2):
            actor_value = self._actor.tp()
        if _ruby_truthy(type == 3):
            actor_value = self._actor.mhp()
        if _ruby_truthy(type == 4):
            actor_value = self._actor.mmp()
        if _ruby_truthy(type == 5):
            actor_value = self._actor.max_tp()
        if _ruby_truthy(type == 6):
            actor_value = g.game_party.gold()
        if _ruby_truthy(value < actor_value):
            value += self.number_refresh_speed(actor_value, value)
            if _ruby_truthy(value >= actor_value):
                value = actor_value
            self.refresh_sprite_number(type, value)
        elif _ruby_truthy(value > actor_value):
            value -= self.number_refresh_speed(actor_value, value)
            if _ruby_truthy(value <= actor_value):
                value = actor_value
            self.refresh_sprite_number(type, value)
        elif True:
            pass
        return self.refresh_name()

    def number_refresh_speed(self, actor_value, value):
        n = 1 * abs(actor_value - value) / 10
        return Array([Array([n, 99999999]).min(), 1]).max()

    def update_number_fix(self, type):
        if _ruby_truthy(type == 0):
            self._hp_number_old = self._actor.hp()
            self._hp_number_refresh = True
        elif _ruby_truthy(type == 1):
            self._mp_number_old = self._actor.mp()
            self._mp_number_refresh = True
        elif _ruby_truthy(type == 2):
            self._tp_number_old = self._actor.tp()
            self._tp_number_refresh = True
        elif _ruby_truthy(type == 3):
            self._hp_number2_old = self._actor.mhp()
            self._hp_number2_refresh = True
        elif _ruby_truthy(type == 4):
            self._mp_number2_old = self._actor.mmp()
            self._mp_number2_refresh = True
        elif _ruby_truthy(type == 5):
            self._tp_number2_old = self._actor.max_tp()
            self._tp_number2_refresh = True
        elif True:
            pass

    def refresh_sprite_number(self, type, value):
        if _ruby_truthy(type == 0):
            self._hp_number_refresh = True
        if _ruby_truthy(type == 0):
            self._hp_number_old = value
        if _ruby_truthy(type == 1):
            self._mp_number_refresh = True
        if _ruby_truthy(type == 1):
            self._mp_number_old = value
        if _ruby_truthy(type == 2):
            self._tp_number_refresh = True
        if _ruby_truthy(type == 2):
            self._tp_number_old = value
        if _ruby_truthy(type == 3):
            self._hp_number2_refresh = True
        if _ruby_truthy(type == 3):
            self._hp_number2_old = value
        if _ruby_truthy(type == 4):
            self._mp_number2_refresh = True
        if _ruby_truthy(type == 4):
            self._mp_number2_old = value
        if _ruby_truthy(type == 5):
            self._tp_number2_refresh = True
        if _ruby_truthy(type == 5):
            self._tp_number2_old = value
        if _ruby_truthy(type == 6):
            self._gold_refresh = True
        if _ruby_truthy(type == 6):
            self._gold_old = value

    def refresh_number(self, type, value, sprite, image, number_cw, number_ch, wave_number=False):
        sprite.bitmap().clear()
        self.clear_number_refresh(type)
        number_color = self.low_number_color(type, number_ch)
        if _ruby_truthy(type == 0 and self.HP_NUMBER_PERCENTAGE):
            value_max = self._actor.mhp()
            value = float(value) / float(value_max) * 100
            if _ruby_truthy(value < 0 and self._actor.hp() > 0 or self._actor.hp() == 1):
                value = 1
        elif _ruby_truthy(type == 1 and self.MP_NUMBER_PERCENTAGE):
            value_max = self._actor.mmp()
            value = float(value) / float(value_max) * 100
        elif _ruby_truthy(type == 2 and self.TP_NUMBER_PERCENTAGE):
            value_max = self._actor.max_tp()
            value = float(value) / float(value_max) * 100
        elif _ruby_truthy(type == 3 and self.HP_NUMBER_PERCENTAGE):
            value = 100
        elif _ruby_truthy(type == 4 and self.MP_NUMBER_PERCENTAGE):
            value = 100
        elif _ruby_truthy(type == 5 and self.TP_NUMBER_PERCENTAGE):
            value = 100
        elif True:
            pass
        if _ruby_truthy(value > 9999999):
            value = 9999999
        number_value = str(abs(value.truncate())).split('')
        wave_h = 0
        wave_h2 = number_ch / 3 if _ruby_truthy(wave_number) else 0
        wave_h3 = wave_h2 if _ruby_truthy(number_color != 0) else 0
        for r in range(0, len(number_value) - 1 + 1):
            number_value_abs = int(number_value[r])
            wh = wave_h2 * wave_h
            wh2 = wave_h2 if _ruby_truthy(wave_h == 0) else 0
            nsrc_rect = Rect(number_cw * number_value_abs, number_color - wave_h3, number_cw, number_ch - wh2)
            sprite.bitmap().blt(number_cw * r, wh, image, nsrc_rect)
            wave_h = 1 if _ruby_truthy(wave_h == 0) else 0
        return self.refresh_number_position(type, len(number_value), number_cw)

    def refresh_number_position(self, type, number_value, number_cw):
        cx = number_value * number_cw
        if _ruby_truthy(type == 0):
            if self.HP_NUMBER_ALIGN_TYPE == 0:
                self._hp_number.x = g.game_system.hud_position()[0] + self.HP_NUMBER_POSITION[0]
            elif self.HP_NUMBER_ALIGN_TYPE == 1:
                self._hp_number.x = g.game_system.hud_position()[0] + self.HP_NUMBER_POSITION[0] - cx / 2
            elif self.HP_NUMBER_ALIGN_TYPE == 2:
                self._hp_number.x = g.game_system.hud_position()[0] + self.HP_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 1):
            if self.MP_NUMBER_ALIGN_TYPE == 0:
                self._mp_number.x = g.game_system.hud_position()[0] + self.MP_NUMBER_POSITION[0]
            elif self.MP_NUMBER_ALIGN_TYPE == 1:
                self._mp_number.x = g.game_system.hud_position()[0] + self.MP_NUMBER_POSITION[0] - cx / 2
            elif self.MP_NUMBER_ALIGN_TYPE == 2:
                self._mp_number.x = g.game_system.hud_position()[0] + self.MP_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 2):
            if self.TP_NUMBER_ALIGN_TYPE == 0:
                self._tp_number.x = g.game_system.hud_position()[0] + self.TP_NUMBER_POSITION[0]
            elif self.TP_NUMBER_ALIGN_TYPE == 1:
                self._tp_number.x = g.game_system.hud_position()[0] + self.TP_NUMBER_POSITION[0] - cx / 2
            elif self.TP_NUMBER_ALIGN_TYPE == 2:
                self._tp_number.x = g.game_system.hud_position()[0] + self.TP_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 3):
            if self.HP_NUMBER_ALIGN_TYPE == 0:
                self._hp_number2.x = g.game_system.hud_position()[0] + self.HP_NUMBER_MAX_POSITION[0]
            elif self.HP_NUMBER_ALIGN_TYPE == 1:
                self._hp_number2.x = g.game_system.hud_position()[0] + self.HP_NUMBER_MAX_POSITION[0] - cx / 2
            elif self.HP_NUMBER_ALIGN_TYPE == 2:
                self._hp_number2.x = g.game_system.hud_position()[0] + self.HP_NUMBER_MAX_POSITION[0] - cx
        elif _ruby_truthy(type == 4):
            if self.MP_NUMBER_ALIGN_TYPE == 0:
                self._mp_number2.x = g.game_system.hud_position()[0] + self.MP_NUMBER_MAX_POSITION[0]
            elif self.MP_NUMBER_ALIGN_TYPE == 1:
                self._mp_number2.x = g.game_system.hud_position()[0] + self.MP_NUMBER_MAX_POSITION[0] - cx / 2
            elif self.MP_NUMBER_ALIGN_TYPE == 2:
                self._mp_number2.x = g.game_system.hud_position()[0] + self.MP_NUMBER_MAX_POSITION[0] - cx
        elif _ruby_truthy(type == 5):
            if self.TP_NUMBER_ALIGN_TYPE == 0:
                self._tp_number2.x = g.game_system.hud_position()[0] + self.TP_NUMBER_MAX_POSITION[0]
            elif self.TP_NUMBER_ALIGN_TYPE == 1:
                self._tp_number2.x = g.game_system.hud_position()[0] + self.TP_NUMBER_MAX_POSITION[0] - cx / 2
            elif self.TP_NUMBER_ALIGN_TYPE == 2:
                self._tp_number2.x = g.game_system.hud_position()[0] + self.TP_NUMBER_MAX_POSITION[0] - cx
        elif _ruby_truthy(type == 6):
            if self.GOLD_NUMBER_ALIGN_TYPE == 0:
                self._gold_number.x = self._gold_pos[0]
            elif self.GOLD_NUMBER_ALIGN_TYPE == 1:
                self._gold_number.x = self._gold_pos[0] - cx / 2
            elif self.GOLD_NUMBER_ALIGN_TYPE == 2:
                self._gold_number.x = self._gold_pos[0] - cx
        elif True:
            pass

    def low_number_color(self, type, number_ch):
        if _ruby_truthy(type == 0):
            if _ruby_truthy(self.HP_NUMBER_LOW_COLOR):
                return number_ch if _ruby_truthy(self._actor.low_hp_is()) else 0
            else:
                return 0
        elif _ruby_truthy(type == 1):
            if _ruby_truthy(self.MP_NUMBER_LOW_COLOR):
                return number_ch if _ruby_truthy(self._actor.low_mp_is()) else 0
            else:
                return 0
        elif _ruby_truthy(type == 2):
            if _ruby_truthy(self.TP_NUMBER_LOW_COLOR):
                return number_ch if _ruby_truthy(self._actor.low_tp_is()) else 0
            else:
                return 0
        else:
            return 0

    def clear_number_refresh(self, type):
        if _ruby_truthy(type == 0):
            self._hp_number_refresh = False
        if _ruby_truthy(type == 1):
            self._mp_number_refresh = False
        if _ruby_truthy(type == 2):
            self._tp_number_refresh = False
        if _ruby_truthy(type == 3):
            self._hp_number2_refresh = False
        if _ruby_truthy(type == 4):
            self._mp_number2_refresh = False
        if _ruby_truthy(type == 5):
            self._tp_number2_refresh = False
        if _ruby_truthy(type == 6):
            self._gold_refresh = False

    def fade_sprite(self, sprite, fade_hud):
        if _ruby_truthy(self._force_hide):
            if _ruby_truthy(self._force_hide_time > 5):
                sprite.opacity = 0
        elif _ruby_truthy(fade_hud):
            if _ruby_truthy(sprite.opacity() > self.SMART_FADE_LIMIT):
                sprite.opacity -= 15
            if _ruby_truthy(sprite.opacity() < self.SMART_FADE_LIMIT):
                sprite.opacity = self.SMART_FADE_LIMIT
        else:
            sprite.opacity += 15

    def icon_limit(self, value, value_max):
        n1 = value / value_max
        n2 = value - n1 * value_max
        if _ruby_truthy(n2 == 0 and value > 0):
            n2 = value_max
        return n2
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = Cache.ultima_hud(RubyString('Layout'))
        self._layout.z = self.HUD_Z
        self._layout.x = g.game_system.hud_position()[0]
        self._layout.y = g.game_system.hud_position()[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._layout.opacity = 0
        self._hud_size_x = Array([g.game_system.hud_position()[0] + self.SMART_FADE_RANGE_X[0], g.game_system.hud_position()[0] + self._layout.bitmap().width() + self.SMART_FADE_RANGE_X[1]])
        self._hud_size_y = Array([g.game_system.hud_position()[1] + self.SMART_FADE_RANGE_Y[0], g.game_system.hud_position()[1] + self._layout.bitmap().height() + self.SMART_FADE_RANGE_Y[1]])

    def update_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        return self.fade_sprite(self._layout, self._fade_hud)

    def create_layout_2(self):
        if _ruby_truthy(not self.SECOND_LAYOUT):
            return
        self._layout2 = Sprite()
        self._layout2.bitmap = Cache.ultima_hud(RubyString('Layout_2'))
        self._layout2.z = self.HUD_Z + self.SECOND_LAYOUT_Z
        self._layout2.x = g.game_system.hud_position()[0] + self.SECOND_LAYOUT_POSITION[0]
        self._layout2.y = g.game_system.hud_position()[1] + self.SECOND_LAYOUT_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._layout2.opacity = 0

    def update_layout_2(self):
        if _ruby_truthy(self._layout2 == None):
            return
        return self.fade_sprite(self._layout2, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_name(self):
        if _ruby_truthy(not self.NAME_VISIBLE):
            return
        self._name = Sprite()
        self._name.bitmap = Bitmap(160, 32)
        self._name.bitmap().font().name = self.NAME_FONT_NAME
        self._name.bitmap().font().size = self.NAME_FONT_SIZE
        self._name.bitmap().font().bold = self.NAME_FONT_BOLD
        self._name.bitmap().font().italic = self.NAME_FONT_ITALIC
        self._name.bitmap().font().color = self.NAME_FONT_COLOR
        self._name.z = self.HUD_Z + self.NAME_Z
        self._name.x = g.game_system.hud_position()[0] + self.NAME_POSITION[0]
        self._name.y = g.game_system.hud_position()[1] + self.NAME_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._name.opacity = 0
        return self.refresh_name()

    def refresh_name(self):
        if _ruby_truthy(self._name == None):
            return
        self._name.bitmap().clear()
        if _ruby_truthy(self.NAME_FONT_SHADOW):
            self._name.bitmap().font().color = self.NAME_FONT_SHADOW_COLOR
            self._name.bitmap().draw_text(self.NAME_FONT_SHADOW_POSITION[0], self.NAME_FONT_SHADOW_POSITION[1], 160, 32, self._actor.name(), self.NAME_ALIGN_TYPE)
            self._name.bitmap().font().color = self.NAME_FONT_COLOR
        return self._name.bitmap().draw_text(0, 0, 160, 32, self._actor.name(), self.NAME_ALIGN_TYPE)

    def update_name(self):
        if _ruby_truthy(self._name == None):
            return
        return self.fade_sprite(self._name, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_hp_number(self):
        if _ruby_truthy(not self.HP_NUMBER_VISIBLE):
            return
        self._hp_number = Sprite()
        self._hp_number.bitmap = Bitmap(self._hp_number_cw * 4, self._hp_number_ch)
        self._hp_number.z = self.HUD_Z + self.HP_NUMBER_Z
        self._hp_number.x = g.game_system.hud_position()[0] + self.HP_NUMBER_POSITION[0]
        self._hp_number.y = g.game_system.hud_position()[1] + self.HP_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._hp_number.opacity = 0

    def create_hp_number_max(self):
        if _ruby_truthy(not self.HP_NUMBER_MAX_VISIBLE):
            return
        self._hp_number2 = Sprite()
        self._hp_number2.bitmap = Bitmap(self._hp_number2_cw * 4, self._hp_number2_ch)
        self._hp_number2.z = self.HUD_Z + self.HP_NUMBER_Z
        self._hp_number2.x = g.game_system.hud_position()[0] + self.HP_NUMBER_MAX_POSITION[0]
        self._hp_number2.y = g.game_system.hud_position()[1] + self.HP_NUMBER_MAX_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._hp_number2.opacity = 0

    def create_hp_meter(self):
        if _ruby_truthy(not self.HP_METER_VISIBLE):
            return
        self._hp_flow_max = self._hp_meter_cw * 2
        self._hp_flow = rand(self._hp_flow_max)
        self._hp_meter = Sprite()
        self._hp_meter.bitmap = Bitmap(self._hp_meter_cw, self._hp_meter_ch)
        self._hp_meter.z = self.HUD_Z + self.HP_METER_Z
        self._hp_meter.x = g.game_system.hud_position()[0] + self.HP_METER_POSITION[0]
        self._hp_meter.y = g.game_system.hud_position()[1] + self.HP_METER_POSITION[1]
        self._hp_meter.angle = self.HP_METER_ANGLE
        self._hp_meter.mirror = self.HP_METER_MIRROR_EFFECT
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._hp_meter.opacity = 0

    def update_flow_hp(self):
        self._hp_meter.bitmap().clear()
        if _ruby_truthy(not self.HP_METER_GRADIENT_ANIMATION):
            self._hp_flow = 0
        meter_width = _rescue(lambda: self._hp_meter_cw * self._actor.hp() / self._actor.mhp(), None)
        if _ruby_truthy(meter_width == None):
            meter_width = 0
        self.execute_hp_damage_flow(meter_width)
        meter_src_rect = Rect(self._hp_flow, 0, meter_width, self._hp_meter_ch)
        self._hp_meter.bitmap().blt(0, 0, self._hp_meter_image, meter_src_rect)
        self._hp_flow += 5
        if _ruby_truthy(self._hp_flow >= self._hp_flow_max):
            self._hp_flow = 0

    def execute_hp_damage_flow(self, meter_width):
        if _ruby_truthy(not self.HP_METER_REDUCTION_ANIMATION):
            return
        if _ruby_truthy(self._hp_old_meter == meter_width):
            return
        n = abs(self._hp_old_meter - meter_width) * 3 / 100
        damage_flow = Array([Array([n, 2]).min(), 0.5]).max()
        self._hp_old_meter -= damage_flow
        if _ruby_truthy(self._hp_old_meter <= meter_width):
            self._hp_old_meter = meter_width
        src_rect_old = Rect(0, self._hp_meter_ch, self._hp_old_meter, self._hp_meter_ch)
        return self._hp_meter.bitmap().blt(0, 0, self._hp_meter_image, src_rect_old)

    def create_hp_icon(self):
        if _ruby_truthy(not self.HP_ICON_VISIBLE):
            return
        self._hp_icon = Sprite()
        icon_width = self._hp_icon_col_max * (self._hp_icon_cw + abs(self.HP_ICON_SPACE[0]))
        icon_height = self._hp_icon_row_max * (self._hp_icon_ch + abs(self.HP_ICON_SPACE[1]))
        self._hp_icon.bitmap = Bitmap(icon_width, icon_height)
        self._hp_icon.z = self.HUD_Z + self.HP_ICON_Z
        self._hp_icon.x = g.game_system.hud_position()[0] + self.HP_ICON_POSITION[0]
        self._hp_icon.y = g.game_system.hud_position()[1] + self.HP_ICON_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._hp_icon.opacity = 0

    def refresh_hp_icon(self):
        self._hp_icon_old = self._actor.hp()
        self._hp_icon.bitmap().clear()
        max_value = self._actor.mhp() / self._hp_icon_real_max * self._hp_icon_real_max
        if _ruby_truthy(self._actor.hp() > max_value):
            icon_max = self.icon_limit(self._actor.mhp(), self._hp_icon_real_max)
        else:
            icon_max = self._actor.mhp()
        for i in range(0, icon_max):
            if _ruby_truthy(i / self._hp_icon_col_max >= self._hp_icon_row_max):
                break
            rx = i * (self._hp_icon_cw + self.HP_ICON_SPACE[0]) - i / self._hp_icon_col_max * (self._hp_icon_cw + self.HP_ICON_SPACE[0]) * self._hp_icon_col_max
            ry = i / self._hp_icon_col_max * (self._hp_icon_ch + self.HP_ICON_SPACE[1])
            i_scr = Rect(0, 0, self._hp_icon_cw, self._hp_icon_ch)
            self._hp_icon.bitmap().blt(rx, ry, self._hp_icon_image, i_scr)
        icon_max = self.icon_limit(self._actor.hp(), self._hp_icon_real_max)
        rx = 0
        ry = 0
        for i in range(0, icon_max):
            if _ruby_truthy(i / self._hp_icon_col_max >= self._hp_icon_row_max):
                break
            rx = i * (self._hp_icon_cw + self.HP_ICON_SPACE[0]) - i / self._hp_icon_col_max * (self._hp_icon_cw + self.HP_ICON_SPACE[0]) * self._hp_icon_col_max
            ry = i / self._hp_icon_col_max * (self._hp_icon_ch + self.HP_ICON_SPACE[1])
            i_scr = Rect(self._hp_icon_cw, 0, self._hp_icon_cw, self._hp_icon_ch)
            self._hp_icon.bitmap().blt(rx, ry, self._hp_icon_image, i_scr)
        return self.refresh_hp_icon_ex(rx, ry)

    def create_hp_icon_ex(self):
        if _ruby_truthy(not self.HP_ICON_EX_VISIBLE):
            return
        self._hp_icon3_anime_phase = 0
        self._hp_icon3 = Sprite()
        self._hp_icon3.bitmap = Bitmap(self._hp_icon2_cw, self._hp_icon2_ch)
        self._hp_icon3.ox = self._hp_icon3.bitmap().width() / 2
        self._hp_icon3.oy = self._hp_icon3.bitmap().height() / 2
        self._hp_icon3.z = self.HUD_Z + self.HP_ICON_Z + 2
        self._hp_icon3_org = Array([g.game_system.hud_position()[0] + self.HP_ICON_POSITION[0] + self.HP_ICON_EX_POSITION[0] + self._hp_icon3.ox(), g.game_system.hud_position()[1] + self.HP_ICON_POSITION[1] + self.HP_ICON_EX_POSITION[1] + self._hp_icon3.oy()])
        self._hp_icon3.x = self._hp_icon3_org[0]
        self._hp_icon3.y = self._hp_icon3_org[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._hp_icon3.opacity = 0

    def refresh_hp_icon_ex(self, rx, ry):
        if _ruby_truthy(self._hp_icon3 == None):
            return
        self._hp_icon3.bitmap().clear()
        if _ruby_truthy(self._actor.hp() == 0):
            return
        i_scr = Rect(0, 0, self._hp_icon2_cw, self._hp_icon2_ch)
        self._hp_icon3.bitmap().blt(0, 0, self._hp_icon2_image, i_scr)
        self._hp_icon3.x = self._hp_icon3_org[0] + rx
        self._hp_icon3.y = self._hp_icon3_org[1] + ry

    def update_icon_hp_ex_anime(self):
        if _ruby_truthy(not self.HP_ICON_EX_ZOOM_EFFECT):
            return
        if _ruby_truthy(self._hp_icon3_anime_phase == 0):
            self._hp_icon3.zoom_x += 0.01
            if _ruby_truthy(self._hp_icon3.zoom_x() >= 1.3):
                self._hp_icon3.zoom_x = 1.3
                self._hp_icon3_anime_phase = 1
        else:
            self._hp_icon3.zoom_x -= 0.01
            if _ruby_truthy(self._hp_icon3.zoom_x() <= 1.05):
                self._hp_icon3.zoom_x = 1.05
                self._hp_icon3_anime_phase = 0
        self._hp_icon3.zoom_y = self._hp_icon3.zoom_x()

    def create_hp_icon_number(self):
        if _ruby_truthy(not self.HP_ICON_NUMBER_VISIBLE):
            return
        self._hp_icon_number_old = Array([-1, -1])
        self._hp_icon_number = Sprite()
        self._hp_icon_number.bitmap = Bitmap(self._hp_icon_number_cw * 4, self._hp_icon_number_ch)
        self._hp_icon_number.z = self.HUD_Z + self.HP_ICON_NUMBER_Z
        self._hp_icon_number.x = g.game_system.hud_position()[0] + self.HP_ICON_NUMBER_POSITION[0]
        self._hp_icon_number.y = g.game_system.hud_position()[1] + self.HP_ICON_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._hp_icon_number.opacity = 0

    def refresh_icon_number_hp(self):
        _aset(self._hp_icon_number_old, 0, self._actor.hp())
        _aset(self._hp_icon_number_old, 1, self._actor.mhp())
        self._hp_icon_number.bitmap().clear()
        value = (self._actor.hp() - 1) / self._hp_icon_col_max / self._hp_icon_row_max
        if _ruby_truthy(value < 0):
            value = 0
        number_value = str(abs(value.truncate())).split('')
        for r in range(0, len(number_value) - 1 + 1):
            number_value_abs = int(number_value[r])
            nsrc_rect = Rect(self._hp_icon_number_cw * number_value_abs, 0, self._hp_icon_number_cw, self._hp_icon_number_ch)
            self._hp_icon_number.bitmap().blt(self._hp_icon_number_cw * r, 0, self._hp_icon_number_image, nsrc_rect)
        cx = len(number_value) * self._hp_icon_number_cw
        if self.HP_ICON_NUMBER_ALIGN_TYPE == 0:
            self._hp_icon_number.x = g.game_system.hud_position()[0] + self.HP_ICON_NUMBER_POSITION[0]
        elif self.HP_ICON_NUMBER_ALIGN_TYPE == 1:
            self._hp_icon_number.x = g.game_system.hud_position()[0] + self.HP_ICON_NUMBER_POSITION[0] - cx / 2
        elif self.HP_ICON_NUMBER_ALIGN_TYPE == 2:
            self._hp_icon_number.x = g.game_system.hud_position()[0] + self.HP_ICON_NUMBER_POSITION[0] - cx

    def can_refresh_icon_number_hp_is(self):
        if _ruby_truthy(self._hp_icon_number_old[0] != self._actor.hp()):
            return True
        if _ruby_truthy(self._hp_icon_number_old[1] != self._actor.mhp()):
            return True
        return False

    def update_hp(self):
        if _ruby_truthy(self._hp_number != None):
            if _ruby_truthy(self.HP_NUMBER_ANIMATION):
                self.update_number(0, self._hp_number_old)
            elif _ruby_truthy(self._hp_number_old != self._actor.hp()):
                self.update_number_fix(0)
            if _ruby_truthy(self._hp_number_refresh):
                self.refresh_number(0, self._hp_number_old, self._hp_number, self._hp_number_image, self._hp_number_cw, self._hp_number_ch, self._hp_wave_number)
            self.fade_sprite(self._hp_number, self._fade_hud)
        if _ruby_truthy(self._hp_number2 != None):
            if _ruby_truthy(self.HP_NUMBER_ANIMATION):
                self.update_number(3, self._hp_number2_old)
            elif _ruby_truthy(self._hp_number2_old != self._actor.mhp()):
                self.update_number_fix(3)
            if _ruby_truthy(self._hp_number2_refresh):
                self.refresh_number(3, self._hp_number2_old, self._hp_number2, self._hp_number2_image, self._hp_number2_cw, self._hp_number2_ch, self._hp_wave_number)
            self.fade_sprite(self._hp_number2, self._fade_hud)
        if _ruby_truthy(self._hp_meter != None):
            self.update_flow_hp()
            self.fade_sprite(self._hp_meter, self._fade_hud)
        if _ruby_truthy(self._hp_icon != None):
            if _ruby_truthy(self._hp_icon_old != self._actor.hp()):
                self.refresh_hp_icon()
            self.fade_sprite(self._hp_icon, self._fade_hud)
        if _ruby_truthy(self._hp_icon3 != None):
            self.update_icon_hp_ex_anime()
            self.fade_sprite(self._hp_icon3, self._fade_hud)
        if _ruby_truthy(self._hp_icon_number != None):
            if _ruby_truthy(self.can_refresh_icon_number_hp_is()):
                self.refresh_icon_number_hp()
            return self.fade_sprite(self._hp_icon_number, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_mp_number(self):
        if _ruby_truthy(not self.MP_NUMBER_VISIBLE):
            return
        self._mp_number = Sprite()
        self._mp_number.bitmap = Bitmap(self._mp_number_cw * 4, self._mp_number_ch)
        self._mp_number.z = self.HUD_Z + self.MP_NUMBER_Z
        self._mp_number.x = g.game_system.hud_position()[0] + self.MP_NUMBER_POSITION[0]
        self._mp_number.y = g.game_system.hud_position()[1] + self.MP_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._mp_number.opacity = 0

    def create_mp_number_max(self):
        if _ruby_truthy(not self.MP_NUMBER_MAX_VISIBLE):
            return
        self._mp_number2 = Sprite()
        self._mp_number2.bitmap = Bitmap(self._mp_number2_cw * 4, self._mp_number2_ch)
        self._mp_number2.z = self.HUD_Z + self.MP_NUMBER_Z
        self._mp_number2.x = g.game_system.hud_position()[0] + self.MP_NUMBER_MAX_POSITION[0]
        self._mp_number2.y = g.game_system.hud_position()[1] + self.MP_NUMBER_MAX_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._mp_number2.opacity = 0

    def create_mp_meter(self):
        if _ruby_truthy(not self.MP_METER_VISIBLE):
            return
        self._mp_flow_max = self._mp_meter_cw * 2
        self._mp_flow = rand(self._mp_flow_max)
        self._mp_meter = Sprite()
        self._mp_meter.bitmap = Bitmap(self._mp_meter_cw, self._mp_meter_ch)
        self._mp_meter.z = self.HUD_Z + self.MP_METER_Z
        self._mp_meter.x = g.game_system.hud_position()[0] + self.MP_METER_POSITION[0]
        self._mp_meter.y = g.game_system.hud_position()[1] + self.MP_METER_POSITION[1]
        self._mp_meter.angle = self.MP_METER_ANGLE
        self._mp_meter.mirror = self.MP_METER_MIRROR_EFFECT
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._mp_meter.opacity = 0

    def update_flow_mp(self):
        self._mp_meter.bitmap().clear()
        if _ruby_truthy(not self.MP_METER_GRADIENT_ANIMATION):
            self._mp_flow = 0
        meter_width = _rescue(lambda: self._mp_meter_cw * self._actor.mp() / self._actor.mmp(), None)
        if _ruby_truthy(meter_width == None):
            meter_width = 0
        self.execute_mp_damage_flow(meter_width)
        meter_src_rect = Rect(self._mp_flow, 0, meter_width, self._mp_meter_ch)
        self._mp_meter.bitmap().blt(0, 0, self._mp_meter_image, meter_src_rect)
        self._mp_flow += 5
        if _ruby_truthy(self._mp_flow >= self._mp_flow_max):
            self._mp_flow = 0

    def execute_mp_damage_flow(self, meter_width):
        if _ruby_truthy(not self.MP_METER_REDUCTION_ANIMATION):
            return
        if _ruby_truthy(self._mp_old_meter == meter_width):
            return
        n = abs(self._mp_old_meter - meter_width) * 3 / 100
        damage_flow = Array([Array([n, 2]).min(), 0.5]).max()
        self._mp_old_meter -= damage_flow
        if _ruby_truthy(self._mp_old_meter <= meter_width):
            self._mp_old_meter = meter_width
        src_rect_old = Rect(0, self._mp_meter_ch, self._mp_old_meter, self._mp_meter_ch)
        return self._mp_meter.bitmap().blt(0, 0, self._mp_meter_image, src_rect_old)

    def create_mp_icon(self):
        if _ruby_truthy(not self.MP_ICON_VISIBLE):
            return
        self._mp_icon = Sprite()
        icon_width = self._mp_icon_col_max * (self._mp_icon_cw + abs(self.MP_ICON_SPACE[0]))
        icon_height = self._mp_icon_row_max * (self._mp_icon_ch + abs(self.MP_ICON_SPACE[1]))
        self._mp_icon.bitmap = Bitmap(icon_width, icon_height)
        self._mp_icon.z = self.HUD_Z + self.MP_ICON_Z
        self._mp_icon.x = g.game_system.hud_position()[0] + self.MP_ICON_POSITION[0]
        self._mp_icon.y = g.game_system.hud_position()[1] + self.MP_ICON_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._mp_icon.opacity = 0

    def refresh_mp_icon(self):
        self._mp_icon_old = self._actor.mp()
        self._mp_icon.bitmap().clear()
        max_value = self._actor.mmp() / self._mp_icon_real_max * self._mp_icon_real_max
        if _ruby_truthy(self._actor.mp() > max_value):
            icon_max = self.icon_limit(self._actor.mmp(), self._mp_icon_real_max)
        else:
            icon_max = self._actor.mmp()
        for i in range(0, icon_max):
            if _ruby_truthy(i / self._mp_icon_col_max >= self._mp_icon_row_max):
                break
            rx = i * (self._mp_icon_cw + self.MP_ICON_SPACE[0]) - i / self._mp_icon_col_max * (self._mp_icon_cw + self.MP_ICON_SPACE[0]) * self._mp_icon_col_max
            ry = i / self._mp_icon_col_max * (self._mp_icon_ch + self.MP_ICON_SPACE[1])
            i_scr = Rect(0, 0, self._mp_icon_cw, self._mp_icon_ch)
            self._mp_icon.bitmap().blt(rx, ry, self._mp_icon_image, i_scr)
        icon_max = self.icon_limit(self._actor.mp(), self._mp_icon_real_max)
        rx = 0
        ry = 0
        for i in range(0, icon_max):
            if _ruby_truthy(i / self._mp_icon_col_max >= self._mp_icon_row_max):
                break
            rx = i * (self._mp_icon_cw + self.MP_ICON_SPACE[0]) - i / self._mp_icon_col_max * (self._mp_icon_cw + self.MP_ICON_SPACE[0]) * self._mp_icon_col_max
            ry = i / self._mp_icon_col_max * (self._mp_icon_ch + self.MP_ICON_SPACE[1])
            i_scr = Rect(self._mp_icon_cw, 0, self._mp_icon_cw, self._mp_icon_ch)
            self._mp_icon.bitmap().blt(rx, ry, self._mp_icon_image, i_scr)
        return self.refresh_mp_icon_ex(rx, ry)

    def create_mp_icon_ex(self):
        if _ruby_truthy(not self.MP_ICON_EX_VISIBLE):
            return
        self._mp_icon3_anime_phase = 0
        self._mp_icon3 = Sprite()
        self._mp_icon3.bitmap = Bitmap(self._mp_icon2_cw, self._mp_icon2_ch)
        self._mp_icon3.ox = self._mp_icon3.bitmap().width() / 2
        self._mp_icon3.oy = self._mp_icon3.bitmap().height() / 2
        self._mp_icon3.z = self.HUD_Z + self.MP_ICON_Z + 2
        self._mp_icon3_org = Array([g.game_system.hud_position()[0] + self.MP_ICON_POSITION[0] + self.MP_ICON_EX_POSITION[0] + self._mp_icon3.ox(), g.game_system.hud_position()[1] + self.MP_ICON_POSITION[1] + self.MP_ICON_EX_POSITION[1] + self._mp_icon3.oy()])
        self._mp_icon3.x = self._mp_icon3_org[0]
        self._mp_icon3.y = self._mp_icon3_org[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._mp_icon3.opacity = 0

    def refresh_mp_icon_ex(self, rx, ry):
        if _ruby_truthy(self._mp_icon3 == None):
            return
        self._mp_icon3.bitmap().clear()
        if _ruby_truthy(self._actor.mp() == 0):
            return
        i_scr = Rect(0, 0, self._mp_icon2_cw, self._mp_icon2_ch)
        self._mp_icon3.bitmap().blt(0, 0, self._mp_icon2_image, i_scr)
        self._mp_icon3.x = self._mp_icon3_org[0] + rx
        self._mp_icon3.y = self._mp_icon3_org[1] + ry

    def update_icon_mp_ex_anime(self):
        if _ruby_truthy(not self.MP_ICON_EX_ZOOM_EFFECT):
            return
        if _ruby_truthy(self._mp_icon3_anime_phase == 0):
            self._mp_icon3.zoom_x += 0.01
            if _ruby_truthy(self._mp_icon3.zoom_x() >= 1.3):
                self._mp_icon3.zoom_x = 1.3
                self._mp_icon3_anime_phase = 1
        else:
            self._mp_icon3.zoom_x -= 0.01
            if _ruby_truthy(self._mp_icon3.zoom_x() <= 1.05):
                self._mp_icon3.zoom_x = 1.05
                self._mp_icon3_anime_phase = 0
        self._mp_icon3.zoom_y = self._mp_icon3.zoom_x()

    def create_mp_icon_number(self):
        if _ruby_truthy(not self.MP_ICON_NUMBER_VISIBLE):
            return
        self._mp_icon_number_old = Array([-1, -1])
        self._mp_icon_number = Sprite()
        self._mp_icon_number.bitmap = Bitmap(self._mp_icon_number_cw * 4, self._mp_icon_number_ch)
        self._mp_icon_number.z = self.HUD_Z + self.MP_ICON_NUMBER_Z
        self._mp_icon_number.x = g.game_system.hud_position()[0] + self.MP_ICON_NUMBER_POSITION[0]
        self._mp_icon_number.y = g.game_system.hud_position()[1] + self.MP_ICON_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._mp_icon_number.opacity = 0

    def refresh_icon_number_mp(self):
        _aset(self._mp_icon_number_old, 0, self._actor.mp())
        _aset(self._mp_icon_number_old, 1, self._actor.mmp())
        self._mp_icon_number.bitmap().clear()
        value = (self._actor.mp() - 1) / self._mp_icon_col_max / self._mp_icon_row_max
        if _ruby_truthy(value < 0):
            value = 0
        number_value = str(abs(value.truncate())).split('')
        for r in range(0, len(number_value) - 1 + 1):
            number_value_abs = int(number_value[r])
            nsrc_rect = Rect(self._mp_icon_number_cw * number_value_abs, 0, self._mp_icon_number_cw, self._mp_icon_number_ch)
            self._mp_icon_number.bitmap().blt(self._mp_icon_number_cw * r, 0, self._mp_icon_number_image, nsrc_rect)
        cx = len(number_value) * self._mp_icon_number_cw
        if self.MP_ICON_NUMBER_ALIGN_TYPE == 0:
            self._mp_icon_number.x = g.game_system.hud_position()[0] + self.MP_ICON_NUMBER_POSITION[0]
        elif self.MP_ICON_NUMBER_ALIGN_TYPE == 1:
            self._mp_icon_number.x = g.game_system.hud_position()[0] + self.MP_ICON_NUMBER_POSITION[0] - cx / 2
        elif self.MP_ICON_NUMBER_ALIGN_TYPE == 2:
            self._mp_icon_number.x = g.game_system.hud_position()[0] + self.MP_ICON_NUMBER_POSITION[0] - cx

    def can_refresh_icon_number_mp_is(self):
        if _ruby_truthy(self._mp_icon_number_old[0] != self._actor.mp()):
            return True
        if _ruby_truthy(self._mp_icon_number_old[1] != self._actor.mmp()):
            return True
        return False

    def update_mp(self):
        if _ruby_truthy(self._mp_number != None):
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(1, self._mp_number_old)
            elif _ruby_truthy(self._mp_number_old != self._actor.mp()):
                self.update_number_fix(1)
            if _ruby_truthy(self._mp_number_refresh):
                self.refresh_number(1, self._mp_number_old, self._mp_number, self._mp_number_image, self._mp_number_cw, self._mp_number_ch, self._mp_wave_number)
            self.fade_sprite(self._mp_number, self._fade_hud)
        if _ruby_truthy(self._mp_number2 != None):
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(4, self._mp_number2_old)
            elif _ruby_truthy(self._mp_number2_old != self._actor.mmp()):
                self.update_number_fix(4)
            if _ruby_truthy(self._mp_number2_refresh):
                self.refresh_number(4, self._mp_number2_old, self._mp_number2, self._mp_number2_image, self._mp_number2_cw, self._mp_number2_ch, self._mp_wave_number)
            self.fade_sprite(self._mp_number2, self._fade_hud)
        if _ruby_truthy(self._mp_meter != None):
            self.update_flow_mp()
            self.fade_sprite(self._mp_meter, self._fade_hud)
        if _ruby_truthy(self._mp_icon != None):
            if _ruby_truthy(self._mp_icon_old != self._actor.mp()):
                self.refresh_mp_icon()
            self.fade_sprite(self._mp_icon, self._fade_hud)
        if _ruby_truthy(self._mp_icon3 != None):
            self.update_icon_mp_ex_anime()
            self.fade_sprite(self._mp_icon3, self._fade_hud)
        if _ruby_truthy(self._mp_icon_number != None):
            if _ruby_truthy(self.can_refresh_icon_number_mp_is()):
                self.refresh_icon_number_mp()
            return self.fade_sprite(self._mp_icon_number, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_tp_number(self):
        if _ruby_truthy(not self.TP_NUMBER_VISIBLE):
            return
        self._tp_number = Sprite()
        self._tp_number.bitmap = Bitmap(self._tp_number_cw * 3, self._tp_number_ch)
        self._tp_number.z = self.HUD_Z + self.TP_NUMBER_Z
        self._tp_number.x = g.game_system.hud_position()[0] + self.TP_NUMBER_POSITION[0]
        self._tp_number.y = g.game_system.hud_position()[1] + self.TP_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._tp_number.opacity = 0

    def create_tp_number_max(self):
        if _ruby_truthy(not self.TP_NUMBER_MAX_VISIBLE):
            return
        self._tp_number2 = Sprite()
        self._tp_number2.bitmap = Bitmap(self._tp_number2_cw * 3, self._tp_number2_ch)
        self._tp_number2.z = self.HUD_Z + self.TP_NUMBER_Z
        self._tp_number2.x = g.game_system.hud_position()[0] + self.TP_NUMBER_MAX_POSITION[0]
        self._tp_number2.y = g.game_system.hud_position()[1] + self.TP_NUMBER_MAX_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._tp_number2.opacity = 0

    def create_tp_meter(self):
        if _ruby_truthy(not self.TP_METER_VISIBLE):
            return
        self._tp_flow_max = self._tp_meter_cw * 2
        self._tp_flow = rand(self._tp_flow_max)
        self._tp_meter = Sprite()
        self._tp_meter.bitmap = Bitmap(self._tp_meter_cw, self._tp_meter_ch)
        self._tp_meter.z = self.HUD_Z + self.TP_METER_Z
        self._tp_meter.x = g.game_system.hud_position()[0] + self.TP_METER_POSITION[0]
        self._tp_meter.y = g.game_system.hud_position()[1] + self.TP_METER_POSITION[1]
        self._tp_meter.angle = self.TP_METER_ANGLE
        self._tp_meter.mirror = self.TP_METER_MIRROR_EFFECT
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._tp_meter.opacity = 0

    def update_flow_tp(self):
        self._tp_meter.bitmap().clear()
        if _ruby_truthy(not self.TP_METER_GRADIENT_ANIMATION):
            self._tp_flow = 0
        meter_width = _rescue(lambda: self._tp_meter_cw * self._actor.tp() / self._actor.max_tp(), None)
        if _ruby_truthy(meter_width == None):
            meter_width = 0
        self.execute_tp_damage_flow(meter_width)
        meter_src_rect = Rect(self._tp_flow, 0, meter_width, self._tp_meter_ch)
        self._tp_meter.bitmap().blt(0, 0, self._tp_meter_image, meter_src_rect)
        self._tp_flow += 5
        if _ruby_truthy(self._tp_flow >= self._tp_flow_max):
            self._tp_flow = 0

    def execute_tp_damage_flow(self, meter_width):
        if _ruby_truthy(not self.TP_METER_REDUCTION_ANIMATION):
            return
        if _ruby_truthy(self._tp_old_meter == meter_width):
            return
        n = abs(self._tp_old_meter - meter_width) * 3 / 100
        damage_flow = Array([Array([n, 2]).min(), 0.5]).max()
        self._tp_old_meter -= damage_flow
        if _ruby_truthy(self._tp_old_meter <= meter_width):
            self._tp_old_meter = meter_width
        src_rect_old = Rect(0, self._tp_meter_ch, self._tp_old_meter, self._tp_meter_ch)
        return self._tp_meter.bitmap().blt(0, 0, self._tp_meter_image, src_rect_old)

    def create_tp_icon(self):
        if _ruby_truthy(not self.TP_ICON_VISIBLE):
            return
        self._tp_icon = Sprite()
        icon_width = self._tp_icon_col_max * (self._tp_icon_cw + abs(self.TP_ICON_SPACE[0]))
        icon_height = self._tp_icon_row_max * (self._tp_icon_ch + abs(self.TP_ICON_SPACE[1]))
        self._tp_icon.bitmap = Bitmap(icon_width, icon_height)
        self._tp_icon.z = self.HUD_Z + self.TP_ICON_Z
        self._tp_icon.x = g.game_system.hud_position()[0] + self.TP_ICON_POSITION[0]
        self._tp_icon.y = g.game_system.hud_position()[1] + self.TP_ICON_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._tp_icon.opacity = 0

    def refresh_tp_icon(self):
        self._tp_icon_old = self._actor.tp()
        self._tp_icon.bitmap().clear()
        max_value = self._actor.max_tp() / self._tp_icon_real_max * self._tp_icon_real_max
        if _ruby_truthy(self._actor.mp() > max_value):
            icon_max = self.icon_limit(self._actor.max_tp(), self._tp_icon_real_max)
        else:
            icon_max = self._actor.max_tp()
        for i in range(0, icon_max):
            if _ruby_truthy(i / self._tp_icon_col_max >= self._tp_icon_row_max):
                break
            rx = i * (self._tp_icon_cw + self.TP_ICON_SPACE[0]) - i / self._tp_icon_col_max * (self._tp_icon_cw + self.TP_ICON_SPACE[0]) * self._tp_icon_col_max
            ry = i / self._tp_icon_col_max * (self._tp_icon_ch + self.TP_ICON_SPACE[1])
            i_scr = Rect(0, 0, self._tp_icon_cw, self._tp_icon_ch)
            self._tp_icon.bitmap().blt(rx, ry, self._tp_icon_image, i_scr)
        icon_max = self.icon_limit(self._actor.tp(), self._tp_icon_real_max)
        rx = 0
        ry = 0
        for i in range(0, icon_max):
            if _ruby_truthy(i / self._tp_icon_col_max >= self._tp_icon_row_max):
                break
            rx = i * (self._tp_icon_cw + self.TP_ICON_SPACE[0]) - i / self._tp_icon_col_max * (self._tp_icon_cw + self.TP_ICON_SPACE[0]) * self._tp_icon_col_max
            ry = i / self._tp_icon_col_max * (self._tp_icon_ch + self.TP_ICON_SPACE[1])
            i_scr = Rect(self._mp_icon_cw, 0, self._tp_icon_cw, self._tp_icon_ch)
            self._tp_icon.bitmap().blt(rx, ry, self._tp_icon_image, i_scr)
        return self.refresh_tp_icon_ex(rx, ry)

    def create_tp_icon_ex(self):
        if _ruby_truthy(not self.TP_ICON_EX_VISIBLE):
            return
        self._tp_icon3_anime_phase = 0
        self._tp_icon3 = Sprite()
        self._tp_icon3.bitmap = Bitmap(self._tp_icon2_cw, self._tp_icon2_ch)
        self._tp_icon3.ox = self._tp_icon3.bitmap().width() / 2
        self._tp_icon3.oy = self._tp_icon3.bitmap().height() / 2
        self._tp_icon3.z = self.HUD_Z + self.TP_ICON_Z + 2
        self._tp_icon3_org = Array([g.game_system.hud_position()[0] + self.TP_ICON_POSITION[0] + self.TP_ICON_EX_POSITION[0] + self._tp_icon3.ox(), g.game_system.hud_position()[1] + self.TP_ICON_POSITION[1] + self.TP_ICON_EX_POSITION[1] + self._tp_icon3.oy()])
        self._tp_icon3.x = self._tp_icon3_org[0]
        self._tp_icon3.y = self._tp_icon3_org[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._tp_icon3.opacity = 0

    def refresh_tp_icon_ex(self, rx, ry):
        if _ruby_truthy(self._tp_icon3 == None):
            return
        self._tp_icon3.bitmap().clear()
        if _ruby_truthy(self._actor.tp() == 0):
            return
        i_scr = Rect(0, 0, self._tp_icon2_cw, self._tp_icon2_ch)
        self._tp_icon3.bitmap().blt(0, 0, self._tp_icon2_image, i_scr)
        self._tp_icon3.x = self._tp_icon3_org[0] + rx
        self._tp_icon3.y = self._tp_icon3_org[1] + ry

    def update_icon_tp_ex_anime(self):
        if _ruby_truthy(not self.MP_ICON_EX_ZOOM_EFFECT):
            return
        if _ruby_truthy(self._tp_icon3_anime_phase == 0):
            self._tp_icon3.zoom_x += 0.01
            if _ruby_truthy(self._tp_icon3.zoom_x() >= 1.3):
                self._tp_icon3.zoom_x = 1.3
                self._tp_icon3_anime_phase = 1
        else:
            self._tp_icon3.zoom_x -= 0.01
            if _ruby_truthy(self._tp_icon3.zoom_x() <= 1.05):
                self._tp_icon3.zoom_x = 1.05
                self._tp_icon3_anime_phase = 0
        self._tp_icon3.zoom_y = self._tp_icon3.zoom_x()

    def create_tp_icon_number(self):
        if _ruby_truthy(not self.TP_ICON_NUMBER_VISIBLE):
            return
        self._tp_icon_number_old = Array([-1, -1])
        self._tp_icon_number = Sprite()
        self._tp_icon_number.bitmap = Bitmap(self._tp_icon_number_cw * 3, self._tp_icon_number_ch)
        self._tp_icon_number.z = self.HUD_Z + self.TP_ICON_NUMBER_Z
        self._tp_icon_number.x = g.game_system.hud_position()[0] + self.TP_ICON_NUMBER_POSITION[0]
        self._tp_icon_number.y = g.game_system.hud_position()[1] + self.TP_ICON_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._tp_icon_number.opacity = 0

    def refresh_icon_number_tp(self):
        _aset(self._tp_icon_number_old, 0, self._actor.tp())
        _aset(self._tp_icon_number_old, 1, self._actor.max_tp())
        self._tp_icon_number.bitmap().clear()
        value = (self._actor.tp() - 1) / self._tp_icon_col_max / self._tp_icon_row_max
        if _ruby_truthy(value < 0):
            value = 0
        number_value = str(abs(value.truncate())).split('')
        for r in range(0, len(number_value) - 1 + 1):
            number_value_abs = int(number_value[r])
            nsrc_rect = Rect(self._tp_icon_number_cw * number_value_abs, 0, self._tp_icon_number_cw, self._tp_icon_number_ch)
            self._tp_icon_number.bitmap().blt(self._tp_icon_number_cw * r, 0, self._tp_icon_number_image, nsrc_rect)
        cx = len(number_value) * self._tp_icon_number_cw
        if self.TP_ICON_NUMBER_ALIGN_TYPE == 0:
            self._tp_icon_number.x = g.game_system.hud_position()[0] + self.TP_ICON_NUMBER_POSITION[0]
        elif self.TP_ICON_NUMBER_ALIGN_TYPE == 1:
            self._tp_icon_number.x = g.game_system.hud_position()[0] + self.TP_ICON_NUMBER_POSITION[0] - cx / 2
        elif self.TP_ICON_NUMBER_ALIGN_TYPE == 2:
            self._tp_icon_number.x = g.game_system.hud_position()[0] + self.TP_ICON_NUMBER_POSITION[0] - cx

    def can_refresh_icon_number_tp_is(self):
        if _ruby_truthy(self._tp_icon_number_old[0] != self._actor.tp()):
            return True
        if _ruby_truthy(self._tp_icon_number_old[1] != self._actor.max_tp()):
            return True
        return False

    def update_tp(self):
        if _ruby_truthy(self._tp_number != None):
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(2, self._tp_number_old)
            elif _ruby_truthy(self._tp_number_old != self._actor.tp()):
                self.update_number_fix(2)
            if _ruby_truthy(self._tp_number_refresh):
                self.refresh_number(2, self._tp_number_old, self._tp_number, self._tp_number_image, self._tp_number_cw, self._tp_number_ch, self._tp_wave_number)
            self.fade_sprite(self._tp_number, self._fade_hud)
        if _ruby_truthy(self._tp_number2 != None):
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(5, self._tp_number2_old)
            elif _ruby_truthy(self._tp_number2_old != self._actor.max_tp()):
                self.update_number_fix(5)
            if _ruby_truthy(self._tp_number2_refresh):
                self.refresh_number(5, self._tp_number2_old, self._tp_number2, self._tp_number2_image, self._tp_number2_cw, self._tp_number2_ch, self._tp_wave_number)
            self.fade_sprite(self._tp_number2, self._fade_hud)
        if _ruby_truthy(self._tp_meter != None):
            self.update_flow_tp()
            self.fade_sprite(self._tp_meter, self._fade_hud)
        if _ruby_truthy(self._tp_icon != None):
            if _ruby_truthy(self._tp_icon_old != self._actor.tp()):
                self.refresh_tp_icon()
            self.fade_sprite(self._tp_icon, self._fade_hud)
        if _ruby_truthy(self._tp_icon3 != None):
            self.update_icon_tp_ex_anime()
            self.fade_sprite(self._tp_icon3, self._fade_hud)
        if _ruby_truthy(self._tp_icon_number != None):
            if _ruby_truthy(self.can_refresh_icon_number_tp_is()):
                self.refresh_icon_number_tp()
            return self.fade_sprite(self._tp_icon_number, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_level_number(self):
        if _ruby_truthy(not self.LEVEL_NUMBER_VISIBLE):
            return
        self._old_level = -1
        self._lv_number = Sprite()
        self._lv_number.bitmap = Bitmap(self._lv_number_cw * 2, self._lv_number_ch)
        self._lv_number.z = self.HUD_Z + self.LEVEL_NUMBER_Z
        self._lv_number.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_POSITION[0]
        self._lv_number.y = g.game_system.hud_position()[1] + self.LEVEL_NUMBER_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._lv_number.opacity = 0

    def create_level_number_exp(self):
        if _ruby_truthy(not self.LEVEL_NUMBER_EXP_VISIBLE):
            return
        self._old_exp = -1
        self._lv_number2 = Sprite()
        self._lv_number2.bitmap = Bitmap(self._lv_number2_cw * 7, self._lv_number2_ch)
        self._lv_number2.z = self.HUD_Z + self.LEVEL_NUMBER_Z
        self._lv_number2.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_EXP_POSITION[0]
        self._lv_number2.y = g.game_system.hud_position()[1] + self.LEVEL_NUMBER_EXP_POSITION[1]
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._lv_number2.opacity = 0

    def create_level_meter(self):
        if _ruby_truthy(not self.LEVEL_METER_VISIBLE):
            return
        self._old_exp_meter = -1
        self._lv_meter = Sprite()
        self._lv_meter.bitmap = Bitmap(self._lv_meter_cw, self._lv_meter_ch)
        self._lv_meter.z = self.HUD_Z + self.LEVEL_METER_Z
        self._lv_meter.x = g.game_system.hud_position()[0] + self.LEVEL_METER_POSITION[0]
        self._lv_meter.y = g.game_system.hud_position()[1] + self.LEVEL_METER_POSITION[1]
        self._lv_meter.angle = self.LEVEL_METER_ANGLE
        self._lv_meter.mirror = self.LEVEL_METER_MIRROR_EFFECT
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._lv_meter.opacity = 0

    def refresh_level_number(self):
        self._lv_number.bitmap().clear()
        self._old_level = self._actor.level()
        number_value = str(abs(self._actor.level())).split('')
        for r in range(0, len(number_value) - 1 + 1):
            number_value_abs = int(number_value[r])
            nsrc_rect = Rect(self._lv_number_cw * number_value_abs, 0, self._lv_number_cw, self._lv_number_ch)
            self._lv_number.bitmap().blt(self._lv_number_cw * r, 0, self._lv_number_image, nsrc_rect)
        cx = len(number_value) * self._lv_number_cw
        if self.LEVEL_NUMBER_ALIGN_TYPE == 0:
            self._lv_number.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_POSITION[0]
        elif self.LEVEL_NUMBER_ALIGN_TYPE == 1:
            self._lv_number.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_POSITION[0] - cx / 2
        elif self.LEVEL_NUMBER_ALIGN_TYPE == 2:
            self._lv_number.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_POSITION[0] - cx

    def refresh_level_number_exp(self):
        self._lv_number2.bitmap().clear()
        self._old_exp = self._actor.exp()
        if _ruby_truthy(self.LEVEL_NUMBER_EXP_TYPE == 0):
            value = self._actor.next_level_exp() - self._actor.exp()
            if _ruby_truthy(self._actor.max_level_is()):
                value = 0
        else:
            value = self._actor.exp()
        if _ruby_truthy(value > 9999999):
            value = 9999999
        number_value = str(abs(value)).split('')
        for r in range(0, len(number_value) - 1 + 1):
            number_value_abs = int(number_value[r])
            nsrc_rect = Rect(self._lv_number2_cw * number_value_abs, 0, self._lv_number2_cw, self._lv_number2_ch)
            self._lv_number2.bitmap().blt(self._lv_number2_cw * r, 0, self._lv_number2_image, nsrc_rect)
        cx = len(number_value) * self._lv_number2_cw
        if self.LEVEL_NUMBER_EXP_ALIGN_TYPE == 0:
            self._lv_number2.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_EXP_POSITION[0]
        elif self.LEVEL_NUMBER_EXP_ALIGN_TYPE == 1:
            self._lv_number2.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_EXP_POSITION[0] - cx / 2
        elif self.LEVEL_NUMBER_EXP_ALIGN_TYPE == 2:
            self._lv_number2.x = g.game_system.hud_position()[0] + self.LEVEL_NUMBER_EXP_POSITION[0] - cx

    def refresh_level_meter(self):
        self._lv_meter.bitmap().clear()
        self._old_exp_meter = self._actor.exp()
        new_level = 0
        lv_width = _rescue(lambda: self._lv_meter_cw * self._actor.remain_exp() / self._actor.real_next_level(), None)
        if _ruby_truthy(lv_width == None or self._actor.level() == 99):
            lv_width = self._lv_meter_cw
        lv_scr = Rect(0, 0, lv_width, self._lv_meter_ch)
        return self._lv_meter.bitmap().blt(0, 0, self._lv_meter_image, lv_scr)

    def update_level(self):
        if _ruby_truthy(self._lv_number != None):
            if _ruby_truthy(self._old_level != self._actor.level()):
                self.refresh_level_number()
            self.fade_sprite(self._lv_number, self._fade_hud)
        if _ruby_truthy(self._lv_number2 != None):
            if _ruby_truthy(self._old_exp != self._actor.exp()):
                self.refresh_level_number_exp()
            self.fade_sprite(self._lv_number2, self._fade_hud)
        if _ruby_truthy(self._lv_meter != None):
            if _ruby_truthy(self._old_exp_meter != self._actor.exp()):
                self.refresh_level_meter()
            return self.fade_sprite(self._lv_meter, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_states(self):
        if _ruby_truthy(not self.STATES_VISIBLE):
            return
        self._status_old = None
        self._status_flow = Array([-24, 0])
        self._status = Sprite()
        self._status.bitmap = Bitmap(24, 24)
        self._status.x = g.game_system.hud_position()[0] + self.STATES_POSITION[0]
        self._status.y = g.game_system.hud_position()[1] + self.STATES_POSITION[1]
        self._status.z = self.HUD_Z + self.STATES_Z
        self._status.angle = self.STATE_ANGLE
        if _ruby_truthy(not g.game_system.hud_visible()):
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

    def update_states(self):
        if _ruby_truthy(self._status == None):
            return
        if _ruby_truthy(self._status_old != self._actor.states()):
            self.refresh_states()
        self.flow_states()
        return self.fade_sprite(self._status, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_face(self):
        if _ruby_truthy(not self.FACE_VISIBLE):
            return
        self._face_old_hp = self._actor.hp()
        self._face_old_mp = self._actor.mp()
        self._face_old_tp = self._actor.tp()
        self._face_name = RubyString('')
        self._face = Sprite()
        self._face_org = Array([g.game_system.hud_position()[0] + self.FACE_POSITION[0], g.game_system.hud_position()[1] + self.FACE_POSITION[1]])
        self._face.x = self._face_org[0]
        self._face.y = self._face_org[1]
        self._face.z = self.HUD_Z + self.FACE_Z
        if _ruby_truthy(not g.game_system.hud_visible()):
            self._face.opacity = 0
        return self.refresh_face_name()

    def refresh_face_name(self):
        self._face_name = self._actor.name()
        if _ruby_truthy(self._face_image != None):
            self._face_image.dispose()
        if _ruby_truthy(self._face.bitmap() != None):
            self._face.bitmap().dispose()
        if _ruby_truthy(self._actor.name() == None or self._actor.name() == RubyString('')):
            return
        self._face_image = _rescue(lambda: Cache.ultima_hud(self._actor.name() + RubyString('_Face')), None)
        if _ruby_truthy(self._face_image == None):
            self._face_image = Bitmap(32, 32)
        self._face_cw = self._face_image.width() / 4 if _ruby_truthy(self.FACE_ANIMATION) else self._face_image.width()
        self._face_ch = self._face_image.height()
        self._face.bitmap = Bitmap(self._face_cw, self._face_ch)
        return self.refresh_face()

    def refresh_face(self):
        self._face_index = g.game_system.hud_face()[1]
        self._face.bitmap().clear()
        f_scr = Rect(self._face_index * self._face_cw, 0, self._face_cw, self._face_ch)
        return self._face.bitmap().blt(0, 0, self._face_image, f_scr)

    def update_face_duration(self):
        if _ruby_truthy(g.game_system.hud_face()[0] == 0):
            return
        g.game_system.hud_face()[0] -= 1
        if _ruby_truthy(g.game_system.hud_face()[0] > 0):
            return
        _aset(g.game_system.hud_face(), 1, 2 if _ruby_truthy(self._actor.low_hp_is()) else 0)
        return self.refresh_face()

    def can_refresh_index_mp_tp_is(self):
        if _ruby_truthy(self._face_old_mp != self._actor.mp()):
            return True
        if _ruby_truthy(self._face_old_tp != self._actor.tp()):
            return True
        return False

    def refresh_face_index_hp(self):
        _aset(g.game_system.hud_face(), 0, self.FACE_ANIMATION_DURATION)
        _aset(g.game_system.hud_face(), 1, 2 if _ruby_truthy(self._face_old_hp > self._actor.hp()) else 1)
        self._face_old_hp = self._actor.hp()

    def refresh_face_index_mp_tp(self):
        _aset(g.game_system.hud_face(), 0, self.FACE_ANIMATION_DURATION)
        _aset(g.game_system.hud_face(), 1, 3 if _ruby_truthy(self._face_old_mp > self._actor.mp()) else 1)
        if _ruby_truthy(self._face_old_tp > self._actor.tp()):
            _aset(g.game_system.hud_face(), 1, 3)
        self._face_old_mp = self._actor.mp()
        self._face_old_tp = self._actor.tp()

    def update_face_shake_effect(self):
        if _ruby_truthy(not self.FACE_SHAKE_EFFECT):
            return
        if _ruby_truthy(self.FACE_ANIMATION):
            return self.update_shake_animated_face()
        else:
            return self.update_shake_still_face()

    def update_shake_still_face(self):
        if _ruby_truthy((g.game_system.hud_face()[0] > 0 and g.game_system.hud_face()[1] == 2) and self._actor.hp() > 0):
            g.game_system.hud_face()[0] -= 1
            self._face.x = self._face_org[0] - 4 + rand(8)
        else:
            self._face.x = self._face_org[0]

    def update_shake_animated_face(self):
        if _ruby_truthy(g.game_system.hud_face()[0] == 0):
            self._face.x = self._face_org[0]
            return
        if _ruby_truthy(g.game_system.hud_face()[1] == 2 and self._actor.hp() > 0):
            self._face.x = self._face_org[0] - 4 + rand(8)
        else:
            self._face.x = self._face_org[0]

    def update_face(self):
        if _ruby_truthy(self._face == None):
            return
        self.fade_sprite(self._face, self._fade_hud)
        if _ruby_truthy(not self.FACE_ANIMATION and self._face_old_hp != self._actor.hp()):
            self.refresh_face_index_hp()
        self.update_face_shake_effect()
        if _ruby_truthy(not self.FACE_ANIMATION):
            return
        self.update_face_duration()
        if _ruby_truthy(self.can_refresh_index_mp_tp_is()):
            self.refresh_face_index_mp_tp()
        if _ruby_truthy(self._face_old_hp != self._actor.hp()):
            self.refresh_face_index_hp()
        if _ruby_truthy(self._face_index != g.game_system.hud_face()[1]):
            return self.refresh_face()
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_equipment(self):
        if _ruby_truthy(not self.EQUIPMENT_VISIBLE):
            return
        if _ruby_truthy(self._equip_layout != None):
            return
        self.create_equipment_layout()
        return self.create_equipment_icons()

    def create_equipment_layout(self):
        self._equip_layout = Sprite()
        self._equip_layout.bitmap = Cache.ultima_hud(RubyString('Equip_Layout'))
        self._equip_layout.z = self.HUD_Z + self.EQUIPMENT_Z
        self._equip_layout.x = self.EQUIPMENT_POSITION[0]
        self._equip_layout.y = self.EQUIPMENT_POSITION[1]
        self._equip_smart_fade = self.EQUIPMENT_DETACHED_SMART_FADE
        self._equip_hud_size_x = Array([self.EQUIPMENT_POSITION[0] + self.EQUIPMENT_SMART_FADE_RANGE_X[0], self.EQUIPMENT_POSITION[0] + self._equip_layout.bitmap().width() + self.EQUIPMENT_SMART_FADE_RANGE_X[1]])
        self._equip_hud_size_y = Array([self.EQUIPMENT_POSITION[1] + self.EQUIPMENT_SMART_FADE_RANGE_Y[0], self.EQUIPMENT_POSITION[1] + self._equip_layout.bitmap().height() + self.EQUIPMENT_SMART_FADE_RANGE_Y[1]])

    def create_equipment_icons(self):
        self._equip_icon = Sprite()
        icon_cw = self._equip_layout.bitmap().width() + 48
        icon_ch = self._equip_layout.bitmap().height() + 48
        self._equip_icon.bitmap = Bitmap(icon_cw, icon_ch)
        self._equip_icon.z = self.HUD_Z + self.EQUIPMENT_Z + 1
        self._equip_icon.x = self.EQUIPMENT_POSITION[0] - 24
        self._equip_icon.y = self.EQUIPMENT_POSITION[1] - 24
        return self.refresh_equipment()

    def set_equipment(self):
        self._equip_wep = self._actor.equips() if _ruby_truthy(self._actor != None) else None

    def refresh_equipment(self):
        self.set_equipment()
        if _ruby_truthy(self._equip_layout == None):
            return
        self._equip_icon.bitmap().clear()
        if _ruby_truthy(self._actor == None):
            return
        self.check_icon_image()
        if _ruby_truthy(self._actor.equips()[0] != None and self.EQUIPMENT_WEAPON_VISIBLE):
            icon_index = self._actor.equips()[0].icon_index()
            icon_pos = Array([self.EQUIPMENT_WEAPON_POSITION[0], self.EQUIPMENT_WEAPON_POSITION[1]])
            self.draw_icons(self._equip_icon, icon_pos[0] + 24, icon_pos[1] + 24, icon_index)
        if _ruby_truthy(self._actor.equips()[1] != None and self.EQUIPMENT_SHIELD_VISIBLE):
            icon_index = self._actor.equips()[1].icon_index()
            icon_pos = Array([self.EQUIPMENT_SHIELD_POSITION[0], self.EQUIPMENT_SHIELD_POSITION[1]])
            self.draw_icons(self._equip_icon, icon_pos[0] + 24, icon_pos[1] + 24, icon_index)
        if _ruby_truthy(self._actor.equips()[2] != None and self.EQUIPMENT_HEAD_VISIBLE):
            icon_index = self._actor.equips()[2].icon_index()
            icon_pos = Array([self.EQUIPMENT_HEAD_POSITION[0], self.EQUIPMENT_HEAD_POSITION[1]])
            self.draw_icons(self._equip_icon, icon_pos[0] + 24, icon_pos[1] + 24, icon_index)
        if _ruby_truthy(self._actor.equips()[3] != None and self.EQUIPMENT_BODY_VISIBLE):
            icon_index = self._actor.equips()[3].icon_index()
            icon_pos = Array([self.EQUIPMENT_BODY_POSITION[0], self.EQUIPMENT_BODY_POSITION[1]])
            self.draw_icons(self._equip_icon, icon_pos[0] + 24, icon_pos[1] + 24, icon_index)
        if _ruby_truthy(self._actor.equips()[4] != None and self.EQUIPMENT_ACCESSORY_VISIBLE):
            icon_index = self._actor.equips()[4].icon_index()
            icon_pos = Array([self.EQUIPMENT_ACCESSORY_POSITION[0], self.EQUIPMENT_ACCESSORY_POSITION[1]])
            return self.draw_icons(self._equip_icon, icon_pos[0] + 24, icon_pos[1] + 24, icon_index)

    def draw_icons(self, sprite, x, y, icon_index):
        icon_rect = Rect(icon_index % 16 * 24, icon_index / 16 * 24, 24, 24)
        return sprite.bitmap().blt(x, y, self._icon_image, icon_rect)

    def update_equipment(self):
        if _ruby_truthy(self._equip_layout == None):
            return
        if _ruby_truthy(self._equip_wep != self._actor.equips()):
            self.refresh_equipment()
        if _ruby_truthy(self._equip_smart_fade):
            self.fade_sprite(self._equip_layout, self._fade_hud_equip)
            return self.fade_sprite(self._equip_icon, self._fade_hud_equip)
        else:
            self.fade_sprite(self._equip_layout, self._fade_hud)
            return self.fade_sprite(self._equip_icon, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def create_gold(self):
        if _ruby_truthy(not self.GOLD_VISIBLE):
            return
        if _ruby_truthy(self._gold != None):
            return
        self.create_gold_layout()
        return self.create_gold_number()

    def create_gold_layout(self):
        self._gold = Sprite()
        self._gold.bitmap = Cache.ultima_hud(RubyString('Gold_Layout'))
        self._gold.x = self.GOLD_POSITION[0]
        self._gold.y = self.GOLD_POSITION[1]
        self._gold.z = self.HUD_Z + self.GOLD_HUD_Z
        self._gold_smart_fade = self.GOLD_DETACHED_SMART_FADE
        self._gold_hud_size_x = Array([self.GOLD_POSITION[0] + self.GOLD_SMART_FADE_RANGE_X[0], self.GOLD_POSITION[0] + self._gold.bitmap().width() + self.GOLD_SMART_FADE_RANGE_X[1]])
        self._gold_hud_size_y = Array([self.GOLD_POSITION[1] + self.GOLD_SMART_FADE_RANGE_Y[0], self.GOLD_POSITION[1] + self._gold.bitmap().height() + self.GOLD_SMART_FADE_RANGE_Y[1]])

    def create_gold_number(self):
        self._gold_old = g.game_party.gold()
        self._gold_refresh = True
        self._gold_number_image = Cache.ultima_hud(RubyString('Gold_Number'))
        self._gold_cw = self._gold_number_image.width() / 10
        self._gold_ch = self._gold_number_image.height()
        self._gold_number = Sprite()
        self._gold_number.bitmap = Bitmap(self._gold_cw * 7, self._gold_ch)
        self._gold_pos = Array([self.GOLD_POSITION[0] + self.GOLD_NUMBER_POSITION[0], self.GOLD_POSITION[1] + self.GOLD_NUMBER_POSITION[1]])
        self._gold_number.x = self._gold_pos[0]
        self._gold_number.y = self._gold_pos[1]
        self._gold_number.z = self.HUD_Z + self.GOLD_HUD_Z + 1

    def update_gold(self):
        if _ruby_truthy(self._gold == None):
            return
        self.update_number(6, self._gold_old)
        self.refresh_number(6, self._gold_old, self._gold_number, self._gold_number_image, self._gold_cw, self._gold_ch, False)
        if _ruby_truthy(self._gold_smart_fade):
            self.fade_sprite(self._gold, self._fade_hud_gold)
            return self.fade_sprite(self._gold_number, self._fade_hud_gold)
        else:
            self.fade_sprite(self._gold, self._fade_hud)
            return self.fade_sprite(self._gold_number, self._fade_hud)
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def dispose(self):
        self.dispose_layout()
        self.dispose_layout_2()
        self.dispose_name()
        self.dispose_face()
        self.dispose_hp_number()
        self.dispose_hp_number_max()
        self.dispose_hp_meter()
        self.dispose_hp_icon()
        self.dispose_hp_icon_ex()
        self.dispose_hp_icon_number()
        self.dispose_mp_number()
        self.dispose_mp_number_max()
        self.dispose_mp_meter()
        self.dispose_mp_icon()
        self.dispose_mp_icon_ex()
        self.dispose_mp_icon_number()
        self.dispose_tp_number()
        self.dispose_tp_number_max()
        self.dispose_tp_meter()
        self.dispose_tp_icon()
        self.dispose_tp_icon_ex()
        self.dispose_tp_icon_number()
        self.dispose_lv_number()
        self.dispose_lv_number_exp()
        self.dispose_lv_meter()
        self.dispose_states()
        self.dispose_equipment()
        return self.dispose_gold()

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.bitmap().dispose()
        return self._layout.dispose()

    def dispose_layout_2(self):
        if _ruby_truthy(self._layout2 == None):
            return
        self._layout2.bitmap().dispose()
        return self._layout2.dispose()

    def dispose_name(self):
        if _ruby_truthy(self._name == None):
            return
        self._name.bitmap().dispose()
        return self._name.dispose()

    def dispose_face(self):
        if _ruby_truthy(self._face == None):
            return
        if _ruby_truthy(self._face_image != None):
            self._face_image.dispose()
        if _ruby_truthy(self._face.bitmap() != None):
            self._face.bitmap().dispose()
        return self._face.dispose()

    def dispose_hp_number(self):
        if _ruby_truthy(self._hp_number == None):
            return
        self._hp_number.bitmap().dispose()
        return self._hp_number.dispose()

    def dispose_hp_number_max(self):
        if _ruby_truthy(self._hp_number2 == None):
            return
        self._hp_number2.bitmap().dispose()
        return self._hp_number2.dispose()

    def dispose_hp_meter(self):
        if _ruby_truthy(self._hp_meter == None):
            return
        self._hp_meter.bitmap().dispose()
        return self._hp_meter.dispose()

    def dispose_hp_icon(self):
        if _ruby_truthy(self._hp_icon == None):
            return
        if _ruby_truthy(self._hp_icon.bitmap() != None):
            self._hp_icon.bitmap().dispose()
        return self._hp_icon.dispose()

    def dispose_hp_icon_ex(self):
        if _ruby_truthy(self._hp_icon3 == None):
            return
        self._hp_icon3.bitmap().dispose()
        return self._hp_icon3.dispose()

    def dispose_hp_icon_number(self):
        if _ruby_truthy(self._hp_icon_number == None):
            return
        self._hp_icon_number.bitmap().dispose()
        return self._hp_icon_number.dispose()

    def dispose_mp_number(self):
        if _ruby_truthy(self._mp_number == None):
            return
        self._mp_number.bitmap().dispose()
        return self._mp_number.dispose()

    def dispose_mp_number_max(self):
        if _ruby_truthy(self._mp_number2 == None):
            return
        self._mp_number2.bitmap().dispose()
        return self._mp_number2.dispose()

    def dispose_mp_meter(self):
        if _ruby_truthy(self._mp_meter == None):
            return
        self._mp_meter.bitmap().dispose()
        return self._mp_meter.dispose()

    def dispose_mp_icon(self):
        if _ruby_truthy(self._mp_icon == None):
            return
        if _ruby_truthy(self._mp_icon.bitmap() != None):
            self._mp_icon.bitmap().dispose()
        return self._mp_icon.dispose()

    def dispose_mp_icon_ex(self):
        if _ruby_truthy(self._mp_icon3 == None):
            return
        self._mp_icon3.bitmap().dispose()
        return self._mp_icon3.dispose()

    def dispose_mp_icon_number(self):
        if _ruby_truthy(self._mp_icon_number == None):
            return
        self._mp_icon_number.bitmap().dispose()
        return self._mp_icon_number.dispose()

    def dispose_tp_number(self):
        if _ruby_truthy(self._tp_number == None):
            return
        self._tp_number.bitmap().dispose()
        return self._tp_number.dispose()

    def dispose_tp_number_max(self):
        if _ruby_truthy(self._tp_number2 == None):
            return
        self._tp_number2.bitmap().dispose()
        return self._tp_number2.dispose()

    def dispose_tp_meter(self):
        if _ruby_truthy(self._tp_meter == None):
            return
        self._tp_meter.bitmap().dispose()
        return self._tp_meter.dispose()

    def dispose_tp_icon(self):
        if _ruby_truthy(self._tp_icon == None):
            return
        if _ruby_truthy(self._tp_icon.bitmap() != None):
            self._tp_icon.bitmap().dispose()
        return self._tp_icon.dispose()

    def dispose_tp_icon_ex(self):
        if _ruby_truthy(self._tp_icon3 == None):
            return
        self._tp_icon3.bitmap().dispose()
        return self._tp_icon3.dispose()

    def dispose_tp_icon_number(self):
        if _ruby_truthy(self._tp_icon_number == None):
            return
        self._tp_icon_number.bitmap().dispose()
        return self._tp_icon_number.dispose()

    def dispose_lv_number(self):
        if _ruby_truthy(self._lv_number == None):
            return
        self._lv_number.bitmap().dispose()
        return self._lv_number.dispose()

    def dispose_lv_number_exp(self):
        if _ruby_truthy(self._lv_number2 == None):
            return
        self._lv_number2.bitmap().dispose()
        return self._lv_number2.dispose()

    def dispose_lv_meter(self):
        if _ruby_truthy(self._lv_meter == None):
            return
        self._lv_meter.bitmap().dispose()
        return self._lv_meter.dispose()

    def dispose_states(self):
        if _ruby_truthy(self._status == None):
            return
        if _ruby_truthy(self._status.bitmap() != None):
            self._status.bitmap().dispose()
        self._status.dispose()
        if _ruby_truthy(self._actor_status != None):
            return self._actor_status.dispose()

    def dispose_equipment(self):
        if _ruby_truthy(self._equip_layout == None):
            return
        self._equip_layout.bitmap().dispose()
        self._equip_layout.dispose()
        self._equip_icon.bitmap().dispose()
        return self._equip_icon.dispose()

    def dispose_gold(self):
        if _ruby_truthy(self._gold == None):
            return
        self._gold_number.bitmap().dispose()
        self._gold.dispose()
        self._gold_number.bitmap().dispose()
        return self._gold_number.dispose()
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
_base_Ultima_Hud = globals().get('Ultima_Hud', RubyObject)

class Ultima_Hud(_base_Ultima_Hud):

    def update(self):
        if _ruby_truthy(self._actor != g.game_actors[30]):
            self.refresh_actor()
        if _ruby_truthy(self._actor == None):
            return
        self.update_visible()
        self.update_layout()
        self.update_layout_2()
        self.update_name()
        self.update_face()
        self.update_hp()
        self.update_mp()
        self.update_tp()
        self.update_level()
        self.update_states()
        self.update_equipment()
        return self.update_gold()

    def update_visible(self):
        self.update_auto_hide()
        if _ruby_truthy(not self.SMART_FADE_EFFECT):
            return
        self._fade_hud = self.smart_fade_in_range_is(self._hud_size_x, self._hud_size_y)
        self.update_gold_smart_fade()
        return self.update_equip_smart_fade()

    def update_auto_hide(self):
        if _ruby_truthy(self.can_auto_hide_is()):
            self._force_hide = True
            self._force_hide_time += 1
        else:
            self._force_hide = False
            self._force_hide_time = 0

    def can_auto_hide_is(self):
        if _ruby_truthy(not g.game_system.hud_visible()):
            return True
        if _ruby_truthy(not self.AUTO_HIDE_FOR_INTERPRETER):
            return False
        if _ruby_truthy(g.game_map.interpreter().running_is()):
            return True
        if _ruby_truthy(g.game_message.visible()):
            return True
        return False

    def smart_fade_in_range_is(self, range_x, range_y):
        if _ruby_truthy(g.game_player.screen_x().between_is(range_x[0], range_x[1]) and g.game_player.screen_y().between_is(range_y[0], range_y[1])):
            return True
        else:
            return False

    def update_gold_smart_fade(self):
        if _ruby_truthy(self._gold == None):
            return
        if _ruby_truthy(not self._gold_smart_fade):
            return
        self._fade_hud_gold = self.smart_fade_in_range_is(self._gold_hud_size_x, self._gold_hud_size_y)

    def update_equip_smart_fade(self):
        if _ruby_truthy(self._equip_layout == None):
            return
        if _ruby_truthy(not self._equip_smart_fade):
            return
        self._fade_hud_equip = self.smart_fade_in_range_is(self._equip_hud_size_x, self._equip_hud_size_y)

    def refresh_actor(self):
        if _ruby_truthy(self.can_initialize_hud_is()):
            self.setup()
            self.create_sprites()
        return self.clear_base_parameters()

    def clear_base_parameters(self):
        self._actor = g.game_actors[30]
        g.game_system.hud_face = Array([1, 0])
        self._hp_old_meter = 0
        self._mp_old_meter = 0
        self._tp_old_meter = 0
        self.refresh_equipment()
        if _ruby_truthy(self._actor != None):
            if _ruby_truthy(self._face != None):
                self._face_old_hp = self._actor.hp()
                self._face_old_mp = self._actor.mp()
                self._face_old_tp = self._actor.tp()
            if _ruby_truthy(self._name != None):
                pass

    def can_initialize_hud_is(self):
        if _ruby_truthy(self._actor != None and g.game_actors[30] != None):
            return False
        return True
Ultima_Hud = _reopen_class(Ultima_Hud, _base_Ultima_Hud)
g.mog_rgss3_ultima_hud = True
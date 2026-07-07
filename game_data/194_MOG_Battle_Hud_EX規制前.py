# Transpiled by SnakeOil
_base_MOG_BATTLE_HUD_EX = globals().get('MOG_BATTLE_HUD_EX', RubyObject)

class MOG_BATTLE_HUD_EX(_base_MOG_BATTLE_HUD_EX):
    MAX_BATTLE_MEMBERS = 4
    HUD_Z = 50
    HUD_POSITION = Array([0, 338])
    MEMBERS_SPACE = Array([0, 0])
    FIXED_HUD_POSITION = Array([])
    FIXED_COMMAND_POSITION = Array([])
    MESSAGE_WINDOW_FADE_HUD = False
    BATTLE_MESSAGE_POSITION = 0
    LOW_PARAMETER_PERCENTAGE = 30
    NAME_VISIBLE = True
    NAME_Z = 5
    NAME_POSITION = Array([0, -7])
    NAME_ALIGN_TYPE = 1
    NAME_FONT_NAME = RubyString('VL-PGothic-Regular')
    NAME_FONT_SIZE = 16
    NAME_FONT_BOLD = False
    NAME_FONT_ITALIC = False
    NAME_FONT_COLOR = Color(255, 255, 255, 255)
    NAME_FONT_SHADOW = False
    NAME_FONT_SHADOW_COLOR = Color(0, 0, 0, 255)
    NAME_FONT_SHADOW_POSITION = Array([2, 2])
    FACE_VISIBLE = True
    FACE_BATTLER = True
    FACE_Z = -1
    FACE_POSITION = Array([23, 6])
    FACE_ANIMATION = True
    FACE_ZOOM_ANIMATION = True
    FACE_ZOOM_MIRROR_EFFECT = True
    FACE_ANIMATION_DURATION = 40
    FACE_SHAKE_EFFECT = True
    TURN_SPRITE_VISIBLE = False
    TURN_SPRITE_Z = 2
    TURN_SPRITE_POSITION = Array([40, -60])
    TURN_BLINK_EFFECT = True
    HP_NUMBER_VISIBLE = True
    HP_NUMBER_Z = 2
    HP_NUMBER_POSITION = Array([132, 17])
    HP_NUMBER_MAX_VISIBLE = False
    HP_NUMBER_MAX_POSITION = Array([180, 30])
    HP_NUMBER_ALIGN_TYPE = 2
    HP_NUMBER_WAVE_ALIGN_EFFECT = False
    HP_NUMBER_PERCENTAGE = False
    HP_NUMBER_ANIMATION = True
    HP_NUMBER_LOW_COLOR = False
    HP_METER_VISIBLE = True
    HP_METER_Z = 1
    HP_METER_POSITION = Array([47, 30])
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
    MP_NUMBER_POSITION = Array([118, 47])
    MP_NUMBER_MAX_VISIBLE = False
    MP_NUMBER_MAX_POSITION = Array([138, 53])
    MP_NUMBER_ALIGN_TYPE = 2
    MP_NUMBER_WAVE_ALIGN_EFFECT = False
    MP_NUMBER_PERCENTAGE = False
    MP_NUMBER_ANIMATION = True
    MP_NUMBER_LOW_COLOR = False
    MP_METER_VISIBLE = True
    MP_METER_Z = 1
    MP_METER_POSITION = Array([39, 47])
    MP_METER_ANGLE = 0
    MP_METER_MIRROR_EFFECT = False
    MP_METER_REDUCTION_ANIMATION = False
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
    TP_NUMBER_Z = 5
    TP_NUMBER_POSITION = Array([8, -3])
    TP_NUMBER_MAX_VISIBLE = False
    TP_NUMBER_MAX_POSITION = Array([165, 73])
    TP_NUMBER_ALIGN_TYPE = 1
    TP_NUMBER_WAVE_ALIGN_EFFECT = False
    TP_NUMBER_PERCENTAGE = False
    TP_NUMBER_ANIMATION = True
    TP_NUMBER_LOW_COLOR = False
    TP_METER_VISIBLE = False
    TP_METER_Z = 1
    TP_METER_POSITION = Array([68, 74])
    TP_METER_ANGLE = 0
    TP_METER_MIRROR_EFFECT = False
    TP_METER_REDUCTION_ANIMATION = True
    TP_METER_GRADIENT_ANIMATION = True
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
    AT_NUMBER_VISIBLE = False
    AT_NUMBER_Z = 2
    AT_NUMBER_POSITION = Array([125, -27])
    AT_NUMBER_MAX_VISIBLE = False
    AT_NUMBER_MAX_POSITION = Array([165, -17])
    AT_NUMBER_ALIGN_TYPE = 2
    AT_NUMBER_WAVE_ALIGN_EFFECT = False
    AT_NUMBER_PERCENTAGE = True
    AT_NUMBER_ANIMATION = False
    AT_METER_VISIBLE = True
    AT_METER_Z = 1
    AT_METER_POSITION = Array([28, 64])
    AT_METER_ANGLE = 0
    AT_METER_MIRROR_EFFECT = False
    AT_METER_GRADIENT_ANIMATION = True
    LEVEL_NUMBER_VISIBLE = False
    LEVEL_NUMBER_Z = 2
    LEVEL_NUMBER_POSITION = Array([84, 0])
    LEVEL_NUMBER_ALIGN_TYPE = 1
    STATES_VISIBLE = True
    STATES_Z = 1
    STATES_POSITION = Array([0, 48])
    STATES_SCROLLING_ANIMATION = False
    STATE_ANGLE = 0
    HIDE_STATES_ID = Array([])
    SECOND_LAYOUT = True
    SECOND_LAYOUT_Z = 4
    SECOND_LAYOUT_POSITION = Array([-5, -10])
MOG_BATTLE_HUD_EX = _reopen_class(MOG_BATTLE_HUD_EX, _base_MOG_BATTLE_HUD_EX)
_base_MOG_BATTLE_HUD_EX = globals().get('MOG_BATTLE_HUD_EX', RubyObject)

class MOG_BATTLE_HUD_EX(_base_MOG_BATTLE_HUD_EX):
    ENABLE_CUSTOM_WINDOWS = True
    BATTLE_LOG_POSITION = Array([0, 0])
    SKILL_WINDOW_SIZE = Array([Graphics.width(), 120])
    SKILL_WINDOW_POSITION = Array([0, 0])
    SKILL_WINDOW_OPACITY = 0
    SKILL_WINDOW_LAYOUT = True
    SKILL_WINDOW_LAYOUT_POSITION = Array([0, -7])
    ITEM_WINDOW_SIZE = Array([Graphics.width(), 120])
    ITEM_WINDOW_POSITION = Array([0, 0])
    ITEM_WINDOW_OPACITY = 0
    ITEM_WINDOW_LAYOUT = True
    ITEM_WINDOW_LAYOUT_POSITION = Array([0, -7])
    AUTO_ADJUST_ACTOR_COMMAND = True
    ACTOR_COMMAND_POSITION = Array([0, 0])
    ACTOR_COMMAND_OPACITY = 0
    ACTOR_COMMAND_LAYOUT = True
    ACTOR_COMMAND_LAYOUT_POSITION = Array([0, 0])
    HELP_WINDOW_SIZE = Array([Graphics.width(), 72])
    HELP_WINDOW_POSITION = Array([Graphics.width() / 2, 0])
    HELP_WINDOW_OPACITY = 0
    HELP_WINDOW_LAYOUT = True
    HELP_WINDOW_LAYOUT_POSITION = Array([0, 0])
    ACTOR_WINDOW_SIZE = Array([Graphics.width(), 120])
    ACTOR_WINDOW_POSITION = Array([Graphics.width() / 2, Graphics.height()])
    ACTOR_WINDOW_OPACITY = 0
    ACTOR_WINDOW_LAYOUT = True
    ACTOR_WINDOW_LAYOUT_POSITION = Array([0, 0])
    ENEMY_WINDOW_SIZE = Array([Graphics.width(), 120])
    ENEMY_WINDOW_POSITION = Array([Graphics.width() / 2, Graphics.height()])
    ENEMY_WINDOW_OPACITY = 0
    ENEMY_WINDOW_LAYOUT = True
    ENEMY_WINDOW_LAYOUT_POSITION = Array([0, 0])
    PARTY_COMMAND_POSITION = Array([Graphics.width() / 2, Graphics.height() / 2])
    PARTY_COMMAND_OPACITY = 0
    PARTY_COMMAND_LAYOUT = True
    PARTY_COMMAND_LAYOUT_POSITION = Array([0, 0])
MOG_BATTLE_HUD_EX = _reopen_class(MOG_BATTLE_HUD_EX, _base_MOG_BATTLE_HUD_EX)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_battle_hud_ex', True)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def battle_hud(self, filename):
        return self.load_bitmap(RubyString('Graphics/Huds/Battle/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('battler_face_pos')
    attr_accessor('hud_pos')
    attr_accessor('hud_pos_real')
    attr_accessor('com_pos')
    attr_accessor('mbhud_force_refresh')
    attr_accessor('mbhud_window')
    attr_accessor('command_visible')
    attr_accessor('refresh_turn_sprite')
    attr_accessor('battle_hud_visible')
    attr_accessor('battle_hud_visible_refresh')
    mog_monogatari_bhud_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._battler_face_pos = Array([])
        self._hud_pos = Array([])
        self._hud_pos_real = Array([])
        self._com_pos = Array([])
        self._mbhud_force_refresh = False
        self._mbhud_window = Array([False, False, False, False, False, False, False])
        self._command_visible = False
        self._refresh_turn_sprite = False
        self._battle_hud_visible = True
        self._battle_hud_visible_refresh = Array([False, False])
        self.mog_monogatari_bhud_initialize()

    def check_screen_xyz_nil(self):
        if _ruby_truthy(not SceneManager.face_battler_is()):
            return
        for actor in g.game_party.battle_members():
            if _ruby_truthy(actor.screen_x() == None):
                actor.screen_x = 0
            if _ruby_truthy(actor.screen_y() == None):
                actor.screen_y = 0
            if _ruby_truthy(actor.screen_z() == None):
                actor.screen_z = 0
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def refresh_battle_hud(self):
        return _rescue(lambda: g.game_temp.check_screen_xyz_nil(), None)
        g.game_temp.mbhud_force_refresh = True

    def battler_face_name(self, actor_id, face_name=RubyString('')):
        for actor in g.game_party.members():
            if _ruby_truthy(actor.id() == actor_id):
                actor.battler_face_name = face_name
        return self.refresh_battle_hud()

    def battle_hud_visible(self, value):
        g.game_temp.battle_hud_visible = value
    mog_monogatari_bhud_command_129 = locals().get('command_129') or getattr(_base_Game_Interpreter, 'command_129', None)

    def command_129(self):
        self.mog_monogatari_bhud_command_129()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return self.refresh_battle_hud()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    attr_accessor('face_animation')
    attr_accessor('battler_face_name')
    mog_monogatari_face_animation = locals().get('setup') or getattr(_base_Game_Actor, 'setup', None)

    def setup(self, actor_id):
        self.mog_monogatari_face_animation(actor_id)
        self._face_animation = Array([0, 0, 0])
        self._battler_face_name = RubyString('Face_') + str(actor_id)

    def real_next_level(self):
        return self.next_level_exp() - self.exp_for_level(self.level())

    def remain_exp(self):
        return self.exp() - self.exp_for_level(self.level())

    def gain_exp_test(self):
        exp_r = rand(self.next_level_exp())
        return self.change_exp(self.exp() + int(exp_r * self.final_exp_rate()), False)

    def low_hp_is(self):
        return self.hp() <= self.mhp() * MOG_BATTLE_HUD_EX.LOW_PARAMETER_PERCENTAGE / 100

    def low_mp_is(self):
        return self.mp() <= self.mmp() * MOG_BATTLE_HUD_EX.LOW_PARAMETER_PERCENTAGE / 100

    def low_tp_is(self):
        return self.tp() <= self.max_tp() * MOG_BATTLE_HUD_EX.LOW_PARAMETER_PERCENTAGE / 100
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):

    def max_battle_members(self):
        return MOG_BATTLE_HUD_EX.MAX_BATTLE_MEMBERS
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def current_index(self):
        if _ruby_truthy(self._actor_index == None):
            return 0
        return self._actor_index if _ruby_truthy(self._actor_index != -1) else 0

    @_classmethod
    def current_index_real(self):
        if _ruby_truthy(self._actor_index == None):
            return -1
        return self._actor_index

    @_classmethod
    def next_actor_avaliable_is(self):
        if _ruby_truthy(self._actor_index == None):
            return False
        next_index = self._actor_index + 1
        if _ruby_truthy(next_index >= len(g.game_party.members())):
            return False
        return True

    @_classmethod
    def next_command_avaliable(self):
        aindex = self._actor_index
        while not _ruby_truthy(self.actor().inputable_is()):
            if _ruby_truthy(not self.actor() or not self.actor().next_command()):
                if _ruby_truthy(self.actor() == None):
                    return False
                aindex += 1
                if _ruby_truthy(aindex >= len(g.game_party.members())):
                    return False
        return True

    @_classmethod
    def can_enable_window_is(self):
        max_members = len(g.game_party.members())
        index_real = self.current_index_real() + 1
        if _ruby_truthy(index_real > max_members):
            return False
        if _ruby_truthy(self.in_turn_is()):
            return False
        if _ruby_truthy(g.imported['mog_battle_cursor']):
            return False
        return True
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_SceneManager = globals().get('SceneManager', RubyObject)

class SceneManager(_base_SceneManager):

    @_classmethod
    def face_battler_is(self):
        if _ruby_truthy(not MOG_BATTLE_HUD_EX.FACE_BATTLER):
            return False
        if _ruby_truthy(g.imported['ve_animated_battle']):
            return False
        if _ruby_truthy(g.imported['ve_actor_battlers']):
            return False
        if _ruby_truthy(g.imported[RubyString('YES-BattleSymphony')]):
            return False
        if _ruby_truthy(g.imported[RubyString('YEA-VisualBattlers')]):
            return False
        if _ruby_truthy(g.imported[RubyString('Galv_Animated_Battlers')]):
            return False
        if _ruby_truthy(g.imported[RubyString('KRX-AnimatedBattlers')]):
            return False
        if _ruby_truthy(g.sv_camera != None):
            return False
        return _rescue(lambda: False if _ruby_truthy(BattleManager.true_surprise() != None) else None, None)
        return _rescue(lambda: False if _ruby_truthy(g.imported['jet']['AnimatedBattlers']) else None, None)
        return True
SceneManager = _reopen_class(SceneManager, _base_SceneManager)
_base_Sprite_Picture = globals().get('Sprite_Picture', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Picture(_base_Sprite_Picture):
    mog_battle_hud_initialize = locals().get('__init__') or getattr(_base_Sprite_Picture, '__init__', None)

    def __init__(self, viewport, picture):
        self.mog_battle_hud_initialize(viewport, picture)
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            self.viewport = None
    mog_battle_hud_update_position = locals().get('update_position') or getattr(_base_Sprite_Picture, 'update_position', None)

    def update_position(self):
        self.mog_battle_hud_update_position()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            self.z = self._picture.number() + 120
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):
    mog_battle_hud_ex_animation_set_sprites = locals().get('animation_set_sprites') or getattr(_base_Sprite_Base, 'animation_set_sprites', None)

    def animation_set_sprites(self, frame):
        self.mog_battle_hud_ex_animation_set_sprites(frame)
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return _rescue(lambda: self.update_sprite_z_animation(), None)

    def update_sprite_z_animation(self):

        def _block_1186(sprite, i):
            sprite.viewport = None
            sprite.z = 100 + i
        return self._ani_sprites.each_with_index(_block_1186)
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    mog_battle_hud_create_actors = locals().get('create_actors') or getattr(_base_Spriteset_Battle, 'create_actors', None)

    def create_actors(self):
        if _ruby_truthy(self.can_create_max_members_is()):
            self._actor_sprites = Array(g.game_party.max_battle_members(), lambda: Sprite_Battler(self._viewport1))
            return
        return self.mog_battle_hud_create_actors()

    def can_create_max_members_is(self):
        if _ruby_truthy(g.imported['ve_animated_battle']):
            return False
        if _ruby_truthy(g.imported['ve_actor_battlers']):
            return False
        if _ruby_truthy(g.sv_camera != None):
            return False
        return True
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_battle_hud_ex_start = locals().get('start') or getattr(_base_Scene_Battle, 'start', None)

    def start(self):
        self.setup_battle_hud_ex()
        return self.mog_battle_hud_ex_start()

    def setup_battle_hud_ex(self):
        self._force_clear_duration = 0

    def clear_all_windows(self):
        if _ruby_truthy(self._actor_window != None):
            self._actor_window.visible = False
            self._actor_window.active = False
        if _ruby_truthy(self._status_window != None):
            self._status_window.visible = False
            self._status_window.active = False
        if _ruby_truthy(self._actor_command_window != None):
            self._actor_command_window.visible = False
            self._actor_command_window.active = False
        if _ruby_truthy(self._party_command_window != None):
            self._party_command_window.visible = False
            self._party_command_window.active = False
        if _ruby_truthy(self._help_window != None):
            self._help_window.visible = False
    mog_battle_hud_ex_update_main = locals().get('update') or getattr(_base_Scene_Battle, 'update', None)

    def update(self):
        self.mog_battle_hud_ex_update_main()
        return self.update_battle_hud_ex()

    def update_battle_hud_ex(self):
        pass
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
if _ruby_truthy(SceneManager.face_battler_is()):
    _base_Game_Actor = globals().get('Game_Actor', Game_Battler)

    class Game_Actor(_base_Game_Actor):
        attr_accessor('screen_x')
        attr_accessor('screen_y')
        attr_accessor('screen_z')

        def use_sprite_is(self):
            return True
    Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
    _base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

    class Sprite_Battler(_base_Sprite_Battler):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_battle_hud_update_collapse = locals().get('update_collapse') or getattr(_base_Sprite_Battler, 'update_collapse', None)

        def update_collapse(self):
            if _ruby_truthy(self.face_can_cancel_method_is()):
                return
            return self.mog_battle_hud_update_collapse()
        mog_battle_hud_update_instant_collapse = locals().get('update_instant_collapse') or getattr(_base_Sprite_Battler, 'update_instant_collapse', None)

        def update_instant_collapse(self):
            if _ruby_truthy(self.face_can_cancel_method_is()):
                return
            return self.mog_battle_hud_update_instant_collapse()
        mog_battle_face_init_visibility = locals().get('init_visibility') or getattr(_base_Sprite_Battler, 'init_visibility', None)

        def init_visibility(self):
            if _ruby_truthy(self.face_can_cancel_method_is()):
                return
            return self.mog_battle_face_init_visibility()

        def face_can_cancel_method_is(self):
            if _ruby_truthy(not SceneManager.face_battler_is()):
                return False
            if _ruby_truthy(isinstance(self._battler, Game_Enemy)):
                return False
            self.opacity = 255
            self.visible = True
            return True
        mog_battle_hud_ex_update_position = locals().get('update_position') or getattr(_base_Sprite_Battler, 'update_position', None)

        def update_position(self):
            if _ruby_truthy(not self.face_sprite_visible_is()):
                self.y = -480
                return
            return self.mog_battle_hud_ex_update_position()

        def face_sprite_visible_is(self):
            if _ruby_truthy(g.game_message.visible() and self.MESSAGE_WINDOW_FADE_HUD):
                return False
            if _ruby_truthy(not g.game_temp.battle_hud_visible()):
                return False
            return True
    Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
_base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

class Window_BattleStatus(_base_Window_BattleStatus):
    include(lambda: MOG_BATTLE_HUD_EX)

    def window_width(self):
        return self.ACTOR_WINDOW_SIZE[0]
    mog_monogatari_refresh = locals().get('refresh') or getattr(_base_Window_BattleStatus, 'refresh', None)

    def refresh(self):
        self.mog_monogatari_refresh()
        self.visible = False
Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):
    mog_hud_battle_hud_ex_turn_sprite_update = locals().get('update') or getattr(_base_Window_ActorCommand, 'update', None)

    def update(self):
        self.mog_hud_battle_hud_ex_turn_sprite_update()
        g.game_temp.command_visible = self.visible()
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
if _ruby_truthy(MOG_BATTLE_HUD_EX.ENABLE_CUSTOM_WINDOWS):
    _base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

    class Window_BattleLog(_base_Window_BattleLog):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_battle_hud_ex_log_initialize = locals().get('__init__') or getattr(_base_Window_BattleLog, '__init__', None)

        def __init__(self):
            self.mog_battle_hud_ex_log_initialize()
            self.x = self.BATTLE_LOG_POSITION[0]
            self.y = self.BATTLE_LOG_POSITION[1]
        mog_battle_hud_ex_log_create_back_sprite = locals().get('create_back_sprite') or getattr(_base_Window_BattleLog, 'create_back_sprite', None)

        def create_back_sprite(self):
            self.x = self.BATTLE_LOG_POSITION[0]
            self.y = self.BATTLE_LOG_POSITION[1]
            return self.mog_battle_hud_ex_log_create_back_sprite()
    Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
    _base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

    class Window_ActorCommand(_base_Window_ActorCommand):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_initialize = locals().get('__init__') or getattr(_base_Window_ActorCommand, '__init__', None)

        def __init__(self):
            self.mog_monogatari_initialize()
            self.create_layout()
        mog_monogatari_actor_command_dispose = locals().get('dispose') or getattr(_base_Window_ActorCommand, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_actor_command_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.ACTOR_COMMAND_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[0]):
                return
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 150
            _aset(g.game_temp.mbhud_window(), 0, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Command'))
            self._layout.z = self.z() - 1
            self._layout.x = self.x() + self.ACTOR_COMMAND_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.ACTOR_COMMAND_LAYOUT_POSITION[1]
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.ACTOR_COMMAND_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.ACTOR_COMMAND_LAYOUT_POSITION[1]
            self._layout.visible = self.active()
            self._layout.z = self.z() - 1
        mog_monogatari_select_actor_command = locals().get('select') or getattr(_base_Window_ActorCommand, 'select', None)

        def select(self, index):
            self.mog_monogatari_select_actor_command(index)
            return self.set_command_position()

        def set_command_position(self):
            self.viewport = None
            self.opacity = self.ACTOR_COMMAND_OPACITY
            battler_index = _rescue(lambda: BattleManager.current_index(), None)
            if _ruby_truthy(battler_index == None):
                battler_index = 0
            if _ruby_truthy(self._actor != None and g.game_temp.hud_pos()[battler_index] != None):
                if _ruby_truthy(self.FIXED_COMMAND_POSITION[battler_index] != None):
                    self.x = self.FIXED_COMMAND_POSITION[battler_index][0]
                    self.y = self.FIXED_COMMAND_POSITION[battler_index][1]
                else:
                    if _ruby_truthy(self.x() + self.width() > Graphics.width()):
                        self.x = Graphics.width() - self.width()
                    if _ruby_truthy(self.x() < 0):
                        self.x = 0
            return self.refresh_layout()
        mog_battle_hud_ex_refresh = locals().get('refresh') or getattr(_base_Window_ActorCommand, 'refresh', None)

        def refresh(self):
            self.mog_battle_hud_ex_refresh()
            g.game_temp.refresh_turn_sprite = True
        mog_monogatari_actor_commnand_update = locals().get('update') or getattr(_base_Window_ActorCommand, 'update', None)

        def update(self):
            self.mog_monogatari_actor_commnand_update()
            self.visible = self.active()
            if _ruby_truthy(self._layout.visible() != None):
                if _ruby_truthy(self._layout.visible() != self.visible()):
                    return self.refresh_layout()
    Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
    _base_Window_PartyCommand = globals().get('Window_PartyCommand', Window_Command)

    class Window_PartyCommand(_base_Window_PartyCommand):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_party_initialize = locals().get('__init__') or getattr(_base_Window_PartyCommand, '__init__', None)

        def __init__(self):
            self.mog_monogatari_party_initialize()
            self.create_layout()
        mog_monogatari_party_window_dispose = locals().get('dispose') or getattr(_base_Window_PartyCommand, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_party_window_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.PARTY_COMMAND_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[1]):
                return
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 150
            _aset(g.game_temp.mbhud_window(), 1, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Party'))
            self._layout.z = self.z() - 1
            self.refresh_layout()
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.PARTY_COMMAND_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.PARTY_COMMAND_LAYOUT_POSITION[1]
            self._layout.visible = self.visible()
        mog_monogatari_select_partycommand = locals().get('select') or getattr(_base_Window_PartyCommand, 'select', None)

        def select(self, index):
            self.mog_monogatari_select_partycommand(index)
            self.viewport = None
            self.x = self.PARTY_COMMAND_POSITION[0] - self.width() / 2
            self.y = self.PARTY_COMMAND_POSITION[1] - self.height() / 2
            self.opacity = self.PARTY_COMMAND_OPACITY
        mog_monogatari_party_window_update = locals().get('update') or getattr(_base_Window_PartyCommand, 'update', None)

        def update(self):
            self.mog_monogatari_party_window_update()
            self.visible = self.active()
            if _ruby_truthy(self._layout != None and self._layout.visible() != self.visible()):
                return self.refresh_layout()
    Window_PartyCommand = _reopen_class(Window_PartyCommand, _base_Window_PartyCommand)
    _base_Window_Help = globals().get('Window_Help', Window_Base)

    class Window_Help(_base_Window_Help):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_battle_help_initialize = locals().get('__init__') or getattr(_base_Window_Help, '__init__', None)

        def __init__(self, line_number=2):
            self._battle_phase = False
            self.mog_monogatari_battle_help_initialize(line_number)
            if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
                self._battle_phase = True
                self.width = self.HELP_WINDOW_SIZE[0]
                self.height = self.HELP_WINDOW_SIZE[1]
                self._org_position = Array([self.HELP_WINDOW_POSITION[0] - self.width() / 2, self.HELP_WINDOW_POSITION[1]])
                self.x = self._org_position[0]
                self.y = self._org_position[1]
                self.opacity = self.HELP_WINDOW_OPACITY
                self.z = MOG_BATTLE_HUD_EX.HUD_Z + 150
                self.create_layout()
        mog_monogatari_help_window_dispose = locals().get('dispose') or getattr(_base_Window_Help, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_help_window_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.HELP_WINDOW_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[2]):
                return
            if _ruby_truthy(not SceneManager.scene_is_is(Scene_Battle)):
                return
            _aset(g.game_temp.mbhud_window(), 2, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Help'))
            self._layout.z = self.z() - 1
            self.refresh_layout()
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.HELP_WINDOW_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.HELP_WINDOW_LAYOUT_POSITION[1]
            self._layout.visible = self.visible()
        mog_monogatari_battle_help_refresh = locals().get('refresh') or getattr(_base_Window_Help, 'refresh', None)

        def refresh(self):
            self.mog_monogatari_battle_help_refresh()
            if _ruby_truthy(self._battle_phase):
                self.x = self._org_position[0]
                self.y = self._org_position[1]
                self.opacity = self.HELP_WINDOW_OPACITY
        mog_monogatari_help_window_update = locals().get('update') or getattr(_base_Window_Help, 'update', None)

        def update(self):
            self.mog_monogatari_help_window_update()
            if _ruby_truthy(self._layout != None):
                if _ruby_truthy(self._layout.visible() != self.visible()):
                    self.refresh_layout()
                self._layout.visible = self.visible()
    Window_Help = _reopen_class(Window_Help, _base_Window_Help)
    _base_Window_BattleActor = globals().get('Window_BattleActor', Window_BattleStatus)

    class Window_BattleActor(_base_Window_BattleActor):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_battle_actor_initialize = locals().get('__init__') or getattr(_base_Window_BattleActor, '__init__', None)

        def __init__(self, info_viewport):
            self._force_hide = self.can_force_hide_is()
            self.mog_monogatari_battle_actor_initialize(info_viewport)
            self.width = self.ACTOR_WINDOW_SIZE[0]
            self.height = self.ACTOR_WINDOW_SIZE[1]
            self._org_position = Array([self.ACTOR_WINDOW_POSITION[0] - self.width() / 2, self.ACTOR_WINDOW_POSITION[1] - self.height()])
            if _ruby_truthy(self._force_hide):
                _aset(self._org_position, 1, Graphics.height() + 64)
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.ACTOR_WINDOW_OPACITY
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 151
            self.viewport = None
            self.create_layout()

        def can_force_hide_is(self):
            if _ruby_truthy(g.imported['ve_target_arrow']):
                return True
            if _ruby_truthy(g.imported['mog_battle_cursor']):
                return True
            return False
        mog_monogatari_actor_window_dispose = locals().get('dispose') or getattr(_base_Window_BattleActor, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_actor_window_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.ACTOR_WINDOW_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[3]):
                return
            _aset(g.game_temp.mbhud_window(), 3, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Target_Actor'))
            self._layout.z = self.z() - 1
            self.refresh_layout()
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.ACTOR_WINDOW_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.ACTOR_WINDOW_LAYOUT_POSITION[1]
            self._layout.visible = self.visible()
        if _ruby_truthy(g.imported['ve_target_arrow']):
            mog_battle_hud_ex_show_actor = locals().get('show_actor') or getattr(_base_Window_BattleActor, 'show_actor', None)

            def show_actor(self):
                if _ruby_truthy(SceneManager.face_battler_is()):
                    return True
                return self.mog_battle_hud_ex_show_actor()
        mog_monogatari_select_actor = locals().get('select') or getattr(_base_Window_BattleActor, 'select', None)

        def select(self, index):
            self.mog_monogatari_select_actor(index)
            self.viewport = None
            self.visible = True
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.ACTOR_WINDOW_OPACITY
        mog_monogatari_actor_window_update = locals().get('update') or getattr(_base_Window_BattleActor, 'update', None)

        def update(self):
            self.mog_monogatari_actor_window_update()
            self.visible = self.active()
            if _ruby_truthy(self._force_hide):
                self.visible = False
            if _ruby_truthy(self._layout != None):
                if _ruby_truthy(self._layout.visible() != self.visible()):
                    return self.refresh_layout()
    Window_BattleActor = _reopen_class(Window_BattleActor, _base_Window_BattleActor)
    _base_Window_BattleEnemy = globals().get('Window_BattleEnemy', Window_Selectable)

    class Window_BattleEnemy(_base_Window_BattleEnemy):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_battle_enemy_initialize = locals().get('__init__') or getattr(_base_Window_BattleEnemy, '__init__', None)

        def __init__(self, info_viewport):
            self._force_hide = self.can_force_hide_is()
            self.mog_monogatari_battle_enemy_initialize(info_viewport)
            self.width = self.ENEMY_WINDOW_SIZE[0]
            self.height = self.ENEMY_WINDOW_SIZE[1]
            self._org_position = Array([self.ENEMY_WINDOW_POSITION[0] - self.width() / 2, self.ENEMY_WINDOW_POSITION[1] - self.height()])
            if _ruby_truthy(self._force_hide):
                _aset(self._org_position, 1, Graphics.height() + 64)
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.ENEMY_WINDOW_OPACITY
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 151
            self.create_layout()

        def can_force_hide_is(self):
            if _ruby_truthy(g.imported['ve_target_arrow']):
                return True
            if _ruby_truthy(g.imported['mog_battle_cursor']):
                return True
            return False
        mog_monogatari_enemy_window_dispose = locals().get('dispose') or getattr(_base_Window_BattleEnemy, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_enemy_window_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.ENEMY_WINDOW_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[4]):
                return
            _aset(g.game_temp.mbhud_window(), 4, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Target_Enemy'))
            self._layout.z = self.z() - 1
            self.refresh_layout()
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.ENEMY_WINDOW_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.ENEMY_WINDOW_LAYOUT_POSITION[1]
            self._layout.visible = self.visible()
        mog_monogatari_select_enemy = locals().get('select') or getattr(_base_Window_BattleEnemy, 'select', None)

        def select(self, index):
            self.mog_monogatari_select_enemy(index)
            self.viewport = None
            self.visible = True
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.ENEMY_WINDOW_OPACITY
        mog_monogatari_enemy_window_update = locals().get('update') or getattr(_base_Window_BattleEnemy, 'update', None)

        def update(self):
            self.mog_monogatari_enemy_window_update()
            if _ruby_truthy(self._force_hide):
                self.visible = False
            if _ruby_truthy(self._layout != None and self._layout.visible() != self.visible()):
                return self.refresh_layout()
        if _ruby_truthy(g.imported[RubyString('YEA-BattleEngine')]):

            def draw_item(self, index):
                self.change_color(self.normal_color())
                name = g.game_troop.alive_members()[index].name()
                return self.draw_text(self.item_rect_for_text(index), name)
    Window_BattleEnemy = _reopen_class(Window_BattleEnemy, _base_Window_BattleEnemy)
    _base_Window_BattleSkill = globals().get('Window_BattleSkill', Window_SkillList)

    class Window_BattleSkill(_base_Window_BattleSkill):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_battle_skill_initialize = locals().get('__init__') or getattr(_base_Window_BattleSkill, '__init__', None)

        def __init__(self, help_window, info_viewport):
            self._force_hide = self.can_force_hide_is()
            self._force_hide_active = self.can_force_hide_active_is()
            self.mog_monogatari_battle_skill_initialize(help_window, info_viewport)
            self.width = self.SKILL_WINDOW_SIZE[0]
            self.height = self.SKILL_WINDOW_SIZE[1]
            self._org_position = Array([self.SKILL_WINDOW_POSITION[0], Graphics.height() - self.height() + self.SKILL_WINDOW_POSITION[1]])
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.SKILL_WINDOW_OPACITY
            self.viewport = None
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 150
            self.create_layout()

        def can_force_hide_active_is(self):
            if _ruby_truthy(g.imported['ve_target_arrow']):
                return True
            if _ruby_truthy(g.imported['mog_battle_cursor'] != None):
                return True
            return False

        def can_force_hide_is(self):
            return False
        mog_monogatari_skill_window_dispose = locals().get('dispose') or getattr(_base_Window_BattleSkill, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_skill_window_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.SKILL_WINDOW_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[5]):
                return
            _aset(g.game_temp.mbhud_window(), 5, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Skill'))
            self._layout.z = self.z() - 1
            self.refresh_layout()
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.SKILL_WINDOW_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.SKILL_WINDOW_LAYOUT_POSITION[1]
            self._layout.visible = self.visible()
        mog_monogatari_select_battle_skill = locals().get('select') or getattr(_base_Window_BattleSkill, 'select', None)

        def select(self, index):
            self.mog_monogatari_select_battle_skill(index)
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.SKILL_WINDOW_OPACITY
        mog_monogatari_skill_window_update = locals().get('update') or getattr(_base_Window_BattleSkill, 'update', None)

        def update(self):
            self.mog_monogatari_skill_window_update()
            if _ruby_truthy(self._force_hide_active):
                self.visible = self.active()
            if _ruby_truthy(self._force_hide):
                self.visible = False
            if _ruby_truthy(self._layout != None and self._layout.visible() != self.visible()):
                return self.refresh_layout()
    Window_BattleSkill = _reopen_class(Window_BattleSkill, _base_Window_BattleSkill)
    _base_Window_BattleItem = globals().get('Window_BattleItem', Window_ItemList)

    class Window_BattleItem(_base_Window_BattleItem):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_monogatari_battle_item_initialize = locals().get('__init__') or getattr(_base_Window_BattleItem, '__init__', None)

        def __init__(self, help_window, info_viewport):
            self._force_hide = self.can_force_hide_is()
            self._force_hide_active = self.can_force_hide_active_is()
            self.mog_monogatari_battle_item_initialize(help_window, info_viewport)
            self.width = self.ITEM_WINDOW_SIZE[0]
            self.height = self.ITEM_WINDOW_SIZE[1]
            self._org_position = Array([self.ITEM_WINDOW_POSITION[0], Graphics.height() - self.height() + self.ITEM_WINDOW_POSITION[1]])
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.viewport = None
            self.opacity = self.ITEM_WINDOW_OPACITY
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 150
            self.create_layout()

        def can_force_hide_active_is(self):
            if _ruby_truthy(g.imported['ve_target_arrow']):
                return True
            if _ruby_truthy(g.imported['mog_battle_cursor'] != None):
                return True
            return False

        def can_force_hide_is(self):
            return False
        mog_monogatari_item_window_dispose = locals().get('dispose') or getattr(_base_Window_BattleItem, 'dispose', None)

        def dispose(self):
            self.mog_monogatari_item_window_dispose()
            return self.dispose_layout()

        def create_layout(self):
            if _ruby_truthy(self._layout != None):
                return
            if _ruby_truthy(not self.ITEM_WINDOW_LAYOUT):
                return
            if _ruby_truthy(g.game_temp.mbhud_window()[6]):
                return
            _aset(g.game_temp.mbhud_window(), 6, True)
            self._layout = Sprite()
            self._layout.bitmap = Cache.battle_hud(RubyString('Layout_Item'))
            self._layout.z = self.z() - 1
            self.refresh_layout()
            self._layout.visible = False

        def dispose_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.dispose()
            self._layout = None

        def refresh_layout(self):
            if _ruby_truthy(self._layout == None):
                return
            self._layout.x = self.x() + self.ITEM_WINDOW_LAYOUT_POSITION[0]
            self._layout.y = self.y() + self.ITEM_WINDOW_LAYOUT_POSITION[1]
            self._layout.visible = self.visible()
        mog_monogatari_select_battle_item = locals().get('select') or getattr(_base_Window_BattleItem, 'select', None)

        def select(self, index):
            self.mog_monogatari_select_battle_item(index)
            self.x = self._org_position[0]
            self.y = self._org_position[1]
            self.opacity = self.ITEM_WINDOW_OPACITY
        mog_monogatari_item_window_update = locals().get('update') or getattr(_base_Window_BattleItem, 'update', None)

        def update(self):
            self.mog_monogatari_item_window_update()
            if _ruby_truthy(self._force_hide_active):
                self.visible = self.active()
            if _ruby_truthy(self._force_hide):
                self.visible = False
            if _ruby_truthy(self._layout != None):
                if _ruby_truthy(self._layout.visible() != self.visible()):
                    return self.refresh_layout()
    Window_BattleItem = _reopen_class(Window_BattleItem, _base_Window_BattleItem)
if _ruby_truthy(g.imported[RubyString('YEA-BattleEngine')]):
    _base_Window_BattleStatusAid = globals().get('Window_BattleStatusAid', Window_BattleStatus)

    class Window_BattleStatusAid(_base_Window_BattleStatusAid):

        def refresh(self):
            self.contents().clear()
            self.visible = False
    Window_BattleStatusAid = _reopen_class(Window_BattleStatusAid, _base_Window_BattleStatusAid)
    _base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

    class Window_BattleStatus(_base_Window_BattleStatus):
        mog_monogatari_bhud_yf_update = locals().get('update') or getattr(_base_Window_BattleStatus, 'update', None)

        def update(self):
            self.mog_monogatari_bhud_yf_update()
            return self.update_visible_yf()

        def update_visible_yf(self):
            self.visible = self.active()
    Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)
    _base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

    class Window_ActorCommand(_base_Window_ActorCommand):
        mog_bhud_yf_command_show = locals().get('show') or getattr(_base_Window_ActorCommand, 'show', None)

        def show(self):
            if _ruby_truthy(not BattleManager.can_enable_window_is()):
                return
            return self.mog_bhud_yf_command_show()
        mog_monogatari_bhud_yf_actorcommand_update = locals().get('update') or getattr(_base_Window_ActorCommand, 'update', None)

        def update(self):
            self.mog_monogatari_bhud_yf_actorcommand_update()
            return self.update_visible_yf()

        def update_visible_yf(self):
            self.visible = self.active()
    Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
    _base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

    class Scene_Battle(_base_Scene_Battle):
        include(lambda: MOG_BATTLE_HUD_EX)
        mog_yf_scene_battle_create_skill_window = locals().get('create_skill_window') or getattr(_base_Scene_Battle, 'create_skill_window', None)

        def create_skill_window(self):
            self.mog_yf_scene_battle_create_skill_window()
            self._skill_window.width = self.SKILL_WINDOW_SIZE[0]
            self._skill_window.height = self.SKILL_WINDOW_SIZE[1]
            self._skill_window.x = self.SKILL_WINDOW_POSITION[0]
            self._skill_window.y = self.SKILL_WINDOW_POSITION[1]
        mog_yf_scene_battle_create_item_window = locals().get('create_item_window') or getattr(_base_Scene_Battle, 'create_item_window', None)

        def create_item_window(self):
            self.mog_yf_scene_battle_create_item_window()
            self._item_window.width = self.ITEM_WINDOW_SIZE[0]
            self._item_window.height = self.ITEM_WINDOW_SIZE[1]
            self._item_window.x = self.ITEM_WINDOW_POSITION[0]
            self._item_window.y = self.ITEM_WINDOW_POSITION[1]

        def next_command(self):
            if _ruby_truthy(BattleManager.next_command()):
                self._status_window.show()
                self.redraw_current_status()
                self._actor_command_window.show()
                self._status_aid_window.hide()
                return self.start_actor_command_selection()
            else:
                return self.turn_start()
        mog_monogatari_yf_sb_update_battle_hud_ex = locals().get('update_battle_hud_ex') or getattr(_base_Scene_Battle, 'update_battle_hud_ex', None)

        def update_battle_hud_ex(self):
            self.update_yf_visible()
            return self.mog_monogatari_yf_sb_update_battle_hud_ex()

        def update_yf_visible(self):
            if _ruby_truthy(self._force_clear_duration > 0):
                return
            self._actor_window.visible = self.stw_can_visible_is()
            self._status_window.visible = self._actor_window.visible()
            self._status_window.opacity = self._actor_window.opacity()

        def stw_can_visible_is(self):
            if _ruby_truthy(not BattleManager.can_enable_window_is()):
                return False
            if _ruby_truthy(self._item_window.visible()):
                return False
            if _ruby_truthy(self._skill_window.visible()):
                return False
            if _ruby_truthy(self._actor_window.active()):
                return True
            return False
        if _ruby_truthy(g.imported[RubyString('YEA-CommandEquip')]):
            mog_yf_command_equip = locals().get('command_equip') or getattr(_base_Scene_Battle, 'command_equip', None)

            def command_equip(self):
                self._actor_command_window.visible = False
                self._actor_command_window.update()
                g.game_temp.battle_hud_visible_refresh = Array([True, False])
                self._spriteset.update_battle_hud_ex()

                def _block_1187(s):
                    return s.dispose_animation()
                _RGSS.each(self._spriteset.battler_sprites(), _block_1187)
                self.mog_yf_command_equip()
                g.game_temp.battle_hud_visible_refresh = Array([True, True])
    Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
if _ruby_truthy(g.imported[RubyString('YEA-EnemyTargetInfo')]):
    _base_Window_Comparison = globals().get('Window_Comparison', Window_Base)

    class Window_Comparison(_base_Window_Comparison):
        mog_battle_hud_ex_yf_refresh = locals().get('refresh') or getattr(_base_Window_Comparison, 'refresh', None)

        def refresh(self):
            self.mog_battle_hud_ex_yf_refresh()
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 152
            self.viewport = None
    Window_Comparison = _reopen_class(Window_Comparison, _base_Window_Comparison)
    _base_Window_ComparisonHelp = globals().get('Window_ComparisonHelp', Window_Base)

    class Window_ComparisonHelp(_base_Window_ComparisonHelp):
        mog_battle_hud_ex_yf_refresh = locals().get('refresh') or getattr(_base_Window_ComparisonHelp, 'refresh', None)

        def refresh(self):
            self.mog_battle_hud_ex_yf_refresh()
            self.z = MOG_BATTLE_HUD_EX.HUD_Z + 152
            self.viewport = None
    Window_ComparisonHelp = _reopen_class(Window_ComparisonHelp, _base_Window_ComparisonHelp)
if _ruby_truthy(g.imported[RubyString('YEA-EnemyTargetInfo')]):
    _base_Window_Comparison = globals().get('Window_Comparison', Window_Base)

    class Window_Comparison(_base_Window_Comparison):
        mog_battle_hud_yf_wcomparison_initialize = locals().get('__init__') or getattr(_base_Window_Comparison, '__init__', None)

        def __init__(self, type):
            self.mog_battle_hud_yf_wcomparison_initialize(type)
            self.z = 102
    Window_Comparison = _reopen_class(Window_Comparison, _base_Window_Comparison)
if _ruby_truthy(g.imported[RubyString('YSA-CATB')]):
    _base_Enemy_CATB_Gauge_Viewport = globals().get('Enemy_CATB_Gauge_Viewport', globals().get('Viewport', _RGSS.Viewport))

    class Enemy_CATB_Gauge_Viewport(_base_Enemy_CATB_Gauge_Viewport):
        mog_battle_hud_ex_yami_initialize = locals().get('__init__') or getattr(_base_Enemy_CATB_Gauge_Viewport, '__init__', None)

        def __init__(self, battler, sprite, type):
            self.mog_battle_hud_ex_yami_initialize(battler, sprite, type)
            self.z = 90
    Enemy_CATB_Gauge_Viewport = _reopen_class(Enemy_CATB_Gauge_Viewport, _base_Enemy_CATB_Gauge_Viewport)
    _base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

    class Game_Battler(_base_Game_Battler):
        attr_accessor('catb_value')
        attr_accessor('max_atb')

        def max_atb(self):
            return MAX_CATB_VALUE
            return 1
    Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    mog_battle_hud_ex_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        _rescue(lambda: self.check_screen_xyz_nil(), None)
        self.mog_battle_hud_ex_initialize()
        self.create_battle_hud_ex()

    def check_screen_xyz_nil(self):
        if _ruby_truthy(not SceneManager.face_battler_is()):
            return
        for actor in g.game_party.battle_members():
            if _ruby_truthy(actor.screen_x() == None):
                actor.screen_x = 0
            if _ruby_truthy(actor.screen_y() == None):
                actor.screen_y = 0
            if _ruby_truthy(actor.screen_z() == None):
                actor.screen_z = 0

    def check_screen_xyz_after(self):
        if _ruby_truthy(not SceneManager.face_battler_is()):
            return

        def _block_1188(actor, index):
            actor.screen_x = _rescue(lambda: g.game_temp.battler_face_pos()[index][0], None)
            actor.screen_y = _rescue(lambda: g.game_temp.battler_face_pos()[index][1], None)
            actor.screen_z = _rescue(lambda: g.game_temp.battler_face_pos()[index][2], None)
        return g.game_party.battle_members().each_with_index(_block_1188)
    mog_battle_hud_ex_dispose = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        self.dispose_battle_hud_ex()
        return self.mog_battle_hud_ex_dispose()
    mog_battle_hud_ex_update = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self.mog_battle_hud_ex_update()
        return self.update_battle_hud_ex()

    def create_battle_hud_ex(self):
        if _ruby_truthy(self._battle_hud_ex != None):
            return
        g.game_temp.battle_hud_visible = True
        self._battle_hud_ex = Monogatari_Bhud(None)
        return self.check_screen_xyz_after()

    def dispose_battle_hud_ex(self):
        if _ruby_truthy(self._battle_hud_ex == None):
            return
        self._battle_hud_ex.dispose()
        self._battle_hud_ex = None
        g.game_temp.mbhud_window = Array([False, False, False, False, False, False, False])

    def update_battle_hud_ex(self):
        if _ruby_truthy(g.game_temp.mbhud_force_refresh()):
            self.refresh_battle_hud()
        if _ruby_truthy(self._battle_hud_ex == None):
            return
        return self._battle_hud_ex.update()

    def refresh_battle_hud(self):
        g.game_temp.mbhud_force_refresh = False
        return _rescue(lambda: self.check_screen_xyz_nil(), None)
        self.dispose_battle_hud_ex()
        self.create_battle_hud_ex()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Monogatari_Bhud = globals().get('Monogatari_Bhud', RubyObject)

class Monogatari_Bhud(_base_Monogatari_Bhud):
    include(lambda: MOG_BATTLE_HUD_EX)

    def __init__(self, viewport):
        self._pre_message_position = g.game_message.position()
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        self._battle_hud = Array([])

        def _block_1189(actor, index):
            return self._battle_hud.push(Battle_Hud_EX(actor, index, self.max_members(), None))
        g.game_party.battle_members().each_with_index(_block_1189)
        self.create_turn_sprite(None)

    def max_members(self):
        if _ruby_truthy(len(g.game_party.members()) > g.game_party.max_battle_members()):
            return g.game_party.max_battle_members()
        return len(g.game_party.members())

    def dispose(self):

        def _block_1190(sprite):
            return sprite.dispose()
        _RGSS.each(self._battle_hud, _block_1190)
        self.dispose_turn_sprite()
        g.game_message.position = self._pre_message_position

    def update(self):

        def _block_1191(sprite):
            return sprite.update()
        _RGSS.each(self._battle_hud, _block_1191)
        self.update_turn_sprite()
        if _ruby_truthy(g.game_temp.battle_hud_visible_refresh()[0]):
            return self.refresh_battle_hud_visible()

    def refresh_battle_hud_visible(self):
        _aset(g.game_temp.battle_hud_visible_refresh(), 0, False)
        self._turn_sprite.visible = g.game_temp.battle_hud_visible_refresh()[1]

        def _block_1192(sprite):
            return sprite.refresh_visible(g.game_temp.battle_hud_visible_refresh()[1])
        return _RGSS.each(self._battle_hud, _block_1192)
Monogatari_Bhud = _reopen_class(Monogatari_Bhud, _base_Monogatari_Bhud)
_base_Monogatari_Bhud = globals().get('Monogatari_Bhud', RubyObject)

class Monogatari_Bhud(_base_Monogatari_Bhud):

    def can_refresh_turn_sprite_is(self):
        if _ruby_truthy(self._turn_sprite.visible() != g.game_temp.command_visible()):
            return True
        if _ruby_truthy(g.game_temp.refresh_turn_sprite()):
            return True
        return False

    def create_turn_sprite(self, viewport):
        if _ruby_truthy(not self.TURN_SPRITE_VISIBLE):
            return
        if _ruby_truthy(self._turn_sprite != None):
            return
        self._turn_sprite = Sprite()
        self._turn_sprite.bitmap = Cache.battle_hud(RubyString('Turn'))
        self._turn_sprite.viewport = viewport
        self._turn_sprite.z = self.HUD_Z + self.TURN_SPRITE_Z
        self._turn_sprite.visible = False
        self._turn_sprite_update_time = 5
        self._turn_sprite_blink = Array([0, 0])

    def dispose_turn_sprite(self):
        if _ruby_truthy(self._turn_sprite == None):
            return
        self._turn_sprite.dispose()
        self._turn_sprite = None

    def update_turn_sprite(self):
        if _ruby_truthy(self._turn_sprite == None):
            return
        if _ruby_truthy(self._turn_sprite_update_time > 0):
            self._turn_sprite_update_time -= 1
            return
        if _ruby_truthy(self.can_refresh_turn_sprite_is()):
            self.update_turn_visible()
        return self.update_turn_blink()

    def update_turn_visible(self):
        g.game_temp.refresh_turn_sprite = False
        self._turn_sprite.visible = g.game_temp.command_visible()
        battler_index = _rescue(lambda: BattleManager.current_index(), None)
        if _ruby_truthy(battler_index == None):
            battler_index = 0
        x = g.game_temp.hud_pos_real()[battler_index][0] + self.TURN_SPRITE_POSITION[0]
        y = g.game_temp.hud_pos_real()[battler_index][1] + self.TURN_SPRITE_POSITION[1]
        self._turn_sprite.x = x
        self._turn_sprite.y = y

    def update_turn_blink(self):
        if _ruby_truthy(not self.TURN_BLINK_EFFECT):
            return
        if _ruby_truthy(not self._turn_sprite.visible()):
            return
        self._turn_sprite_blink[0] += 1
        if self._turn_sprite_blink[0] in range(0, 30 + 1):
            self._turn_sprite_blink[1] += 3
        elif self._turn_sprite_blink[0] in range(31, 60 + 1):
            self._turn_sprite_blink[1] -= 3
        else:
            self._turn_sprite_blink = Array([0, 0])
        self._turn_sprite.opacity = 150 + self._turn_sprite_blink[1]
Monogatari_Bhud = _reopen_class(Monogatari_Bhud, _base_Monogatari_Bhud)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):
    include(lambda: MOG_BATTLE_HUD_EX)

    def __init__(self, actor=None, index=0, max_members=0, viewport=None):
        self.pre_cache()
        self.setup(actor, index, max_members)
        self.create_sprites(viewport)

    def setup(self, actor, index, max_members):
        self._actor = actor
        self._actor_index = index
        self._max_members = max_members
        self._actor.face_animation = Array([0, 0, 0])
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
        self._sprite_visible = True
        self._sprite_visitle_wait = 0
        self.setup_actor()
        return self.setup_position()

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
        self._at_number_refresh = True
        self._at_number2_refresh = True
        self._at_number_old = self.actor_at()
        self._at_number2_old = self.actor_max_at()
        self._at_old_meter = 0
        catb = _rescue(lambda: ATB.MAX_AP, None)
        if _ruby_truthy(catb != None):
            self._ccwinter_atb = True

    def terminate(self):
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            self._actor.atb = _rescue(lambda: 0, None)

    def actor_at(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return self._actor.at()
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._actor.atb()
        if _ruby_truthy(g.imported[RubyString('YSA-CATB')]):
            return self._actor.catb_value()
        if _ruby_truthy(self._ccwinter_atb != None):
            return self._actor.ap()
        return 0

    def actor_max_at(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return g.game_system.at_max()
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._actor.max_atb()
        if _ruby_truthy(g.imported[RubyString('YSA-CATB')]):
            return self._actor.max_atb()
        if _ruby_truthy(self._ccwinter_atb != None):
            return ATB.MAX_AP
        return 1

    def actor_cast(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return self._actor.at_cast()[1]
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._actor.atb()
        if _ruby_truthy(self._ccwinter_atb != None):
            _rescue(lambda: self._actor.chant_count(), 0)
        return 0

    def actor_max_cast(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return abs(self._actor.at_cast()[0].speed())
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._actor.max_atb()
        if _ruby_truthy(self._ccwinter_atb != None):
            _rescue(lambda: self._actor.max_chant_count(), 1)
        return 1

    def actor_cast_is(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            if _ruby_truthy(not self._actor.at_cast().empty_is()):
                return True
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            if _ruby_truthy(self._actor.cast_action_is()):
                return True
        if _ruby_truthy(self._ccwinter_atb):
            if _ruby_truthy(self._actor.chanting_is()):
                return True
        return False

    def create_sprites(self, viewport):
        self.dispose()
        if _ruby_truthy(self._actor == None):
            return
        self.create_layout(viewport)
        self.create_layout_2(viewport)
        self.create_name(viewport)
        self.create_face(viewport)
        self.create_hp_number(viewport)
        self.create_hp_number_max(viewport)
        self.create_hp_meter(viewport)
        self.create_hp_icon(viewport)
        self.create_hp_icon_ex(viewport)
        self.create_hp_icon_number(viewport)
        self.create_mp_number(viewport)
        self.create_mp_number_max(viewport)
        self.create_mp_meter(viewport)
        self.create_mp_icon(viewport)
        self.create_mp_icon_ex(viewport)
        self.create_mp_icon_number(viewport)
        self.create_tp_number(viewport)
        self.create_tp_number_max(viewport)
        self.create_tp_meter(viewport)
        self.create_tp_icon(viewport)
        self.create_tp_icon_ex(viewport)
        self.create_tp_icon_number(viewport)
        self.create_at_number(viewport)
        self.create_at_number_max(viewport)
        self.create_at_meter(viewport)
        self.create_level_number(viewport)
        self.create_states(viewport)
        return self.update()

    def sprite_visible_is(self):
        if _ruby_truthy(g.game_message.visible() and self.MESSAGE_WINDOW_FADE_HUD):
            return False
        if _ruby_truthy(not g.game_temp.battle_hud_visible()):
            return False
        return True

    def sprite_visible(self, sprite):
        if _ruby_truthy(self._sprite_visible):
            if not _ruby_truthy(self._sprite_visitle_wait > 0):
                sprite.opacity += 5
        else:
            sprite.opacity -= 10
            self._sprite_visitle_wait = 5
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def setup_position(self):
        sprite_width = (Graphics.width() - 64) / 4
        sprite_center = sprite_width / 2
        if _ruby_truthy(len(g.game_party.battle_members()) > 4):
            members = len(g.game_party.battle_members()) - 4
            fx = 32 * members
        else:
            fx = 0
        space_x = self.MEMBERS_SPACE[0] - fx
        space_y = self.MEMBERS_SPACE[1]
        center = Graphics.width() / 2
        members_space = (Graphics.width() + space_x) / self._max_members
        members_space2 = members_space * self._actor_index
        members_space3 = members_space / 2 * (self._max_members - 1)
        members_space_y = space_y * self._actor_index
        x = self.HUD_POSITION[0] - sprite_center + center + members_space2 - members_space3
        screen_resize_y = 0
        if _ruby_truthy(Graphics.height() > 416):
            screen_resize_y = Graphics.height() - 416
        y = self.HUD_POSITION[1] + members_space_y + screen_resize_y
        self._hud_position = Array([x, y])
        if _ruby_truthy(g.game_temp.hud_pos_real()[self._actor_index] == None):
            _aset(g.game_temp.hud_pos_real(), self._actor_index, Array([]))
        _aset(g.game_temp.hud_pos_real(), self._actor_index, Array([x, y]))
        x2 = x + sprite_center
        if _ruby_truthy(g.game_temp.hud_pos()[self._actor_index] == None):
            _aset(g.game_temp.hud_pos(), self._actor_index, Array([]))
        _aset(g.game_temp.hud_pos(), self._actor_index, Array([x2, y]))
        if _ruby_truthy(self.FIXED_HUD_POSITION[self._actor_index] != None):
            self._hud_position = Array([self.FIXED_HUD_POSITION[self._actor_index][0], self.FIXED_HUD_POSITION[self._actor_index][1]])
            _aset(g.game_temp.hud_pos_real(), self._actor_index, Array([self._hud_position[0], self._hud_position[1]]))
            if _ruby_truthy(g.game_temp.hud_pos()[self._actor_index] == None):
                _aset(g.game_temp.hud_pos(), self._actor_index, Array([]))
            return _aset(g.game_temp.hud_pos(), self._actor_index, Array([Graphics.width() / 2, Graphics.height() / 2 + 96]))
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('cache_bhud_sprites')

    def cache_battle_hud(self):
        if _ruby_truthy(self._cache_bhud_sprites == None):
            return self.execute_cache_bhud_sprites()

    def execute_cache_bhud_sprites(self):
        self._cache_bhud_sprites = Array([])
        windows = Array([RubyString('Layout_Command'), RubyString('Layout_Party'), RubyString('Layout_Help'), RubyString('Layout_Target_Actor'), RubyString('Layout_Target_Enemy'), RubyString('Layout_Skill'), RubyString('Layout_Item')])
        for s in windows:
            pass
        sprites = Array([RubyString('Layout'), RubyString('Layout_2'), RubyString('MP_Number'), RubyString('Max_MP_Number'), RubyString('MP_Icon'), RubyString('MP_Icon_EX'), RubyString('MP_Icon_Number'), RubyString('TP_Number'), RubyString('Max_TP_Number'), RubyString('TP_Icon'), RubyString('TP_Icon_EX'), RubyString('TP_Icon_Number'), RubyString('AT_Number'), RubyString('Max_AT_Number'), RubyString('AT_Icon'), RubyString('AT_Icon_EX'), RubyString('AT_Icon_Number'), RubyString('LV_Number'), RubyString('Turn'), RubyString('Iconset')])
        for s in sprites:
            pass
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    mog_monogatari_bhud_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

    def __init__(self):
        g.game_temp.cache_battle_hud()
        self.mog_monogatari_bhud_initialize()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def pre_cache(self):
        g.game_temp.cache_battle_hud()
        self._force_hide = False
        self._force_hide_time = 0
        self._fade_hud = False
        self._fade_hud_gold = False
        self._fade_hud_equip = False
        self._layout_image = Cache.battle_hud(RubyString('Layout'))
        self._layout_cw = self._layout_image.width()
        self._layout_ch = self._layout_image.height()
        self._layout2_image = _rescue(lambda: Cache.battle_hud(RubyString('Layout_2')), None)
        if _ruby_truthy(self._layout2_image != None):
            self._layout2_cw = self._layout2_image.width()
        if _ruby_truthy(self._layout2_image != None):
            self._layout2_ch = self._layout2_image.height()
        if _ruby_truthy(self._layout2_cw == None):
            self._layout2_cw = 0
        if _ruby_truthy(self.HP_NUMBER_VISIBLE):
            self._hp_number_image = Cache.battle_hud(RubyString('HP_Number'))
            self._hp_number_cw = self._hp_number_image.width() / 10
            if _ruby_truthy(self.HP_NUMBER_LOW_COLOR):
                self._hp_number_ch = self._hp_number_image.height() / 2
            else:
                self._hp_number_ch = self._hp_number_image.height()
            self._hp_wave_number = self.HP_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._hp_wave_number):
                self._hp_number_ch += self._hp_number_ch / 2
        if _ruby_truthy(self.HP_NUMBER_MAX_VISIBLE):
            self._hp_number2_image = Cache.battle_hud(RubyString('Max_HP_Number'))
            self._hp_number2_cw = self._hp_number2_image.width() / 10
            self._hp_number2_ch = self._hp_number2_image.height()
        if _ruby_truthy(self.HP_METER_VISIBLE):
            self._hp_meter_image = Cache.battle_hud(RubyString('HP_Meter'))
            if _ruby_truthy(self.HP_METER_GRADIENT_ANIMATION):
                self._hp_meter_cw = self._hp_meter_image.width() / 3
            else:
                self._hp_meter_cw = self._hp_meter_image.width()
            if _ruby_truthy(self.HP_METER_REDUCTION_ANIMATION):
                self._hp_meter_ch = self._hp_meter_image.height() / 2
            else:
                self._hp_meter_ch = self._hp_meter_image.height()
        if _ruby_truthy(self.HP_ICON_VISIBLE):
            self._hp_icon_image = Cache.battle_hud(RubyString('HP_Icon'))
            self._hp_icon_cw = self._hp_icon_image.width() / 2
            self._hp_icon_ch = self._hp_icon_image.height()
        if _ruby_truthy(self.HP_ICON_EX_VISIBLE):
            self._hp_icon2_image = Cache.battle_hud(RubyString('HP_Icon_EX'))
            self._hp_icon2_cw = self._hp_icon2_image.width()
            self._hp_icon2_ch = self._hp_icon2_image.height()
        if _ruby_truthy(self.HP_ICON_NUMBER_VISIBLE):
            self._hp_icon_number_image = Cache.battle_hud(RubyString('HP_Icon_Number'))
            self._hp_icon_number_cw = self._hp_icon_number_image.width() / 10
            self._hp_icon_number_ch = self._hp_icon_number_image.height()
        if _ruby_truthy(self.MP_NUMBER_VISIBLE):
            self._mp_number_image = Cache.battle_hud(RubyString('MP_Number'))
            self._mp_number_cw = self._mp_number_image.width() / 10
            if _ruby_truthy(self.MP_NUMBER_LOW_COLOR):
                self._mp_number_ch = self._mp_number_image.height() / 2
            else:
                self._mp_number_ch = self._mp_number_image.height()
            self._mp_wave_number = self.MP_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._mp_wave_number):
                self._mp_number_ch += self._mp_number_ch / 2
        if _ruby_truthy(self.MP_NUMBER_MAX_VISIBLE):
            self._mp_number2_image = Cache.battle_hud(RubyString('Max_MP_Number'))
            self._mp_number2_cw = self._mp_number2_image.width() / 10
            self._mp_number2_ch = self._mp_number2_image.height()
        if _ruby_truthy(self.MP_METER_VISIBLE):
            self._mp_meter_image = Cache.battle_hud(RubyString('MP_Meter'))
            if _ruby_truthy(self.MP_METER_GRADIENT_ANIMATION):
                self._mp_meter_cw = self._mp_meter_image.width() / 3
            else:
                self._mp_meter_cw = self._mp_meter_image.width()
            if _ruby_truthy(self.MP_METER_REDUCTION_ANIMATION):
                self._mp_meter_ch = self._mp_meter_image.height() / 2
            else:
                self._mp_meter_ch = self._mp_meter_image.height()
        if _ruby_truthy(self.MP_ICON_VISIBLE):
            self._mp_icon_image = Cache.battle_hud(RubyString('MP_Icon'))
            self._mp_icon_cw = self._mp_icon_image.width() / 2
            self._mp_icon_ch = self._mp_icon_image.height()
        if _ruby_truthy(self.MP_ICON_EX_VISIBLE):
            self._mp_icon2_image = Cache.battle_hud(RubyString('MP_Icon_EX'))
            self._mp_icon2_cw = self._mp_icon2_image.width()
            self._mp_icon2_ch = self._mp_icon2_image.height()
        if _ruby_truthy(self.MP_ICON_NUMBER_VISIBLE):
            self._mp_icon_number_image = Cache.battle_hud(RubyString('MP_Icon_Number'))
            self._mp_icon_number_cw = self._mp_icon_number_image.width() / 10
            self._mp_icon_number_ch = self._mp_icon_number_image.height()
        if _ruby_truthy(self.TP_NUMBER_VISIBLE):
            self._tp_number_image = Cache.battle_hud(RubyString('TP_Number'))
            self._tp_number_cw = self._tp_number_image.width() / 10
            if _ruby_truthy(self.TP_NUMBER_LOW_COLOR):
                self._tp_number_ch = self._tp_number_image.height() / 2
            else:
                self._tp_number_ch = self._tp_number_image.height()
            self._tp_wave_number = self.TP_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._tp_wave_number):
                self._tp_number_ch += self._tp_number_ch / 2
        if _ruby_truthy(self.TP_NUMBER_MAX_VISIBLE):
            self._tp_number2_image = Cache.battle_hud(RubyString('Max_TP_Number'))
            self._tp_number2_cw = self._tp_number2_image.width() / 10
            self._tp_number2_ch = self._tp_number2_image.height()
        if _ruby_truthy(self.TP_METER_VISIBLE):
            self._tp_meter_image = Cache.battle_hud(RubyString('TP_Meter'))
            if _ruby_truthy(self.TP_METER_GRADIENT_ANIMATION):
                self._tp_meter_cw = self._tp_meter_image.width() / 3
            else:
                self._tp_meter_cw = self._tp_meter_image.width()
            if _ruby_truthy(self.TP_METER_REDUCTION_ANIMATION):
                self._tp_meter_ch = self._tp_meter_image.height() / 2
            else:
                self._tp_meter_ch = self._tp_meter_image.height()
        if _ruby_truthy(self.TP_ICON_VISIBLE):
            self._tp_icon_image = Cache.battle_hud(RubyString('TP_Icon'))
            self._tp_icon_cw = self._tp_icon_image.width() / 2
            self._tp_icon_ch = self._tp_icon_image.height()
        if _ruby_truthy(self.TP_ICON_EX_VISIBLE):
            self._tp_icon2_image = Cache.battle_hud(RubyString('TP_Icon_EX'))
            self._tp_icon2_cw = self._tp_icon2_image.width()
            self._tp_icon2_ch = self._tp_icon2_image.height()
        if _ruby_truthy(self.TP_ICON_NUMBER_VISIBLE):
            self._tp_icon_number_image = Cache.battle_hud(RubyString('TP_Icon_Number'))
            self._tp_icon_number_cw = self._tp_icon_number_image.width() / 10
            self._tp_icon_number_ch = self._tp_icon_number_image.height()
        if _ruby_truthy(self.AT_NUMBER_VISIBLE):
            self._at_number_image = Cache.battle_hud(RubyString('AT_Number'))
            self._at_number_cw = self._at_number_image.width() / 10
            self._at_number_ch = self._at_number_image.height()
            self._at_wave_number = self.AT_NUMBER_WAVE_ALIGN_EFFECT
            if _ruby_truthy(self._at_wave_number):
                self._at_number_ch += self._at_number_ch / 2
        if _ruby_truthy(self.AT_NUMBER_MAX_VISIBLE):
            self._at_number2_image = Cache.battle_hud(RubyString('Max_AT_Number'))
            self._at_number2_cw = self._at_number2_image.width() / 10
            self._at_number2_ch = self._at_number2_image.height()
        if _ruby_truthy(self.AT_METER_VISIBLE):
            self._at_meter_image = Cache.battle_hud(RubyString('AT_Meter'))
            if _ruby_truthy(self.AT_METER_GRADIENT_ANIMATION):
                self._at_meter_cw = self._at_meter_image.width() / 3
            else:
                self._at_meter_cw = self._at_meter_image.width()
            self._at_meter_ch = self._at_meter_image.height() / 3
        if _ruby_truthy(self.LEVEL_NUMBER_VISIBLE):
            self._lv_number_image = Cache.battle_hud(RubyString('LV_Number'))
            self._lv_number_cw = self._lv_number_image.width() / 10
            self._lv_number_ch = self._lv_number_image.height()
        if _ruby_truthy(self.STATES_VISIBLE or EQUIPMENT_VISIBLE):
            self._icon_image = Cache.system(RubyString('Iconset'))

    def check_icon_image(self):
        if _ruby_truthy(self._icon_image == None or self._icon_image.disposed_is()):
            self._icon_image = Cache.system(RubyString('Iconset'))
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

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
            actor_value = self.actor_at()
        if _ruby_truthy(type == 7):
            actor_value = self.actor_max_at()
        if _ruby_truthy(value < actor_value):
            value += self.number_refresh_speed(actor_value, value)
            if _ruby_truthy(value >= actor_value):
                value = actor_value
            return self.refresh_sprite_number(type, value)
        elif _ruby_truthy(value > actor_value):
            value -= self.number_refresh_speed(actor_value, value)
            if _ruby_truthy(value <= actor_value):
                value = actor_value
            return self.refresh_sprite_number(type, value)
        elif True:
            pass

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
        elif _ruby_truthy(type == 6):
            self._at_number_old = self.actor_at()
            self._at_number_refresh = True
        elif _ruby_truthy(type == 7):
            self._at_number2_old = self.actor_max_at()
            self._at_number2_refresh = True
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
            self._at_number_refresh = True
        if _ruby_truthy(type == 6):
            self._at_number_old = value
        if _ruby_truthy(type == 7):
            self._at_number2_refresh = True
        if _ruby_truthy(type == 7):
            self._at_number2_old = value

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
        elif _ruby_truthy(type == 6 and self.AT_NUMBER_PERCENTAGE):
            value_max = self.actor_max_at()
            value = float(value) / float(value_max) * 100
        elif _ruby_truthy(type == 7 and self.AT_NUMBER_PERCENTAGE):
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
                self._hp_number.x = self._hud_position[0] + self.HP_NUMBER_POSITION[0]
            elif self.HP_NUMBER_ALIGN_TYPE == 1:
                self._hp_number.x = self._hud_position[0] + self.HP_NUMBER_POSITION[0] - cx / 2
            elif self.HP_NUMBER_ALIGN_TYPE == 2:
                self._hp_number.x = self._hud_position[0] + self.HP_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 1):
            if self.MP_NUMBER_ALIGN_TYPE == 0:
                self._mp_number.x = self._hud_position[0] + self.MP_NUMBER_POSITION[0]
            elif self.MP_NUMBER_ALIGN_TYPE == 1:
                self._mp_number.x = self._hud_position[0] + self.MP_NUMBER_POSITION[0] - cx / 2
            elif self.MP_NUMBER_ALIGN_TYPE == 2:
                self._mp_number.x = self._hud_position[0] + self.MP_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 2):
            if self.TP_NUMBER_ALIGN_TYPE == 0:
                self._tp_number.x = self._hud_position[0] + self.TP_NUMBER_POSITION[0]
            elif self.TP_NUMBER_ALIGN_TYPE == 1:
                self._tp_number.x = self._hud_position[0] + self.TP_NUMBER_POSITION[0] - cx / 2
            elif self.TP_NUMBER_ALIGN_TYPE == 2:
                self._tp_number.x = self._hud_position[0] + self.TP_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 3):
            if self.HP_NUMBER_ALIGN_TYPE == 0:
                self._hp_number2.x = self._hud_position[0] + self.HP_NUMBER_MAX_POSITION[0]
            elif self.HP_NUMBER_ALIGN_TYPE == 1:
                self._hp_number2.x = self._hud_position[0] + self.HP_NUMBER_MAX_POSITION[0] - cx / 2
            elif self.HP_NUMBER_ALIGN_TYPE == 2:
                self._hp_number2.x = self._hud_position[0] + self.HP_NUMBER_MAX_POSITION[0] - cx
        elif _ruby_truthy(type == 4):
            if self.MP_NUMBER_ALIGN_TYPE == 0:
                self._mp_number2.x = self._hud_position[0] + self.MP_NUMBER_MAX_POSITION[0]
            elif self.MP_NUMBER_ALIGN_TYPE == 1:
                self._mp_number2.x = self._hud_position[0] + self.MP_NUMBER_MAX_POSITION[0] - cx / 2
            elif self.MP_NUMBER_ALIGN_TYPE == 2:
                self._mp_number2.x = self._hud_position[0] + self.MP_NUMBER_MAX_POSITION[0] - cx
        elif _ruby_truthy(type == 5):
            if self.TP_NUMBER_ALIGN_TYPE == 0:
                self._tp_number2.x = self._hud_position[0] + self.TP_NUMBER_MAX_POSITION[0]
            elif self.TP_NUMBER_ALIGN_TYPE == 1:
                self._tp_number2.x = self._hud_position[0] + self.TP_NUMBER_MAX_POSITION[0] - cx / 2
            elif self.TP_NUMBER_ALIGN_TYPE == 2:
                self._tp_number2.x = self._hud_position[0] + self.TP_NUMBER_MAX_POSITION[0] - cx
        elif _ruby_truthy(type == 6):
            if self.MP_NUMBER_ALIGN_TYPE == 0:
                self._at_number.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0]
            elif self.MP_NUMBER_ALIGN_TYPE == 1:
                self._at_number.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0] - cx / 2
            elif self.MP_NUMBER_ALIGN_TYPE == 2:
                self._at_number.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0] - cx
        elif _ruby_truthy(type == 7):
            if self.AT_NUMBER_ALIGN_TYPE == 0:
                self._at_number2.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0]
            elif self.AT_NUMBER_ALIGN_TYPE == 1:
                self._at_number2.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0] - cx / 2
            elif self.AT_NUMBER_ALIGN_TYPE == 2:
                self._at_number2.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0] - cx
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
            self._at_number_refresh = False
        if _ruby_truthy(type == 7):
            self._at_number2_refresh = False

    def icon_limit(self, value, value_max):
        n1 = value / value_max
        n2 = value - n1 * value_max
        if _ruby_truthy(n2 == 0 and value > 0):
            n2 = value_max
        return n2
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_layout(self, viewport):
        self._layout = Sprite()
        self._layout.bitmap = self._layout_image
        self._layout.z = self.HUD_Z
        self._layout.x = self._hud_position[0]
        self._layout.y = self._hud_position[1]
        self._layout.opacity = 0
        self._layout.viewport = viewport

    def update_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        return self.sprite_visible(self._layout)

    def create_layout_2(self, viewport):
        if _ruby_truthy(not self.SECOND_LAYOUT):
            return
        self._layout2 = Sprite()
        self._layout2.bitmap = self._layout2_image
        self._layout2.z = self.HUD_Z + self.SECOND_LAYOUT_Z
        self._layout2.x = self._hud_position[0] + self.SECOND_LAYOUT_POSITION[0]
        self._layout2.y = self._hud_position[1] + self.SECOND_LAYOUT_POSITION[1]
        self._layout2.opacity = 0
        self._layout2.viewport = viewport

    def update_layout_2(self):
        if _ruby_truthy(self._layout2 == None):
            return
        return self.sprite_visible(self._layout2)
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_name(self, viewport):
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
        self._name.x = self._hud_position[0] + self.NAME_POSITION[0]
        self._name.y = self._hud_position[1] + self.NAME_POSITION[1]
        self._name.viewport = viewport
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
        return self.sprite_visible(self._name)
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_hp_number(self, viewport):
        if _ruby_truthy(not self.HP_NUMBER_VISIBLE):
            return
        self._hp_number = Sprite()
        self._hp_number.bitmap = Bitmap(self._hp_number_cw * 6, self._hp_number_ch)
        self._hp_number.z = self.HUD_Z + self.HP_NUMBER_Z
        self._hp_number.x = self._hud_position[0] + self.HP_NUMBER_POSITION[0]
        self._hp_number.y = self._hud_position[1] + self.HP_NUMBER_POSITION[1]
        self._hp_number.viewport = viewport
        self._hp_number.opacity = 0

    def create_hp_number_max(self, viewport):
        if _ruby_truthy(not self.HP_NUMBER_MAX_VISIBLE):
            return
        self._hp_number2 = Sprite()
        self._hp_number2.bitmap = Bitmap(self._hp_number2_cw * 6, self._hp_number2_ch)
        self._hp_number2.z = self.HUD_Z + self.HP_NUMBER_Z
        self._hp_number2.x = self._hud_position[0] + self.HP_NUMBER_MAX_POSITION[0]
        self._hp_number2.y = self._hud_position[1] + self.HP_NUMBER_MAX_POSITION[1]
        self._hp_number2.viewport = viewport
        self._hp_number2.opacity = 0

    def create_hp_meter(self, viewport):
        if _ruby_truthy(not self.HP_METER_VISIBLE):
            return
        self._hp_flow_max = self._hp_meter_cw * 2
        self._hp_flow = rand(self._hp_flow_max)
        self._hp_meter = Sprite()
        self._hp_meter.bitmap = Bitmap(self._hp_meter_cw, self._hp_meter_ch)
        self._hp_meter.z = self.HUD_Z + self.HP_METER_Z
        self._hp_meter.x = self._hud_position[0] + self.HP_METER_POSITION[0]
        self._hp_meter.y = self._hud_position[1] + self.HP_METER_POSITION[1]
        self._hp_meter.angle = self.HP_METER_ANGLE
        self._hp_meter.mirror = self.HP_METER_MIRROR_EFFECT
        self._hp_meter.viewport = viewport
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
        self._hp_flow += 2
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

    def create_hp_icon(self, viewport):
        if _ruby_truthy(not self.HP_ICON_VISIBLE):
            return
        self._hp_icon = Sprite()
        icon_width = self._hp_icon_col_max * (self._hp_icon_cw + abs(self.HP_ICON_SPACE[0]))
        icon_height = self._hp_icon_row_max * (self._hp_icon_ch + abs(self.HP_ICON_SPACE[1]))
        self._hp_icon.bitmap = Bitmap(icon_width, icon_height)
        self._hp_icon.z = self.HUD_Z + self.HP_ICON_Z
        self._hp_icon.x = self._hud_position[0] + self.HP_ICON_POSITION[0]
        self._hp_icon.y = self._hud_position[1] + self.HP_ICON_POSITION[1]
        self._hp_icon.viewport = viewport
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

    def create_hp_icon_ex(self, viewport):
        if _ruby_truthy(not self.HP_ICON_EX_VISIBLE):
            return
        self._hp_icon3_anime_phase = 0
        self._hp_icon3 = Sprite()
        self._hp_icon3.bitmap = Bitmap(self._hp_icon2_cw, self._hp_icon2_ch)
        self._hp_icon3.ox = self._hp_icon3.bitmap().width() / 2
        self._hp_icon3.oy = self._hp_icon3.bitmap().height() / 2
        self._hp_icon3.z = self.HUD_Z + self.HP_ICON_Z + 2
        self._hp_icon3_org = Array([self._hud_position[0] + self.HP_ICON_POSITION[0] + self.HP_ICON_EX_POSITION[0] + self._hp_icon3.ox(), self._hud_position[1] + self.HP_ICON_POSITION[1] + self.HP_ICON_EX_POSITION[1] + self._hp_icon3.oy()])
        self._hp_icon3.x = self._hp_icon3_org[0]
        self._hp_icon3.y = self._hp_icon3_org[1]
        self._hp_icon3.viewport = viewport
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

    def create_hp_icon_number(self, viewport):
        if _ruby_truthy(not self.HP_ICON_NUMBER_VISIBLE):
            return
        self._hp_icon_number_old = Array([-1, -1])
        self._hp_icon_number = Sprite()
        self._hp_icon_number.bitmap = Bitmap(self._hp_icon_number_cw * 4, self._hp_icon_number_ch)
        self._hp_icon_number.z = self.HUD_Z + self.HP_ICON_NUMBER_Z
        self._hp_icon_number.x = self._hud_position[0] + self.HP_ICON_NUMBER_POSITION[0]
        self._hp_icon_number.y = self._hud_position[1] + self.HP_ICON_NUMBER_POSITION[1]
        self._hp_icon_number.viewport = viewport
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
            self._hp_icon_number.x = self._hud_position[0] + self.HP_ICON_NUMBER_POSITION[0]
        elif self.HP_ICON_NUMBER_ALIGN_TYPE == 1:
            self._hp_icon_number.x = self._hud_position[0] + self.HP_ICON_NUMBER_POSITION[0] - cx / 2
        elif self.HP_ICON_NUMBER_ALIGN_TYPE == 2:
            self._hp_icon_number.x = self._hud_position[0] + self.HP_ICON_NUMBER_POSITION[0] - cx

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
            self.sprite_visible(self._hp_number)
            if _ruby_truthy(self._hp_number_refresh):
                self.refresh_number(0, self._hp_number_old, self._hp_number, self._hp_number_image, self._hp_number_cw, self._hp_number_ch, self._hp_wave_number)
        if _ruby_truthy(self._hp_number2 != None):
            if _ruby_truthy(self.HP_NUMBER_ANIMATION):
                self.update_number(3, self._hp_number2_old)
            elif _ruby_truthy(self._hp_number2_old != self._actor.mhp()):
                self.update_number_fix(3)
            if _ruby_truthy(self._hp_number2_refresh):
                self.refresh_number(3, self._hp_number2_old, self._hp_number2, self._hp_number2_image, self._hp_number2_cw, self._hp_number2_ch, self._hp_wave_number)
            self.sprite_visible(self._hp_number2)
        if _ruby_truthy(self._hp_meter != None):
            self.sprite_visible(self._hp_meter)
            self.update_flow_hp()
        if _ruby_truthy(self._hp_icon != None):
            self.sprite_visible(self._hp_icon)
            if _ruby_truthy(self._hp_icon_old != self._actor.hp()):
                self.refresh_hp_icon()
        if _ruby_truthy(self._hp_icon3 != None):
            self.sprite_visible(self._hp_icon3)
            self.update_icon_hp_ex_anime()
        if _ruby_truthy(self._hp_icon_number != None):
            self.sprite_visible(self._hp_icon_number)
            if _ruby_truthy(self.can_refresh_icon_number_hp_is()):
                return self.refresh_icon_number_hp()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_mp_number(self, viewport):
        if _ruby_truthy(not self.MP_NUMBER_VISIBLE):
            return
        self._mp_number = Sprite()
        self._mp_number.bitmap = Bitmap(self._mp_number_cw * 6, self._mp_number_ch)
        self._mp_number.z = self.HUD_Z + self.MP_NUMBER_Z
        self._mp_number.x = self._hud_position[0] + self.MP_NUMBER_POSITION[0]
        self._mp_number.y = self._hud_position[1] + self.MP_NUMBER_POSITION[1]
        self._mp_number.viewport = viewport
        self._mp_number.opacity = 0

    def create_mp_number_max(self, viewport):
        if _ruby_truthy(not self.MP_NUMBER_MAX_VISIBLE):
            return
        self._mp_number2 = Sprite()
        self._mp_number2.bitmap = Bitmap(self._mp_number2_cw * 6, self._mp_number2_ch)
        self._mp_number2.z = self.HUD_Z + self.MP_NUMBER_Z
        self._mp_number2.x = self._hud_position[0] + self.MP_NUMBER_MAX_POSITION[0]
        self._mp_number2.y = self._hud_position[1] + self.MP_NUMBER_MAX_POSITION[1]
        self._mp_number2.viewport = viewport
        self._mp_number2.opacity = 0

    def create_mp_meter(self, viewport):
        if _ruby_truthy(not self.MP_METER_VISIBLE):
            return
        self._mp_flow_max = self._mp_meter_cw * 2
        self._mp_flow = rand(self._mp_flow_max)
        self._mp_meter = Sprite()
        self._mp_meter.bitmap = Bitmap(self._mp_meter_cw, self._mp_meter_ch)
        self._mp_meter.z = self.HUD_Z + self.MP_METER_Z
        self._mp_meter.x = self._hud_position[0] + self.MP_METER_POSITION[0]
        self._mp_meter.y = self._hud_position[1] + self.MP_METER_POSITION[1]
        self._mp_meter.angle = self.MP_METER_ANGLE
        self._mp_meter.mirror = self.MP_METER_MIRROR_EFFECT
        self._mp_meter.viewport = viewport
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
        self._mp_flow += 2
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

    def create_mp_icon(self, viewport):
        if _ruby_truthy(not self.MP_ICON_VISIBLE):
            return
        self._mp_icon = Sprite()
        icon_width = self._mp_icon_col_max * (self._mp_icon_cw + abs(self.MP_ICON_SPACE[0]))
        icon_height = self._mp_icon_row_max * (self._mp_icon_ch + abs(self.MP_ICON_SPACE[1]))
        self._mp_icon.bitmap = Bitmap(icon_width, icon_height)
        self._mp_icon.z = self.HUD_Z + self.MP_ICON_Z
        self._mp_icon.x = self._hud_position[0] + self.MP_ICON_POSITION[0]
        self._mp_icon.y = self._hud_position[1] + self.MP_ICON_POSITION[1]
        self._mp_icon.viewport = viewport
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

    def create_mp_icon_ex(self, viewport):
        if _ruby_truthy(not self.MP_ICON_EX_VISIBLE):
            return
        self._mp_icon3_anime_phase = 0
        self._mp_icon3 = Sprite()
        self._mp_icon3.bitmap = Bitmap(self._mp_icon2_cw, self._mp_icon2_ch)
        self._mp_icon3.ox = self._mp_icon3.bitmap().width() / 2
        self._mp_icon3.oy = self._mp_icon3.bitmap().height() / 2
        self._mp_icon3.z = self.HUD_Z + self.MP_ICON_Z + 2
        self._mp_icon3_org = Array([self._hud_position[0] + self.MP_ICON_POSITION[0] + self.MP_ICON_EX_POSITION[0] + self._mp_icon3.ox(), self._hud_position[1] + self.MP_ICON_POSITION[1] + self.MP_ICON_EX_POSITION[1] + self._mp_icon3.oy()])
        self._mp_icon3.x = self._mp_icon3_org[0]
        self._mp_icon3.y = self._mp_icon3_org[1]
        self._mp_icon3.viewport = viewport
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

    def create_mp_icon_number(self, viewport):
        if _ruby_truthy(not self.MP_ICON_NUMBER_VISIBLE):
            return
        self._mp_icon_number_old = Array([-1, -1])
        self._mp_icon_number = Sprite()
        self._mp_icon_number.bitmap = Bitmap(self._mp_icon_number_cw * 4, self._mp_icon_number_ch)
        self._mp_icon_number.z = self.HUD_Z + self.MP_ICON_NUMBER_Z
        self._mp_icon_number.x = self._hud_position[0] + self.MP_ICON_NUMBER_POSITION[0]
        self._mp_icon_number.y = self._hud_position[1] + self.MP_ICON_NUMBER_POSITION[1]
        self._mp_icon_number.viewport = viewport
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
            self._mp_icon_number.x = self._hud_position[0] + self.MP_ICON_NUMBER_POSITION[0]
        elif self.MP_ICON_NUMBER_ALIGN_TYPE == 1:
            self._mp_icon_number.x = self._hud_position[0] + self.MP_ICON_NUMBER_POSITION[0] - cx / 2
        elif self.MP_ICON_NUMBER_ALIGN_TYPE == 2:
            self._mp_icon_number.x = self._hud_position[0] + self.MP_ICON_NUMBER_POSITION[0] - cx

    def can_refresh_icon_number_mp_is(self):
        if _ruby_truthy(self._mp_icon_number_old[0] != self._actor.mp()):
            return True
        if _ruby_truthy(self._mp_icon_number_old[1] != self._actor.mmp()):
            return True
        return False

    def update_mp(self):
        if _ruby_truthy(self._mp_number != None):
            self.sprite_visible(self._mp_number)
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(1, self._mp_number_old)
            elif _ruby_truthy(self._mp_number_old != self._actor.mp()):
                self.update_number_fix(1)
            if _ruby_truthy(self._mp_number_refresh):
                self.refresh_number(1, self._mp_number_old, self._mp_number, self._mp_number_image, self._mp_number_cw, self._mp_number_ch, self._mp_wave_number)
        if _ruby_truthy(self._mp_number2 != None):
            self.sprite_visible(self._mp_number2)
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(4, self._mp_number2_old)
            elif _ruby_truthy(self._mp_number2_old != self._actor.mmp()):
                self.update_number_fix(4)
            if _ruby_truthy(self._mp_number2_refresh):
                self.refresh_number(4, self._mp_number2_old, self._mp_number2, self._mp_number2_image, self._mp_number2_cw, self._mp_number2_ch, self._mp_wave_number)
        if _ruby_truthy(self._mp_meter != None):
            self.sprite_visible(self._mp_meter)
            self.update_flow_mp()
        if _ruby_truthy(self._mp_icon != None):
            self.sprite_visible(self._mp_icon)
            if _ruby_truthy(self._mp_icon_old != self._actor.mp()):
                self.refresh_mp_icon()
        if _ruby_truthy(self._mp_icon3 != None):
            self.sprite_visible(self._mp_icon3)
            self.update_icon_mp_ex_anime()
        if _ruby_truthy(self._mp_icon_number != None):
            self.sprite_visible(self._mp_icon_number)
            if _ruby_truthy(self.can_refresh_icon_number_mp_is()):
                return self.refresh_icon_number_mp()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_tp_number(self, viewport):
        if _ruby_truthy(not self.TP_NUMBER_VISIBLE):
            return
        self._tp_number = Sprite()
        self._tp_number.bitmap = Bitmap(self._tp_number_cw * 3, self._tp_number_ch)
        self._tp_number.z = self.HUD_Z + self.TP_NUMBER_Z
        self._tp_number.x = self._hud_position[0] + self.TP_NUMBER_POSITION[0]
        self._tp_number.y = self._hud_position[1] + self.TP_NUMBER_POSITION[1]
        self._tp_number.viewport = viewport
        self._tp_number.opacity = 0

    def create_tp_number_max(self, viewport):
        if _ruby_truthy(not self.TP_NUMBER_MAX_VISIBLE):
            return
        self._tp_number2 = Sprite()
        self._tp_number2.bitmap = Bitmap(self._tp_number2_cw * 3, self._tp_number2_ch)
        self._tp_number2.z = self.HUD_Z + self.TP_NUMBER_Z
        self._tp_number2.x = self._hud_position[0] + self.TP_NUMBER_MAX_POSITION[0]
        self._tp_number2.y = self._hud_position[1] + self.TP_NUMBER_MAX_POSITION[1]
        self._tp_number2.viewport = viewport
        self._tp_number2.opacity = 0

    def create_tp_meter(self, viewport):
        if _ruby_truthy(not self.TP_METER_VISIBLE):
            return
        self._tp_flow_max = self._tp_meter_cw * 2
        self._tp_flow = rand(self._tp_flow_max)
        self._tp_meter = Sprite()
        self._tp_meter.bitmap = Bitmap(self._tp_meter_cw, self._tp_meter_ch)
        self._tp_meter.z = self.HUD_Z + self.TP_METER_Z
        self._tp_meter.x = self._hud_position[0] + self.TP_METER_POSITION[0]
        self._tp_meter.y = self._hud_position[1] + self.TP_METER_POSITION[1]
        self._tp_meter.angle = self.TP_METER_ANGLE
        self._tp_meter.mirror = self.TP_METER_MIRROR_EFFECT
        self._tp_meter.viewport = viewport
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
        self._tp_flow += 2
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

    def create_tp_icon(self, viewport):
        if _ruby_truthy(not self.TP_ICON_VISIBLE):
            return
        self._tp_icon = Sprite()
        icon_width = self._tp_icon_col_max * (self._tp_icon_cw + abs(self.TP_ICON_SPACE[0]))
        icon_height = self._tp_icon_row_max * (self._tp_icon_ch + abs(self.TP_ICON_SPACE[1]))
        self._tp_icon.bitmap = Bitmap(icon_width, icon_height)
        self._tp_icon.z = self.HUD_Z + self.TP_ICON_Z
        self._tp_icon.x = self._hud_position[0] + self.TP_ICON_POSITION[0]
        self._tp_icon.y = self._hud_position[1] + self.TP_ICON_POSITION[1]
        self._tp_icon.viewport = viewport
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

    def create_tp_icon_ex(self, viewport):
        if _ruby_truthy(not self.TP_ICON_EX_VISIBLE):
            return
        self._tp_icon3_anime_phase = 0
        self._tp_icon3 = Sprite()
        self._tp_icon3.bitmap = Bitmap(self._tp_icon2_cw, self._tp_icon2_ch)
        self._tp_icon3.ox = self._tp_icon3.bitmap().width() / 2
        self._tp_icon3.oy = self._tp_icon3.bitmap().height() / 2
        self._tp_icon3.z = self.HUD_Z + self.TP_ICON_Z + 2
        self._tp_icon3_org = Array([self._hud_position[0] + self.TP_ICON_POSITION[0] + self.TP_ICON_EX_POSITION[0] + self._tp_icon3.ox(), self._hud_position[1] + self.TP_ICON_POSITION[1] + self.TP_ICON_EX_POSITION[1] + self._tp_icon3.oy()])
        self._tp_icon3.x = self._tp_icon3_org[0]
        self._tp_icon3.y = self._tp_icon3_org[1]
        self._tp_icon3.viewport = viewport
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

    def create_tp_icon_number(self, viewport):
        if _ruby_truthy(not self.TP_ICON_NUMBER_VISIBLE):
            return
        self._tp_icon_number_old = Array([-1, -1])
        self._tp_icon_number = Sprite()
        self._tp_icon_number.bitmap = Bitmap(self._tp_icon_number_cw * 3, self._tp_icon_number_ch)
        self._tp_icon_number.z = self.HUD_Z + self.TP_ICON_NUMBER_Z
        self._tp_icon_number.x = self._hud_position[0] + self.TP_ICON_NUMBER_POSITION[0]
        self._tp_icon_number.y = self._hud_position[1] + self.TP_ICON_NUMBER_POSITION[1]
        self._tp_icon_number.viewport = viewport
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
            self._tp_icon_number.x = self._hud_position[0] + self.TP_ICON_NUMBER_POSITION[0]
        elif self.TP_ICON_NUMBER_ALIGN_TYPE == 1:
            self._tp_icon_number.x = self._hud_position[0] + self.TP_ICON_NUMBER_POSITION[0] - cx / 2
        elif self.TP_ICON_NUMBER_ALIGN_TYPE == 2:
            self._tp_icon_number.x = self._hud_position[0] + self.TP_ICON_NUMBER_POSITION[0] - cx

    def can_refresh_icon_number_tp_is(self):
        if _ruby_truthy(self._tp_icon_number_old[0] != self._actor.tp()):
            return True
        if _ruby_truthy(self._tp_icon_number_old[1] != self._actor.max_tp()):
            return True
        return False

    def update_tp(self):
        if _ruby_truthy(self._tp_number != None):
            self.sprite_visible(self._tp_number)
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(2, self._tp_number_old)
            elif _ruby_truthy(self._tp_number_old != self._actor.tp()):
                self.update_number_fix(2)
            if _ruby_truthy(self._tp_number_refresh):
                self.refresh_number(2, self._tp_number_old, self._tp_number, self._tp_number_image, self._tp_number_cw, self._tp_number_ch, self._tp_wave_number)
        if _ruby_truthy(self._tp_number2 != None):
            self.sprite_visible(self._tp_number2)
            if _ruby_truthy(self.MP_NUMBER_ANIMATION):
                self.update_number(5, self._tp_number2_old)
            elif _ruby_truthy(self._tp_number2_old != self._actor.max_tp()):
                self.update_number_fix(5)
            if _ruby_truthy(self._tp_number2_refresh):
                self.refresh_number(5, self._tp_number2_old, self._tp_number2, self._tp_number2_image, self._tp_number2_cw, self._tp_number2_ch, self._tp_wave_number)
        if _ruby_truthy(self._tp_meter != None):
            self.sprite_visible(self._tp_meter)
            self.update_flow_tp()
        if _ruby_truthy(self._tp_icon != None):
            self.sprite_visible(self._tp_icon)
            if _ruby_truthy(self._tp_icon_old != self._actor.tp()):
                self.refresh_tp_icon()
        if _ruby_truthy(self._tp_icon3 != None):
            self.sprite_visible(self._tp_icon3)
            self.update_icon_tp_ex_anime()
        if _ruby_truthy(self._tp_icon_number != None):
            self.sprite_visible(self._tp_icon_number)
            if _ruby_truthy(self.can_refresh_icon_number_tp_is()):
                return self.refresh_icon_number_tp()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_at_number(self, viewport):
        if _ruby_truthy(not self.AT_NUMBER_VISIBLE):
            return
        self._at_number = Sprite()
        self._at_number.bitmap = Bitmap(self._at_number_cw * 4, self._at_number_ch)
        self._at_number.z = self.HUD_Z + self.AT_NUMBER_Z
        self._at_number.x = self._hud_position[0] + self.AT_NUMBER_POSITION[0]
        self._at_number.y = self._hud_position[1] + self.AT_NUMBER_POSITION[1]
        self._at_number.viewport = viewport
        self._at_number.opacity = 0

    def create_at_number_max(self, viewport):
        if _ruby_truthy(not self.AT_NUMBER_MAX_VISIBLE):
            return
        self._at_number2 = Sprite()
        self._at_number2.bitmap = Bitmap(self._at_number2_cw * 4, self._at_number2_ch)
        self._at_number2.z = self.HUD_Z + self.AT_NUMBER_Z
        self._at_number2.x = self._hud_position[0] + self.AT_NUMBER_MAX_POSITION[0]
        self._at_number2.y = self._hud_position[1] + self.AT_NUMBER_MAX_POSITION[1]
        self._at_number2.viewport = viewport
        self._at_number2.opacity = 0

    def create_at_meter(self, viewport):
        if _ruby_truthy(not self.AT_METER_VISIBLE):
            return
        self._at_flow_max = self._at_meter_cw * 2
        self._at_flow = rand(self._at_flow_max)
        self._at_meter = Sprite()
        self._at_meter.bitmap = Bitmap(self._at_meter_cw, self._at_meter_ch)
        self._at_meter.z = self.HUD_Z + self.AT_METER_Z
        self._at_meter.x = self._hud_position[0] + self.AT_METER_POSITION[0]
        self._at_meter.y = self._hud_position[1] + self.AT_METER_POSITION[1]
        self._at_meter.angle = self.AT_METER_ANGLE
        self._at_meter.mirror = self.AT_METER_MIRROR_EFFECT
        self._at_meter.viewport = viewport
        self._at_meter.opacity = 0

    def update_flow_at(self):
        self._at_meter.bitmap().clear()
        if _ruby_truthy(not self.AT_METER_GRADIENT_ANIMATION):
            self._at_flow = 0
        if _ruby_truthy(self.actor_cast_is()):
            meter_width = _rescue(lambda: self._at_meter_cw * self.actor_cast() / self.actor_max_cast(), None)
            if _ruby_truthy(meter_width == None):
                meter_width = 0
            ch = self._at_meter_ch * 2
        else:
            meter_width = _rescue(lambda: self._at_meter_cw * self.actor_at() / self.actor_max_at(), None)
            if _ruby_truthy(meter_width == None):
                meter_width = 0
            ch = self._at_meter_ch if _ruby_truthy(self.actor_at() >= self.actor_max_at()) else 0
        meter_src_rect = Rect(self._at_flow, ch, meter_width, self._at_meter_ch)
        self._at_meter.bitmap().blt(0, 0, self._at_meter_image, meter_src_rect)
        self._at_flow += 2
        if _ruby_truthy(self._at_flow >= self._at_flow_max):
            self._at_flow = 0

    def update_at(self):
        if _ruby_truthy(self._at_number != None):
            self.sprite_visible(self._at_number)
            if _ruby_truthy(self.AT_NUMBER_ANIMATION):
                self.update_number(6, self._at_number_old)
            elif _ruby_truthy(self._at_number_old != self.actor_at()):
                self.update_number_fix(6)
            if _ruby_truthy(self._at_number_refresh):
                self.refresh_number(6, self._at_number_old, self._at_number, self._at_number_image, self._at_number_cw, self._at_number_ch, self._at_wave_number)
        if _ruby_truthy(self._at_number2 != None):
            self.sprite_visible(self._at_number2)
            if _ruby_truthy(self.AT_NUMBER_ANIMATION):
                self.update_number(7, self._at_number2_old)
            elif _ruby_truthy(self._at_number2_old != self.actor_max_at()):
                self.update_number_fix(7)
            if _ruby_truthy(self._at_number2_refresh):
                self.refresh_number(7, self._at_number2_old, self._at_number2, self._at_number2_image, self._at_number2_cw, self._at_number2_ch, self._at_wave_number)
        if _ruby_truthy(self._at_meter != None):
            self.sprite_visible(self._at_meter)
            return self.update_flow_at()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_level_number(self, viewport):
        if _ruby_truthy(not self.LEVEL_NUMBER_VISIBLE):
            return
        self._old_level = -1
        self._lv_number = Sprite()
        self._lv_number.bitmap = Bitmap(self._lv_number_cw * 2, self._lv_number_ch)
        self._lv_number.z = self.HUD_Z + self.LEVEL_NUMBER_Z
        self._lv_number.x = self._hud_position[0] + self.LEVEL_NUMBER_POSITION[0]
        self._lv_number.y = self._hud_position[1] + self.LEVEL_NUMBER_POSITION[1]
        self._lv_number.viewport = viewport
        self._lv_number.opacity = 0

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
            self._lv_number.x = self._hud_position[0] + self.LEVEL_NUMBER_POSITION[0]
        elif self.LEVEL_NUMBER_ALIGN_TYPE == 1:
            self._lv_number.x = self._hud_position[0] + self.LEVEL_NUMBER_POSITION[0] - cx / 2
        elif self.LEVEL_NUMBER_ALIGN_TYPE == 2:
            self._lv_number.x = self._hud_position[0] + self.LEVEL_NUMBER_POSITION[0] - cx

    def update_level(self):
        if _ruby_truthy(self._lv_number == None):
            return
        self.sprite_visible(self._lv_number)
        if _ruby_truthy(self._old_level != self._actor.level()):
            return self.refresh_level_number()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_states(self, viewport):
        if _ruby_truthy(not self.STATES_VISIBLE):
            return
        self._status_old = None
        self._status_flow = Array([-24, 0])
        self._status_size_real = 0
        self._status = Sprite()
        self._status.bitmap = Bitmap(24, 24)
        self._status.x = self._hud_position[0] + self.STATES_POSITION[0]
        self._status.y = self._hud_position[1] + self.STATES_POSITION[1]
        self._status.z = self.HUD_Z + self.STATES_Z
        self._status.angle = self.STATE_ANGLE
        self._status.viewport = viewport
        self._status.opacity = 0

    def refresh_states(self):
        self.check_icon_image()
        self._status_size_real = self.set_real_states_size()
        self._status_old = self._actor.states()
        self._status_flow = Array([0, 0])
        self._states_size = 26 * self._status_size_real if _ruby_truthy(self._status_size_real > 0) else 24
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
        self._actor_status = Bitmap(self._states_size, 24)
        index = 0
        for i in self._actor.states():
            if _ruby_truthy(self.HIDE_STATES_ID.include_is(i.id())):
                continue
            rect = Rect(i.icon_index() % 16 * 24, i.icon_index() / 16 * 24, 24, 24)
            self._actor_status.blt(26 * index, 0, self._icon_image, rect)
            index += 1

    def set_real_states_size(self):
        n = 0
        for i in self._actor.states():
            if _ruby_truthy(self.HIDE_STATES_ID.include_is(i.id())):
                continue
            n += 1
        return n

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
        self.sprite_visible(self._status)
        if _ruby_truthy(self._status_old != self._actor.states()):
            self.refresh_states()
        return self.flow_states()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def create_face(self, viewport):
        if _ruby_truthy(not self.FACE_VISIBLE):
            return
        self._face_old_hp = self._actor.hp()
        self._face_old_mp = self._actor.mp()
        self._face_old_tp = self._actor.tp()
        self._face_name = RubyString('')
        self._face = Sprite()
        self._face_org = Array([self._hud_position[0] + self.FACE_POSITION[0], self._hud_position[1] + self.FACE_POSITION[1]])
        self._face.x = self._face_org[0]
        self._face.y = self._face_org[1]
        self._face.z = self.HUD_Z + self.FACE_Z
        self._face.viewport = viewport
        self._face.opacity = 0
        return self.refresh_face_name()

    def refresh_face_name(self):
        if _ruby_truthy(self._face_image != None):
            self._face_image.dispose()
        if _ruby_truthy(self._face.bitmap() != None):
            self._face.bitmap().dispose()
        if _ruby_truthy(self._actor == None or self._actor.id() == None):
            return
        self._face_image = _rescue(lambda: Cache.battle_hud(str(self._actor.battler_face_name())), None)
        if _ruby_truthy(self._face_image == None):
            self._face_image = Bitmap(32, 32)
        self._face_cw = self._face_image.width() / 5 if _ruby_truthy(self.FACE_ANIMATION) else self._face_image.width()
        self._face_ch = self._face_image.height()
        self._face.ox = self._face_cw / 2
        self._face.oy = self._face_ch / 2
        self._face.bitmap = Bitmap(self._face_cw, self._face_ch)
        self._face_org = Array([self._hud_position[0] + self.FACE_POSITION[0], self._hud_position[1] + self._face.oy() + self.FACE_POSITION[1]])
        if _ruby_truthy(g.game_temp.battler_face_pos()[self._actor_index] == None):
            _aset(g.game_temp.battler_face_pos(), self._actor_index, Array([]))
        self._face.x = self._face_org[0]
        self._face.y = self._face_org[1]
        limit_Y = self._hud_position[1] + self.FACE_POSITION[1] + self._face_image.height()
        fy = self._face_org[1]
        if _ruby_truthy(limit_Y > Graphics.height()):
            self._face.y = Graphics.height() - (self._face_image.height() - self._face.oy())
            fy = Graphics.height() - 16
            _aset(self._face_org, 1, self._face.y())
        _aset(g.game_temp.battler_face_pos()[self._actor_index], 0, self._face_org[0])
        _aset(g.game_temp.battler_face_pos()[self._actor_index], 1, fy)
        _aset(g.game_temp.battler_face_pos()[self._actor_index], 2, self._face.z())
        return self.clear_face_index()

    def refresh_face(self):
        self._face.mirror = False
        self._face.zoom_x = 1.0
        self._face.zoom_y = 1.0
        self._face_index = self._actor.face_animation()[1]
        self._face.bitmap().clear()
        if _ruby_truthy(not self.FACE_ANIMATION):
            f_scr = Rect(0, 0, self._face_cw, self._face_ch)
        else:
            f_scr = Rect(self._face_index * self._face_cw, 0, self._face_cw, self._face_ch)
        return self._face.bitmap().blt(0, 0, self._face_image, f_scr)

    def update_face_duration(self):
        if _ruby_truthy(self._actor.face_animation()[0] == 0):
            return
        self._actor.face_animation()[0] -= 1
        self.update_face_shake_effect()
        if _ruby_truthy(self._actor.face_animation()[1] == 2):
            self.update_face_zoom()
        if _ruby_truthy(self._actor.face_animation()[0] > 0):
            return
        return self.clear_face_index()

    def clear_face_index(self):
        _aset(self._actor.face_animation(), 1, 3 if _ruby_truthy(self._actor.low_hp_is()) else 0)
        if _ruby_truthy(self._actor.dead_is()):
            _aset(self._actor.face_animation(), 1, 4)
        return self.refresh_face()

    def update_face_zoom(self):
        if _ruby_truthy(not self.FACE_ZOOM_ANIMATION):
            return
        if self._actor.face_animation()[0] in range(30, 60 + 1):
            self._face.zoom_x += 0.01
            if _ruby_truthy(self._face.zoom_x() > 1.3):
                self._face.zoom_x = 1.3
            if not _ruby_truthy(not self.FACE_ZOOM_MIRROR_EFFECT):
                self._face.mirror = True
        elif self._actor.face_animation()[0] in range(1, 29 + 1):
            self._face.zoom_x -= 0.01
            if _ruby_truthy(self._face.zoom_x() < 1.0):
                self._face.zoom_x = 1.0
            self._face.mirror = False
        else:
            self._face.zoom_x = 1.0
            self._face.mirror = False
        self._face.zoom_y = self._face.zoom_x()

    def can_refresh_index_mp_tp_is(self):
        if _ruby_truthy(self._face_old_mp != self._actor.mp()):
            return True
        return False

    def refresh_face_index_hp(self):
        _aset(self._actor.face_animation(), 0, self.FACE_ANIMATION_DURATION)
        _aset(self._actor.face_animation(), 1, 3 if _ruby_truthy(self._face_old_hp > self._actor.hp()) else 1)
        self._face_old_hp = self._actor.hp()

    def refresh_face_index_mp_tp(self):
        if _ruby_truthy(self._face_old_mp < self._actor.mp()):
            _aset(self._actor.face_animation(), 0, self.FACE_ANIMATION_DURATION)
            _aset(self._actor.face_animation(), 1, 1)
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
        if _ruby_truthy((self._actor.face_animation()[0] > 0 and self._actor.face_animation()[1] == 3) and self._actor.hp() > 0):
            self._face.x = self._face_org[0] - 4 + rand(8)
        else:
            self._face.x = self._face_org[0]

    def update_shake_animated_face(self):
        if _ruby_truthy(self._actor.face_animation()[0] == 0):
            self._face.x = self._face_org[0]
            return
        if _ruby_truthy(self._actor.face_animation()[1] == 3 and self._actor.hp() > 0):
            self._face.x = self._face_org[0] - 4 + rand(8)
        else:
            self._face.x = self._face_org[0]

    def update_face(self):
        if _ruby_truthy(self._face == None):
            return
        self.sprite_visible(self._face)
        if _ruby_truthy(not self.FACE_ANIMATION and self._face_old_hp != self._actor.hp()):
            self.refresh_face_index_hp()
        self.update_face_duration()
        if _ruby_truthy(not self.FACE_ANIMATION):
            return
        if _ruby_truthy(self.can_refresh_index_mp_tp_is()):
            self.refresh_face_index_mp_tp()
        if _ruby_truthy(self._face_old_hp != self._actor.hp()):
            self.refresh_face_index_hp()
        if _ruby_truthy(self._face_index != self._actor.face_animation()[1]):
            return self.refresh_face()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    mog_battle_hud_battle_process_victory = locals().get('process_victory') or getattr(_base_BattleManager, 'process_victory', None)

    @_classmethod
    def process_victory(self):
        self.execute_face_effect()
        return self.mog_battle_hud_battle_process_victory()

    @_classmethod
    def execute_face_effect(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        for i in g.game_party.members():
            if _ruby_truthy(i.hp() > 0):
                i.face_animation = Array([120, 1, 0])
    mog_battle_hud_ex_message_battle_process_defeat = locals().get('process_defeat') or getattr(_base_BattleManager, 'process_defeat', None)

    @_classmethod
    def process_defeat(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        return self.mog_battle_hud_ex_message_battle_process_defeat()
    mog_battle_hud_ex_message_battle_process_escape = locals().get('process_escape') or getattr(_base_BattleManager, 'process_escape', None)

    @_classmethod
    def process_escape(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        return self.mog_battle_hud_ex_message_battle_process_escape()
    mog_battle_hud_ex_message_battle_display_exp = locals().get('display_exp') or getattr(_base_BattleManager, 'display_exp', None)

    @_classmethod
    def display_exp(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        return self.mog_battle_hud_ex_message_battle_display_exp()
    mog_battle_hud_ex_message_battle_gain_gold = locals().get('gain_gold') or getattr(_base_BattleManager, 'gain_gold', None)

    @_classmethod
    def gain_gold(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        return self.mog_battle_hud_ex_message_battle_gain_gold()
    mog_battle_hud_ex_message_battle_gain_drop_items = locals().get('gain_drop_items') or getattr(_base_BattleManager, 'gain_drop_items', None)

    @_classmethod
    def gain_drop_items(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        return self.mog_battle_hud_ex_message_battle_gain_drop_items()
    mog_battle_hud_ex_message_battle_gain_exp = locals().get('gain_exp') or getattr(_base_BattleManager, 'gain_exp', None)

    @_classmethod
    def gain_exp(self):
        g.game_message.position = MOG_BATTLE_HUD_EX.BATTLE_MESSAGE_POSITION
        return self.mog_battle_hud_ex_message_battle_gain_exp()
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_monogatari_use_item = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        self.execute_face_animation()
        return self.mog_monogatari_use_item()

    def execute_face_animation(self):
        if _ruby_truthy(isinstance(self._subject, Game_Enemy)):
            return
        self._subject.face_animation = Array([60, 2, 0])
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def dispose(self):
        self.terminate()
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
        self.dispose_at_number()
        self.dispose_at_number_max()
        self.dispose_at_meter()
        self.dispose_lv_number()
        return self.dispose_states()

    def dispose_layout(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.dispose()
        self._layout = None

    def dispose_layout_2(self):
        if _ruby_truthy(self._layout2 == None):
            return
        self._layout2.dispose()
        self._layout2 = None

    def dispose_name(self):
        if _ruby_truthy(self._name == None):
            return
        self._name.bitmap().dispose()
        self._name.dispose()
        self._name = None

    def dispose_face(self):
        if _ruby_truthy(self._face == None):
            return
        if _ruby_truthy(self._face.bitmap() != None):
            self._face.bitmap().dispose()
        self._face.dispose()
        self._face = None
        if _ruby_truthy(self._face_image != None):
            return self._face_image.dispose()

    def dispose_hp_number(self):
        if _ruby_truthy(self._hp_number == None):
            return
        self._hp_number.bitmap().dispose()
        self._hp_number.dispose()
        self._hp_number = None

    def dispose_hp_number_max(self):
        if _ruby_truthy(self._hp_number2 == None):
            return
        self._hp_number2.bitmap().dispose()
        self._hp_number2.dispose()
        self._hp_number2 = None

    def dispose_hp_meter(self):
        if _ruby_truthy(self._hp_meter == None):
            return
        self._hp_meter.bitmap().dispose()
        self._hp_meter.dispose()
        self._hp_meter = None

    def dispose_hp_icon(self):
        if _ruby_truthy(self._hp_icon == None):
            return
        if _ruby_truthy(self._hp_icon.bitmap() != None):
            self._hp_icon.bitmap().dispose()
        self._hp_icon.dispose()
        self._hp_icon = None

    def dispose_hp_icon_ex(self):
        if _ruby_truthy(self._hp_icon3 == None):
            return
        self._hp_icon3.bitmap().dispose()
        self._hp_icon3.dispose()
        self._hp_icon3 = None

    def dispose_hp_icon_number(self):
        if _ruby_truthy(self._hp_icon_number == None):
            return
        self._hp_icon_number.bitmap().dispose()
        self._hp_icon_number.dispose()
        self._hp_icon_number = None

    def dispose_mp_number(self):
        if _ruby_truthy(self._mp_number == None):
            return
        self._mp_number.bitmap().dispose()
        self._mp_number.dispose()
        self._mp_number = None

    def dispose_mp_number_max(self):
        if _ruby_truthy(self._mp_number2 == None):
            return
        self._mp_number2.bitmap().dispose()
        self._mp_number2.dispose()
        self._mp_number2 = None

    def dispose_mp_meter(self):
        if _ruby_truthy(self._mp_meter == None):
            return
        self._mp_meter.bitmap().dispose()
        self._mp_meter.dispose()
        self._mp_meter = None

    def dispose_mp_icon(self):
        if _ruby_truthy(self._mp_icon == None):
            return
        if _ruby_truthy(self._mp_icon.bitmap() != None):
            self._mp_icon.bitmap().dispose()
        self._mp_icon.dispose()
        self._mp_icon = None

    def dispose_mp_icon_ex(self):
        if _ruby_truthy(self._mp_icon3 == None):
            return
        self._mp_icon3.bitmap().dispose()
        self._mp_icon3.dispose()
        self._mp_icon3 = None

    def dispose_mp_icon_number(self):
        if _ruby_truthy(self._mp_icon_number == None):
            return
        self._mp_icon_number.bitmap().dispose()
        self._mp_icon_number.dispose()
        self._mp_icon_number = None

    def dispose_tp_number(self):
        if _ruby_truthy(self._tp_number == None):
            return
        self._tp_number.bitmap().dispose()
        self._tp_number.dispose()
        self._tp_number = None

    def dispose_tp_number_max(self):
        if _ruby_truthy(self._tp_number2 == None):
            return
        self._tp_number2.bitmap().dispose()
        self._tp_number2.dispose()
        self._tp_number2 = None

    def dispose_tp_meter(self):
        if _ruby_truthy(self._tp_meter == None):
            return
        self._tp_meter.bitmap().dispose()
        self._tp_meter.dispose()
        self._tp_meter = None

    def dispose_tp_icon(self):
        if _ruby_truthy(self._tp_icon == None):
            return
        if _ruby_truthy(self._tp_icon.bitmap() != None):
            self._tp_icon.bitmap().dispose()
        self._tp_icon.dispose()
        self._tp_icon = None

    def dispose_tp_icon_ex(self):
        if _ruby_truthy(self._tp_icon3 == None):
            return
        self._tp_icon3.bitmap().dispose()
        self._tp_icon3.dispose()
        self._tp_icon3 = None

    def dispose_tp_icon_number(self):
        if _ruby_truthy(self._tp_icon_number == None):
            return
        self._tp_icon_number.bitmap().dispose()
        self._tp_icon_number.dispose()
        self._tp_icon_numbe = None

    def dispose_at_number(self):
        if _ruby_truthy(self._at_number == None):
            return
        self._at_number.bitmap().dispose()
        self._at_number.dispose()
        self._at_number = None

    def dispose_at_number_max(self):
        if _ruby_truthy(self._at_number2 == None):
            return
        self._at_number2.bitmap().dispose()
        self._at_number2.dispose()
        self._at_number2 = None

    def dispose_at_meter(self):
        if _ruby_truthy(self._at_meter == None):
            return
        self._at_meter.bitmap().dispose()
        self._at_meter.dispose()
        self._at_meter = None

    def dispose_lv_number(self):
        if _ruby_truthy(self._lv_number == None):
            return
        self._lv_number.bitmap().dispose()
        self._lv_number.dispose()
        self._lv_number = None

    def dispose_states(self):
        if _ruby_truthy(self._status == None):
            return
        if _ruby_truthy(self._status.bitmap() != None):
            self._status.bitmap().dispose()
        self._status.dispose()
        if _ruby_truthy(self._actor_status != None):
            self._actor_status.dispose()
        self._status = None
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
_base_Battle_Hud_EX = globals().get('Battle_Hud_EX', RubyObject)

class Battle_Hud_EX(_base_Battle_Hud_EX):

    def refresh_visible(self, vis):
        if _ruby_truthy(self._layout):
            self._layout.visible = vis
        if _ruby_truthy(self._layout2):
            self._layout2.visible = vis
        if _ruby_truthy(self._name):
            self._name.visible = vis
        if _ruby_truthy(self._lv_number):
            self._lv_number.visible = vis
        if _ruby_truthy(self._status):
            self._status.visible = vis
        if _ruby_truthy(self._face):
            self._face.visible = vis
        if _ruby_truthy(self._hp_number):
            self._hp_number.visible = vis
        if _ruby_truthy(self._hp_number2):
            self._hp_number2.visible = vis
        if _ruby_truthy(self._hp_meter):
            self._hp_meter.visible = vis
        if _ruby_truthy(self._hp_icon):
            self._hp_icon.visible = vis
        if _ruby_truthy(self._hp_icon3):
            self._hp_icon3.visible = vis
        if _ruby_truthy(self._hp_icon_number):
            self._hp_icon_number.visible = vis
        if _ruby_truthy(self._mp_number):
            self._mp_number.visible = vis
        if _ruby_truthy(self._mp_number2):
            self._mp_number2.visible = vis
        if _ruby_truthy(self._mp_meter):
            self._mp_meter.visible = vis
        if _ruby_truthy(self._mp_icon):
            self._mp_icon.visible = vis
        if _ruby_truthy(self._mp_icon3):
            self._mp_icon3.visible = vis
        if _ruby_truthy(self._mp_icon_number):
            self._mp_icon_number.visible = vis
        if _ruby_truthy(self._tp_number):
            self._tp_number.visible = vis
        if _ruby_truthy(self._tp_number2):
            self._tp_number2.visible = vis
        if _ruby_truthy(self._tp_meter):
            self._tp_meter.visible = vis
        if _ruby_truthy(self._tp_icon):
            self._tp_icon.visible = vis
        if _ruby_truthy(self._tp_icon3):
            self._tp_icon3.visible = vis
        if _ruby_truthy(self._tp_icon_number):
            self._tp_icon_number.visible = vis
        if _ruby_truthy(self._at_number):
            self._at_number.visible = vis
        if _ruby_truthy(self._at_number2):
            self._at_number2.visible = vis
        if _ruby_truthy(self._at_meter):
            self._at_meter.visible = vis

    def update(self):
        if _ruby_truthy(self._actor == None):
            return
        self._sprite_visible = self.sprite_visible_is()
        if _ruby_truthy(self._sprite_visitle_wait > 0):
            self._sprite_visitle_wait -= 1
        self.update_layout()
        self.update_layout_2()
        self.update_name()
        self.update_face()
        self.update_hp()
        self.update_mp()
        self.update_tp()
        self.update_at()
        self.update_level()
        return self.update_states()
Battle_Hud_EX = _reopen_class(Battle_Hud_EX, _base_Battle_Hud_EX)
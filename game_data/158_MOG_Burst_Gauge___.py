# Transpiled by SnakeOil
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_burst_mode', True)
_base_MOG_BURST_MODE = globals().get('MOG_BURST_MODE', RubyObject)

class MOG_BURST_MODE(_base_MOG_BURST_MODE):
    ENABLE_BURST_MODE = True
    ENABLE_BURST_SKILL = True
    RESET_BURST_GAUGE_AFTER_BATTLE = True
    RESET_BURST_SKILL_AFTER_BATTLE = True
    INITIAL_BURST_SKILL = Hash({1: 489, 2: 494, 3: 499, 4: 504, 5: 509, 6: 514, 7: 519, 8: 524, 9: 529, 10: 535})
    ENABLE_BURST_POWER = True
    BURST_POWER_PERC = 0
    ENABLE_BURST_DEFENSE = True
    BURST_DEFENSE_PERC = 0
    BURST_GAUGE_POINTS = 5
    BURST_GAUGE_SKILL_POINTS = 15
    ENABLE_ACTOR_DAMAGE_POINT = True
    ENABLE_BACKGROUND_EFFECT = False
    POSITION_Z = 50
    LAYOUT_POSITION = Array([350, 363])
    METER_POSITION = Array([3, 5])
    NUMBER_POSITION = Array([181, 0])
    EX_LAYOUT_POSITION = Array([50, 13])
    EX_METER_POSITION = Array([2, 5])
    EX_MAX_POSITION = Array([45, -10])
    BURST_MODE_WORD = RubyString('Burst Mode')
    BURST_MODE_WORD_POSITION = Array([40, -10])
    BURST_SKILL_WORD = RubyString('Overdrive')
    BURST_SKILL_WORD_POSITION = Array([45, -10])
    BURST_FONT_SIZE = 16
    METER_ANIMATION_SPEED = 0.5
MOG_BURST_MODE = _reopen_class(MOG_BURST_MODE, _base_MOG_BURST_MODE)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    attr_accessor('burst_skill')
    mog_burst_skill_setup = locals().get('setup') or getattr(_base_Game_Actor, 'setup', None)

    def setup(self, actor_id):
        self.mog_burst_skill_setup(actor_id)
        self._burst_skill = MOG_BURST_MODE.INITIAL_BURST_SKILL[self._actor_id]
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('burstgauge')
    attr_accessor('burstgauge_data')
    attr_accessor('burst_active')
    attr_accessor('burstskill')
    attr_accessor('burstskill_data')
    attr_accessor('burstskill_active')
    mog_burstgauge_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._burstgauge = 0
        self._burstgauge_data = Array([False, MOG_BURST_MODE.LAYOUT_POSITION[0], MOG_BURST_MODE.LAYOUT_POSITION[1], False])
        self._burst_active = MOG_BURST_MODE.ENABLE_BURST_MODE
        self._burstskill = 0
        self._burstskill_data = Array([False, MOG_BURST_MODE.LAYOUT_POSITION[0], MOG_BURST_MODE.LAYOUT_POSITION[1], False, None])
        self._burstskill_active = MOG_BURST_MODE.ENABLE_BURST_SKILL
        self.mog_burstgauge_initialize()

    def burstgauge(self):
        return Array([Array([self._burstgauge, 0]).max(), 100]).min()

    def burstskill(self):
        return Array([Array([self._burstskill, 0]).max(), 100]).min()

    def burst_attack_is(self, battler):
        if _ruby_truthy(not g.game_system.burst_active()):
            return False
        if _ruby_truthy(not g.game_system.burstskill_active()):
            return False
        if _ruby_truthy(not g.game_system.burstskill_data()[0]):
            return False
        if _ruby_truthy(not g.game_system.burstgauge_data()[0]):
            return False
        if _ruby_truthy(g.game_system.burstskill() < 100):
            return False
        if _ruby_truthy(isinstance(battler, Game_Enemy)):
            return False
        if _ruby_truthy(battler.burst_skill() == None):
            return False
        skill = _rescue(lambda: g.data_skills[battler.burst_skill()], None)
        if _ruby_truthy(skill):
            if _ruby_truthy(not battler.skill_cost_payable_is(skill)):
                return False
        return True

    def burst_skill_is(self, skill_id):

        def _block_1131(skill):
            if _ruby_truthy(skill_id == skill[1]):
                return True
        _RGSS.each(MOG_BURST_MODE.INITIAL_BURST_SKILL, _block_1131)
        return False
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def enable_burst_mode(self, value=True):
        g.game_system.burst_active = value

    def enable_burst_skill(self, value=True):
        g.game_system.burstskill_active = value

    def gain_burst_skill_gauge(self, value):
        if _ruby_truthy(not g.game_system.burst_active()):
            return
        g.game_system.burstskill += value
        if _ruby_truthy(g.game_system.burstskill() >= 100):
            _aset(g.game_system.burstskill_data(), 0, True)
        return _aset(g.game_system.burstskill_data(), 3, False)

    def gain_burst_gauge(self, value):
        if _ruby_truthy(not g.game_system.burst_active()):
            return
        if _ruby_truthy(not g.game_system.burstskill_active()):
            return
        g.game_system.burstgauge += value
        if _ruby_truthy(g.game_system.burstgauge() >= 100):
            _aset(g.game_system.burstgauge_data(), 0, True)
        return _aset(g.game_system.burstgauge_data(), 3, False)

    def actor_burst_skill_id(self, actor_id, skill_id):
        g.game_party.members()[actor_id].burst_skill = _rescue(lambda: skill_id, None)

    def burstgauge_position(self, x, y):
        _aset(g.game_system.burstgauge_data(), 1, x)
        return _aset(g.game_system.burstgauge_data(), 2, y)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    mog_burstgauge_process_victory = locals().get('process_victory') or getattr(_base_BattleManager, 'process_victory', None)

    @_classmethod
    def process_victory(self):
        g.game_temp.battle_end = True
        return self.mog_burstgauge_process_victory()
    mog_burstgauge_process_defeat = locals().get('process_defeat') or getattr(_base_BattleManager, 'process_defeat', None)

    @_classmethod
    def process_defeat(self):
        g.game_temp.battle_end = True
        return self.mog_burstgauge_process_defeat()
    mog_burstgauge_process_abort = locals().get('process_abort') or getattr(_base_BattleManager, 'process_abort', None)

    @_classmethod
    def process_abort(self):
        g.game_temp.battle_end = True
        return self.mog_burstgauge_process_abort()
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('battle_end')
    mog_burstgauge_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._battle_end = False
        self.mog_burstgauge_initialize()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    mog_burstgauge_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        self.mog_burstgauge_initialize()
        self.create_burstgauge()
    mog_burstgauge_dispose = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        self.mog_burstgauge_dispose()
        return self.dispose_burstgauge()
    mog_burstgauge_update = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self.mog_burstgauge_update()
        return self.update_burstgauge()

    def create_burstgauge(self):
        self._burstgauge = Sprite_Burst_Gauge()

    def dispose_burstgauge(self):
        if _ruby_truthy(not self._burstgauge):
            return
        return self._burstgauge.dispose()

    def update_burstgauge(self):
        if _ruby_truthy(not self._burstgauge):
            return
        return self._burstgauge.update()
    mog_burst_mode_create_battleback2 = locals().get('create_battleback2') or getattr(_base_Spriteset_Battle, 'create_battleback2', None)

    def create_battleback2(self):
        self.mog_burst_mode_create_battleback2()
        if _ruby_truthy(MOG_BURST_MODE.ENABLE_BACKGROUND_EFFECT):
            self._back2_sprite.blend_type = 2 if _ruby_truthy(g.game_system.burstgauge_data()[0]) else 0
    mog_burst_mode_update_battleback2 = locals().get('update_battleback2') or getattr(_base_Spriteset_Battle, 'update_battleback2', None)

    def update_battleback2(self):
        if _ruby_truthy(MOG_BURST_MODE.ENABLE_BACKGROUND_EFFECT):
            self._back2_sprite.blend_type = 2 if _ruby_truthy(g.game_system.burstgauge_data()[0]) else 0
        return self.mog_burst_mode_update_battleback2()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Sprite_Burst_Gauge = globals().get('Sprite_Burst_Gauge', RubyObject)

class Sprite_Burst_Gauge(_base_Sprite_Burst_Gauge):
    include(lambda: MOG_BURST_MODE)

    def __init__(self):
        self.clear_burst_parameters(True)
        g.game_temp.battle_end = False
        self.pre_cache()
        self.create_layout()
        self.create_meter()
        self.create_number()
        self.create_layout_ex()
        self.create_meter_ex()
        self.create_max()
        self.create_burst_mode()
        self.update_visible_real()

    def pre_cache(self):
        self._ovd_image = Array([])
        self._ovd_image.push(Cache.system(RubyString('Burstgauge_Layout')))
        self._ovd_image.push(Cache.system(RubyString('Burstgauge_Meter')))
        self._ovd_image.push(Cache.system(RubyString('Burstgauge_Number')))
        return self._ovd_image.push(Cache.system(RubyString('Burstskill_Layout')))

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = self._ovd_image[0].dup()
        self._layout.x = g.game_system.burstgauge_data()[1]
        self._layout.y = g.game_system.burstgauge_data()[2]
        self._layout.z = self.POSITION_Z
        self._layout.opacity = 0

    def create_meter(self):
        self._meter = Sprite()
        self._meter_cw = self._ovd_image[1].width() / 3
        self._meter_ch = self._ovd_image[1].height() / 3
        self._meter.bitmap = Bitmap(self._meter_cw, self._meter_ch)
        self._meter_f = Array([0, self._meter_cw * 2])
        self._meter.x = self._layout.x() + self.METER_POSITION[0]
        self._meter.y = self._layout.y() + self.METER_POSITION[1]
        self._meter.z = self._layout.z() + 1
        self._meter.opacity = 0

    def update_meter(self):
        self._meter.bitmap().clear()
        rw = self._meter_cw * g.game_system.burstgauge() / 100
        rh = 0 if _ruby_truthy(not g.game_system.burstgauge_data()[0]) else self._meter_ch
        mrect = Rect(self._meter_f[0], rh, rw, self._meter_ch)
        self._meter.bitmap().blt(0, 0, self._ovd_image[1], mrect)
        self._meter_f[0] += self.METER_ANIMATION_SPEED
        if _ruby_truthy(self._meter_f[0] > self._meter_f[1]):
            return _aset(self._meter_f, 0, 0)

    def create_number(self):
        self._number_value = 0
        self._number = Sprite()
        self._number_cw = self._ovd_image[2].width() / 10
        self._number_ch = self._ovd_image[2].height()
        self._number.bitmap = Bitmap(self._number_cw * 3, self._number_ch)
        self._number.x = self._layout.x() + self.NUMBER_POSITION[0]
        self._number.y = self._layout.y() + self.NUMBER_POSITION[1]
        self._number.z = self._layout.z() + 2
        self._number.opacity = 0
        return self.refresh_number()

    def refresh_number(self):
        self._number.bitmap().clear()
        self._number_value = g.game_system.burstgauge()
        number = str(abs(self._number_value)).split('')
        self._number.x = self._layout.x() + self.NUMBER_POSITION[0] - len(number) * (self._number_cw / 2)
        for r in range(0, len(number) - 1 + 1):
            number_abs = int(number[r])
            nsrc_rect = Rect(self._number_cw * number_abs, 0, self._number_cw, self._number_ch)
            self._number.bitmap().blt(self._number_cw * r, 0, self._ovd_image[2], nsrc_rect)

    def create_layout_ex(self):
        self._layout_ex = Sprite()
        self._layout_ex.bitmap = self._ovd_image[3].dup()
        self._layout_ex.x = g.game_system.burstgauge_data()[1] + self.EX_LAYOUT_POSITION[0]
        self._layout_ex.y = g.game_system.burstgauge_data()[2] + self.EX_LAYOUT_POSITION[1]
        self._layout_ex.z = self.POSITION_Z
        self._layout_ex.opacity = 0

    def create_meter_ex(self):
        self._meter_ex = Sprite()
        self._meter_ex.bitmap = Bitmap(self._meter_cw, self._meter_ch)
        self._meter_ex_f = Array([0, self._meter_cw * 2])
        self._meter_ex.x = self._layout_ex.x() + self.EX_METER_POSITION[0]
        self._meter_ex.y = self._layout_ex.y() + self.EX_METER_POSITION[1]
        self._meter_ex.z = self._layout_ex.z() + 1
        self._meter_ex.opacity = 0
        self._meter_bk = 0

    def update_meter_ex(self):
        self._meter_ex.bitmap().clear()
        rw = self._meter_cw * g.game_system.burstskill() / 100
        mrect = Rect(self._meter_ex_f[0], self._meter_ch * 2, rw, self._meter_ch)
        self._meter_ex.bitmap().blt(0, 0, self._ovd_image[1], mrect)
        self._meter_ex_f[0] += self.METER_ANIMATION_SPEED + 1
        if _ruby_truthy(self._meter_ex_f[0] > self._meter_ex_f[1]):
            return _aset(self._meter_ex_f, 0, 0)

    def create_max(self):
        self._max_sprite = Sprite()
        self._max_sprite.x = self._layout_ex.x() + self.BURST_SKILL_WORD_POSITION[0]
        self._max_sprite.y = self._layout_ex.y() + self.BURST_SKILL_WORD_POSITION[1]
        self._max_sprite.z = self._layout_ex.z() + 2
        self._max_sprite.opacity = 0
        self._max_sprite.bitmap = Bitmap(96, 32)
        self._max_sprite.bitmap().font().size = self.BURST_FONT_SIZE
        self._max_sprite.bitmap().font().bold = True
        return self._max_sprite.bitmap().draw_text(0, 0, 96, 32, MOG_BURST_MODE.BURST_SKILL_WORD, 1)

    def create_burst_mode(self):
        self._burst_sprite = Sprite()
        self._burst_sprite.x = self._layout.x() + self.BURST_MODE_WORD_POSITION[0]
        self._burst_sprite.y = self._layout.y() + self.BURST_MODE_WORD_POSITION[1]
        self._burst_sprite.z = self._layout.z() + 2
        self._burst_sprite.opacity = 0
        self._burst_sprite.bitmap = Bitmap(96, 32)
        self._burst_sprite.bitmap().font().size = self.BURST_FONT_SIZE
        self._burst_sprite.bitmap().font().bold = True
        return self._burst_sprite.bitmap().draw_text(0, 0, 96, 32, self.BURST_MODE_WORD, 1)

    def dispose(self):
        self._layout.bitmap().dispose()
        self._layout.dispose()
        self._meter.bitmap().dispose()
        self._meter.dispose()
        self._number.bitmap().dispose()
        self._number.dispose()
        self._layout_ex.bitmap().dispose()
        self._layout_ex.dispose()
        self._meter_ex.bitmap().dispose()
        self._meter_ex.dispose()
        self._max_sprite.bitmap().dispose()
        self._max_sprite.dispose()
        self._burst_sprite.bitmap().dispose()
        self._burst_sprite.dispose()
        return self.clear_burst_parameters()

    def clear_burst_parameters(self, initial=False):
        if _ruby_truthy(self.RESET_BURST_GAUGE_AFTER_BATTLE and (not initial)):
            _aset(g.game_system.burstskill_data(), 0, False)
            g.game_system.burstskill = 0
        _aset(g.game_system.burstskill_data(), 3, False)
        _aset(g.game_system.burstskill_data(), 4, None)
        if _ruby_truthy(self.RESET_BURST_GAUGE_AFTER_BATTLE and (not initial)):
            g.game_system.burstgauge = 0
            _aset(g.game_system.burstgauge_data(), 0, False)
        return _aset(g.game_system.burstgauge_data(), 3, False)

    def update(self):
        self.update_meter()
        if _ruby_truthy(self._number_value != g.game_system.burstgauge()):
            self.refresh_number()
        self.update_meter_ex()
        return self.update_visible()

    def update_visible(self):
        if _ruby_truthy(not self.sprite_visible_is()):
            self._layout.opacity -= 5
            self._meter.opacity -= 5
            self._number.opacity -= 5
            self._layout_ex.opacity -= 5
            self._meter_ex.opacity -= 5
            self._max_sprite.opacity -= 5
            self._burst_sprite.opacity -= 5
        else:
            self._layout.opacity += 5
            self._meter.opacity += 5
            self._number.opacity += 5
            if _ruby_truthy(g.game_system.burstgauge_data()[0]):
                self._layout_ex.opacity += 5
                self._meter_ex.opacity += 5
                self._burst_sprite.opacity += 5
                self._max_sprite.opacity += 5 if _ruby_truthy(g.game_system.burstskill_data()[0]) else -5
            else:
                self._layout_ex.opacity -= 5
                self._meter_ex.opacity -= 5
                self._max_sprite.opacity -= 5
                self._burst_sprite.opacity -= 5
        return self.update_visible_real()

    def update_visible_real(self):
        self._layout.visible = g.game_system.burst_active()
        self._meter.visible = self._layout.visible()
        self._number.visible = self._layout.visible()
        self._burst_sprite.visible = self._layout.visible()
        self._layout_ex.visible = g.game_system.burstskill_active()
        self._meter_ex.visible = self._layout_ex.visible()
        self._max_sprite.visible = self._layout_ex.visible()

    def sprite_visible_is(self):
        if _ruby_truthy(g.game_temp.battle_end()):
            return False
        if _ruby_truthy(g.game_message.visible()):
            return False
        return True
Sprite_Burst_Gauge = _reopen_class(Sprite_Burst_Gauge, _base_Sprite_Burst_Gauge)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    mog_burstgauge_execute_damage = locals().get('execute_damage') or getattr(_base_Game_Battler, 'execute_damage', None)

    def execute_damage(self, user):
        if _ruby_truthy(self.can_execute_burt_effect_is()):
            self.execute_burst_effect(user)
        self.mog_burstgauge_execute_damage(user)
        if _ruby_truthy(self.burstgauge_points_is(user)):
            return self.execute_burstgauge_points(user)

    def can_execute_burt_effect_is(self):
        if _ruby_truthy(self._result.hp_damage() <= 0):
            return False
        if _ruby_truthy(not g.game_system.burstgauge_data()[0]):
            return False
        if _ruby_truthy(g.game_system.burstgauge() == 0):
            return False
        return True

    def burstgauge_points_is(self, user):
        if _ruby_truthy(not g.game_system.burst_active()):
            return False
        if _ruby_truthy(g.game_troop.all_dead_is()):
            return False
        if _ruby_truthy(g.game_party.all_dead_is()):
            return False
        skill_id = _rescue(lambda: user.actions()[0].item().id(), None)
        if _ruby_truthy(skill_id and g.game_system.burst_skill_is(skill_id)):
            return False
        return True

    def execute_burst_effect(self, user):
        if _ruby_truthy(self.can_burst_defense_effect_is(user) and self._result.hp_damage() > 1):
            dmg2 = self._result.hp_damage() * MOG_BURST_MODE.BURST_DEFENSE_PERC / 100
            dmg = self._result.hp_damage() - dmg2
            if _ruby_truthy(dmg < 0):
                dmg = 0
            self._result.hp_damage = dmg
            if _ruby_truthy(self._result.hp_damage() < 0):
                self._result.hp_damage = 0
        if _ruby_truthy(self.can_burst_power_effect_is(user)):
            dmg = self._result.hp_damage() * MOG_BURST_MODE.BURST_POWER_PERC / 100
            self._result.hp_damage += dmg

    def can_burst_defense_effect_is(self, user):
        if _ruby_truthy(not MOG_BURST_MODE.ENABLE_BURST_DEFENSE):
            return False
        if _ruby_truthy(isinstance(self, Game_Enemy)):
            return False
        if _ruby_truthy(isinstance(user, Game_Actor)):
            return False
        return True

    def can_burst_power_effect_is(self, user):
        if _ruby_truthy(not MOG_BURST_MODE.ENABLE_BURST_POWER):
            return False
        if _ruby_truthy(isinstance(self, Game_Actor)):
            return False
        if _ruby_truthy(isinstance(user, Game_Enemy)):
            return False
        return True

    def execute_burstgauge_points(self, user):
        battler_action = _rescue(lambda: user.actions()[0].item(), None)
        if _ruby_truthy(battler_action == None):
            return
        if _ruby_truthy(g.game_system.burstgauge_data()[3]):
            return
        pre_burst_value = g.game_system.burstgauge()
        value = self.set_burst_points(user, battler_action)
        self.gain_burst_points(value, user, battler_action)
        _aset(g.game_system.burstskill_data(), 0, True if _ruby_truthy(g.game_system.burstskill() >= 100) else False)
        if _ruby_truthy(pre_burst_value.between_is(1, 99) and Array([0, 100]).include_is(g.game_system.burstgauge())):
            return self.set_burst_max_min()

    def set_burst_points(self, user, battler_action):
        if _ruby_truthy(RE_MATCH(battler_action.note(), '<Burst Points = (\\\\d+)>')):
            return int(g.group_1)
        else:
            return 1 + MOG_BURST_MODE.BURST_GAUGE_POINTS + rand(5)

    def set_skill_points(self, user, battler_action):
        if _ruby_truthy(RE_MATCH(battler_action.note(), '<Burst Skill Points = (\\\\d+)>')):
            return int(g.group_1)
        else:
            return 1 + MOG_BURST_MODE.BURST_GAUGE_SKILL_POINTS + rand(5)

    def gain_burst_points(self, value, user, battler_action):
        if _ruby_truthy(not g.game_system.burstgauge_data()[0]):
            if _ruby_truthy(isinstance(user, Game_Enemy)):
                if _ruby_truthy(isinstance(self, Game_Actor) and MOG_BURST_MODE.ENABLE_ACTOR_DAMAGE_POINT):
                    g.game_system.burstgauge -= value / 2
            else:
                g.game_system.burstgauge += value
        else:
            if _ruby_truthy(isinstance(user, Game_Enemy)):
                if _ruby_truthy(isinstance(self, Game_Actor) and MOG_BURST_MODE.ENABLE_ACTOR_DAMAGE_POINT):
                    g.game_system.burstgauge -= value / 2
            else:
                g.game_system.burstgauge -= value
            if _ruby_truthy(isinstance(user, Game_Actor)):
                self.add_burst_attack(user, battler_action)
        if _ruby_truthy(g.game_system.burstgauge() <= 0):
            g.game_system.burstskill = 0
        return _aset(g.game_variables, 90, g.game_system.burstskill())

    def set_burst_max_min(self):
        _aset(g.game_system.burstgauge_data(), 3, True)
        return _aset(g.game_system.burstgauge_data(), 0, self.set_burst_Gauge(g.game_system.burstgauge()))

    def add_burst_attack(self, user, battler_action):
        if _ruby_truthy(not g.game_system.burstskill_active()):
            return
        if _ruby_truthy(user.burst_skill() == battler_action.id()):
            return
        value = self.set_skill_points(user, battler_action)
        if _ruby_truthy(value < 1):
            value = 1
        ov = g.game_system.burstskill()
        ov += value
        if _ruby_truthy(g.game_system.burstskill().between_is(1, 99) and (ov <= 0 or ov >= 100)):
            if _ruby_truthy(g.imported['mog_atb_system']):
                g.game_temp.refresh_actor_command = True
        g.game_system.burstskill += value
        if _ruby_truthy(g.game_system.burstgauge() <= 0):
            g.game_system.burstskill = 0
        return _aset(g.game_variables, 90, g.game_system.burstskill())

    def set_burst_Gauge(self, burst_gauge):
        if _ruby_truthy(g.game_system.burstgauge_data()[0] and burst_gauge == 0):
            return False
        if _ruby_truthy(not g.game_system.burstgauge_data()[0] and burst_gauge == 100):
            return True
        return False
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_burst_gauge_use_item = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        self.clear_burst_attack()
        self.mog_burst_gauge_use_item()
        return _aset(g.game_system.burstgauge_data(), 3, False)

    def clear_burst_attack(self):
        if _ruby_truthy(self._subject == None):
            return
        if _ruby_truthy(not g.game_system.burst_attack_is(self._subject)):
            return
        if _ruby_truthy(self._subject.current_action().item().id() != self._subject.burst_skill()):
            return
        _aset(g.game_system.burstskill_data(), 0, False)
        _aset(g.game_system.burstskill_data(), 3, False)
        _aset(g.game_system.burstskill_data(), 4, None)
        g.game_system.burstskill = 0
    mog_burstattack_command_attack = locals().get('command_attack') or getattr(_base_Scene_Battle, 'command_attack', None)

    def command_attack(self):
        if _ruby_truthy(BattleManager.actor() == None):
            return
        if _ruby_truthy(g.game_system.burst_attack_is(BattleManager.actor()) and (not g.game_system.burstskill_data()[3])):
            self.command_burst_skill()
            return
        return self.mog_burstattack_command_attack()

    def command_burst_skill(self):
        skill = g.data_skills[BattleManager.actor().burst_skill()]
        BattleManager.actor().input().set_attack()
        if _ruby_truthy(Array([0, 2, 3, 4, 5, 6, 8, 10, 11]).include_is(skill.scope())):
            self.next_command()
            if _ruby_truthy(g.imported['actor_picture_cm']):
                self._spriteset.cm_force_hide()
            if _ruby_truthy(g.imported['mog_atb_system']):
                return BattleManager.command_end()
        else:
            return self.select_enemy_selection()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    mog_burstgauge_turn_end = locals().get('turn_end') or getattr(_base_BattleManager, 'turn_end', None)

    @_classmethod
    def turn_end(self):
        self.mog_burstgauge_turn_end()
        _aset(g.game_system.burstgauge_data(), 3, False)
        _aset(g.game_system.burstskill_data(), 3, False)
        return _aset(g.game_system.burstskill_data(), 4, None)
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):
    mog_burstgauge_add_attack_command = locals().get('add_attack_command') or getattr(_base_Window_ActorCommand, 'add_attack_command', None)

    def add_attack_command(self):
        if _ruby_truthy(g.game_system.burstskill_data()[4] == self._actor and g.game_system.burstskill_data()[3]):
            _aset(g.game_system.burstskill_data(), 3, False)
            _aset(g.game_system.burstskill_data(), 4, None)
        if _ruby_truthy(g.game_system.burst_attack_is(self._actor) and (not g.game_system.burstskill_data()[3])):
            self.add_command(MOG_BURST_MODE.BURST_SKILL_WORD, 'attack', self._actor.attack_usable_is())
            return
        return self.mog_burstgauge_add_attack_command()
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
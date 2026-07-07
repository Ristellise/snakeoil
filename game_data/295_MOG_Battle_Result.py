# Transpiled by SnakeOil
_base_MOG_BATLE_RESULT = globals().get('MOG_BATLE_RESULT', RubyObject)

class MOG_BATLE_RESULT(_base_MOG_BATLE_RESULT):
    RESULT_EXP_POSITION = Array([440, 80])
    RESULT_GOLD_POSITION = Array([476, 125])
    RESULT_LEVELWORD_POSITION = Array([0, 0])
    RESULT_LEVEL_POSITION = Array([230, -7])
    RESULT_PARAMETER_POSITION = Array([70, 70])
    RESULT_NEW_SKILL_POSITION = Array([240, 230])
    RESULT_LEVELUP_ANIMATION_ID = 37
MOG_BATLE_RESULT = _reopen_class(MOG_BATLE_RESULT, _base_MOG_BATLE_RESULT)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_battler_result', True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('level_parameter')
    attr_accessor('level_parameter_old')
    attr_accessor('result')
    attr_accessor('battle_end')
    mog_result_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._level_parameter = Array([])
        self._level_parameter_old = Array([])
        self._result = False
        self._battle_end = False
        self.mog_result_initialize()

    def sprite_visible(self):
        if _ruby_truthy(g.game_message.visible()):
            return False
        if _ruby_truthy(g.game_temp.battle_end()):
            return False
        return True
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    mog_result_display_level_up = locals().get('display_level_up') or getattr(_base_Game_Actor, 'display_level_up', None)

    def display_level_up(self, new_skills):
        if _ruby_truthy(g.game_temp.result()):
            g.game_temp.level_parameter = Array([self._level, new_skills])
            return
        return self.mog_result_display_level_up(new_skills)
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def process_victory(self):
        self.play_battle_end_me()
        self.replay_bgm_and_bgs()
        self.battle_end(0)
        SceneManager.return_()
        return True
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_battle_result_pre_terminate = locals().get('pre_terminate') or getattr(_base_Scene_Battle, 'pre_terminate', None)

    def pre_terminate(self):
        if _ruby_truthy(self.can_enable_battle_result_is()):
            self.execute_result()
        return self.mog_battle_result_pre_terminate()

    def can_enable_battle_result_is(self):
        if _ruby_truthy(not g.game_troop.all_dead_is()):
            return False
        if _ruby_truthy(g.game_party.members().empty_is()):
            return False
        if _ruby_truthy(g.game_party.all_dead_is()):
            return False
        return True

    def execute_result(self):
        result = Battle_Result()
        if _ruby_truthy(g.imported['mog_combo_count']):
            _aset(g.game_temp.combo_hit(), 2, _rescue(lambda: 0, None))
        self._status_window.visible = False
        if _ruby_truthy(g.imported['mog_battle_command_ex']):
            if _ruby_truthy(self._window_actor_face != None):
                self._window_actor_face.visible = False

        def _block_1437():
            result.update()
            self._spriteset.update()
            Graphics.update()
            Input.update()
            if _ruby_truthy(result.victory_phase() == 10):
                raise BreakFromBlock()
        loop(_block_1437)
        return result.dispose()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):
    include(lambda: MOG_BATLE_RESULT)
    attr_accessor('victory_phase')

    def __init__(self):
        g.game_temp.battle_end = True
        g.game_temp.result = True
        self._victory_phase = 0
        self._victory_wait_duration = 0
        self._fade_result_window = False
        self.create_victory_sprites()

    def create_victory_sprites(self):
        self._result_number = Cache.system(RubyString('Result_Number_1'))
        self._result_number2 = Cache.system(RubyString('Result_Number_2'))
        self._result_cw = self._result_number.width() / 10
        self._result_ch = self._result_number.height() / 2
        self._result2_cw = self._result_number2.width() / 10
        self._result2_ch = self._result_number2.height() / 2
        self.create_victory_text()
        self.create_victory_layout()
        self.create_victory_exp()
        self.create_victory_gold()
        return self.create_window_treasure()

    def victory_wait_is(self):
        if _ruby_truthy(self._victory_wait_duration <= 0):
            return False
        self._victory_wait_duration -= 1
        return True

    def end_victory(self):
        self._victory_wait_duration = 10
        return self.dispose()

    def create_victory_layout(self):
        if _ruby_truthy(self._victory_layout_sprite != None):
            return
        self._victory_layout_sprite = Sprite()
        self._victory_layout_sprite.z = 1001
        self._victory_layout_sprite.bitmap = Cache.system(RubyString('Result_Layout'))
        self._victory_layout_sprite.zoom_x = 2.0
        self._victory_layout_sprite.opacity = 0

    def create_victory_text(self):
        if _ruby_truthy(self._victory_sprite != None):
            return
        self._victory_sprite = Sprite()
        self._victory_sprite.z = 1000
        self._victory_sprite.bitmap = Cache.system(RubyString('Result'))
        self._victory_sprite.ox = self._victory_sprite.width() / 2
        self._victory_sprite.oy = self._victory_sprite.height() / 2
        self._victory_sprite.x = self._victory_sprite.ox()
        self._victory_sprite.y = self._victory_sprite.oy()
        self._victory_sprite.zoom_x = 1.5
        self._victory_sprite.zoom_y = 1.5
        self._victory_sprite.opacity = 0
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def dispose(self):
        g.game_temp.result = False
        self._victory_sprite.bitmap().dispose()
        self._victory_sprite.dispose()
        self._victory_layout_sprite.bitmap().dispose()
        self._victory_layout_sprite.dispose()
        self._exp_number.bitmap().dispose()
        self._exp_number.dispose()
        self._gold_number.bitmap().dispose()
        self._gold_number.dispose()
        self._result_number.dispose()
        self._window_treasure.dispose()
        self.dispose_level_up()
        self._result_number.dispose()
        self._result_number2.dispose()
        return self._tr_viewport.dispose()

    def dispose_result_actor_bitmap(self):
        if _ruby_truthy(self._result_actor_sprite == None):
            return
        if _ruby_truthy(self._result_actor_sprite.bitmap() == None):
            return
        return self._result_actor_sprite.bitmap().dispose()

    def dispose_level_up(self):
        if _ruby_truthy(self._levelup_layout == None):
            return
        self._levelup_layout.bitmap().dispose()
        self._levelup_layout.dispose()
        self._levelup_word.bitmap().dispose()
        self._levelup_word.dispose()
        self._result_actor_sprite.bitmap().dispose()
        self._result_actor_sprite.dispose()
        self._parameter_sprite.bitmap().dispose()
        self._parameter_sprite.dispose()
        self._level_sprite.bitmap().dispose()
        self._level_sprite.dispose()
        if _ruby_truthy(self._new_skill_window):
            return self._new_skill_window.dispose()
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def update(self):
        g.game_temp.battle_end = True
        if _ruby_truthy(g.mog_rgss3_pause != None):
            if _ruby_truthy(MOG_PAUSE.PAUSE_SCENE_BATTLE):
                self.update_pause()
        if _ruby_truthy(self._victory_phase == None):
            return
        if _ruby_truthy(self._fade_result_window):
            self.update_victory_fade()
        if _ruby_truthy(self.victory_wait_is()):
            return
        if self._victory_phase == 0:
            self.update_victory_initial()
        elif self._victory_phase == 1:
            self.update_victory_initial2()
        elif self._victory_phase == 2:
            self.update_victory_initial3()
        elif self._victory_phase == 3:
            self.update_victory_exp()
        elif self._victory_phase == 4:
            self.update_victory_gold()
        elif self._victory_phase == 5:
            self.update_victory_item()
        elif self._victory_phase == 6:
            self.update_victory_levelup()
        elif self._victory_phase == 9:
            self.update_skip_result()
        if _ruby_truthy(Input.trigger_is('C')):
            if _ruby_truthy(self._victory_phase == 10):
                return self.end_victory()
            elif _ruby_truthy(self._victory_phase.between_is(1, 5)):
                Sound.play_cursor()
                self._victory_phase = 9
            elif True:
                pass

    def update_skip_result(self):
        self._victory_sprite.opacity -= 10
        self._victory_sprite.visible = False
        self._victory_layout_sprite.opacity += 10
        self._victory_layout_sprite.zoom_x = 1.0
        self._gold_number.opacity += 10
        self._gold_number.zoom_x = 1.0
        self._gold_number.zoom_y = 1.0
        self._exp_number.opacity += 10
        self._exp_number.zoom_x = 1.0
        self._exp_number.zoom_y = 1.0
        self._window_treasure.contents_opacity += 10
        if _ruby_truthy(self._exp_old != self._exp_total):
            self._exp_old = self._exp_total
            self.refresh_exp_number()
        if _ruby_truthy(self._gold_total):
            self._gold_old = self._gold_total
            self.refresh_gold_number()
        self._window_treasure.x = 0
        if _ruby_truthy(self._window_treasure.contents_opacity() == 255):
            return self.update_victory_item()

    def update_victory_fade(self):
        fade_speed = 10
        self._victory_sprite.opacity -= fade_speed
        self._victory_layout_sprite.opacity -= fade_speed
        self._gold_number.opacity -= fade_speed
        self._exp_number.opacity -= fade_speed
        self._window_treasure.contents_opacity -= fade_speed

    def update_victory_initial(self):
        self._victory_sprite.zoom_x -= 0.01
        self._victory_sprite.zoom_y -= 0.01
        self._victory_sprite.opacity += 10
        if _ruby_truthy(self._victory_sprite.zoom_x() <= 1.0):
            self._victory_sprite.zoom_x = 1
            self._victory_sprite.zoom_y = 1
            self._victory_sprite.opacity = 255
            self._victory_phase = 1
            self._victory_wait_duration = 20

    def update_victory_initial2(self):
        self._victory_sprite.zoom_x += 0.01
        self._victory_sprite.zoom_y += 0.01
        self._victory_sprite.opacity -= 10
        if _ruby_truthy(self._victory_sprite.opacity() <= 0):
            self._victory_sprite.zoom_x = 1
            self._victory_sprite.zoom_y = 1
            self._victory_sprite.opacity = 0
            self._victory_phase = 2

    def update_victory_initial3(self):
        self._victory_layout_sprite.zoom_x -= 0.02
        self._victory_layout_sprite.opacity += 10
        if _ruby_truthy(self._victory_layout_sprite.zoom_x() <= 1.0):
            self._victory_layout_sprite.zoom_x = 1
            self._victory_layout_sprite.opacity = 255
            self._victory_phase = 3
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def create_victory_exp(self):
        self._exp_number = Sprite()
        self._exp_number.bitmap = Bitmap(self._result_number.width(), self._result_ch)
        self._exp_number.z = 1002
        self._exp_number.y = self.RESULT_EXP_POSITION[1]
        self._exp_number.zoom_x = 2
        self._exp_number.zoom_y = 2
        self._exp_total = g.game_troop.exp_total()
        self._exp_number.opacity = 0
        self._exp_old = 0
        self._exp_ref = _rescue(lambda: (1 * self._exp_total / 111).truncate(), None)
        if _ruby_truthy(self._exp_ref < 1 or self._exp_ref == None):
            self._exp_ref = 1
        if _ruby_truthy(self._exp_total == 0):
            self._exp_ref = 0
        return self.refresh_exp_number()

    def update_victory_exp(self):
        self.update_exp_sprite()
        return self.update_exp_number()

    def update_exp_sprite(self):
        self._exp_number.opacity += 15
        if _ruby_truthy(self._exp_number.zoom_x() > 1.0):
            self._exp_number.zoom_x -= 0.03
            if _ruby_truthy(self._exp_number.zoom_x() <= 1.0):
                self._exp_number.zoom_x = 1.0
        self._exp_number.zoom_y = self._exp_number.zoom_x()
        if _ruby_truthy(self._exp_old >= self._exp_total and self._exp_number.zoom_x() == 1.0):
            self._victory_phase = 4
            return Sound.play_cursor()

    def refresh_exp_number(self):
        self._exp_number.bitmap().clear()
        return self.draw_result_exp(self._exp_old, 0, 0)

    def update_exp_number(self):
        if _ruby_truthy(self._exp_old == self._exp_total):
            return
        self._exp_old += self._exp_ref
        if _ruby_truthy(self._exp_old > self._exp_total):
            self._exp_old = self._exp_total
        return self.refresh_exp_number()

    def draw_result_exp(self, value, x, y):
        ncw = self._result_cw
        nch = self._result_ch
        number = str(abs(value)).split('')
        x2 = x - len(number) * ncw
        self._exp_number.ox = len(number) * ncw / 2
        self._exp_number.oy = self._result_ch / 2
        self._exp_number.x = self.RESULT_EXP_POSITION[0] + self._result_cw + self._exp_number.ox() - len(number) * ncw
        for r in range(0, len(number) - 1 + 1):
            number_abs = int(number[r])
            nsrc_rect = Rect(ncw * number_abs, 0, ncw, nch)
            self._exp_number.bitmap().blt(x + ncw * r, y, self._result_number, nsrc_rect)
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def create_victory_gold(self):
        self._gold_number = Sprite()
        self._gold_number.bitmap = Bitmap(self._result_number.width(), self._result_ch)
        self._gold_number.z = 1002
        self._gold_number.y = self.RESULT_GOLD_POSITION[1]
        self._gold_number.opacity = 0
        self._gold_number.zoom_x = 2
        self._gold_number.zoom_y = 2
        self._gold_total = g.game_troop.gold_total()
        self._gold_old = 0
        self._gold_ref = _rescue(lambda: (1 * self._gold_total / 111).truncate(), None)
        if _ruby_truthy(self._gold_ref < 1 or self._gold_ref == None):
            self._gold_ref = 1
        if _ruby_truthy(self._gold_total == 0):
            self._gold_ref = 0
        g.game_party.gain_gold(g.game_troop.gold_total())
        return self.refresh_gold_number()

    def update_victory_gold(self):
        self.update_gold_sprite()
        return self.update_gold_number()

    def update_gold_sprite(self):
        self._gold_number.opacity += 15
        if _ruby_truthy(self._gold_number.zoom_x() > 1.0):
            self._gold_number.zoom_x -= 0.03
            if _ruby_truthy(self._gold_number.zoom_x() <= 1.0):
                self._gold_number.zoom_x = 1.0
        self._gold_number.zoom_y = self._gold_number.zoom_x()
        if _ruby_truthy(self._gold_old >= self._gold_total and self._gold_number.zoom_x() == 1.0):
            self._victory_phase = 5
            return Sound.play_cursor()

    def refresh_gold_number(self):
        self._gold_number.bitmap().clear()
        return self.draw_result_gold(self._gold_old, 0, 0)

    def update_gold_number(self):
        if _ruby_truthy(self._gold_old == self._gold_total):
            return
        self._gold_old += self._gold_ref
        if _ruby_truthy(self._gold_old > self._gold_total):
            self._gold_old = self._gold_total
        return self.refresh_gold_number()

    def draw_result_gold(self, value, x, y):
        ncw = self._result_cw
        nch = self._result_ch
        number = str(abs(value)).split('')
        x2 = x - len(number) * ncw
        self._gold_number.ox = len(number) * ncw / 2
        self._gold_number.oy = self._result_ch / 2
        self._gold_number.x = self.RESULT_GOLD_POSITION[0] + self._result_cw + self._gold_number.ox() - len(number) * ncw
        for r in range(0, len(number) - 1 + 1):
            number_abs = int(number[r])
            nsrc_rect = Rect(ncw * number_abs, self._result_ch, ncw, nch)
            self._gold_number.bitmap().blt(x + ncw * r, y, self._result_number, nsrc_rect)
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def create_window_treasure(self):
        self._tr_viewport = Viewport(-8, 164, Graphics.width() + 32, 118)
        self._tr_viewport.z = 1003
        self._window_treasure = Window_Treasure()
        self._window_treasure.viewport = self._tr_viewport

    def update_victory_item(self):
        self._window_treasure.update()
        self._actor_level = Array([])
        if _ruby_truthy(self._window_treasure.x() != 0 and self._victory_phase >= 6):
            return
        self._victory_phase = 6
        if _ruby_truthy(g.data_system.opt_extra_exp()):
            self._result_member_max = len(g.game_party.members())
        else:
            self._result_member_max = len(g.game_party.battle_members())
        self._result_member_id = 0
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Window_Treasure = globals().get('Window_Treasure', Window_Base)

class Window_Treasure(_base_Window_Treasure):

    def __init__(self):
        super().__init__(-Graphics.width(), -10, Graphics.width() + 32, 288)
        self.opacity = 0
        self.contents_opacity = 0
        self.contents().font().size = 24
        self.contents().font().bold = True
        self.z = 1003
        self._range_max = 256
        self._wait_time = 30
        self._scroll = False
        self.draw_treasure()

    def draw_treasure(self):
        self.contents().clear()
        space_x = Graphics.width() / 3

        def _block_1438(item, index):
            xi = index * space_x - index / 3 * (space_x * 3)
            yi = index / 3 * 32
            g.game_party.gain_item(item, 1)
            return self.draw_item_name(item, xi, yi, True, 140)
        g.game_troop.make_drop_items().each_with_index(_block_1438)
        self._range_max = len(g.game_troop.make_drop_items()) / 3 * 32
        if _ruby_truthy(len(g.game_troop.make_drop_items()) > 12):
            self._scroll = True

    def update(self):
        super().update()
        self.contents_opacity += 10
        if _ruby_truthy(self.x() < 0):
            self.x += 15
            if _ruby_truthy(self.x() >= 0):
                self.x = 0
                Sound.play_cursor()
        if _ruby_truthy((self._scroll and self.contents_opacity() == 255) and self.x() == 0):
            if _ruby_truthy(self._wait_time > 0):
                self._wait_time -= 1
            if _ruby_truthy(self._wait_time > 0):
                return
            self.y -= 1
            if _ruby_truthy(self.y() < -self._range_max):
                self.y = 128
            if _ruby_truthy(self.y() == -10):
                self._wait_time = 30
Window_Treasure = _reopen_class(Window_Treasure, _base_Window_Treasure)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def create_levelup(self):
        if _ruby_truthy(self._levelup_layout == None):
            self._levelup_layout = Sprite()
            self._levelup_layout.z = 1000
            self._levelup_layout.bitmap = Cache.system(RubyString('Result_Levelup'))
        if _ruby_truthy(self._levelup_word == None):
            self._levelup_word = Sprite()
            self._levelup_word.z = 1001
            self._levelup_word.bitmap = Cache.system(RubyString('Result_Levelword'))
            self._levelup_word.ox = self._levelup_word.bitmap().width() / 2
            self._levelup_word.oy = self._levelup_word.bitmap().height() / 2
            self._levelup_word.x = self._levelup_word.ox() + self.RESULT_LEVELWORD_POSITION[0]
            self._levelup_word.y = self._levelup_word.oy() + self.RESULT_LEVELWORD_POSITION[1]
        self._levelup_word.blend_type = 1
        self._levelup_word.zoom_x = 2
        self._levelup_word.zoom_y = 2

    def create_parameter_number(self):
        if _ruby_truthy(self._parameter_sprite == None):
            self._parameter_sprite = Sprite()
            self._parameter_sprite.bitmap = Bitmap(250, 220)
            self._parameter_sprite.z = 1001
            self._parameter_sprite.x = self.RESULT_PARAMETER_POSITION[0]
            self._parameter_sprite.y = self.RESULT_PARAMETER_POSITION[1]
            self._parameter_sprite.bitmap().font().size = 16
            self._parameter_sprite.bitmap().font().bold = True
        return self.refresh_parameter()

    def refresh_parameter(self):
        self._parameter_animation = 0
        self._parameter_sprite.bitmap().clear()
        self._parameter_sprite.opacity = 0
        self._parameter_sprite.x = self.RESULT_PARAMETER_POSITION[0] - 200
        actor_old = g.game_temp.level_parameter_old()
        self.draw_result_parameter(self._actor_result.mhp(), actor_old[1], 0, 28 * 0)
        self.draw_result_parameter(self._actor_result.mmp(), actor_old[2], 0, 28 * 1)
        self.draw_result_parameter(self._actor_result.atk(), actor_old[3], 0, 28 * 2)
        self.draw_result_parameter(self._actor_result.def_(), actor_old[4], 0, 28 * 3)
        self.draw_result_parameter(self._actor_result.mat(), actor_old[5], 0, 28 * 4)
        self.draw_result_parameter(self._actor_result.mdf(), actor_old[6], 0, 28 * 5)
        self.draw_result_parameter(self._actor_result.agi(), actor_old[7], 0, 28 * 6)
        return self.draw_result_parameter(self._actor_result.luk(), actor_old[8], 0, 28 * 7)

    def draw_result_parameter(self, value, value2, x, y):
        ncw = self._result2_cw
        nch = self._result2_ch
        number = str(abs(value)).split('')
        x2 = x + len(number) * ncw + 16
        for r in range(0, len(number) - 1 + 1):
            number_abs = int(number[r])
            nsrc_rect = Rect(ncw * number_abs, 0, ncw, nch)
            self._parameter_sprite.bitmap().blt(x + ncw * r, y, self._result_number2, nsrc_rect)
        value3 = value - value2
        par = RubyString('')
        if _ruby_truthy(value > value2):
            par = RubyString('+')
            self._parameter_sprite.bitmap().font().color = Color(50, 255, 255)
        elif _ruby_truthy(value < value2):
            par = RubyString('')
            self._parameter_sprite.bitmap().font().color = Color(255, 155, 100)
        elif True:
            pass
        if _ruby_truthy(value == value2):
            return
        return self._parameter_sprite.bitmap().draw_text(x2, y - 8, 100, 32, str(par) + str(value3), 0)

    def create_result_actor(self):
        if _ruby_truthy(self._result_actor_sprite == None):
            self._result_actor_sprite = Sprite()
            self._result_actor_sprite.z = 999
        self.dispose_result_actor_bitmap()
        self._result_actor_sprite.bitmap = Cache.picture(RubyString('Actor') + str(self._actor_result.id()))
        self._result_actor_org = Array([380 - self._result_actor_sprite.bitmap().width() / 2, Graphics.height() - self._result_actor_sprite.bitmap().height()])
        self._result_actor_sprite.x = self._result_actor_org[0] + 200
        self._result_actor_sprite.y = self._result_actor_org[1]
        self._result_actor_sprite.opacity = 0

    def check_new_skill(self):
        self._new_skills = g.game_temp.level_parameter()[1]
        self._new_skills_index = 0

    def show_new_skill(self, start=False):
        if not _ruby_truthy(start):
            Sound.play_recovery()
        self._new_skill_window.draw_new_skill(self._new_skills[self._new_skills_index])
        self._new_skills_index += 1
        if _ruby_truthy(self._new_skills_index == len(self._new_skills) or self._new_skills[self._new_skills_index] == None):
            self._new_skills = None

    def check_level_up(self):
        if _ruby_truthy(self._new_skills != None and (not self._new_skills.empty_is())):
            self.show_new_skill()
            return
        for battler_id in range(self._result_member_id, self._result_member_max + 1):
            actor_result = g.game_party.members()[self._result_member_id]
            g.game_temp.level_parameter = Array([])
            g.game_temp.level_parameter_old = Array([])
            g.game_temp.level_parameter_old = _rescue(lambda: Array([actor_result.level(), actor_result.mhp(), actor_result.mmp(), actor_result.atk(), actor_result.def_(), actor_result.mat(), actor_result.mdf(), actor_result.agi(), actor_result.luk()]), None)
            self._result_member_id += 1
            self._new_skills = None
            self._new_skills_index = 0
            if _ruby_truthy(self._result_member_id > len(g.game_party.battle_members())):
                g.game_temp.level_parameter = Array([])
                g.game_temp.level_parameter_old = Array([])
                continue
            if _ruby_truthy(g.game_temp.level_parameter() != None and (not g.game_temp.level_parameter().empty_is())):
                self.show_level_result()
                break
        if _ruby_truthy(not g.game_temp.level_parameter().empty_is()):
            return
        if _ruby_truthy(self._result_member_id >= self._result_member_max):
            self._victory_phase = 10

    def create_level(self):
        if _ruby_truthy(self._level_sprite == None):
            self._level_sprite = Sprite()
            self._level_sprite.bitmap = Bitmap(200, 64)
            self._level_sprite.z = 1002
        self._level_sprite.bitmap().font().size = 48
        self._level_sprite.bitmap().font().bold = True
        self._level_sprite.x = self.RESULT_LEVEL_POSITION[0]
        self._level_sprite.y = self.RESULT_LEVEL_POSITION[1]
        self._level_sprite.bitmap().clear()
        self._level_sprite.bitmap().font().color = Color(255, 255, 255)
        self._level_sprite.bitmap().draw_text(0, 0, 100, 64, self._actor_result.level(), 1)
        levelup = self._actor_result.level() - g.game_temp.level_parameter_old()[0]
        self._level_sprite.bitmap().font().color = Color(50, 255, 255)
        self._level_sprite.bitmap().font().size = 18
        return self._level_sprite.bitmap().draw_text(80, 0, 100, 64, RubyString('+') + str(levelup), 0)

    def create_new_skill_window(self):
        if _ruby_truthy(self._new_skill_window == None):
            self._new_skill_window = Window_Result_Skill()
        self._new_skill_window.x = self.RESULT_NEW_SKILL_POSITION[0]
        self._new_skill_window.y = self.RESULT_NEW_SKILL_POSITION[1]
        self.check_new_skill()
        if _ruby_truthy(self._new_skills != None and (not self._new_skills.empty_is())):
            return self.show_new_skill()
        else:
            self._new_skill_window.x = -Graphics.width()

    def show_level_result(self):
        Sound.play_cursor()
        self._actor_result = _rescue(lambda: g.game_party.members()[self._result_member_id - 1], None)
        if _ruby_truthy(self._actor_result == None):
            return
        self._actor_result.animation_id = self.RESULT_LEVELUP_ANIMATION_ID
        self._fade_result_window = True
        self.create_levelup()
        self.create_level()
        self.create_parameter_number()
        self.create_result_actor()
        return self.create_new_skill_window()
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Battle_Result = globals().get('Battle_Result', RubyObject)

class Battle_Result(_base_Battle_Result):

    def update_victory_levelup(self):
        if _ruby_truthy(Input.trigger_is('C')):
            self.check_level_up()
        self.update_show_levelup()
        if _ruby_truthy(self._levelup_layout == None):
            return self._window_treasure.update()
        else:
            self._window_treasure.contents_opacity -= 15

    def update_show_levelup(self):
        if _ruby_truthy(self._levelup_layout == None):
            return
        if _ruby_truthy(self._result_actor_sprite == None):
            return
        self._new_skill_window.update()
        if _ruby_truthy(self._result_actor_sprite.x() > self._result_actor_org[0]):
            self._result_actor_sprite.x -= 5
            self._result_actor_sprite.opacity += 7
            if _ruby_truthy(self._result_actor_sprite.x() <= self._result_actor_org[0]):
                self._result_actor_sprite.x = self._result_actor_org[0]
                self._result_actor_sprite.opacity = 255
        if _ruby_truthy(self._levelup_word.zoom_x() > 1.0):
            self._levelup_word.zoom_x -= 0.03
            if _ruby_truthy(self._levelup_word.zoom_x() < 1.0):
                self._levelup_word.zoom_x = 1.0
                self._levelup_word.blend_type = 0
        self._levelup_word.zoom_y = self._levelup_word.zoom_x()
        if _ruby_truthy(self._parameter_sprite.x() < self.RESULT_PARAMETER_POSITION[0]):
            self._parameter_sprite.opacity += 13
            self._parameter_sprite.x += 5
            if _ruby_truthy(self._parameter_sprite.x() >= self.RESULT_PARAMETER_POSITION[0]):
                self._parameter_sprite.opacity = 255
                self._parameter_sprite.x = self.RESULT_PARAMETER_POSITION[0]
Battle_Result = _reopen_class(Battle_Result, _base_Battle_Result)
_base_Window_Result_Skill = globals().get('Window_Result_Skill', Window_Base)

class Window_Result_Skill(_base_Window_Result_Skill):

    def __init__(self):
        super().__init__(0, 0, 270, 58)
        self.opacity = 160
        self.contents_opacity = 255
        self.contents().font().bold = True
        self.z = 1003
        self._animation_time = 999
        self._org = Array([MOG_BATLE_RESULT.RESULT_NEW_SKILL_POSITION[0], MOG_BATLE_RESULT.RESULT_NEW_SKILL_POSITION[1]])

    def draw_new_skill(self, skill):
        self.contents().clear()
        self.contents().font().size = 16
        self.contents().font().color = Color(100, 200, 100)
        self.contents().draw_text(0, 0, 100, 32, RubyString('New Skill'), 0)
        self.contents().font().color = Color(255, 255, 255)
        self.draw_item_name_skill(skill, 70, 0, True, 170)
        self.x = self._org[0]
        self.y = self._org[1]
        self._animation_time = 0
        self.opacity = 0
        self.contents_opacity = 0

    def draw_item_name_skill(self, item, x, y, enabled=True, width=172):
        if not _ruby_truthy(item):
            return
        self.draw_icon(item.icon_index(), x, y, enabled)
        self.change_color(self.normal_color(), enabled)
        return self.draw_text(x + 24, y + 4, width, self.line_height(), item.name())

    def update(self):
        super().update()
        if _ruby_truthy(self._animation_time == 999):
            return
        if _ruby_truthy(self._animation_time != 999):
            self._animation_time += 1
        if self._animation_time in range(0, 30 + 1):
            self.y -= 1
            self.opacity += 5
            self.contents_opacity += 5
        elif self._animation_time in range(31, 60 + 1):
            self.y += 1
            self.opacity += 5
            self.contents_opacity += 5
        else:
            self.y = self._org[1]
            self.opacity = 255
            self.contents_opacity = 255
            self._animation_time = 999
Window_Result_Skill = _reopen_class(Window_Result_Skill, _base_Window_Result_Skill)
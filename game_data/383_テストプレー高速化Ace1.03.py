# Transpiled by SnakeOil
_base_SpeedUp = globals().get('SpeedUp', RubyObject)

class SpeedUp(_base_SpeedUp):
    SPEED_RATE = 2
    TEST = True
    SWITCH_A = 999
    SWITCH_B = 999
    MESSAGE_BUTTON = True
    MESSAGE_SWITCH = True
    NOBATTLE_BUTTON = True
    NOBATTLE_SWITCH = True
    INBATTLE_BUTTON = True
    INBATTLE_SWITCH = True
    INPUT_SPEED = 'R'
    INPUT_BATTLE_WIN = 'Y'
    INPUT_SWITCH_A = 'Z'
    TIME_NO_SPD = True
SpeedUp = _reopen_class(SpeedUp, _base_SpeedUp)
_base_SpeedUp = globals().get('SpeedUp', RubyObject)

class SpeedUp(_base_SpeedUp):

    @_classmethod
    def xp_style_is(self):
        return g.lnx_include != None and g.lnx_include['lnx11a'] != None
SpeedUp = _reopen_class(SpeedUp, _base_SpeedUp)
_base_DataManager = globals().get('DataManager', object)

class DataManager(_base_DataManager):
    setup_new_game_spd = locals().get('setup_new_game') or getattr(_base_DataManager, 'setup_new_game', None)

    @_classmethod
    def setup_new_game(self):
        self.setup_new_game_spd()
        Graphics.spd_frame_count = 0
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    on_before_save_spd = locals().get('on_before_save') or getattr(_base_Game_System, 'on_before_save', None)

    def on_before_save(self):
        self._spd_frames_on_save = Graphics.spd_frame_count()
        self.on_before_save_spd()
        return self.show_spd_playtime()
    on_after_load_spd = locals().get('on_after_load') or getattr(_base_Game_System, 'on_after_load', None)

    def on_after_load(self):
        Graphics.spd_frame_count = self._spd_frames_on_save
        self.on_after_load_spd()
        return self.show_spd_playtime()

    def playtime_count(self, count):
        return count / Graphics.frame_rate()

    def playtime_s_count(self, count):
        hour = self.playtime_count(count) / 60 / 60
        min = self.playtime_count(count) / 60 % 60
        sec = self.playtime_count(count) % 60
        return sprintf(RubyString('%02d:%02d:%02d'), hour, min, sec)

    def playtime_s(self):
        count = Graphics.spd_frame_count() if _ruby_truthy(SpeedUp.TIME_NO_SPD) else Graphics.frame_count()
        return self.playtime_s_count(count)

    def show_spd_playtime(self):
        text = sprintf(RubyString('(テストプレー高速化)\u3000プレイ時間\u3000早送り込み[%s]\u3000早送り抜き[%s]'), self.playtime_s_count(Graphics.frame_count()), self.playtime_s_count(Graphics.spd_frame_count()))
        return print(text)
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):

    def change_switch_a(self):
        if _ruby_truthy(SpeedUp.SWITCH_A == 0):
            return False
        if _ruby_truthy(SpeedUp.SWITCH_B == 0):
            return False
        if _ruby_truthy(g.game_switches[SpeedUp.SWITCH_B] == False):
            return False
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return Graphics.test_is() or SpeedUp.INBATTLE_SWITCH
        else:
            return Graphics.test_is() or SpeedUp.NOBATTLE_SWITCH
    update_basic_spd = locals().get('update_basic') or getattr(_base_Scene_Base, 'update_basic', None)

    def update_basic(self):
        if _ruby_truthy(Input.trigger_is(SpeedUp.INPUT_SWITCH_A) and self.change_switch_a()):
            _aset(g.game_switches, SpeedUp.SWITCH_A, not g.game_switches[SpeedUp.SWITCH_A])
        return self.update_basic_spd()
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
_base_Graphics = globals().get('Graphics', object)

class Graphics(_base_Graphics):

    @_classmethod
    def spd_frame_count(self):
        if _ruby_truthy(self._spd_frame_count == None):
            self._spd_frame_count = Graphics.frame_count()
        return self._spd_frame_count

    @_classmethod
    def set_spd_frame_count(self, count):
        self._spd_frame_count = count

    @_classmethod
    def test_is(self):
        return g.TEST and SpeedUp.TEST

    @_classmethod
    def speedup_on_is(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return self.can_battle_speedup_is()
        else:
            return self.can_normal_speedup_is()

    @_classmethod
    def can_normal_speedup_is(self):
        a = (self.test_is() or SpeedUp.NOBATTLE_BUTTON) and Input.press_is(SpeedUp.INPUT_SPEED)
        b = (self.test_is() or SpeedUp.NOBATTLE_SWITCH) and g.game_switches[SpeedUp.SWITCH_A]
        return a ^ b

    @_classmethod
    def can_battle_speedup_is(self):
        a = (self.test_is() or SpeedUp.INBATTLE_BUTTON) and Input.press_is(SpeedUp.INPUT_SPEED)
        b = (self.test_is() or SpeedUp.INBATTLE_SWITCH) and g.game_switches[SpeedUp.SWITCH_A]
        return a ^ b

    @_classmethod
    def can_message_no_wait_is(self):
        a = (self.test_is() or SpeedUp.MESSAGE_BUTTON) and Input.press_is(SpeedUp.INPUT_SPEED)
        b = (self.test_is() or SpeedUp.MESSAGE_SWITCH) and g.game_switches[SpeedUp.SWITCH_A]
        return a ^ b

    @_classmethod
    def can_message_skip_input_is(self):
        a = (self.test_is() or SpeedUp.MESSAGE_BUTTON) and Input.press_is(SpeedUp.INPUT_SPEED)
        b = (self.test_is() or SpeedUp.MESSAGE_SWITCH) and g.game_switches[SpeedUp.SWITCH_A]
        return a ^ b

    @_classmethod
    def can_all_enemy_kill_is(self):
        return (g.TEST and Input.trigger_is(SpeedUp.INPUT_BATTLE_WIN)) and (not g.game_troop.all_dead_is())
    update_spd = locals().get('update') or getattr(_base_Graphics, 'update', None)

    @_classmethod
    def update(self):
        if _ruby_truthy(Graphics.frame_count() % SpeedUp.SPEED_RATE > 0 and self.speedup_on_is()):
            Graphics.frame_count += 1
        else:
            Graphics.spd_frame_count += 1
            return self.update_spd()
    wait_spd = locals().get('wait') or getattr(_base_Graphics, 'wait', None)

    @_classmethod
    def wait(self, duration):
        if _ruby_truthy(self.speedup_on_is()):
            duration /= SpeedUp.SPEED_RATE
        return self.wait_spd(duration)
    fadein_spd = locals().get('fadein') or getattr(_base_Graphics, 'fadein', None)

    @_classmethod
    def fadein(self, duration):
        if _ruby_truthy(self.speedup_on_is()):
            duration /= SpeedUp.SPEED_RATE
        return self.fadein_spd(duration)
    fadeout_spd = locals().get('fadeout') or getattr(_base_Graphics, 'fadeout', None)

    @_classmethod
    def fadeout(self, duration):
        if _ruby_truthy(self.speedup_on_is()):
            duration /= SpeedUp.SPEED_RATE
        return self.fadeout_spd(duration)
    transition_spd = locals().get('transition') or getattr(_base_Graphics, 'transition', None)

    @_classmethod
    def transition(self, duration=10, filename=RubyString(''), vague=40):
        if _ruby_truthy(self.speedup_on_is()):
            duration /= SpeedUp.SPEED_RATE
        return self.transition_spd(duration, filename, vague)
Graphics = _reopen_class(Graphics, _base_Graphics)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):

    def wait_for_one_character(self):
        self.update_show_fast()
        if not _ruby_truthy((self._show_fast or self._line_show_fast) or Graphics.can_message_no_wait_is()):
            return Fiber.yield_()

    def input_pause(self):
        self.pause = True
        self.wait(10)
        while not _ruby_truthy((Input.trigger_is('B') or Input.trigger_is('C')) or Graphics.can_message_skip_input_is()):
            Fiber.yield_()
        Input.update()
        self.pause = False
Window_Message = _reopen_class(Window_Message, _base_Window_Message)
_base_Window_PartyCommand = globals().get('Window_PartyCommand', Window_Command)

class Window_PartyCommand(_base_Window_PartyCommand):
    process_handling_spd = locals().get('process_handling') or getattr(_base_Window_PartyCommand, 'process_handling', None)

    def process_handling(self):
        if _ruby_truthy(self.active() and g.game_troop.all_dead_is()):
            self.close()
            self.deactivate()
        self.process_handling_spd()
        if _ruby_truthy(self.active() and Graphics.can_all_enemy_kill_is()):
            return SceneManager.scene().all_enemy_kill()
Window_PartyCommand = _reopen_class(Window_PartyCommand, _base_Window_PartyCommand)
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):
    process_handling_spd = locals().get('process_handling') or getattr(_base_Window_ActorCommand, 'process_handling', None)

    def process_handling(self):
        if _ruby_truthy(self.active() and g.game_troop.all_dead_is()):
            self.close()
            self.deactivate()
        self.process_handling_spd()
        if _ruby_truthy(self.active() and Graphics.can_all_enemy_kill_is()):
            return SceneManager.scene().all_enemy_kill()
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def show_fast_is(self):
        return (Input.press_is('A') or Input.press_is('C')) or Graphics.speedup_on_is()

    def all_enemy_kill(self):
        Sound.play_ok()
        for enemy in g.game_troop.members():
            enemy.hp -= 999999
            enemy.perform_collapse_effect()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
# Transpiled by SnakeOil
_base_BATTLE_S_UP = globals().get('BATTLE_S_UP', RubyObject)

class BATTLE_S_UP(_base_BATTLE_S_UP):
    KEY1 = Array(['L'])
    KEY2 = Array(['A'])
    KEY3 = Array([])
    ASPD = 4
    TEST = False
BATTLE_S_UP = _reopen_class(BATTLE_S_UP, _base_BATTLE_S_UP)
if _ruby_truthy(not BATTLE_S_UP.TEST or (BATTLE_S_UP.TEST and (g.TEST or g.BTEST))):
    _base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

    class Sprite_Base(_base_Sprite_Base):
        update_animation_speedup = locals().get('update_animation') or getattr(_base_Sprite_Base, 'update_animation', None)

        def update_animation(self):
            number = BATTLE_S_UP.ASPD if _ruby_truthy((SceneManager.scene_is_is(Scene_Battle) and g.game_troop.show_fast_extra()) and (g.game_troop.show_fast_extra_flag2() or g.game_troop.show_fast_extra_flag3())) else 1

            def _block_1110():
                return self.update_animation_speedup()
            return _RGSS.times(number, _block_1110)
    Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
    _base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

    class Scene_Battle(_base_Scene_Battle):
        start_sup = locals().get('start') or getattr(_base_Scene_Battle, 'start', None)

        def start(self):
            self.start_sup()
            g.game_troop.show_fast_extra = True
        wait_for_animation_speedup = locals().get('wait_for_animation') or getattr(_base_Scene_Battle, 'wait_for_animation', None)

        def wait_for_animation(self):
            self.show_fast_extra_is()
            self.wait(5)
            return self.wait_for_animation_speedup()
        wait_for_effect_speedup = locals().get('wait_for_effect') or getattr(_base_Scene_Battle, 'wait_for_effect', None)

        def wait_for_effect(self):
            self.show_fast_extra_is()
            self.wait(5)
            return self.wait_for_effect_speedup()
        wait_speedup = locals().get('wait') or getattr(_base_Scene_Battle, 'wait', None)

        def wait(self, duration):
            self.show_fast_extra_is()

            def _block_1111(i):
                if _ruby_truthy(i < duration / 20):
                    return self.update_for_wait()
            _RGSS.times(duration, _block_1111)
            return self.wait_speedup(duration)
        abs_wait_short_speedup = locals().get('abs_wait_short') or getattr(_base_Scene_Battle, 'abs_wait_short', None)

        def abs_wait_short(self):
            self.show_fast_extra_is()
            self.abs_wait(5)
            return self.abs_wait_short_speedup()
        abs_wait_speedup = locals().get('abs_wait') or getattr(_base_Scene_Battle, 'abs_wait', None)

        def abs_wait(self, duration):
            self.show_fast_extra_is()

            def _block_1112(i):
                if _ruby_truthy(i < duration / 20):
                    return self.update_for_wait()
            _RGSS.times(duration, _block_1112)
            return self.abs_wait_speedup(duration)

        def show_fast_extra_is(self):
            return g.game_troop.show_fast_extra() and (g.game_troop.show_fast_extra_flag1() or g.game_troop.show_fast_extra_flag2())
    Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
    _base_Game_Troop = globals().get('Game_Troop', Game_Unit)

    class Game_Troop(_base_Game_Troop):
        attr_accessor('show_fast_extra')
        initialize_h_sp_battle = locals().get('__init__') or getattr(_base_Game_Troop, '__init__', None)

        def __init__(self):
            self.initialize_h_sp_battle()
            self._show_fast_extra = True

        def show_fast_extra_flag1(self):
            BATTLE_S_UP.KEY1.empty_is()

            def _block_1113(k):
                if _ruby_truthy(Input.press_is(k)):
                    return True
            return _RGSS.each(BATTLE_S_UP.KEY1, _block_1113)

        def show_fast_extra_flag2(self):
            BATTLE_S_UP.KEY2.empty_is()

            def _block_1114(k):
                if _ruby_truthy(Input.press_is(k)):
                    return True
            return _RGSS.each(BATTLE_S_UP.KEY2, _block_1114)

        def show_fast_extra_flag3(self):
            BATTLE_S_UP.KEY3.empty_is()

            def _block_1115(k):
                if _ruby_truthy(Input.press_is(k)):
                    return True
            return _RGSS.each(BATTLE_S_UP.KEY3, _block_1115)
    Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
    _base_BattleManager = globals().get('BattleManager', object)

    class BattleManager(_base_BattleManager):
        process_victory_h_sp_battle = locals().get('process_victory') or getattr(_base_BattleManager, 'process_victory', None)

        @_classmethod
        def process_victory(self):
            g.game_troop.show_fast_extra = False
            return self.process_victory_h_sp_battle()
        process_escape_h_sp_battle = locals().get('process_escape') or getattr(_base_BattleManager, 'process_escape', None)

        @_classmethod
        def process_escape(self):
            g.game_troop.show_fast_extra = False
            return self.process_escape_h_sp_battle()
        process_defeat_h_sp_battle = locals().get('process_defeat') or getattr(_base_BattleManager, 'process_defeat', None)

        @_classmethod
        def process_defeat(self):
            g.game_troop.show_fast_extra = False
            return self.process_defeat_h_sp_battle()
    BattleManager = _reopen_class(BattleManager, _base_BattleManager)
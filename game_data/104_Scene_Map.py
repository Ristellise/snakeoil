# Transpiled by SnakeOil
_base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Map(_base_Scene_Map):

    def start(self):
        super().start()
        SceneManager.clear()
        g.game_player.straighten()
        g.game_map.refresh()
        g.game_message.visible = False
        self.create_spriteset()
        self.create_all_windows()
        self._menu_calling = False

    def perform_transition(self):
        if _ruby_truthy(Graphics.brightness() == 0):
            Graphics.transition(0)
            return self.fadein(self.fadein_speed())
        else:
            return super().perform_transition()

    def transition_speed(self):
        return 15

    def pre_terminate(self):
        super().pre_terminate()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            self.pre_battle_scene()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Title)):
            return self.pre_title_scene()

    def terminate(self):
        super().terminate()
        SceneManager.snapshot_for_background()
        self.dispose_spriteset()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return self.perform_battle_transition()

    def update(self):
        super().update()
        g.game_map.update(True)
        g.game_player.update()
        g.game_timer.update()
        self._spriteset.update()
        if _ruby_truthy(self.scene_change_ok_is()):
            return self.update_scene()

    def scene_change_ok_is(self):
        return not g.game_message.busy_is() and (not g.game_message.visible())

    def update_scene(self):
        self.check_gameover()
        if not _ruby_truthy(self.scene_changing_is()):
            self.update_transfer_player()
        if not _ruby_truthy(self.scene_changing_is()):
            self.update_encounter()
        if not _ruby_truthy(self.scene_changing_is()):
            self.update_call_menu()
        if not _ruby_truthy(self.scene_changing_is()):
            return self.update_call_debug()

    def update_for_fade(self):
        self.update_basic()
        g.game_map.update(False)
        return self._spriteset.update()

    def fade_loop(self, duration, _yield_block=None):

        def _block_1062(i):
            _yield_block(255 * (i + 1) / duration)
            return self.update_for_fade()
        return _RGSS.times(duration, _block_1062)

    def fadein(self, duration):

        def _block_1063(v):
            Graphics.brightness = v
        return self.fade_loop(duration, _block_1063)

    def fadeout(self, duration):

        def _block_1064(v):
            Graphics.brightness = 255 - v
        return self.fade_loop(duration, _block_1064)

    def white_fadein(self, duration):

        def _block_1065(v):
            return self._viewport.color().set(255, 255, 255, 255 - v)
        return self.fade_loop(duration, _block_1065)

    def white_fadeout(self, duration):

        def _block_1066(v):
            return self._viewport.color().set(255, 255, 255, v)
        return self.fade_loop(duration, _block_1066)

    def create_spriteset(self):
        self._spriteset = Spriteset_Map()

    def dispose_spriteset(self):
        return self._spriteset.dispose()

    def create_all_windows(self):
        self.create_message_window()
        self.create_scroll_text_window()
        return self.create_location_window()

    def create_message_window(self):
        self._message_window = Window_Message()

    def create_scroll_text_window(self):
        self._scroll_text_window = Window_ScrollText()

    def create_location_window(self):
        self._map_name_window = Window_MapName()

    def update_transfer_player(self):
        if _ruby_truthy(g.game_player.transfer_is()):
            return self.perform_transfer()

    def update_encounter(self):
        if _ruby_truthy(g.game_player.encounter()):
            return SceneManager.call(Scene_Battle)

    def update_call_menu(self):
        if _ruby_truthy(g.game_system.menu_disabled() or g.game_map.interpreter().running_is()):
            self._menu_calling = False
        else:
            try:
                self._menu_calling = self._menu_calling or Input.trigger_is('B')
            except Exception:
                self._menu_calling = Input.trigger_is('B')
            if _ruby_truthy(self._menu_calling and (not g.game_player.moving_is())):
                return self.call_menu()

    def call_menu(self):
        Sound.play_ok()
        SceneManager.call(Scene_Menu)
        return Window_MenuCommand.init_command_position()

    def update_call_debug(self):
        if _ruby_truthy(g.TEST and Input.press_is('F9')):
            return SceneManager.call(Scene_Debug)

    def perform_transfer(self):
        self.pre_transfer()
        g.game_player.perform_transfer()
        return self.post_transfer()

    def pre_transfer(self):
        self._map_name_window.close()
        if g.game_temp.fade_type() == 0:
            return self.fadeout(self.fadeout_speed())
        elif g.game_temp.fade_type() == 1:
            return self.white_fadeout(self.fadeout_speed())

    def post_transfer(self):
        if g.game_temp.fade_type() == 0:
            Graphics.wait(self.fadein_speed() / 2)
            self.fadein(self.fadein_speed())
        elif g.game_temp.fade_type() == 1:
            Graphics.wait(self.fadein_speed() / 2)
            self.white_fadein(self.fadein_speed())
        return self._map_name_window.open()

    def pre_battle_scene(self):
        Graphics.update()
        Graphics
        self._spriteset.dispose_characters()
        BattleManager.save_bgm_and_bgs()
        BattleManager.play_battle_bgm()
        return Sound.play_battle_start()

    def pre_title_scene(self):
        return self.fadeout(self.fadeout_speed_to_title())

    def perform_battle_transition(self):
        Graphics.transition(60, RubyString('Graphics/System/BattleStart'), 100)
        return Graphics

    def fadeout_speed(self):
        return 30

    def fadein_speed(self):
        return 30

    def fadeout_speed_to_title(self):
        return 60
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
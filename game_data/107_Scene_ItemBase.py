# Transpiled by SnakeOil
_base_Scene_ItemBase = globals().get('Scene_ItemBase', Scene_MenuBase)

class Scene_ItemBase(_base_Scene_ItemBase):

    def start(self):
        super().start()
        return self.create_actor_window()

    def create_actor_window(self):
        self._actor_window = Window_MenuActor()
        self._actor_window.set_handler('ok', self.method('on_actor_ok'))
        return self._actor_window.set_handler('cancel', self.method('on_actor_cancel'))

    def item(self):
        return self._item_window.item()

    def user(self):

        def _block_1067(member):
            return member.pha()
        return g.game_party.movable_members().max_by(_block_1067)

    def cursor_left_is(self):
        return self._item_window.index() % 2 == 0

    def show_sub_window(self, window):
        width_remain = Graphics.width() - window.width()
        window.x = width_remain if _ruby_truthy(self.cursor_left_is()) else 0
        self._viewport.rect().x = self._viewport.ox = 0 if _ruby_truthy(self.cursor_left_is()) else window.width()
        self._viewport.rect().width = width_remain
        return window.show().activate()

    def hide_sub_window(self, window):
        self._viewport.rect().x = self._viewport.ox = 0
        self._viewport.rect().width = Graphics.width()
        window.hide().deactivate()
        return self.activate_item_window()

    def on_actor_ok(self):
        if _ruby_truthy(self.item_usable_is()):
            return self.use_item()
        else:
            return Sound.play_buzzer()

    def on_actor_cancel(self):
        return self.hide_sub_window(self._actor_window)

    def determine_item(self):
        if _ruby_truthy(self.item().for_friend_is()):
            self.show_sub_window(self._actor_window)
            return self._actor_window.select_for_item(self.item())
        else:
            self.use_item()
            return self.activate_item_window()

    def activate_item_window(self):
        self._item_window.refresh()
        return self._item_window.activate()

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

        def _block_1068(target):
            return target.item_test(self.user(), self.item())
        return self.item_target_actors().any_is(_block_1068)

    def use_item_to_actors(self):

        def _block_1069(target):

            def _block_1070():
                return target.item_apply(self.user(), self.item())
            return _RGSS.times(self.item().repeats(), _block_1070)
        return _RGSS.each(self.item_target_actors(), _block_1069)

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
Scene_ItemBase = _reopen_class(Scene_ItemBase, _base_Scene_ItemBase)
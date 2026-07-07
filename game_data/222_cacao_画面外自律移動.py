# Transpiled by SnakeOil
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    CTRL_BGMOVE = RubyString('<uninhibited>')
    _cao_bgmove_setup_page_settings = locals().get('setup_page_settings') or getattr(_base_Game_Event, 'setup_page_settings', None)

    def setup_page_settings(self):
        self._cao_bgmove_setup_page_settings()
        self._uninhibited_movement = self._event.name().include_is(self.CTRL_BGMOVE)

        def _block_1270(command):
            if _ruby_truthy(command.code() != 108 and command.code() != 408):
                raise BreakFromBlock()
            if _ruby_truthy(command.parameters()[0].include_is(self.CTRL_BGMOVE)):
                self._uninhibited_movement = True
                raise BreakFromBlock()
        return _RGSS.each(self._list, _block_1270)

    def update_self_movement(self):
        if _ruby_truthy(self.self_movable_is()):
            if self._move_type == 1:
                return self.move_type_random()
            elif self._move_type == 2:
                return self.move_type_toward_player()
            elif self._move_type == 3:
                return self.move_type_custom()

    def self_movable_is(self):
        if not _ruby_truthy(self._uninhibited_movement or self.near_the_screen_is()):
            return False
        if not _ruby_truthy(self._stop_count > self.stop_count_threshold()):
            return False
        return True
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
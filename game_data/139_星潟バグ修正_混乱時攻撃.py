# Transpiled by SnakeOil
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    clear_atk_num = locals().get('clear') or getattr(_base_Game_Action, 'clear', None)

    def clear(self):
        self.clear_atk_num()
        self._atk_num_added = False
    make_targets_atk_num = locals().get('make_targets') or getattr(_base_Game_Action, 'make_targets', None)

    def make_targets(self):
        a = self.make_targets_atk_num()
        if _ruby_truthy((not self.forcing() and self.subject().confusion_is()) and self.attack_is()):
            if not _ruby_truthy(self._atk_num_added):
                n = 1 + int(self.subject().atk_times_add())
                a = a.inject(Array([]))
                self._atk_num_added = True
        return a
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
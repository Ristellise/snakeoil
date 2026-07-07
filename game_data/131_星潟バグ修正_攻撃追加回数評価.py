# Transpiled by SnakeOil
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    evaluate_item_i_repeats = locals().get('evaluate_item') or getattr(_base_Game_Action, 'evaluate_item', None)

    def evaluate_item(self):
        self.evaluate_item_i_repeats()
        self._value *= self.item().repeats()
        if _ruby_truthy(self.attack_is()):
            self._value *= 1 + int(self.subject().atk_times_add())
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
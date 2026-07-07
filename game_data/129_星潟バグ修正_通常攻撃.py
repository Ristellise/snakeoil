# Transpiled by SnakeOil
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    targets_for_opponents_attack_change = locals().get('targets_for_opponents') or getattr(_base_Game_Action, 'targets_for_opponents', None)

    def targets_for_opponents(self):
        array_data = self.targets_for_opponents_attack_change()
        if _ruby_truthy(self.attack_is()):
            number = int(self._subject.atk_times_add())
            if _ruby_truthy(number <= 0):
                return array_data
            if _ruby_truthy(self.item().for_random_is()):

                def _block_1099():
                    array_data += Array(self.item().number_of_targets(), lambda: self.opponents_unit().random_target())
                _RGSS.times(number, _block_1099)
            elif _ruby_truthy(self.item().for_one_is()):
                pass
            else:

                def _block_1100():
                    array_data += self.opponents_unit().alive_members()
                _RGSS.times(number, _block_1100)
        return array_data
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
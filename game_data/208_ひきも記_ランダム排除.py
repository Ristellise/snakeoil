# Transpiled by SnakeOil
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):

    def speed(self):
        speed = self.subject().agi()
        if _ruby_truthy(self.item()):
            speed += self.item().speed()
        if _ruby_truthy(self.attack_is()):
            speed += self.subject().atk_speed()
        return speed
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
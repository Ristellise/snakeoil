# Transpiled by SnakeOil
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def command_331(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])

        def _block_1104(enemy):
            if _ruby_truthy(enemy.dead_is()):
                raise NextFromBlock()
            enemy.change_hp(value, self._params[4])
            if _ruby_truthy(enemy.dead_is()):
                return enemy.perform_collapse_effect()
        return self.iterate_enemy_index(self._params[0], _block_1104)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    change_hp_no_h1 = locals().get('change_hp') or getattr(_base_Game_BattlerBase, 'change_hp', None)

    def change_hp(self, value, enable_death):
        if _ruby_truthy(self.hp() <= 0 and value < 0):
            return
        return self.change_hp_no_h1(value, enable_death)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
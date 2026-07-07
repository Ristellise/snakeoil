# Transpiled by SnakeOil
_base_Game_Variables = globals().get('Game_Variables', RubyObject)

class Game_Variables(_base_Game_Variables):

    def convert_fixnum(self):
        for i in range(1, 5000 + 1):
            if _ruby_truthy(g.game_variables[i].class_() != Fixnum):
                _aset(g.game_variables, i, 0)
Game_Variables = _reopen_class(Game_Variables, _base_Game_Variables)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    uma006_command_118 = locals().get('command_118') or getattr(_base_Game_Interpreter, 'command_118', None)

    def command_118(self):
        if _ruby_truthy(RE_MATCH(self._params[0], '(.*)名の代入：\\\\[(\\\\d+)\\\\]')):
            if _ruby_truthy(int(g.group_2) >= 1 and int(g.group_2) <= 5000):
                if not _ruby_truthy(g.game_variables[int(g.group_2)].class_() == Fixnum):
                    return
                if not _ruby_truthy(g.game_variables[int(g.group_2)] >= 1):
                    return
                if g.group_1 == RubyString('アクター'):
                    name = g.data_actors[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('職業'):
                    name = g.data_classes[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('スキル'):
                    name = g.data_skills[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('アイテム'):
                    name = g.data_items[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('武器'):
                    name = g.data_weapons[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('防具'):
                    name = g.data_armors[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('敵キャラ'):
                    name = g.data_enemies[g.game_variables[int(g.group_2)]]
                elif g.group_1 == RubyString('ステート'):
                    name = g.data_states[g.game_variables[int(g.group_2)]]
                if not _ruby_truthy(name == None):
                    return _aset(g.game_variables, int(g.group_2), name.name())
        elif _ruby_truthy(RE_MATCH(self._params[0], '変数の操作：整数変換')):
            return g.game_variables.convert_fixnum()
        else:
            return self.uma006_command_118()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
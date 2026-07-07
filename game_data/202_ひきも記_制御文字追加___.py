# Transpiled by SnakeOil
_base_TMECEX = globals().get('TMECEX', RubyObject)

class TMECEX(_base_TMECEX):
    SW_AUTO_MESSAGE = 9
TMECEX = _reopen_class(TMECEX, _base_TMECEX)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):
    pass
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Actor = globals().get('Game_Actor', RubyObject)

class Game_Actor(_base_Game_Actor):
    pass
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    pass
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):
    tmecex_window_base_convert_escape_characters = locals().get('convert_escape_characters') or getattr(_base_Window_Base, 'convert_escape_characters', None)

    def convert_escape_characters(self, text):
        result = self.tmecex_window_base_convert_escape_characters(text)

        def _block_1207():
            return self.actor_class_name(int(g.group_1))
        result.gsub_bang('\\\\eJ\\\\[(\\\\d+)\\\\]', _block_1207)

        def _block_1208():
            return self.actor_nickname(int(g.group_1))
        result.gsub_bang('\\\\eK\\\\[(\\\\d+)\\\\]', _block_1208)

        def _block_1209():
            item = g.data_items[int(g.group_1)]
            item
            item.icon_index()
            return item.name()
        result.gsub_bang('\\\\eIT\\\\[(\\\\d+)\\\\]', _block_1209)

        def _block_1210():
            item = g.data_weapons[int(g.group_1)]
            item
            item.icon_index()
            return item.name()
        result.gsub_bang('\\\\eIW\\\\[(\\\\d+)\\\\]', _block_1210)

        def _block_1211():
            item = g.data_armors[int(g.group_1)]
            item
            item.icon_index()
            return item.name()
        result.gsub_bang('\\\\eIA\\\\[(\\\\d+)\\\\]', _block_1211)

        def _block_1212():
            skill = g.data_skills[int(g.group_1)]
            skill
            skill.icon_index()
            return skill.name()
        result.gsub_bang('\\\\eS\\\\[(\\\\d+)\\\\]', _block_1212)
        return result

    def actor_class_name(self, n):
        if _ruby_truthy(g.game_variables[99] == 0):
            _aset(g.game_variables, 99, RubyString('颯太郎'))
        if _ruby_truthy(n > 12):
            actor = g.game_actors[n] if _ruby_truthy(n >= 1) else None
            actor
            return actor.class_().name()
        elif _ruby_truthy(n == 1):
            actor = g.game_variables[99]
        elif _ruby_truthy(n >= 2 and n <= 12):
            actor = g.game_variables[289 + n]
        elif True:
            pass

    def actor_nickname(self, n):
        actor = g.game_actors[n] if _ruby_truthy(n >= 1) else None
        actor
        return actor.nickname()
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
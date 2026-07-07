# Transpiled by SnakeOil
_base_Rokan = globals().get('Rokan', RubyObject)

class Rokan(_base_Rokan):
    _base_Game_Start_Command = globals().get('Game_Start_Command', RubyObject)

    class Game_Start_Command(_base_Game_Start_Command):
        GSV = 0
        DEF_LIST = Hash({3: Array([RubyString('ギャラリー'), 107, 0, 0]), 4: Array([RubyString('回想'), 108, 0, 0])})
        COMMAND_LIST = Hash({0: Array([0, 1, 3, 4, 2]), 1: Array([0, 1, 3, 2]), 2: Array([0, 1, 4, 2]), 3: Array([0, 1, 3, 4, 2])})
    Game_Start_Command = _reopen_class(Game_Start_Command, _base_Game_Start_Command)
Rokan = _reopen_class(Rokan, _base_Rokan)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('スタートコマンド拡張'), True)
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):
    include(lambda: Rokan.Game_Start_Command)

    @_classmethod
    def def_list(self):
        return self.DEF_LIST

    @_classmethod
    def command_list(self):
        return self.COMMAND_LIST[g.game_variables[self.GSV]]

    @_classmethod
    def setup_ex_command(self, index):
        self.create_game_objects()
        data = self.def_list()[self.command_list()[index]]
        g.game_party.setup_starting_members()
        g.game_map.setup(data[1])
        g.game_player.moveto(data[2], data[3])
        g.game_player.refresh()
        Graphics.frame_count = 0
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_Window_TitleCommand = globals().get('Window_TitleCommand', Window_Command)

class Window_TitleCommand(_base_Window_TitleCommand):

    def make_command_list(self):

        def _block_1350(i):
            if i == 0:
                return self.add_command(Vocab.new_game(), 'new_game')
            elif i == 1:
                return self.add_command(Vocab.continue_(), 'continue', self.continue_enabled())
            elif i == 2:
                return self.add_command(Vocab.shutdown(), 'shutdown')
            else:
                return self.add_command(DataManager.def_list()[i][0], 'ex_command')
        return _RGSS.each(DataManager.command_list(), _block_1350)
Window_TitleCommand = _reopen_class(Window_TitleCommand, _base_Window_TitleCommand)
_base_Scene_Title = globals().get('Scene_Title', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Title(_base_Scene_Title):
    _ex_command_create_command_window = locals().get('create_command_window') or getattr(_base_Scene_Title, 'create_command_window', None)

    def create_command_window(self):
        self._ex_command_create_command_window()
        return self._command_window.set_handler('ex_command', self.method('command_ex'))

    def command_ex(self):
        DataManager.setup_ex_command(self._command_window.index())
        self.close_command_window()
        self.fadeout_all()
        g.game_map.autoplay()
        return SceneManager.goto(Scene_Map)
Scene_Title = _reopen_class(Scene_Title, _base_Scene_Title)
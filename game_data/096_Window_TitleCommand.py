# Transpiled by SnakeOil
_base_Window_TitleCommand = globals().get('Window_TitleCommand', Window_Command)

class Window_TitleCommand(_base_Window_TitleCommand):

    def __init__(self):
        super().__init__(0, 0)
        self.update_placement()
        if _ruby_truthy(self.continue_enabled()):
            self.select_symbol('continue')
        self.openness = 0
        self.open()

    def window_width(self):
        return 160

    def update_placement(self):
        self.x = (Graphics.width() - self.width()) / 2
        self.y = (Graphics.height() * 1.6 - self.height()) / 2

    def make_command_list(self):
        self.add_command(Vocab.new_game(), 'new_game')
        self.add_command(Vocab.continue_(), 'continue', self.continue_enabled())
        return self.add_command(Vocab.shutdown(), 'shutdown')

    def continue_enabled(self):
        return DataManager.save_file_exists_is()
Window_TitleCommand = _reopen_class(Window_TitleCommand, _base_Window_TitleCommand)
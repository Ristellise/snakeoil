# Transpiled by SnakeOil
_base_Window_GameEnd = globals().get('Window_GameEnd', Window_Command)

class Window_GameEnd(_base_Window_GameEnd):

    def __init__(self):
        super().__init__(0, 0)
        self.update_placement()
        self.openness = 0
        self.open()

    def window_width(self):
        return 160

    def update_placement(self):
        self.x = (Graphics.width() - self.width()) / 2
        self.y = (Graphics.height() - self.height()) / 2

    def make_command_list(self):
        self.add_command(Vocab.to_title(), 'to_title')
        self.add_command(Vocab.shutdown(), 'shutdown')
        return self.add_command(Vocab.cancel(), 'cancel')
Window_GameEnd = _reopen_class(Window_GameEnd, _base_Window_GameEnd)
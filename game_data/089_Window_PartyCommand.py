# Transpiled by SnakeOil
_base_Window_PartyCommand = globals().get('Window_PartyCommand', Window_Command)

class Window_PartyCommand(_base_Window_PartyCommand):

    def __init__(self):
        super().__init__(0, 0)
        self.openness = 0
        self.deactivate()

    def window_width(self):
        return 128

    def visible_line_number(self):
        return 4

    def make_command_list(self):
        self.add_command(Vocab.fight(), 'fight')
        return self.add_command(Vocab.escape(), 'escape', BattleManager.can_escape_is())

    def setup(self):
        self.clear_command_list()
        self.make_command_list()
        self.refresh()
        self.select(0)
        self.activate()
        return self.open()
Window_PartyCommand = _reopen_class(Window_PartyCommand, _base_Window_PartyCommand)
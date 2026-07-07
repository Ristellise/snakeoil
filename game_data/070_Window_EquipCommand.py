# Transpiled by SnakeOil
_base_Window_EquipCommand = globals().get('Window_EquipCommand', Window_HorzCommand)

class Window_EquipCommand(_base_Window_EquipCommand):

    def __init__(self, x, y, width):
        self._window_width = width
        super().__init__(x, y)

    def window_width(self):
        return self._window_width

    def col_max(self):
        return 3

    def make_command_list(self):
        self.add_command(Vocab.equip2(), 'equip')
        self.add_command(Vocab.optimize(), 'optimize')
        return self.add_command(Vocab.clear(), 'clear')
Window_EquipCommand = _reopen_class(Window_EquipCommand, _base_Window_EquipCommand)
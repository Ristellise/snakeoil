# Transpiled by SnakeOil
_base_Window_MenuCommand = globals().get('Window_MenuCommand', Window_Command)

class Window_MenuCommand(_base_Window_MenuCommand):

    @_classmethod
    def init_command_position(self):
        self.cls_last_command_symbol = None

    def __init__(self):
        super().__init__(0, 0)
        self.select_last()

    def window_width(self):
        return 160

    def visible_line_number(self):
        return self.item_max()

    def make_command_list(self):
        self.add_main_commands()
        self.add_formation_command()
        self.add_original_commands()
        self.add_save_command()
        return self.add_game_end_command()

    def add_main_commands(self):
        self.add_command(Vocab.item(), 'item', self.main_commands_enabled())
        self.add_command(Vocab.skill(), 'skill', self.main_commands_enabled())
        self.add_command(Vocab.equip(), 'equip', self.main_commands_enabled())
        self.add_command(Vocab.status(), 'status', self.main_commands_enabled())
        return self.add_command(Vocab.distribute_parameter(), 'distribute_parameter', self.distribute_parameter_enabled())

    def add_formation_command(self):
        return self.add_command(Vocab.formation(), 'formation', self.formation_enabled())

    def add_original_commands(self):
        pass

    def add_save_command(self):
        return self.add_command(Vocab.save(), 'save', self.save_enabled())

    def add_game_end_command(self):
        return self.add_command(Vocab.game_end(), 'game_end')

    def main_commands_enabled(self):
        return g.game_party.exists()

    def formation_enabled(self):
        return len(g.game_party.members()) >= 2 and (not g.game_system.formation_disabled())

    def save_enabled(self):
        return g.game_system.save_disabled()

    def process_ok(self):
        self.cls_last_command_symbol = self.current_symbol()
        return super().process_ok()

    def select_last(self):
        return self.select_symbol(self.cls_last_command_symbol)

    def battle_skill_enabled(self):
        return KGC.SkillCPSystem.USE_MENU_SET_SKILL_COMMAND

    def distribute_parameter_enabled(self):
        return True
Window_MenuCommand = _reopen_class(Window_MenuCommand, _base_Window_MenuCommand)
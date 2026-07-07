# Transpiled by SnakeOil
_base_Window_ActorCommand = globals().get('Window_ActorCommand', Window_Command)

class Window_ActorCommand(_base_Window_ActorCommand):

    def __init__(self):
        super().__init__(0, 0)
        self.openness = 0
        self.deactivate()
        self._actor = None

    def window_width(self):
        return 128

    def visible_line_number(self):
        return 4

    def make_command_list(self):
        if not _ruby_truthy(self._actor):
            return
        self.add_attack_command()
        self.add_skill_commands()
        self.add_guard_command()
        return self.add_item_command()

    def add_attack_command(self):
        return self.add_command(Vocab.attack(), 'attack', self._actor.attack_usable_is())

    def add_skill_commands(self):

        def _block_1059(stype_id):
            name = g.data_system.skill_types()[stype_id]
            return self.add_command(name, 'skill', True, stype_id)
        return _RGSS.each(self._actor.added_skill_types().sort(), _block_1059)

    def add_guard_command(self):
        return self.add_command(Vocab.guard(), 'guard', self._actor.guard_usable_is())

    def add_item_command(self):
        return self.add_command(Vocab.item(), 'item')

    def setup(self, actor):
        self._actor = actor
        self.clear_command_list()
        self.make_command_list()
        if _ruby_truthy(self._actor):
            self._actor.last_actor_command = self._list[self.index()]
        last_command = self._actor.last_actor_command()
        if _ruby_truthy(last_command and self._list.include_is(last_command)):
            self.select(self._list.index(last_command))
        self.refresh()
        self.select(0)
        self.activate()
        return self.open()
Window_ActorCommand = _reopen_class(Window_ActorCommand, _base_Window_ActorCommand)
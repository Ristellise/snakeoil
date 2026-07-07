# Transpiled by SnakeOil
_base_Scene_Skill = globals().get('Scene_Skill', Scene_ItemBase)

class Scene_Skill(_base_Scene_Skill):

    def start(self):
        super().start()
        self.create_help_window()
        self.create_command_window()
        self.create_status_window()
        return self.create_item_window()

    def create_command_window(self):
        wy = self._help_window.height()
        self._command_window = Window_SkillCommand(0, wy)
        self._command_window.viewport = self._viewport
        self._command_window.help_window = self._help_window
        self._command_window.actor = self._actor
        self._command_window.set_handler('skill', self.method('command_skill'))
        self._command_window.set_handler('cancel', self.method('return_scene'))
        self._command_window.set_handler('pagedown', self.method('next_actor'))
        return self._command_window.set_handler('pageup', self.method('prev_actor'))

    def create_status_window(self):
        y = self._help_window.height()
        self._status_window = Window_SkillStatus(self._command_window.width(), y)
        self._status_window.viewport = self._viewport
        self._status_window.actor = self._actor

    def create_item_window(self):
        wx = 0
        wy = self._status_window.y() + self._status_window.height()
        ww = Graphics.width()
        wh = Graphics.height() - wy
        self._item_window = Window_SkillList(wx, wy, ww, wh)
        self._item_window.actor = self._actor
        self._item_window.viewport = self._viewport
        self._item_window.help_window = self._help_window
        self._item_window.set_handler('ok', self.method('on_item_ok'))
        self._item_window.set_handler('cancel', self.method('on_item_cancel'))
        self._command_window.skill_window = self._item_window

    def user(self):
        return self._actor

    def command_skill(self):
        self._item_window.activate()
        return self._item_window.select_last()

    def on_item_ok(self):
        self._actor.last_skill().object = self.item()
        return self.determine_item()

    def on_item_cancel(self):
        self._item_window.unselect()
        return self._command_window.activate()

    def play_se_for_item(self):
        return Sound.play_use_skill()

    def use_item(self):
        super().use_item()
        self._status_window.refresh()
        return self._item_window.refresh()

    def on_actor_change(self):
        self._command_window.actor = self._actor
        self._status_window.actor = self._actor
        self._item_window.actor = self._actor
        return self._command_window.activate()
Scene_Skill = _reopen_class(Scene_Skill, _base_Scene_Skill)
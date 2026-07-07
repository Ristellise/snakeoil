# Transpiled by SnakeOil
_base_WD_battlepicture_ini = globals().get('WD_battlepicture_ini', RubyObject)

class WD_battlepicture_ini(_base_WD_battlepicture_ini):
    Picture_opacity = 250
    Picture_x = 10
    Picture_y = 10
    Hidepicture1 = True
    Hidepicture2 = True
    Hidepicture3 = True
WD_battlepicture_ini = _reopen_class(WD_battlepicture_ini, _base_WD_battlepicture_ini)
_base_Window_BattlePicture = globals().get('Window_BattlePicture', Window_Base)

class Window_BattlePicture(_base_Window_BattlePicture):

    def __init__(self):
        super().__init__(-16, -16, 640 + 32, 480 + 32)

    def set(self, face_name):
        self.contents().clear()
        bitmap1 = Cache.picture(face_name)
        rect1 = Rect(0, 0, bitmap1.width(), bitmap1.height())
        x = 480 - bitmap1.width() / 2 + WD_battlepicture_ini.Picture_x
        y = 496 - bitmap1.height() + WD_battlepicture_ini.Picture_y
        return self.contents().blt(x, y, bitmap1, rect1, WD_battlepicture_ini.Picture_opacity)
Window_BattlePicture = _reopen_class(Window_BattlePicture, _base_Window_BattlePicture)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    wd_orig_create_info_viewport_009 = locals().get('create_info_viewport') or getattr(_base_Scene_Battle, 'create_info_viewport', None)

    def create_info_viewport(self):
        self._battle_picture_window = Window_BattlePicture()
        self._battle_picture_window.hide()
        self._battle_picture_window.opacity = 0
        return self.wd_orig_create_info_viewport_009()
    wd_orig_next_command_009 = locals().get('next_command') or getattr(_base_Scene_Battle, 'next_command', None)

    def next_command(self):
        self._battle_picture_window.hide()
        return self.wd_orig_next_command_009()
    wd_orig_prior_command_009 = locals().get('prior_command') or getattr(_base_Scene_Battle, 'prior_command', None)

    def prior_command(self):
        self._battle_picture_window.hide()
        return self.wd_orig_prior_command_009()
    wd_orig_start_actor_command_selection_009 = locals().get('start_actor_command_selection') or getattr(_base_Scene_Battle, 'start_actor_command_selection', None)

    def start_actor_command_selection(self):
        self.wd_orig_start_actor_command_selection_009()
        self._battle_picture_window.show()
        return self._battle_picture_window.set(BattleManager.actor().face_name())
    wd_orig_on_skill_ok_009 = locals().get('on_skill_ok') or getattr(_base_Scene_Battle, 'on_skill_ok', None)

    def on_skill_ok(self):
        self._skill = self._skill_window.item()
        if _ruby_truthy(not self._skill.need_selection_is()):
            pass
        elif _ruby_truthy(self._skill.for_opponent_is()):
            if _ruby_truthy(WD_battlepicture_ini.Hidepicture2 == False):
                self._battle_picture_window.show()
        elif _ruby_truthy(WD_battlepicture_ini.Hidepicture3 == False):
            self._battle_picture_window.show()
        return self.wd_orig_on_skill_ok_009()
    wd_orig_command_skill_009 = locals().get('command_skill') or getattr(_base_Scene_Battle, 'command_skill', None)

    def command_skill(self):
        if _ruby_truthy(WD_battlepicture_ini.Hidepicture1):
            self._battle_picture_window.hide()
        return self.wd_orig_command_skill_009()
    wd_orig_command_item_009 = locals().get('command_item') or getattr(_base_Scene_Battle, 'command_item', None)

    def command_item(self):
        if _ruby_truthy(WD_battlepicture_ini.Hidepicture1):
            self._battle_picture_window.hide()
        return self.wd_orig_command_item_009()
    wd_orig_on_skill_cancel_009 = locals().get('on_skill_cancel') or getattr(_base_Scene_Battle, 'on_skill_cancel', None)

    def on_skill_cancel(self):
        self._battle_picture_window.show()
        return self.wd_orig_on_skill_cancel_009()
    wd_orig_on_item_cancel_009 = locals().get('on_item_cancel') or getattr(_base_Scene_Battle, 'on_item_cancel', None)

    def on_item_cancel(self):
        self._battle_picture_window.show()
        return self.wd_orig_on_item_cancel_009()
    wd_orig_select_actor_selection_009 = locals().get('select_actor_selection') or getattr(_base_Scene_Battle, 'select_actor_selection', None)

    def select_actor_selection(self):
        if _ruby_truthy(WD_battlepicture_ini.Hidepicture3):
            self._battle_picture_window.hide()
        else:
            self._battle_picture_window.show()
        return self.wd_orig_select_actor_selection_009()
    wd_orig_on_actor_cancel_009 = locals().get('on_actor_cancel') or getattr(_base_Scene_Battle, 'on_actor_cancel', None)

    def on_actor_cancel(self):
        self._actor_window.hide()
        if self._actor_command_window.current_symbol() == 'attack':
            self._battle_picture_window.show()
        elif self._actor_command_window.current_symbol() == 'skill':
            if _ruby_truthy(WD_battlepicture_ini.Hidepicture1):
                self._battle_picture_window.hide()
            else:
                self._battle_picture_window.show()
        elif self._actor_command_window.current_symbol() == 'item':
            if _ruby_truthy(WD_battlepicture_ini.Hidepicture1):
                self._battle_picture_window.hide()
            else:
                self._battle_picture_window.show()
        return self.wd_orig_on_actor_cancel_009()
    wd_orig_select_enemy_selection_cancel_009 = locals().get('select_enemy_selection') or getattr(_base_Scene_Battle, 'select_enemy_selection', None)

    def select_enemy_selection(self):
        if _ruby_truthy(WD_battlepicture_ini.Hidepicture2):
            self._battle_picture_window.hide()
        else:
            self._battle_picture_window.show()
        return self.wd_orig_select_enemy_selection_cancel_009()
    wd_orig_on_enemy_cancel_009 = locals().get('on_enemy_cancel') or getattr(_base_Scene_Battle, 'on_enemy_cancel', None)

    def on_enemy_cancel(self):
        if self._actor_command_window.current_symbol() == 'attack':
            self._battle_picture_window.show()
        elif self._actor_command_window.current_symbol() == 'skill':
            if _ruby_truthy(WD_battlepicture_ini.Hidepicture1):
                self._battle_picture_window.hide()
            else:
                self._battle_picture_window.show()
        elif self._actor_command_window.current_symbol() == 'item':
            if _ruby_truthy(WD_battlepicture_ini.Hidepicture1):
                self._battle_picture_window.hide()
            else:
                self._battle_picture_window.show()
        return self.wd_orig_on_enemy_cancel_009()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
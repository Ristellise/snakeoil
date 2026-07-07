# Transpiled by SnakeOil
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):

    def __init__(self, viewport, battler=None):
        self.initialize_sprite_battler_n03(viewport, battler)
        self._real_x = self._real_y = 0
        if _ruby_truthy(self._battler != None):
            self.update_bitmap()
        self._hidden_enemy_appear_ok = False

    def setup_new_effect(self):
        if _ruby_truthy(not self._battler_visible and self._battler.alive_is()):
            self.start_effect('appear')
            self._hidden_enemy_appear_ok = True
        if _ruby_truthy(self._battler_visible and self._battler.sprite_effect_type()):
            self.start_effect(self._battler.sprite_effect_type())
            self._battler.sprite_effect_type = None

    def init_visibility(self):
        self._battler_visible = self._battler.alive_is()
        if _ruby_truthy(self._battler.sv().state(1) != RubyString('敵コラプス')):
            self._battler_visible = True
        if _ruby_truthy(self._hidden_enemy_appear_ok):
            self._battler_visible = True
        if not _ruby_truthy(self._battler_visible):
            self.opacity = 0
        if _ruby_truthy(self._battler_visible):
            self.opacity = 255
        self._battler.sv().weapon_visible = self._battler_visible
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
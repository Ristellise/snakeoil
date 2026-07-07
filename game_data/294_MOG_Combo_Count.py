# Transpiled by SnakeOil
_base_MOG_COMBO_COUNT = globals().get('MOG_COMBO_COUNT', RubyObject)

class MOG_COMBO_COUNT(_base_MOG_COMBO_COUNT):
    TIME_COUNT = True
    COMBO_TIME = 120
    ENEMY_CANCEL_COMBO = True
    COMBO_POSITION = Array([20, 50])
    HIT_POSITION = Array([55, 20])
    TOTAL_POSITION = Array([100, -20])
    HUD_Z = 1
MOG_COMBO_COUNT = _reopen_class(MOG_COMBO_COUNT, _base_MOG_COMBO_COUNT)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_combo_count', True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('combo_hit')
    attr_accessor('cache_combo_hit')
    mog_combo_display_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._combo_hit = Array([0, 0, 0])
        self.cache_cbhit()
        self.mog_combo_display_initialize()

    def cache_cbhit(self):
        self._cache_combo_hit = Array([])
        self._cache_combo_hit.push(Cache.system(RubyString('Combo_HUD')))
        self._cache_combo_hit.push(Cache.system(RubyString('Combo_damage')))
        return self._cache_combo_hit.push(Cache.system(RubyString('Combo_Number')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_Battler = globals().get('Game_Battler', RubyObject)

class Game_Battler(_base_Game_Battler):
    mog_combo_display_execute_damage = locals().get('execute_damage') or getattr(_base_Game_Battler, 'execute_damage', None)

    def execute_damage(self, user):
        self.mog_combo_display_execute_damage(user)
        if _ruby_truthy(self._result.hp_damage() > 0):
            if _ruby_truthy(isinstance(user, Game_Actor)):
                g.game_temp.combo_hit()[0] += 1
                g.game_temp.combo_hit()[1] += self._result.hp_damage()
                return _aset(g.game_temp.combo_hit(), 2, MOG_COMBO_COUNT.COMBO_TIME)
            elif _ruby_truthy(MOG_COMBO_COUNT.ENEMY_CANCEL_COMBO == True):
                return _aset(g.game_temp.combo_hit(), 2, 0)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    mog_combo_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        self.create_cb_sprite()
        self.mog_combo_initialize()

    def create_cb_sprite(self):
        self._combo_sprite = Combo_Sprite_Hud()
    mog_combo_dispose = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        self.mog_combo_dispose()
        return self._combo_sprite.dispose()
    mog_combo_update = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self.mog_combo_update()
        return self.update_combo_hit()

    def update_combo_hit(self):
        self._combo_sprite.update()
        self._combo_sprite.combo_wait = True if _ruby_truthy(self.animation_is() or self.effect_is()) else False
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Combo_Sprite_Hud = globals().get('Combo_Sprite_Hud', RubyObject)

class Combo_Sprite_Hud(_base_Combo_Sprite_Hud):
    attr_accessor('combo_wait')
    include(lambda: MOG_COMBO_COUNT)

    def __init__(self):
        g.game_temp.combo_hit = Array([0, 0, 0])
        self._combo_wait = False
        self._combo_hit_old = 0
        self._animation_speed = 0
        self._pos_x = self.COMBO_POSITION[0]
        self._pos_x_fix = 0
        self._pos_y = self.COMBO_POSITION[1]
        self.create_combo_sprite()
        self.create_total_damage_sprite()
        self.create_hud_sprite()

    def create_hud_sprite(self):
        self._hud = Sprite()
        self._hud.bitmap = g.game_temp.cache_combo_hit()[0]
        self._hud.z = self.HUD_Z
        self._hud.x = self.COMBO_POSITION[0]
        self._hud.y = self.COMBO_POSITION[1]
        self._hud.opacity = 250
        self._hud.visible = False

    def create_total_damage_sprite(self):
        self._total_image = g.game_temp.cache_combo_hit()[1]
        self._total = Sprite()
        self._total.bitmap = Bitmap(self._combo_image.width(), self._combo_image.height())
        self._total_im_cw = self._total_image.width() / 10
        self._total_im_ch = self._total_image.height()
        self._total.z = self.HUD_Z + 1
        self._total.visible = False
        self._total_orig_x = self.COMBO_POSITION[0] + self.TOTAL_POSITION[0]
        self._total_orig_y = self.COMBO_POSITION[1] + self.TOTAL_POSITION[1]
        self._total.x = self._total_orig_x
        self._total.y = self._total_orig_y
        self._total.zoom_x = 1.0
        self._total.zoom_y = 1.0
        self._total.opacity = 250

    def create_combo_sprite(self):
        self._combo_image = g.game_temp.cache_combo_hit()[2]
        self._combo = Sprite()
        self._combo.bitmap = Bitmap(self._combo_image.width(), self._combo_image.height())
        self._combo_im_cw = self._combo_image.width() / 10
        self._combo_im_ch = self._combo_image.height()
        self._combo.ox = self._combo_im_cw / 2
        self._combo.oy = self._combo_im_ch / 2
        self._combo_orig_x = self._combo.ox() + self.COMBO_POSITION[0] + self.HIT_POSITION[0]
        self._combo_orig_y = self._combo.oy() + self.COMBO_POSITION[1] + self.HIT_POSITION[1]
        self._combo.zoom_x = 1.0
        self._combo.zoom_y = 1.0
        self._combo.opacity = 250
        self._combo.z = self.HUD_Z + 2
        self._combo.visible = False

    def dispose(self):
        if _ruby_truthy(self._hud == None):
            return
        self._hud.dispose()
        self._hud = None
        self._combo.bitmap().dispose()
        self._combo.dispose()
        self._total.bitmap().dispose()
        return self._total.dispose()

    def refresh(self):
        self._combo_hit_old = g.game_temp.combo_hit()[0]
        self._combo.bitmap().clear()
        self._total.bitmap().clear()
        self._combo_number_text = str(abs(g.game_temp.combo_hit()[0])).split('')
        for r in range(0, len(self._combo_number_text) - 1 + 1):
            self._combo_number_abs = int(self._combo_number_text[r])
            self._combo_src_rect = Rect(self._combo_im_cw * self._combo_number_abs, 0, self._combo_im_cw, self._combo_im_ch)
            self._combo.bitmap().blt(self._combo_im_cw * r, 0, self._combo_image, self._combo_src_rect)
        self._total_number_text = str(abs(g.game_temp.combo_hit()[1])).split('')
        for r in range(0, len(self._total_number_text) - 1 + 1):
            self._total_number_abs = int(self._total_number_text[r])
            self._total_src_rect = Rect(self._total_im_cw * self._total_number_abs, 0, self._total_im_cw, self._total_im_ch)
            self._total.bitmap().blt(self._total_im_cw * r, 20, self._total_image, self._total_src_rect)
        self._pos_x_fix = self._combo_im_cw / 2 * len(self._combo_number_text)
        self._combo.x = self._combo_orig_x - self._pos_x_fix
        self._combo.y = self._combo_orig_y
        self._combo.zoom_x = 2
        self._combo.zoom_y = 2
        self._combo.opacity = 70
        self._combo.visible = True
        self._total.x = self._total_orig_x + 20
        self._total.y = self._total_orig_y
        self._total.opacity = 100
        self._total.visible = True
        self._hud.x = self.COMBO_POSITION[0]
        self._hud.y = self.COMBO_POSITION[1]
        self._hud.opacity = 255
        self._hud.visible = True

    def slide_update(self):
        if _ruby_truthy(not self._combo.visible()):
            return
        if _ruby_truthy(g.game_temp.combo_hit()[2] > 0 and (not self._combo_wait)):
            if _ruby_truthy(self.TIME_COUNT):
                g.game_temp.combo_hit()[2] -= 1
        if _ruby_truthy(g.game_temp.combo_hit()[2] > 0 and g.game_temp.combo_hit()[0] > 0):
            if _ruby_truthy(self._total.x() > self._total_orig_x):
                self._total.x -= 1
                self._total.opacity += 8
            else:
                self._total.x = self._total_orig_x
                self._total.opacity = 255
            if _ruby_truthy(self._combo.zoom_x() > 1.0):
                self._combo.zoom_x -= 0.05
                self._combo.zoom_y -= 0.05
                self._combo.opacity += 8
            else:
                self._combo.zoom_x = 1
                self._combo.zoom_y = 1
                self._combo.opacity = 255
                self._combo.x = self._combo_orig_x - self._pos_x_fix
                self._combo.y = self._combo_orig_y
        elif _ruby_truthy(g.game_temp.combo_hit()[2] == 0 and self._combo.visible()):
            self._combo.x -= 5
            self._combo.opacity -= 10
            self._total.x -= 3
            self._total.opacity -= 10
            self._hud.x += 5
            self._hud.opacity -= 10
            _aset(g.game_temp.combo_hit(), 0, 0)
            self._combo_hit_old = g.game_temp.combo_hit()[0]
            _aset(g.game_temp.combo_hit(), 1, 0)
            if _ruby_truthy(self._combo.opacity() <= 0):
                self._combo.visible = False
                self._total.visible = False
                self._hud.visible = False
        elif True:
            pass

    def cancel(self):
        g.game_temp.combo_hit = Array([0, 0, 0])
        self._combo_hit_old = 0

    def clear(self):
        return _aset(g.game_temp.combo_hit(), 2, 0)

    def update(self):
        if _ruby_truthy(self._hud == None):
            return
        if _ruby_truthy(g.game_temp.combo_hit()[0] != self._combo_hit_old):
            self.refresh()
        return self.slide_update()
Combo_Sprite_Hud = _reopen_class(Combo_Sprite_Hud, _base_Combo_Sprite_Hud)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_combo_count_pre_terminate = locals().get('pre_terminate') or getattr(_base_Scene_Battle, 'pre_terminate', None)

    def pre_terminate(self):
        _aset(g.game_temp.combo_hit(), 2, 0)
        return self.mog_combo_count_pre_terminate()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
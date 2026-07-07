# Transpiled by SnakeOil
ATB.ver('enemy_gauge', 1.61)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):
    atb_initialize = locals().get('__init__') or getattr(_base_Sprite_Battler, '__init__', None)

    def __init__(self, viewport, battler=None):
        self.atb_initialize(viewport, battler)
        if _ruby_truthy(battler and battler.enemy_is()):
            self._gauge_sprite = Spriteset_Enemy_Gauge(self)
    atb_dispose = locals().get('dispose') or getattr(_base_Sprite_Battler, 'dispose', None)

    def dispose(self):
        if _ruby_truthy(self._gauge_sprite):
            self._gauge_sprite.dispose()
        return self.atb_dispose()
    atb_update_position = locals().get('update_position') or getattr(_base_Sprite_Battler, 'update_position', None)

    def update_position(self):
        self.atb_update_position()
        if _ruby_truthy(self._gauge_sprite):
            return self._gauge_sprite.update_rect(self.x(), self.y(), self.z())
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
_base_Spriteset_Enemy_Gauge = globals().get('Spriteset_Enemy_Gauge', RubyObject)

class Spriteset_Enemy_Gauge(_base_Spriteset_Enemy_Gauge):

    def __init__(self, battler_sprite):
        self._sprites = Array(4, lambda i: Sprite_Enemy_Gauge(battler_sprite, i))

    def refresh_status(self):

        def _block_1172(sprite):
            return sprite.refresh()
        return _RGSS.each(self._sprites, _block_1172)

    def refresh_ap(self):
        return self._sprites[3].refresh()

    def dispose(self):

        def _block_1173(sprite):
            return sprite.dispose()
        return _RGSS.each(self._sprites, _block_1173)

    def update_rect(self, x, y, z):

        def _block_1174(sprite):
            return sprite.update_rect(x, y, z)
        return _RGSS.each(self._sprites, _block_1174)
Spriteset_Enemy_Gauge = _reopen_class(Spriteset_Enemy_Gauge, _base_Spriteset_Enemy_Gauge)
_base_Sprite_Enemy_Gauge = globals().get('Sprite_Enemy_Gauge', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Enemy_Gauge(_base_Sprite_Enemy_Gauge):

    def __init__(self, battler_sprite, gauge_number=None):
        self._battler_sprite = battler_sprite
        self._battler = battler_sprite.battler()
        super().__init__(self._battler_sprite.viewport())
        self._front_flag = ATB.ENEMY_GAUGE_FRONT
        if _ruby_truthy(self._battler.gauge_front()):
            self._front_flag = True
        if _ruby_truthy(self._battler.gauge_back()):
            self._front_flag = False
        self.bitmap = Bitmap(Graphics.width(), Graphics.height())
        self._gauge_number = gauge_number
        if _ruby_truthy(isinstance(self._battler, Game_Enemy)):
            self._gauge_width = self._battler.gauge_width(self._gauge_number)
            self._gauge_high = self._battler.gauge_high()
        else:
            self._gauge_width = 100
            self._gauge_high = 0

    def update_rect(self, x, y, z):
        self.x = x - self._gauge_width / 2
        self.y = y - self._gauge_high
        self.y += ATB.ENEMY_GAUGE_POS_DATA[self._gauge_number]
        self.z = self._battler_sprite.z() + (1 if _ruby_truthy(self._front_flag) else -1)

    def clear(self):
        return self.bitmap().clear()

    def refresh(self):
        if _ruby_truthy(self._battler.draw_gauge_is(self._gauge_number)):
            return self.draw_gauge()
        else:
            return self.clear()

    def draw_gauge(self):
        self.clear()
        data = self.gauge_data()
        rate = data[0]
        color = data[1]
        if _ruby_truthy(rate < 0.0 or rate.nan_is()):
            rate = 0.0
        if _ruby_truthy(rate > 1.0):
            rate = 1.0
        fill_w = int(self._gauge_width * rate)
        color[0].alpha = ATB.ENEMY_AP_GAUGE_ALPHA
        color[1].alpha = ATB.ENEMY_AP_GAUGE_ALPHA
        self.bitmap().fill_rect(0, 0, self._gauge_width, 6, color[0])
        return self.bitmap().gradient_fill_rect(0, 0, fill_w, 6, color[1], color[2])

    def gauge_data(self):
        if self._gauge_number == 0:
            rate = self._battler.hp() / float(self._battler.mhp())
        elif self._gauge_number == 1:
            rate = self._battler.mp() / float(self._battler.mmp())
        elif self._gauge_number == 2:
            rate = self._battler.tp() / float(self._battler.max_tp())
        elif self._gauge_number == 3:
            return Array([self._battler.ap_rate(), self._battler.ap_gauge_color()])
        return Array([rate, ATB.ENEMY_GAUGE_COLOR_DATA[self._gauge_number]])
Sprite_Enemy_Gauge = _reopen_class(Sprite_Enemy_Gauge, _base_Sprite_Enemy_Gauge)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):

    def draw_gauge_is(self, gauge_number):
        if _ruby_truthy(not self.alive_is()):
            return False
        if _ruby_truthy(g.game_switches[ATB.ENEMY_AP_GAUGE_HIDE_SWITCH] == True):
            return False
        if _ruby_truthy(ATB.ENEMY_AP_GAUGE_HIDE_IN_TURN and BattleManager.in_turn_is()):
            return False
        if _ruby_truthy(g.game_temp.ap_gauge_hide_by_anime() != Array([])):
            return False

        def _block_1175(obj):
            if _ruby_truthy(obj.no_draw_gauge(gauge_number)):
                return not ATB.ENEMY_GAUGE_DRAW_DATA[gauge_number]
        _RGSS.each(self.feature_objects(), _block_1175)
        return ATB.ENEMY_GAUGE_DRAW_DATA[gauge_number]

    def gauge_width(self, gauge_number):
        if gauge_number == 0:
            if _ruby_truthy(RE_MATCH(self.enemy().note(), '<ＨＰゲージ長さ=(\\\\d+)>')):
                return int(g.group_1)
        elif gauge_number == 1:
            if _ruby_truthy(RE_MATCH(self.enemy().note(), '<ＭＰゲージ長さ=(\\\\d+)>')):
                return int(g.group_1)
        elif gauge_number == 2:
            if _ruby_truthy(RE_MATCH(self.enemy().note(), '<ＴＰゲージ長さ=(\\\\d+)>')):
                return int(g.group_1)
        elif gauge_number == 3:
            if _ruby_truthy(RE_MATCH(self.enemy().note(), '<ＡＰゲージ長さ=(\\\\d+)>')):
                return int(g.group_1)
        return ATB.ENEMY_GAUGE_WIDTH_DATA[gauge_number]

    def gauge_high(self):
        return int(g.group_1) if _ruby_truthy(RE_MATCH(self.enemy().note(), '<ゲージ高さ=(\\\\-*\\\\d+)>')) else 0

    def gauge_front(self):
        return RE_MATCH(self.enemy().note(), '<ゲージ手前>')

    def gauge_back(self):
        return RE_MATCH(self.enemy().note(), '<ゲージ奥>')
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def no_draw_gauge(self, gauge_number):
        if not _ruby_truthy(self._no_draw_gauge):
            self._no_draw_gauge = Array([])
            for i in range(0, 3 + 1):
                if i == 0:
                    match = '<ＨＰゲージ表示>'
                elif i == 1:
                    match = '<ＭＰゲージ表示>'
                elif i == 2:
                    match = '<ＴＰゲージ表示>'
                elif i == 3:
                    match = '<ＡＰゲージ表示>'
                _aset(self._no_draw_gauge, i, True if _ruby_truthy(RE_MATCH(self._note, match)) else False)
        return self._no_draw_gauge[gauge_number]
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_ATB = globals().get('ATB', RubyObject)

class ATB(_base_ATB):
    ENEMY_GAUGE_COLOR_DATA = Array([_base_ATB.ENEMY_HP_GAUGE_COLOR, _base_ATB.ENEMY_MP_GAUGE_COLOR, _base_ATB.ENEMY_TP_GAUGE_COLOR])

    def text_color(self, n):
        return Cache.text_color(n)
ATB = _reopen_class(ATB, _base_ATB)
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):
    atb_start_animation = locals().get('start_animation') or getattr(_base_Sprite_Base, 'start_animation', None)

    def start_animation(self, animation, mirror=False):
        self.atb_start_animation(animation, mirror)
        if _ruby_truthy((self._animation and SceneManager.scene_is_is(Scene_Battle)) and ATB.ENEMY_AP_GAUGE_HIDE_ANIMATION.include_is(self._animation.id())):
            return g.game_temp.ap_gauge_hide_by_anime().push(self.object_id())
    atb_dispose_animation = locals().get('dispose_animation') or getattr(_base_Sprite_Base, 'dispose_animation', None)

    def dispose_animation(self):
        g.game_temp.ap_gauge_hide_by_anime().delete(self.object_id())
        return self.atb_dispose_animation()
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('ap_gauge_hide_by_anime')
    atb_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.atb_initialize()
        self._ap_gauge_hide_by_anime = Array([])
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    atb_start = locals().get('start') or getattr(_base_Scene_Battle, 'start', None)

    def start(self):
        g.game_temp.ap_gauge_hide_by_anime = Array([])
        return self.atb_start()

    def refresh_status(self):
        self._status_window.refresh()
        return self._spriteset.refresh_enemy_status()

    def refresh_ap(self):
        self._status_window.refresh_ap()
        return self._spriteset.refresh_enemy_ap()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):

    def refresh_enemy_status(self):
        if not _ruby_truthy(self._enemy_sprites):
            return

        def _block_1176(sprite):
            return sprite.refresh_status()
        return _RGSS.each(self._enemy_sprites, _block_1176)

    def refresh_enemy_ap(self):
        if not _ruby_truthy(self._enemy_sprites):
            return

        def _block_1177(sprite):
            return sprite.refresh_ap()
        return _RGSS.each(self._enemy_sprites, _block_1177)
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):

    def refresh_status(self):
        return self._gauge_sprite.refresh_status()

    def refresh_ap(self):
        return self._gauge_sprite.refresh_ap()
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
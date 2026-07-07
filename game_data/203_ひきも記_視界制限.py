# Transpiled by SnakeOil
_base_TMBLSIGHT = globals().get('TMBLSIGHT', RubyObject)

class TMBLSIGHT(_base_TMBLSIGHT):
    SIGHT = Hash({})
    _aset(SIGHT, 3, 9999)
    _aset(SIGHT, 182, 340)
    _aset(SIGHT, 36, 340)
    _aset(SIGHT, 40, 340)
    _aset(SIGHT, 41, 228)
    _aset(SIGHT, 261, 228)
    _aset(SIGHT, 45, 340)
    _aset(SIGHT, 58, 340)
    _aset(SIGHT, 256, 340)
    _aset(SIGHT, 257, 340)
    _aset(SIGHT, 260, 340)
    VN_SIGHT = 999
TMBLSIGHT = _reopen_class(TMBLSIGHT, _base_TMBLSIGHT)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def sight_power(self):
        if not _ruby_truthy(self._sight_power):
            self._sight_power = int(g.group_1) if _ruby_truthy(RE_MATCH('<視界補正\\\\s*(\\\\-*\\\\d+)\\\\s*>', self._note)) else 0
        return self._sight_power
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_Game_Actor = globals().get('Game_Actor', RubyObject)

class Game_Actor(_base_Game_Actor):

    def sight_power(self):

        def _block_1213(result, object):
            return result + object.sight_power()
        return self.feature_objects().inject(0, _block_1213)
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Sprite_SightShadow = globals().get('Sprite_SightShadow', globals().get('Sprite', _RGSS.Sprite))

class Sprite_SightShadow(_base_Sprite_SightShadow):

    def __init__(self, viewport=None):
        super().__init__(viewport)
        self.z = 10
        self.bitmap = Bitmap(Graphics.width(), Graphics.height())
        self._bitmap_shadow = Bitmap(RubyString('Graphics/System/sight_shadow'))

    def dispose(self):
        self.bitmap().dispose()
        self._bitmap_shadow.dispose()
        return super().dispose()

    def update(self):
        super().update()
        if _ruby_truthy(TMBLSIGHT.SIGHT[g.game_map.map_id()]):
            self.visible = True
            w = TMBLSIGHT.SIGHT[g.game_map.map_id()]
            w += g.game_variables[TMBLSIGHT.VN_SIGHT]

            def _block_1214(actor):
                w = Array([w + actor.sight_power(), 48]).max()
            _RGSS.each(g.game_party.battle_members(), _block_1214)
            x = g.game_player.screen_x() - w / 2
            y = g.game_player.screen_y() - w / 2 - 16
            if _ruby_truthy((w != self._last_w or x != self._last_x) or y != self._last_y):
                self._last_w = w
                self._last_x = x
                self._last_y = y
                self.bitmap().clear()
                rect = Rect(x, y, w, w)
                self.bitmap().stretch_blt(rect, self._bitmap_shadow, self._bitmap_shadow.rect())
                color = Color(0, 0, 0)
                self.bitmap().fill_rect(0, 0, Graphics.width(), y, color)
                self.bitmap().fill_rect(0, y + w, Graphics.width(), Graphics.height() - y - w, color)
                self.bitmap().fill_rect(0, y, x, w, color)
                return self.bitmap().fill_rect(x + w, y, Graphics.width() - x - w, w, color)
        else:
            self.visible = False
Sprite_SightShadow = _reopen_class(Sprite_SightShadow, _base_Sprite_SightShadow)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    tmblsight_spriteset_map_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

    def __init__(self):
        self.tmblsight_spriteset_map_initialize()
        self.create_sight_shadow()

    def create_sight_shadow(self):
        self._sight_shadow_sprite = Sprite_SightShadow(self._viewport2)
        return self.update_sight_shadow()
    tmblsight_spriteset_map_dispose = locals().get('dispose') or getattr(_base_Spriteset_Map, 'dispose', None)

    def dispose(self):
        self.dispose_sight_shadow()
        return self.tmblsight_spriteset_map_dispose()

    def dispose_sight_shadow(self):
        return self._sight_shadow_sprite.dispose()
    tmblsight_spriteset_map_update = locals().get('update') or getattr(_base_Spriteset_Map, 'update', None)

    def update(self):
        self.update_sight_shadow()
        return self.tmblsight_spriteset_map_update()

    def update_sight_shadow(self):
        if _ruby_truthy(self._sight_shadow_sprite):
            return self._sight_shadow_sprite.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
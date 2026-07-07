# Transpiled by SnakeOil
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_ayesha_at_gauge', True)
_base_AYESHA_ATB_GAUGE = globals().get('AYESHA_ATB_GAUGE', RubyObject)

class AYESHA_ATB_GAUGE(_base_AYESHA_ATB_GAUGE):
    GAUGE_TYPE = 0
    LAYOUT_POS = Array([-5, 70])
    POINT_POS = Array([2, 50])
    CENTER_POS = Array([11, 9])
    GAUGE_SIZE = Array([170, 31])
    SPRITE_Z = 1
    Z_FIX = False
AYESHA_ATB_GAUGE = _reopen_class(AYESHA_ATB_GAUGE, _base_AYESHA_ATB_GAUGE)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def ayesha_atb(self, filename):
        return self.load_bitmap(RubyString('Graphics/Ayesha_ATB/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    attr_accessor('hidden')
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('ay_gauge_data')
    attr_accessor('battle_end')
    mog_ayesha_gauge_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._ay_gauge_data = Array([False, False, Array([0, 0])])
        self._battle_end = False
        self.mog_ayesha_gauge_initialize()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('ay_gauge_type')
    mog_ayesha_gauge_sys_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._ay_gauge_type = AYESHA_ATB_GAUGE.GAUGE_TYPE
        self.mog_ayesha_gauge_sys_initialize()
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    include(lambda: AYESHA_ATB_GAUGE)
    mog_ayesha_atb_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        self.mog_ayesha_atb_initialize()
        self.create_ayesha_atb()
    mog_ayesha_atb_dispose = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        self.dispose_ayesha_atb()
        return self.mog_ayesha_atb_dispose()
    mog_ayesha_atb_update = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self.mog_ayesha_atb_update()
        return self.update_ayesha_atb()

    def create_ayesha_atb(self):
        if _ruby_truthy(self._schala_atb != None):
            return
        view = self._viewport1 if _ruby_truthy(self.Z_FIX) else None
        self._ayesha_atb = Ayesha_ATB_Gauge(view)

    def dispose_ayesha_atb(self):
        if _ruby_truthy(self._ayesha_atb == None):
            return
        self._ayesha_atb.dispose()
        self._ayesha_atb = None

    def update_ayesha_atb(self):
        if _ruby_truthy(self._ayesha_atb == None):
            return
        return self._ayesha_atb.update()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    mog_ayesha_gauge_command_129 = locals().get('command_129') or getattr(_base_Game_Interpreter, 'command_129', None)

    def command_129(self):
        self.mog_ayesha_gauge_command_129()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return _aset(g.game_temp.ay_gauge_data(), 1, True)
    mog_ayesha_at_command_335 = locals().get('command_335') or getattr(_base_Game_Interpreter, 'command_335', None)

    def command_335(self):
        self.mog_ayesha_at_command_335()
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return _aset(g.game_temp.ay_gauge_data(), 1, True)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Ayesha_ATB_Gauge = globals().get('Ayesha_ATB_Gauge', RubyObject)

class Ayesha_ATB_Gauge(_base_Ayesha_ATB_Gauge):
    include(lambda: AYESHA_ATB_GAUGE)

    def __init__(self, viewport=None):
        _aset(g.game_temp.ay_gauge_data(), 0, False)
        self._faces = Array([])
        self.create_sprites(viewport)

    def create_sprites(self, viewport=None):
        if _ruby_truthy(len(g.game_party.members()) == 0 or len(g.game_troop.members()) == 0):
            return
        self._layout = Sprite()
        self._layout.bitmap = Cache.ayesha_atb(RubyString('ATB_Layout'))
        self._layout.z = self.SPRITE_Z
        self._layout.opacity = 0
        self._layout.viewport = viewport
        _aset(g.game_temp.ay_gauge_data(), 2, Array([self._layout.bitmap().width(), self._layout.height()]))
        self._layout.x = self.LAYOUT_POS[0] + self._layout.ox()
        self._layout.y = self.LAYOUT_POS[1] + self._layout.oy()
        if _ruby_truthy(g.game_system.ay_gauge_type() == 1):
            self._layout.angle = 270
            self._layout.x += self._layout.bitmap().width()

        def _block_1448(i):
            return self._faces.push(Ayesha_Sprite_Icon(viewport, i))
        return _RGSS.each(self.battlers(), _block_1448)

    def battlers(self):
        return g.game_troop.members() + g.game_party.battle_members()

    def dispose(self):

        def _block_1449(sprite):
            return sprite.dipose_schala_point()
        _RGSS.each(self._faces, _block_1449)
        if _ruby_truthy(self._layout == None):
            return
        self._layout.bitmap().dispose()
        self._layout.dispose()
        self._layout = None

    def update(self):
        if _ruby_truthy(self._layout == None):
            return

        def _block_1450(sprite):
            return sprite.update_schala_point()
        _RGSS.each(self._faces, _block_1450)
        self._layout.opacity += -10 if _ruby_truthy(not self.sprite_visible_is()) else 10
        self._layout.visible = not g.game_message.visible()
        if _ruby_truthy(g.game_temp.ay_gauge_data()[1]):
            return self.refresh_ayesha_gauge()

    def sprite_visible_is(self):
        if _ruby_truthy(g.game_temp.ay_gauge_data()[0]):
            return False
        if _ruby_truthy(g.game_message.visible()):
            return False
        if _ruby_truthy(g.game_temp.battle_end()):
            return False
        return True

    def refresh_ayesha_gauge(self):
        _aset(g.game_temp.ay_gauge_data(), 1, False)
        self.dispose()
        return self.create_sprites(None)
Ayesha_ATB_Gauge = _reopen_class(Ayesha_ATB_Gauge, _base_Ayesha_ATB_Gauge)
_base_Ayesha_Sprite_Icon = globals().get('Ayesha_Sprite_Icon', globals().get('Sprite', _RGSS.Sprite))

class Ayesha_Sprite_Icon(_base_Ayesha_Sprite_Icon):
    include(lambda: AYESHA_ATB_GAUGE)

    def __init__(self, viewport, battler=None):
        super().__init__(viewport)
        self._target = battler
        self._gauge_size = self.GAUGE_SIZE[0]
        if _ruby_truthy(self._target == None):
            return
        self.create_bitmap()
        self.ox = self._cw / 2
        self.oy = self._ch / 2
        self.x = 0
        self.y = 0
        self.z = self._sz
        self.opacity = 0
        self._pos_y = 0
        self._gy = g.game_temp.ay_gauge_data()[2][0] - self.oy()
        if _ruby_truthy(g.game_system.ay_gauge_type() == 1):
            self._x2 = self.ox() + self.LAYOUT_POS[0] + self.POINT_POS[0] - (self._gauge_size + 5)
            self._y2 = self.oy() + self.LAYOUT_POS[1] + self.POINT_POS[1] - self._gy
            if _ruby_truthy(isinstance(self._target, Game_Enemy)):
                self._y2 += self.GAUGE_SIZE[1]
        else:
            self._x2 = self.ox() + self.LAYOUT_POS[0] + self.POINT_POS[0]
            self._y2 = self.oy() + self.LAYOUT_POS[1] + self.POINT_POS[1] + self._gauge_size
            if _ruby_truthy(isinstance(self._target, Game_Enemy)):
                self._x2 += self.GAUGE_SIZE[1]
        self._x = 0
        self._y = 0
        self._cast_time = Array([False, 0])
        self._wait_fade = 2
        self._center = Array([self.LAYOUT_POS[0] + self.ox() + 11, self.LAYOUT_POS[1] + self.oy() + 9])
        catb = _rescue(lambda: ATB.MAX_AP, None)
        if _ruby_truthy(catb != None):
            self._ccwinter_atb = True
        self._atb = self.actor_at()
        self.create_charge()

    def create_charge(self):
        self._charge = Sprite()
        self._charge.bitmap = _rescue(lambda: Cache.ayesha_atb(RubyString('Cast')), None)
        return self.update_charge()

    def update_charge(self):
        self._charge.z = self.z()
        self._charge.x = self.x()
        self._charge.y = self.y()
        self._charge.opacity = self.opacity()

    def create_bitmap(self):
        self._face_index = Array([0, 0])
        self._s_bitmap = Array([])
        b_nm = RubyString('Actor') if _ruby_truthy(isinstance(self._target, Game_Actor)) else RubyString('Enemy')
        b_id = self._target.id() if _ruby_truthy(isinstance(self._target, Game_Actor)) else self._target.enemy_id()
        return _rescue(lambda: self._s_bitmap.push(Cache.ayesha_atb(str(b_nm) + RubyString('_') + str(b_id))), None)
        return _rescue(lambda: self._s_bitmap.push(Cache.ayesha_atb(str(b_nm) + RubyString('_ATB'))) if _ruby_truthy(self._s_bitmap[0] == None) else None, None)
        if _ruby_truthy(self._s_bitmap[0] == None):
            _aset(self._s_bitmap, 0, Bitmap(32, 32))
        return _rescue(lambda: self._s_bitmap.push(Cache.ayesha_atb(str(b_nm) + RubyString('_') + str(b_id) + RubyString('B'))), None)
        self._cw = self._s_bitmap[0].width()
        self._ch = self._s_bitmap[0].height()
        self._sz = self.SPRITE_Z + 1
        self.bitmap = self._s_bitmap[0]
        self.refresh_bitmap()

    def refresh_bitmap(self):
        _aset(self._face_index, 1, self._face_index[0])
        self.bitmap = self._s_bitmap[self._face_index[0]]
        self.zoom_x = 1.0
        self._center = Array([self.LAYOUT_POS[0] + self.ox() + self.CENTER_POS[0], self.LAYOUT_POS[1] + self.oy() + self.CENTER_POS[1]])
        if _ruby_truthy(self.bitmap() == None):
            self.bitmap = self._s_bitmap[0]
            self.zoom_x = 1.4
            self._center = Array([self.LAYOUT_POS[0] + self.ox() + self.CENTER_POS[0] + 6, self.LAYOUT_POS[1] + self.oy() + self.CENTER_POS[1] + 7])

    def dipose_schala_point(self):
        if _ruby_truthy(self.bitmap() == None or self.bitmap().disposed_is()):
            return
        self.bitmap().dispose()
        self.bitmap = None
        return self.dispose_charge()

    def dispose_charge(self):
        if _ruby_truthy(self._charge.bitmap() != None):
            self._charge.bitmap().dispose()
        return self._charge.dispose()

    def update_schala_point(self):
        if _ruby_truthy((self.bitmap() == None or self.bitmap().disposed_is()) or not self.visible()):
            return
        if _ruby_truthy(self.can_update_atb_is()):
            if not _ruby_truthy(self._wait_fade > 0):
                self.opacity += 10
            self.update_atb()
        else:
            self.opacity -= 10
            self.zoom_x = 1.0
            _aset(self._cast_time, 0, False)
            self._wait_fade = 2
        self.execute_move(0, self.x(), self._x)
        self.execute_move(1, self.y(), self._y)
        self.zoom_y = self.zoom_x()
        if _ruby_truthy(self.sprite_visible_is()):
            self.opacity = 0
        self.update_charge()
        if _ruby_truthy(self._wait_fade > 0):
            self._wait_fade -= 1

    def sprite_visible_is(self):
        if _ruby_truthy(g.game_message.visible()):
            return True
        if _ruby_truthy(g.game_temp.battle_end()):
            return True
        return False

    def check_all_dead_is(self):
        if _ruby_truthy(not isinstance(self._target, Game_Enemy)):
            return
        self.visible = False
        _aset(g.game_temp.ay_gauge_data(), 0, True)

        def _block_1451(b):
            if _ruby_truthy(not b.dead_is()):
                return _aset(g.game_temp.ay_gauge_data(), 0, False)
        return _RGSS.each(g.game_troop.members(), _block_1451)

    def can_update_atb_is(self):
        if _ruby_truthy((self._target == None or self._target.dead_is()) or self._target.hidden()):
            return False
        if _ruby_truthy(g.game_temp.ay_gauge_data()[0]):
            return False
        return True

    def update_atb(self):
        self.update_atb_type()
        if _ruby_truthy(self.atb_max_is()):
            self._x = self._center[0]
            self._y = self._center[1]
            _aset(self._face_index, 0, 1)
        else:
            if _ruby_truthy(g.game_system.ay_gauge_type() == 1):
                if _ruby_truthy(self.actor_cast_is()):
                    self._x = self._x2 + self.gauge_cast() - self._gauge_size * self._atb / self._atb_max
                    self._y = self._y2
                else:
                    self._x = self._x2 + self._gauge_size * self._atb / self._atb_max
                    self._y = self._y2
                if _ruby_truthy(self.Z_FIX):
                    self.z = self._sz + self._x
            else:
                if _ruby_truthy(self.actor_cast_is()):
                    self._y = self._y2 - self.gauge_cast() + self._gauge_size * self._atb / self._atb_max
                    self._x = self._x2
                else:
                    self._y = self._y2 - self._gauge_size * self._atb / self._atb_max
                    self._x = self._x2
                if _ruby_truthy(self.Z_FIX):
                    self.z = self._sz + (self._gauge_size - self._y)
            _aset(self._face_index, 0, 0)
            self.zoom_x = 1.0
        if _ruby_truthy(self._face_index[0] != self._face_index[1]):
            return self.refresh_bitmap()

    def atb_max_is(self):
        if _ruby_truthy(abs(self._atb) >= abs(self._atb_max)):
            if _ruby_truthy(g.imported['mog_atb_system']):
                if _ruby_truthy(BattleManager.battler_in_turn_is(self._target)):
                    return True
            else:
                return True
        if _ruby_truthy(self._cast_time[1] > 0):
            return True
        return False

    def update_atb_type(self):
        if _ruby_truthy(self.actor_cast_is()):
            self._atb_max = self.actor_max_cast()
            self._atb = self.actor_cast()
            self._cast_time = Array([True, 0])
            self._charge.visible = True
        else:
            self._atb_max = self.actor_max_at()
            self._atb = self.actor_at()
            if _ruby_truthy(self._cast_time[0]):
                _aset(self._cast_time, 1, self.cast_wait_time())
            if _ruby_truthy(self._cast_time[1] > 0):
                self._cast_time[1] -= 1
            _aset(self._cast_time, 0, False)
            if not _ruby_truthy(self._cast_time[1] > 55):
                self._charge.visible = False
        if _ruby_truthy(self._atb_max == 0):
            self._atb_max = 1

    def execute_move(self, type, cp, np):
        sp = 5 + abs(cp - np) / 20
        if _ruby_truthy(cp > np):
            cp -= sp
            if _ruby_truthy(cp < np):
                cp = np
        elif _ruby_truthy(cp < np):
            cp += sp
            if _ruby_truthy(cp > np):
                cp = np
        elif True:
            pass
        if _ruby_truthy(type == 0):
            self.x = cp
        if _ruby_truthy(type == 1):
            self.y = cp

    def actor_at(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return self._target.atb()
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._target.atb()
        if _ruby_truthy(g.imported[RubyString('YSA-CATB')]):
            return self._target.catb_value()
        if _ruby_truthy(self._ccwinter_atb != None):
            return self._target.ap()
        return 0

    def actor_max_at(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return self._target.atb_max()
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._target.max_atb()
        if _ruby_truthy(g.imported[RubyString('YSA-CATB')]):
            return self._target.max_atb()
        if _ruby_truthy(self._ccwinter_atb != None):
            return ATB.MAX_AP
        return 1

    def actor_cast(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            _rescue(lambda: self._target.atb_cast()[1], None)
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return -self._target.atb()
        if _ruby_truthy(self._ccwinter_atb != None):
            _rescue(lambda: self._target.chant_count(), 0)
        return 0

    def actor_max_cast(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            if _ruby_truthy(self._target.atb_cast()[2] != 0):
                return self._target.atb_cast()[2]
            return abs(self._target.atb_cast()[0].speed())
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            return self._target.max_atb()
        if _ruby_truthy(self._ccwinter_atb != None):
            _rescue(lambda: -self._target.max_chant_count(), 1)
        return 1

    def gauge_cast(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            return self._gauge_size
        return 0

    def actor_cast_is(self):
        if _ruby_truthy(g.imported['mog_atb_system']):
            pass
        if _ruby_truthy(g.imported['ve_active_time_battle']):
            pass
        if _ruby_truthy(self._ccwinter_atb):
            pass
        return False

    def cast_wait_time(self):
        if _ruby_truthy(self._ccwinter_atb):
            return 10
        return 60
Ayesha_Sprite_Icon = _reopen_class(Ayesha_Sprite_Icon, _base_Ayesha_Sprite_Icon)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    attr_accessor('chant_count')
    attr_accessor('max_chant_count')
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
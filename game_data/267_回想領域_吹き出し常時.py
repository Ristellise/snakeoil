# Transpiled by SnakeOil
_base_Rokan = globals().get('Rokan', RubyObject)

class Rokan(_base_Rokan):
    _base_Auto_Balloon = globals().get('Auto_Balloon', RubyObject)

    class Auto_Balloon(_base_Auto_Balloon):
        DBO = 4
    Auto_Balloon = _reopen_class(Auto_Balloon, _base_Auto_Balloon)
Rokan = _reopen_class(Rokan, _base_Rokan)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('フキダシアイコン常時再生'), True)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    attr_reader('auto_balloon')
    _auto_balloon_init = locals().get('init_public_members') or getattr(_base_Game_Event, 'init_public_members', None)

    def init_public_members(self):
        self._auto_balloon_init()
        self._auto_balloon = 0

    def distance_from_player(self):
        return abs(self.distance_x_from(g.game_player.x())) + abs(self.distance_y_from(g.game_player.y()))
    _auto_balloon_setup_page = locals().get('setup_page') or getattr(_base_Game_Event, 'setup_page', None)

    def setup_page(self, new_page):
        self._auto_balloon = 0
        return self._auto_balloon_setup_page(new_page)
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Character(_base_Sprite_Character):
    include(lambda: Rokan.Auto_Balloon)
    _auto_balloon_dispose = locals().get('dispose') or getattr(_base_Sprite_Character, 'dispose', None)

    def dispose(self):
        self.dispose_auto_balloon()
        return self._auto_balloon_dispose()

    def dispose_auto_balloon(self):
        self._bw = 10
        self._bx = -1
        self._auto_balloon_id = 0
        if _ruby_truthy(self._auto_balloon_sprite):
            self._auto_balloon_sprite.dispose()
            self._auto_balloon_sprite = None
    _auto_balloon_update = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

    def update(self):
        self.update_auto_balloon()
        return self._auto_balloon_update()

    def distance_from_player(self):
        return self._character.distance_from_player()

    def distance_balloon_opacity(self):
        self.DBO == 0
        return 255 - 50 * (self.distance_from_player() - self.DBO)

    def auto_balloon_x(self):
        return self._bx * 32 + 64

    def auto_balloon_y(self):
        return (self._auto_balloon_id - 1) * 32

    def start_auto_balloon(self):
        self.dispose_auto_balloon()
        self._auto_balloon_id = self._character.auto_balloon()
        self._auto_balloon_sprite = Sprite(self.viewport())
        self._auto_balloon_sprite.bitmap = Cache.system(RubyString('Balloon'))
        self._auto_balloon_sprite.z = self.z() + 200
        self._auto_balloon_sprite.ox = 16
        self._auto_balloon_sprite.oy = 32

    def update_auto_balloon(self):
        if _ruby_truthy(isinstance(self._character, Game_Event)):
            if _ruby_truthy(self._character.auto_balloon() == 0 or not self._balloon_duration == 0):
                return self.dispose_auto_balloon()
            else:
                if _ruby_truthy(not self._auto_balloon_sprite or self._auto_balloon_id != self._character.auto_balloon()):
                    self.start_auto_balloon()
                self._auto_balloon_sprite.x = self.x()
                self._auto_balloon_sprite.y = self.y() - self.height()
                self._auto_balloon_sprite.opacity = self.distance_balloon_opacity()
                if _ruby_truthy(self._bw == 10):
                    self._bw = 0
                    self._bx = 0 if _ruby_truthy(self._bx == 4) else self._bx + 1
                    return self._auto_balloon_sprite.src_rect().set(self.auto_balloon_x(), self.auto_balloon_y(), 32, 32)
                else:
                    self._bw = self._bw + 1
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
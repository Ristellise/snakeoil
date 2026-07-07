# Transpiled by SnakeOil
EXMAP_ATPLN_MAPS = Array([Array([24, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([25, RubyString('fog'), 5, -2, 10, 80, 0]), Array([33, RubyString('back_Rock'), 0, 10, 50, 255, 0]), Array([42, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([59, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([80, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([49, RubyString('hikari2'), 0, 0, 10, 100, 0]), Array([90, RubyString('hikari2'), 0, 0, 10, 100, 0]), Array([62, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([63, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([64, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([68, RubyString('fog'), 5, -2, 10, 80, 0]), Array([70, RubyString('fog'), 5, -2, 10, 80, 0]), Array([73, RubyString('fog'), 5, -2, 10, 80, 0]), Array([91, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([92, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([96, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([116, RubyString('fog'), 5, -2, 10, 80, 0]), Array([117, RubyString('hikari2'), 0, 0, 10, 100, 0]), Array([118, RubyString('fog'), 5, -2, 10, 80, 0]), Array([119, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([120, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([123, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([124, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([146, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([154, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([168, RubyString('fog'), 5, -2, 10, 80, 0]), Array([172, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([173, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([175, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([177, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([178, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([179, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([180, RubyString('fog'), 5, -2, 10, 80, 0]), Array([181, RubyString('fog'), 5, -2, 10, 80, 0]), Array([182, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([183, RubyString('hikari2'), 0, 0, 10, 100, 0]), Array([184, RubyString('hikari2'), 0, 0, 10, 100, 0]), Array([188, RubyString('dark2'), 0, 0, 10, 100, 0]), Array([176, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([189, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([219, RubyString('くもも'), 5, -3, 50, 130, 0]), Array([233, RubyString('sandstorm1'), 10, -3, 10, 80, 2]), Array([234, RubyString('sandstorm1'), 10, -3, 10, 80, 2]), Array([238, RubyString('sandstorm1'), 10, -3, 10, 40, 2]), Array([41, RubyString('sandstorm1'), 10, -3, 10, 40, 2]), Array([44, RubyString('sandstorm1'), 10, -3, 10, 40, 2]), Array([57, RubyString('sandstorm1'), 10, -3, 10, 40, 2]), Array([258, RubyString('sandstorm1'), 10, -3, 10, 80, 2]), Array([262, RubyString('sandstorm1'), 10, -3, 10, 80, 2]), Array([263, RubyString('sandstorm1'), 10, -3, 10, 40, 2])])
EXMAP_ATPLN_FOLDER = 0
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    _exmapln_setup = locals().get('setup') or getattr(_base_Game_Map, 'setup', None)
    _exmapln_update = locals().get('update') or getattr(_base_Game_Map, 'update', None)
    _exmapln_set_display_pos = locals().get('set_display_pos') or getattr(_base_Game_Map, 'set_display_pos', None)
    _exmapln_scroll_down = locals().get('scroll_down') or getattr(_base_Game_Map, 'scroll_down', None)
    _exmapln_scroll_left = locals().get('scroll_left') or getattr(_base_Game_Map, 'scroll_left', None)
    _exmapln_scroll_right = locals().get('scroll_right') or getattr(_base_Game_Map, 'scroll_right', None)
    _exmapln_scroll_up = locals().get('scroll_up') or getattr(_base_Game_Map, 'scroll_up', None)
    attr_reader('fog')

    def setup(self, map_id):
        self._exmapln_setup(map_id)
        return self.setup_fog()

    def setup_fog(self):
        self._fog = Array([0, RubyString(''), 0, 0, 50, 0, 0])
        self._fog_sx = 0
        self._fog_sy = 0
        self._fog_x = 0
        self._fog_y = 0
        for data in EXMAP_ATPLN_MAPS:
            if _ruby_truthy(self._map_id == data[0]):
                self._fog = data
                self._fog_sx = data[2]
                self._fog_sy = data[3]
                break

    def update(self, main=False):
        self._exmapln_update(main)
        return self.update_fog()

    def set_display_pos(self, x, y):
        self._exmapln_set_display_pos(x, y)
        self._fog_x = x
        self._fog_y = y

    def calc_fog_x(self, bitmap):
        return 0 if _ruby_truthy(bitmap == None) else self._fog_x / 8

    def calc_fog_y(self, bitmap):
        return 0 if _ruby_truthy(bitmap == None) else self._fog_y / 8

    def scroll_down(self, distance):
        last_y = self._display_y
        self._exmapln_scroll_down(distance)
        if _ruby_truthy(self.loop_vertical_is()):
            self._fog_y += distance
        else:
            self._fog_y += self._display_y - last_y

    def scroll_left(self, distance):
        last_x = self._display_x
        self._exmapln_scroll_left(distance)
        if _ruby_truthy(self.loop_horizontal_is()):
            self._fog_x -= distance
        else:
            self._fog_x += self._display_x - last_x

    def scroll_right(self, distance):
        last_x = self._display_x
        self._exmapln_scroll_right(distance)
        if _ruby_truthy(self.loop_horizontal_is()):
            self._fog_x += distance
        else:
            self._fog_x += self._display_x - last_x

    def scroll_up(self, distance):
        last_y = self._display_y
        self._exmapln_scroll_up(distance)
        if _ruby_truthy(self._fog != None):
            if _ruby_truthy(self.loop_vertical_is()):
                self._fog_y -= distance
            else:
                self._fog_y += self._display_y - last_y

    def update_fog(self):
        self._fog_x += self._fog_sx * 2
        self._fog_y += self._fog_sy * 2
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    _exmapln_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)
    _exmapln_dispose = locals().get('dispose') or getattr(_base_Spriteset_Map, 'dispose', None)
    _exmapln_update = locals().get('update') or getattr(_base_Spriteset_Map, 'update', None)

    def __init__(self):
        self.create_fog()
        self._exmapln_initialize()

    def create_fog(self):
        self._fog = Plane()
        if _ruby_truthy(g.game_map.fog() != None):
            self._fog.z = g.game_map.fog()[4]
            self._fog.opacity = g.game_map.fog()[5]
            self._fog.blend_type = g.game_map.fog()[6]

    def dispose(self):
        self._exmapln_dispose()
        return self._fog.dispose()

    def update(self):
        self._exmapln_update()
        return self.update_fog()

    def update_fog(self):
        if _ruby_truthy(self._fog_name != g.game_map.fog()[1]):
            self._fog_name = g.game_map.fog()[1]
            if _ruby_truthy(self._fog.bitmap() != None):
                self._fog.bitmap().dispose()
                self._fog.bitmap = None
            if _ruby_truthy(self._fog_name != RubyString('')):
                if EXMAP_ATPLN_FOLDER == 0:
                    self._fog.bitmap = Cache.system(self._fog_name)
                elif EXMAP_ATPLN_FOLDER == 1:
                    self._fog.bitmap = Cache.parallax(self._fog_name)
                elif EXMAP_ATPLN_FOLDER == 2:
                    self._fog.bitmap = Cache.picture(self._fog_name)
                elif EXMAP_ATPLN_FOLDER == 3:
                    self._fog.bitmap = Cache.animation(self._fog_name, 0)
            Graphics.frame_reset()
        self._fog.ox = g.game_map.calc_fog_x(self._fog.bitmap())
        self._fog.oy = g.game_map.calc_fog_y(self._fog.bitmap())
        self._fog.z = g.game_map.fog()[4]
        self._fog.opacity = g.game_map.fog()[5]
        self._fog.blend_type = g.game_map.fog()[6]
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
# Transpiled by SnakeOil
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    attr_reader('screen')
    attr_reader('interpreter')
    attr_reader('events')
    attr_reader('display_x')
    attr_reader('display_y')
    attr_reader('parallax_name')
    attr_reader('vehicles')
    attr_reader('battleback1_name')
    attr_reader('battleback2_name')
    attr_accessor('name_display')
    attr_accessor('need_refresh')

    def __init__(self):
        self._screen = Game_Screen()
        self._interpreter = Game_Interpreter()
        self._map_id = 0
        self._events = Hash({})
        self._display_x = 0
        self._display_y = 0
        self.create_vehicles()
        self._name_display = True

    def setup(self, map_id):
        self._map_id = map_id
        self._map = load_data(sprintf(RubyString('Data/Map%03d.rvdata2'), self._map_id))
        self._tileset_id = self._map.tileset_id()
        self._display_x = 0
        self._display_y = 0
        self.referesh_vehicles()
        self.setup_events()
        self.setup_scroll()
        self.setup_parallax()
        self.setup_battleback()
        self._need_refresh = False

    def create_vehicles(self):
        self._vehicles = Array([])
        _aset(self._vehicles, 0, Game_Vehicle('boat'))
        _aset(self._vehicles, 1, Game_Vehicle('ship'))
        return _aset(self._vehicles, 2, Game_Vehicle('airship'))

    def referesh_vehicles(self):

        def _block_938(vehicle):
            return vehicle.refresh()
        return _RGSS.each(self._vehicles, _block_938)

    def vehicle(self, type):
        if _ruby_truthy(type == 'boat'):
            return self._vehicles[0]
        if _ruby_truthy(type == 'ship'):
            return self._vehicles[1]
        if _ruby_truthy(type == 'airship'):
            return self._vehicles[2]
        return None

    def boat(self):
        return self._vehicles[0]

    def ship(self):
        return self._vehicles[1]

    def airship(self):
        return self._vehicles[2]

    def setup_events(self):
        self._events = Hash({})

        def _block_939(i, event):
            return _aset(self._events, i, Game_Event(self._map_id, event))
        _RGSS.each(self._map.events(), _block_939)
        self._common_events = self.parallel_common_events().collect()
        return self.refresh_tile_events()

    def parallel_common_events(self):

        def _block_940(event):
            return event and event.parallel_is()
        return g.data_common_events.select(_block_940)

    def setup_scroll(self):
        self._scroll_direction = 2
        self._scroll_rest = 0
        self._scroll_speed = 4

    def setup_parallax(self):
        self._parallax_name = self._map.parallax_name()
        self._parallax_loop_x = self._map.parallax_loop_x()
        self._parallax_loop_y = self._map.parallax_loop_y()
        self._parallax_sx = self._map.parallax_sx()
        self._parallax_sy = self._map.parallax_sy()
        self._parallax_x = 0
        self._parallax_y = 0

    def setup_battleback(self):
        if _ruby_truthy(self._map.specify_battleback()):
            self._battleback1_name = self._map.battleback1_name()
            self._battleback2_name = self._map.battleback2_name()
        else:
            self._battleback1_name = None
            self._battleback2_name = None

    def set_display_pos(self, x, y):
        if not _ruby_truthy(self.loop_horizontal_is()):
            x = Array([0, Array([x, self.width() - self.screen_tile_x()]).min()]).max()
        if not _ruby_truthy(self.loop_vertical_is()):
            y = Array([0, Array([y, self.height() - self.screen_tile_y()]).min()]).max()
        self._display_x = (x + self.width()) % self.width()
        self._display_y = (y + self.height()) % self.height()
        self._parallax_x = x
        self._parallax_y = y

    def parallax_ox(self, bitmap):
        if _ruby_truthy(self._parallax_loop_x):
            return self._parallax_x * 16
        else:
            w1 = Array([bitmap.width() - Graphics.width(), 0]).max()
            w2 = Array([self.width() * 32 - Graphics.width(), 1]).max()
            return self._parallax_x * 16 * w1 / w2

    def parallax_oy(self, bitmap):
        if _ruby_truthy(self._parallax_loop_y):
            return self._parallax_y * 16
        else:
            h1 = Array([bitmap.height() - Graphics.height(), 0]).max()
            h2 = Array([self.height() * 32 - Graphics.height(), 1]).max()
            return self._parallax_y * 16 * h1 / h2

    def map_id(self):
        return self._map_id

    def tileset(self):
        return g.data_tilesets[self._tileset_id]

    def display_name(self):
        return self._map.display_name()

    def width(self):
        return self._map.width()

    def height(self):
        return self._map.height()

    def loop_horizontal_is(self):
        return self._map.scroll_type() == 2 or self._map.scroll_type() == 3

    def loop_vertical_is(self):
        return self._map.scroll_type() == 1 or self._map.scroll_type() == 3

    def disable_dash_is(self):
        return self._map.disable_dashing()

    def encounter_list(self):
        return self._map.encounter_list()

    def encounter_step(self):
        return self._map.encounter_step()

    def data(self):
        return self._map.data()

    def overworld_is(self):
        return self.tileset().mode() == 0

    def screen_tile_x(self):
        return Graphics.width() / 32

    def screen_tile_y(self):
        return Graphics.height() / 32

    def adjust_x(self, x):
        if _ruby_truthy(self.loop_horizontal_is() and x < self._display_x - (self.width() - self.screen_tile_x()) / 2):
            return x - self._display_x + self._map.width()
        else:
            return x - self._display_x

    def adjust_y(self, y):
        if _ruby_truthy(self.loop_vertical_is() and y < self._display_y - (self.height() - self.screen_tile_y()) / 2):
            return y - self._display_y + self._map.height()
        else:
            return y - self._display_y

    def round_x(self, x):
        self.loop_horizontal_is()
        (x + self.width()) % self.width()
        return x

    def round_y(self, y):
        self.loop_vertical_is()
        (y + self.height()) % self.height()
        return y

    def x_with_direction(self, x, d):
        return x + (1 if _ruby_truthy(d == 6) else -1 if _ruby_truthy(d == 4) else 0)

    def y_with_direction(self, y, d):
        return y + (1 if _ruby_truthy(d == 2) else -1 if _ruby_truthy(d == 8) else 0)

    def round_x_with_direction(self, x, d):
        return self.round_x(x + (1 if _ruby_truthy(d == 6) else -1 if _ruby_truthy(d == 4) else 0))

    def round_y_with_direction(self, y, d):
        return self.round_y(y + (1 if _ruby_truthy(d == 2) else -1 if _ruby_truthy(d == 8) else 0))

    def autoplay(self):
        if _ruby_truthy(self._map.autoplay_bgm()):
            self._map.bgm().play()
        if _ruby_truthy(self._map.autoplay_bgs()):
            return self._map.bgs().play()

    def refresh(self):

        def _block_941(event):
            return event.refresh()
        self._events.each_value(_block_941)

        def _block_942(event):
            return event.refresh()
        _RGSS.each(self._common_events, _block_942)
        self.refresh_tile_events()
        self._need_refresh = False

    def refresh_tile_events(self):
        self._tile_events = self._events.values().select()

    def events_xy(self, x, y):

        def _block_943(event):
            return event.pos_is(x, y)
        return self._events.values().select(_block_943)

    def events_xy_nt(self, x, y):

        def _block_944(event):
            return event.pos_nt_is(x, y)
        return self._events.values().select(_block_944)

    def tile_events_xy(self, x, y):

        def _block_945(event):
            return event.pos_nt_is(x, y)
        return self._tile_events.select(_block_945)

    def event_id_xy(self, x, y):
        list = self.events_xy(x, y)
        list.empty_is()
        return list[0].id()

    def scroll_down(self, distance):
        if _ruby_truthy(self.loop_vertical_is()):
            self._display_y += distance
            self._display_y %= self._map.height()
            if _ruby_truthy(self._parallax_loop_y):
                self._parallax_y += distance
        else:
            last_y = self._display_y
            self._display_y = Array([self._display_y + distance, self.height() - self.screen_tile_y()]).min()
            self._parallax_y += self._display_y - last_y

    def scroll_left(self, distance):
        if _ruby_truthy(self.loop_horizontal_is()):
            self._display_x += self._map.width() - distance
            self._display_x %= self._map.width()
            if _ruby_truthy(self._parallax_loop_x):
                self._parallax_x -= distance
        else:
            last_x = self._display_x
            self._display_x = Array([self._display_x - distance, 0]).max()
            self._parallax_x += self._display_x - last_x

    def scroll_right(self, distance):
        if _ruby_truthy(self.loop_horizontal_is()):
            self._display_x += distance
            self._display_x %= self._map.width()
            if _ruby_truthy(self._parallax_loop_x):
                self._parallax_x += distance
        else:
            last_x = self._display_x
            self._display_x = Array([self._display_x + distance, self.width() - self.screen_tile_x()]).min()
            self._parallax_x += self._display_x - last_x

    def scroll_up(self, distance):
        if _ruby_truthy(self.loop_vertical_is()):
            self._display_y += self._map.height() - distance
            self._display_y %= self._map.height()
            if _ruby_truthy(self._parallax_loop_y):
                self._parallax_y -= distance
        else:
            last_y = self._display_y
            self._display_y = Array([self._display_y - distance, 0]).max()
            self._parallax_y += self._display_y - last_y

    def valid_is(self, x, y):
        return ((x >= 0 and x < self.width()) and y >= 0) and y < self.height()

    def check_passage(self, x, y, bit):

        def _block_946(tile_id):
            flag = self.tileset().flags()[tile_id]
            if _ruby_truthy(flag & 16 != 0):
                raise NextFromBlock()
            if _ruby_truthy(flag & bit == 0):
                return True
            if _ruby_truthy(flag & bit == bit):
                return False
        _RGSS.each(self.all_tiles(x, y), _block_946)
        return False

    def tile_id(self, x, y, z):
        return self._map.data()[x, y, z] or 0

    def layered_tiles(self, x, y):

        def _block_947(z):
            return self.tile_id(x, y, z)
        return Array([2, 1, 0]).collect(_block_947)

    def all_tiles(self, x, y):
        return self.tile_events_xy(x, y).collect() + self.layered_tiles(x, y)

    def autotile_type(self, x, y, z):
        self.tile_id(x, y, z) >= 2048
        return (self.tile_id(x, y, z) - 2048) / 48

    def passable_is(self, x, y, d):
        return self.check_passage(x, y, 1 << d / 2 - 1 & 15)

    def boat_passable_is(self, x, y):
        return self.check_passage(x, y, 512)

    def ship_passable_is(self, x, y):
        return self.check_passage(x, y, 1024)

    def airship_land_ok_is(self, x, y):
        return self.check_passage(x, y, 2048) and self.check_passage(x, y, 15)

    def layered_tiles_flag_is(self, x, y, bit):

        def _block_948(tile_id):
            return self.tileset().flags()[tile_id] & bit != 0
        return self.layered_tiles(x, y).any_is(_block_948)

    def ladder_is(self, x, y):
        return self.valid_is(x, y) and self.layered_tiles_flag_is(x, y, 32)

    def bush_is(self, x, y):
        return self.valid_is(x, y) and self.layered_tiles_flag_is(x, y, 64)

    def counter_is(self, x, y):
        return self.valid_is(x, y) and self.layered_tiles_flag_is(x, y, 128)

    def damage_floor_is(self, x, y):
        return self.valid_is(x, y) and self.layered_tiles_flag_is(x, y, 256)

    def terrain_tag(self, x, y):
        if not _ruby_truthy(self.valid_is(x, y)):
            return 0

        def _block_949(tile_id):
            tag = self.tileset().flags()[tile_id] >> 12
            if _ruby_truthy(tag > 0):
                return tag
        _RGSS.each(self.layered_tiles(x, y), _block_949)
        return 0

    def region_id(self, x, y):
        self.valid_is(x, y)
        return self._map.data()[x, y, 3] >> 8

    def start_scroll(self, direction, distance, speed):
        self._scroll_direction = direction
        self._scroll_rest = distance
        self._scroll_speed = speed

    def scrolling_is(self):
        return self._scroll_rest > 0

    def update(self, main=False):
        if _ruby_truthy(self._need_refresh):
            self.refresh()
        if _ruby_truthy(main):
            self.update_interpreter()
        self.update_scroll()
        self.update_events()
        self.update_vehicles()
        self.update_parallax()
        return self._screen.update()

    def update_scroll(self):
        if not _ruby_truthy(self.scrolling_is()):
            return
        last_x = self._display_x
        last_y = self._display_y
        self.do_scroll(self._scroll_direction, self.scroll_distance())
        if _ruby_truthy(self._display_x == last_x and self._display_y == last_y):
            self._scroll_rest = 0
        else:
            self._scroll_rest -= self.scroll_distance()

    def scroll_distance(self):
        return 2 ** self._scroll_speed / 256.0

    def do_scroll(self, direction, distance):
        if direction == 2:
            return self.scroll_down(distance)
        elif direction == 4:
            return self.scroll_left(distance)
        elif direction == 6:
            return self.scroll_right(distance)
        elif direction == 8:
            return self.scroll_up(distance)

    def update_events(self):

        def _block_950(event):
            return event.update()
        self._events.each_value(_block_950)

        def _block_951(event):
            return event.update()
        return _RGSS.each(self._common_events, _block_951)

    def update_vehicles(self):

        def _block_952(vehicle):
            return vehicle.update()
        return _RGSS.each(self._vehicles, _block_952)

    def update_parallax(self):
        if _ruby_truthy(self._parallax_loop_x):
            self._parallax_x += self._parallax_sx / 64.0
        if _ruby_truthy(self._parallax_loop_y):
            self._parallax_y += self._parallax_sy / 64.0

    def change_tileset(self, tileset_id):
        self._tileset_id = tileset_id
        return self.refresh()

    def change_battleback(self, battleback1_name, battleback2_name):
        self._battleback1_name = battleback1_name
        self._battleback2_name = battleback2_name

    def change_parallax(self, name, loop_x, loop_y, sx, sy):
        self._parallax_name = name
        if _ruby_truthy(self._parallax_loop_x and (not loop_x)):
            self._parallax_x = 0
        if _ruby_truthy(self._parallax_loop_y and (not loop_y)):
            self._parallax_y = 0
        self._parallax_loop_x = loop_x
        self._parallax_loop_y = loop_y
        self._parallax_sx = sx
        self._parallax_sy = sy

    def update_interpreter(self):

        def _block_953():
            self._interpreter.update()
            if _ruby_truthy(self._interpreter.running_is()):
                return
            if _ruby_truthy(self._interpreter.event_id() > 0):
                self.unlock_event(self._interpreter.event_id())
                self._interpreter.clear()
            if not _ruby_truthy(self.setup_starting_event()):
                return
        return loop(_block_953)

    def unlock_event(self, event_id):
        if _ruby_truthy(self._events[event_id]):
            return self._events[event_id].unlock()

    def setup_starting_event(self):
        if _ruby_truthy(self._need_refresh):
            self.refresh()
        if _ruby_truthy(self._interpreter.setup_reserved_common_event()):
            return True
        if _ruby_truthy(self.setup_starting_map_event()):
            return True
        if _ruby_truthy(self.setup_autorun_common_event()):
            return True
        return False

    def any_event_starting_is(self):

        def _block_954(event):
            return event.starting()
        return self._events.values().any_is(_block_954)

    def setup_starting_map_event(self):
        event = self._events.values().find()
        if _ruby_truthy(event):
            event.clear_starting_flag()
        if _ruby_truthy(event):
            self._interpreter.setup(event.list(), event.id())
        return event

    def setup_autorun_common_event(self):
        event = g.data_common_events.find()
        if _ruby_truthy(event):
            self._interpreter.setup(event.list())
        return event
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
# Transpiled by SnakeOil
_base_Game_Vehicle = globals().get('Game_Vehicle', Game_Character)

class Game_Vehicle(_base_Game_Vehicle):
    attr_reader('altitude')
    attr_reader('driving')

    def __init__(self, type):
        super().__init__()
        self._type = type
        self._altitude = 0
        self._driving = False
        self._direction = 4
        self._walk_anime = False
        self._step_anime = False
        self._walking_bgm = None
        self.init_move_speed()
        self.load_system_settings()

    def init_move_speed(self):
        if _ruby_truthy(self._type == 'boat'):
            self._move_speed = 4
        if _ruby_truthy(self._type == 'ship'):
            self._move_speed = 5
        if _ruby_truthy(self._type == 'airship'):
            self._move_speed = 6

    def system_vehicle(self):
        if _ruby_truthy(self._type == 'boat'):
            return g.data_system.boat()
        if _ruby_truthy(self._type == 'ship'):
            return g.data_system.ship()
        if _ruby_truthy(self._type == 'airship'):
            return g.data_system.airship()
        return None

    def load_system_settings(self):
        self._map_id = self.system_vehicle().start_map_id()
        self._x = self.system_vehicle().start_x()
        self._y = self.system_vehicle().start_y()
        self._character_name = self.system_vehicle().character_name()
        self._character_index = self.system_vehicle().character_index()

    def refresh(self):
        if _ruby_truthy(self._driving):
            self._map_id = g.game_map.map_id()
            self.sync_with_player()
        elif _ruby_truthy(self._map_id == g.game_map.map_id()):
            self.moveto(self._x, self._y)
        elif True:
            pass
        if _ruby_truthy(self._type == 'airship'):
            self._priority_type = 2 if _ruby_truthy(self._driving) else 0
        else:
            self._priority_type = 1
        self._walk_anime = self._step_anime = self._driving

    def set_location(self, map_id, x, y):
        self._map_id = map_id
        self._x = x
        self._y = y
        return self.refresh()

    def pos_is(self, x, y):
        return self._map_id == g.game_map.map_id() and super().pos_is(x, y)

    def transparent(self):
        return self._map_id != g.game_map.map_id() or super().transparent()

    def get_on(self):
        self._driving = True
        self._walk_anime = True
        self._step_anime = True
        self._walking_bgm = RPG.BGM.last()
        return self.system_vehicle().bgm().play()

    def get_off(self):
        self._driving = False
        self._walk_anime = False
        self._step_anime = False
        self._direction = 4
        return self._walking_bgm.play()

    def sync_with_player(self):
        self._x = g.game_player.x()
        self._y = g.game_player.y()
        self._real_x = g.game_player.real_x()
        self._real_y = g.game_player.real_y()
        self._direction = g.game_player.direction()
        return self.update_bush_depth()

    def speed(self):
        return self._move_speed

    def screen_y(self):
        return super().screen_y() - self.altitude()

    def movable_is(self):
        return not self.moving_is() and (not (self._type == 'airship' and self._altitude < self.max_altitude()))

    def update(self):
        super().update()
        if _ruby_truthy(self._type == 'airship'):
            return self.update_airship_altitude()

    def update_airship_altitude(self):
        if _ruby_truthy(self._driving):
            if _ruby_truthy(self._altitude < self.max_altitude() and self.takeoff_ok_is()):
                self._altitude += 1
        elif _ruby_truthy(self._altitude > 0):
            self._altitude -= 1
            if _ruby_truthy(self._altitude == 0):
                self._priority_type = 0
        elif True:
            pass
        self._step_anime = self._altitude == self.max_altitude()
        if _ruby_truthy(self._altitude > 0):
            self._priority_type = 2

    def max_altitude(self):
        return 32

    def takeoff_ok_is(self):
        return g.game_player.followers().gather_is()

    def land_ok_is(self, x, y, d):
        if _ruby_truthy(self._type == 'airship'):
            if not _ruby_truthy(g.game_map.airship_land_ok_is(x, y)):
                return False
            if not _ruby_truthy(g.game_map.events_xy(x, y).empty_is()):
                return False
        else:
            x2 = g.game_map.round_x_with_direction(x, d)
            y2 = g.game_map.round_y_with_direction(y, d)
            if not _ruby_truthy(g.game_map.valid_is(x2, y2)):
                return False
            if not _ruby_truthy(g.game_map.passable_is(x2, y2, self.reverse_dir(d))):
                return False
            if _ruby_truthy(self.collide_with_characters_is(x2, y2)):
                return False
        return True
Game_Vehicle = _reopen_class(Game_Vehicle, _base_Game_Vehicle)
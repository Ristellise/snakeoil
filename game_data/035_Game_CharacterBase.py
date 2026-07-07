# Transpiled by SnakeOil
_base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

class Game_CharacterBase(_base_Game_CharacterBase):
    attr_reader('id')
    attr_reader('x')
    attr_reader('y')
    attr_reader('real_x')
    attr_reader('real_y')
    attr_reader('tile_id')
    attr_reader('character_name')
    attr_reader('character_index')
    attr_reader('move_speed')
    attr_reader('move_frequency')
    attr_reader('walk_anime')
    attr_reader('step_anime')
    attr_reader('direction_fix')
    attr_reader('opacity')
    attr_reader('blend_type')
    attr_reader('direction')
    attr_reader('pattern')
    attr_reader('priority_type')
    attr_reader('through')
    attr_reader('bush_depth')
    attr_accessor('animation_id')
    attr_accessor('balloon_id')
    attr_accessor('transparent')

    def __init__(self):
        self.init_public_members()
        self.init_private_members()

    def init_public_members(self):
        self._id = 0
        self._x = 0
        self._y = 0
        self._real_x = 0
        self._real_y = 0
        self._tile_id = 0
        self._character_name = RubyString('')
        self._character_index = 0
        self._move_speed = 4
        self._move_frequency = 6
        self._walk_anime = True
        self._step_anime = False
        self._direction_fix = False
        self._opacity = 255
        self._blend_type = 0
        self._direction = 2
        self._pattern = 1
        self._priority_type = 1
        self._through = False
        self._bush_depth = 0
        self._animation_id = 0
        self._balloon_id = 0
        self._transparent = False

    def init_private_members(self):
        self._original_direction = 2
        self._original_pattern = 1
        self._anime_count = 0
        self._stop_count = 0
        self._jump_count = 0
        self._jump_peak = 0
        self._locked = False
        self._prelock_direction = 0
        self._move_succeed = True

    def pos_is(self, x, y):
        return self._x == x and self._y == y

    def pos_nt_is(self, x, y):
        return self.pos_is(x, y) and (not self._through)

    def normal_priority_is(self):
        return self._priority_type == 1

    def moving_is(self):
        return self._real_x != self._x or self._real_y != self._y

    def jumping_is(self):
        return self._jump_count > 0

    def jump_height(self):
        return (self._jump_peak * self._jump_peak - abs(self._jump_count - self._jump_peak) ** 2) / 2

    def stopping_is(self):
        return not self.moving_is() and (not self.jumping_is())

    def real_move_speed(self):
        return self._move_speed + (1 if _ruby_truthy(self.dash_is()) else 0)

    def distance_per_frame(self):
        return 2 ** self.real_move_speed() / 256.0

    def dash_is(self):
        return False

    def debug_through_is(self):
        return False

    def straighten(self):
        if _ruby_truthy(self._walk_anime or self._step_anime):
            self._pattern = 1
        self._anime_count = 0

    def reverse_dir(self, d):
        return 10 - d

    def passable_is(self, x, y, d):
        x2 = g.game_map.round_x_with_direction(x, d)
        y2 = g.game_map.round_y_with_direction(y, d)
        if not _ruby_truthy(g.game_map.valid_is(x2, y2)):
            return False
        if _ruby_truthy(self._through or self.debug_through_is()):
            return True
        if not _ruby_truthy(self.map_passable_is(x, y, d)):
            return False
        if not _ruby_truthy(self.map_passable_is(x2, y2, self.reverse_dir(d))):
            return False
        if _ruby_truthy(self.collide_with_characters_is(x2, y2)):
            return False
        return True

    def diagonal_passable_is(self, x, y, horz, vert):
        x2 = g.game_map.round_x_with_direction(x, horz)
        y2 = g.game_map.round_y_with_direction(y, vert)
        return self.passable_is(x, y, vert) and self.passable_is(x, y2, horz) or (self.passable_is(x, y, horz) and self.passable_is(x2, y, vert))

    def map_passable_is(self, x, y, d):
        return g.game_map.passable_is(x, y, d)

    def collide_with_characters_is(self, x, y):
        return self.collide_with_events_is(x, y) or self.collide_with_vehicles_is(x, y)

    def collide_with_events_is(self, x, y):

        def _block_955(event):
            return event.normal_priority_is() or isinstance(self, Game_Event)
        return g.game_map.events_xy_nt(x, y).any_is(_block_955)

    def collide_with_vehicles_is(self, x, y):
        return g.game_map.boat().pos_nt_is(x, y) or g.game_map.ship().pos_nt_is(x, y)

    def moveto(self, x, y):
        self._x = x % g.game_map.width()
        self._y = y % g.game_map.height()
        self._real_x = self._x
        self._real_y = self._y
        self._prelock_direction = 0
        self.straighten()
        return self.update_bush_depth()

    def set_direction(self, d):
        if _ruby_truthy(not self._direction_fix and d != 0):
            self._direction = d
        self._stop_count = 0

    def tile_is(self):
        return self._tile_id > 0 and self._priority_type == 0

    def object_character_is(self):
        return self._tile_id > 0 or self._character_name[0, 1] == RubyString('!')

    def shift_y(self):
        return self.object_character_is()

    def screen_x(self):
        return g.game_map.adjust_x(self._real_x) * 32 + 16

    def screen_y(self):
        return g.game_map.adjust_y(self._real_y) * 32 + 32 - self.shift_y() - self.jump_height()

    def screen_z(self):
        return self._priority_type * 100

    def update(self):
        self.update_animation()
        if _ruby_truthy(self.jumping_is()):
            return self.update_jump()
        if _ruby_truthy(self.moving_is()):
            return self.update_move()
        return self.update_stop()

    def update_jump(self):
        self._jump_count -= 1
        self._real_x = (self._real_x * self._jump_count + self._x) / (self._jump_count + 1.0)
        self._real_y = (self._real_y * self._jump_count + self._y) / (self._jump_count + 1.0)
        self.update_bush_depth()
        if _ruby_truthy(self._jump_count == 0):
            self._real_x = self._x = g.game_map.round_x(self._x)
            self._real_y = self._y = g.game_map.round_y(self._y)

    def update_move(self):
        if _ruby_truthy(self._x < self._real_x):
            self._real_x = Array([self._real_x - self.distance_per_frame(), self._x]).max()
        if _ruby_truthy(self._x > self._real_x):
            self._real_x = Array([self._real_x + self.distance_per_frame(), self._x]).min()
        if _ruby_truthy(self._y < self._real_y):
            self._real_y = Array([self._real_y - self.distance_per_frame(), self._y]).max()
        if _ruby_truthy(self._y > self._real_y):
            self._real_y = Array([self._real_y + self.distance_per_frame(), self._y]).min()
        if not _ruby_truthy(self.moving_is()):
            return self.update_bush_depth()

    def update_stop(self):
        if not _ruby_truthy(self._locked):
            self._stop_count += 1

    def update_animation(self):
        self.update_anime_count()
        if _ruby_truthy(self._anime_count > 18 - self.real_move_speed() * 2):
            self.update_anime_pattern()
            self._anime_count = 0

    def update_anime_count(self):
        if _ruby_truthy(self.moving_is() and self._walk_anime):
            self._anime_count += 1.5
        elif _ruby_truthy(self._step_anime or self._pattern != self._original_pattern):
            self._anime_count += 1
        elif True:
            pass

    def update_anime_pattern(self):
        if _ruby_truthy(not self._step_anime and self._stop_count > 0):
            self._pattern = self._original_pattern
        else:
            self._pattern = (self._pattern + 1) % 4

    def ladder_is(self):
        return g.game_map.ladder_is(self._x, self._y)

    def update_bush_depth(self):
        if _ruby_truthy(((self.normal_priority_is() and (not self.object_character_is())) and self.bush_is()) and (not self.jumping_is())):
            if not _ruby_truthy(self.moving_is()):
                self._bush_depth = 8
        else:
            self._bush_depth = 0

    def bush_is(self):
        return g.game_map.bush_is(self._x, self._y)

    def terrain_tag(self):
        return g.game_map.terrain_tag(self._x, self._y)

    def region_id(self):
        return g.game_map.region_id(self._x, self._y)

    def increase_steps(self):
        if _ruby_truthy(self.ladder_is()):
            self.set_direction(8)
        self._stop_count = 0
        return self.update_bush_depth()

    def set_graphic(self, character_name, character_index):
        self._tile_id = 0
        self._character_name = character_name
        self._character_index = character_index
        self._original_pattern = 1

    def check_event_trigger_touch_front(self):
        x2 = g.game_map.round_x_with_direction(self._x, self._direction)
        y2 = g.game_map.round_y_with_direction(self._y, self._direction)
        return self.check_event_trigger_touch(x2, y2)

    def check_event_trigger_touch(self, x, y):
        return False

    def move_straight(self, d, turn_ok=True):
        self._move_succeed = self.passable_is(self._x, self._y, d)
        if _ruby_truthy(self._move_succeed):
            self.set_direction(d)
            self._x = g.game_map.round_x_with_direction(self._x, d)
            self._y = g.game_map.round_y_with_direction(self._y, d)
            self._real_x = g.game_map.x_with_direction(self._x, self.reverse_dir(d))
            self._real_y = g.game_map.y_with_direction(self._y, self.reverse_dir(d))
            return self.increase_steps()
        elif _ruby_truthy(turn_ok):
            self.set_direction(d)
            return self.check_event_trigger_touch_front()
        elif True:
            pass

    def move_diagonal(self, horz, vert):
        self._move_succeed = self.diagonal_passable_is(self.x(), self.y(), horz, vert)
        if _ruby_truthy(self._move_succeed):
            self._x = g.game_map.round_x_with_direction(self._x, horz)
            self._y = g.game_map.round_y_with_direction(self._y, vert)
            self._real_x = g.game_map.x_with_direction(self._x, self.reverse_dir(horz))
            self._real_y = g.game_map.y_with_direction(self._y, self.reverse_dir(vert))
            self.increase_steps()
        if _ruby_truthy(self._direction == self.reverse_dir(horz)):
            self.set_direction(horz)
        if _ruby_truthy(self._direction == self.reverse_dir(vert)):
            return self.set_direction(vert)
Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
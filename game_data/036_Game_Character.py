# Transpiled by SnakeOil
_base_Game_Character = globals().get('Game_Character', Game_CharacterBase)

class Game_Character(_base_Game_Character):
    ROUTE_END = 0
    ROUTE_MOVE_DOWN = 1
    ROUTE_MOVE_LEFT = 2
    ROUTE_MOVE_RIGHT = 3
    ROUTE_MOVE_UP = 4
    ROUTE_MOVE_LOWER_L = 5
    ROUTE_MOVE_LOWER_R = 6
    ROUTE_MOVE_UPPER_L = 7
    ROUTE_MOVE_UPPER_R = 8
    ROUTE_MOVE_RANDOM = 9
    ROUTE_MOVE_TOWARD = 10
    ROUTE_MOVE_AWAY = 11
    ROUTE_MOVE_FORWARD = 12
    ROUTE_MOVE_BACKWARD = 13
    ROUTE_JUMP = 14
    ROUTE_WAIT = 15
    ROUTE_TURN_DOWN = 16
    ROUTE_TURN_LEFT = 17
    ROUTE_TURN_RIGHT = 18
    ROUTE_TURN_UP = 19
    ROUTE_TURN_90D_R = 20
    ROUTE_TURN_90D_L = 21
    ROUTE_TURN_180D = 22
    ROUTE_TURN_90D_R_L = 23
    ROUTE_TURN_RANDOM = 24
    ROUTE_TURN_TOWARD = 25
    ROUTE_TURN_AWAY = 26
    ROUTE_SWITCH_ON = 27
    ROUTE_SWITCH_OFF = 28
    ROUTE_CHANGE_SPEED = 29
    ROUTE_CHANGE_FREQ = 30
    ROUTE_WALK_ANIME_ON = 31
    ROUTE_WALK_ANIME_OFF = 32
    ROUTE_STEP_ANIME_ON = 33
    ROUTE_STEP_ANIME_OFF = 34
    ROUTE_DIR_FIX_ON = 35
    ROUTE_DIR_FIX_OFF = 36
    ROUTE_THROUGH_ON = 37
    ROUTE_THROUGH_OFF = 38
    ROUTE_TRANSPARENT_ON = 39
    ROUTE_TRANSPARENT_OFF = 40
    ROUTE_CHANGE_GRAPHIC = 41
    ROUTE_CHANGE_OPACITY = 42
    ROUTE_CHANGE_BLENDING = 43
    ROUTE_PLAY_SE = 44
    ROUTE_SCRIPT = 45
    attr_reader('move_route_forcing')

    def init_public_members(self):
        super().init_public_members()
        self._move_route_forcing = False

    def init_private_members(self):
        super().init_private_members()
        self._move_route = None
        self._move_route_index = 0
        self._original_move_route = None
        self._original_move_route_index = 0
        self._wait_count = 0

    def memorize_move_route(self):
        self._original_move_route = self._move_route
        self._original_move_route_index = self._move_route_index

    def restore_move_route(self):
        self._move_route = self._original_move_route
        self._move_route_index = self._original_move_route_index
        self._original_move_route = None

    def force_move_route(self, move_route):
        if not _ruby_truthy(self._original_move_route):
            self.memorize_move_route()
        self._move_route = move_route
        self._move_route_index = 0
        self._move_route_forcing = True
        self._prelock_direction = 0
        self._wait_count = 0

    def update_stop(self):
        super().update_stop()
        if _ruby_truthy(self._move_route_forcing):
            return self.update_routine_move()

    def update_routine_move(self):
        if _ruby_truthy(self._wait_count > 0):
            self._wait_count -= 1
        else:
            self._move_succeed = True
            command = self._move_route.list()[self._move_route_index]
            if _ruby_truthy(command):
                self.process_move_command(command)
                return self.advance_move_route_index()

    def process_move_command(self, command):
        params = command.parameters()
        if isinstance(command.code(), self.ROUTE_END):
            return self.process_route_end()
        elif isinstance(command.code(), self.ROUTE_MOVE_DOWN):
            return self.move_straight(2)
        elif isinstance(command.code(), self.ROUTE_MOVE_LEFT):
            return self.move_straight(4)
        elif isinstance(command.code(), self.ROUTE_MOVE_RIGHT):
            return self.move_straight(6)
        elif isinstance(command.code(), self.ROUTE_MOVE_UP):
            return self.move_straight(8)
        elif isinstance(command.code(), self.ROUTE_MOVE_LOWER_L):
            return self.move_diagonal(4, 2)
        elif isinstance(command.code(), self.ROUTE_MOVE_LOWER_R):
            return self.move_diagonal(6, 2)
        elif isinstance(command.code(), self.ROUTE_MOVE_UPPER_L):
            return self.move_diagonal(4, 8)
        elif isinstance(command.code(), self.ROUTE_MOVE_UPPER_R):
            return self.move_diagonal(6, 8)
        elif isinstance(command.code(), self.ROUTE_MOVE_RANDOM):
            return self.move_random()
        elif isinstance(command.code(), self.ROUTE_MOVE_TOWARD):
            return self.move_toward_player()
        elif isinstance(command.code(), self.ROUTE_MOVE_AWAY):
            return self.move_away_from_player()
        elif isinstance(command.code(), self.ROUTE_MOVE_FORWARD):
            return self.move_forward()
        elif isinstance(command.code(), self.ROUTE_MOVE_BACKWARD):
            return self.move_backward()
        elif isinstance(command.code(), self.ROUTE_JUMP):
            return self.jump(params[0], params[1])
        elif isinstance(command.code(), self.ROUTE_WAIT):
            self._wait_count = params[0] - 1
        elif isinstance(command.code(), self.ROUTE_TURN_DOWN):
            return self.set_direction(2)
        elif isinstance(command.code(), self.ROUTE_TURN_LEFT):
            return self.set_direction(4)
        elif isinstance(command.code(), self.ROUTE_TURN_RIGHT):
            return self.set_direction(6)
        elif isinstance(command.code(), self.ROUTE_TURN_UP):
            return self.set_direction(8)
        elif isinstance(command.code(), self.ROUTE_TURN_90D_R):
            return self.turn_right_90()
        elif isinstance(command.code(), self.ROUTE_TURN_90D_L):
            return self.turn_left_90()
        elif isinstance(command.code(), self.ROUTE_TURN_180D):
            return self.turn_180()
        elif isinstance(command.code(), self.ROUTE_TURN_90D_R_L):
            return self.turn_right_or_left_90()
        elif isinstance(command.code(), self.ROUTE_TURN_RANDOM):
            return self.turn_random()
        elif isinstance(command.code(), self.ROUTE_TURN_TOWARD):
            return self.turn_toward_player()
        elif isinstance(command.code(), self.ROUTE_TURN_AWAY):
            return self.turn_away_from_player()
        elif isinstance(command.code(), self.ROUTE_SWITCH_ON):
            return _aset(g.game_switches, params[0], True)
        elif isinstance(command.code(), self.ROUTE_SWITCH_OFF):
            return _aset(g.game_switches, params[0], False)
        elif isinstance(command.code(), self.ROUTE_CHANGE_SPEED):
            self._move_speed = params[0]
        elif isinstance(command.code(), self.ROUTE_CHANGE_FREQ):
            self._move_frequency = params[0]
        elif isinstance(command.code(), self.ROUTE_WALK_ANIME_ON):
            self._walk_anime = True
        elif isinstance(command.code(), self.ROUTE_WALK_ANIME_OFF):
            self._walk_anime = False
        elif isinstance(command.code(), self.ROUTE_STEP_ANIME_ON):
            self._step_anime = True
        elif isinstance(command.code(), self.ROUTE_STEP_ANIME_OFF):
            self._step_anime = False
        elif isinstance(command.code(), self.ROUTE_DIR_FIX_ON):
            self._direction_fix = True
        elif isinstance(command.code(), self.ROUTE_DIR_FIX_OFF):
            self._direction_fix = False
        elif isinstance(command.code(), self.ROUTE_THROUGH_ON):
            self._through = True
        elif isinstance(command.code(), self.ROUTE_THROUGH_OFF):
            self._through = False
        elif isinstance(command.code(), self.ROUTE_TRANSPARENT_ON):
            self._transparent = True
        elif isinstance(command.code(), self.ROUTE_TRANSPARENT_OFF):
            self._transparent = False
        elif isinstance(command.code(), self.ROUTE_CHANGE_GRAPHIC):
            return self.set_graphic(params[0], params[1])
        elif isinstance(command.code(), self.ROUTE_CHANGE_OPACITY):
            self._opacity = params[0]
        elif isinstance(command.code(), self.ROUTE_CHANGE_BLENDING):
            self._blend_type = params[0]
        elif isinstance(command.code(), self.ROUTE_PLAY_SE):
            return params[0].play()
        elif isinstance(command.code(), self.ROUTE_SCRIPT):
            return self.eval(params[0])

    def distance_x_from(self, x):
        result = self._x - x
        if _ruby_truthy(g.game_map.loop_horizontal_is() and abs(result) > g.game_map.width() / 2):
            if _ruby_truthy(result < 0):
                result += g.game_map.width()
            else:
                result -= g.game_map.width()
        return result

    def distance_y_from(self, y):
        result = self._y - y
        if _ruby_truthy(g.game_map.loop_vertical_is() and abs(result) > g.game_map.height() / 2):
            if _ruby_truthy(result < 0):
                result += g.game_map.height()
            else:
                result -= g.game_map.height()
        return result

    def move_random(self):
        return self.move_straight(2 + rand(4) * 2, False)

    def move_toward_character(self, character):
        sx = self.distance_x_from(character.x())
        sy = self.distance_y_from(character.y())
        if _ruby_truthy(abs(sx) > abs(sy)):
            self.move_straight(4 if _ruby_truthy(sx > 0) else 6)
            if _ruby_truthy(not self._move_succeed and sy != 0):
                return self.move_straight(8 if _ruby_truthy(sy > 0) else 2)
        elif _ruby_truthy(sy != 0):
            self.move_straight(8 if _ruby_truthy(sy > 0) else 2)
            if _ruby_truthy(not self._move_succeed and sx != 0):
                return self.move_straight(4 if _ruby_truthy(sx > 0) else 6)
        elif True:
            pass

    def move_away_from_character(self, character):
        sx = self.distance_x_from(character.x())
        sy = self.distance_y_from(character.y())
        if _ruby_truthy(abs(sx) > abs(sy)):
            self.move_straight(6 if _ruby_truthy(sx > 0) else 4)
            if _ruby_truthy(not self._move_succeed and sy != 0):
                return self.move_straight(2 if _ruby_truthy(sy > 0) else 8)
        elif _ruby_truthy(sy != 0):
            self.move_straight(2 if _ruby_truthy(sy > 0) else 8)
            if _ruby_truthy(not self._move_succeed and sx != 0):
                return self.move_straight(6 if _ruby_truthy(sx > 0) else 4)
        elif True:
            pass

    def turn_toward_character(self, character):
        sx = self.distance_x_from(character.x())
        sy = self.distance_y_from(character.y())
        if _ruby_truthy(abs(sx) > abs(sy)):
            return self.set_direction(4 if _ruby_truthy(sx > 0) else 6)
        elif _ruby_truthy(sy != 0):
            return self.set_direction(8 if _ruby_truthy(sy > 0) else 2)
        elif True:
            pass

    def turn_away_from_character(self, character):
        sx = self.distance_x_from(character.x())
        sy = self.distance_y_from(character.y())
        if _ruby_truthy(abs(sx) > abs(sy)):
            return self.set_direction(6 if _ruby_truthy(sx > 0) else 4)
        elif _ruby_truthy(sy != 0):
            return self.set_direction(2 if _ruby_truthy(sy > 0) else 8)
        elif True:
            pass

    def turn_toward_player(self):
        return self.turn_toward_character(g.game_player)

    def turn_away_from_player(self):
        return self.turn_away_from_character(g.game_player)

    def move_toward_player(self):
        return self.move_toward_character(g.game_player)

    def move_away_from_player(self):
        return self.move_away_from_character(g.game_player)

    def move_forward(self):
        return self.move_straight(self._direction)

    def move_backward(self):
        last_direction_fix = self._direction_fix
        self._direction_fix = True
        self.move_straight(self.reverse_dir(self._direction), False)
        self._direction_fix = last_direction_fix

    def jump(self, x_plus, y_plus):
        if _ruby_truthy(abs(x_plus) > abs(y_plus)):
            if _ruby_truthy(x_plus != 0):
                self.set_direction(4 if _ruby_truthy(x_plus < 0) else 6)
        elif _ruby_truthy(y_plus != 0):
            self.set_direction(8 if _ruby_truthy(y_plus < 0) else 2)
        self._x += x_plus
        self._y += y_plus
        distance = Math.sqrt(x_plus * x_plus + y_plus * y_plus).round()
        self._jump_peak = 10 + distance - self._move_speed
        self._jump_count = self._jump_peak * 2
        self._stop_count = 0
        return self.straighten()

    def process_route_end(self):
        if _ruby_truthy(self._move_route.repeat()):
            self._move_route_index = -1
        elif _ruby_truthy(self._move_route_forcing):
            self._move_route_forcing = False
            return self.restore_move_route()
        elif True:
            pass

    def advance_move_route_index(self):
        if _ruby_truthy(self._move_succeed or self._move_route.skippable()):
            self._move_route_index += 1

    def turn_right_90(self):
        if self._direction == 2:
            return self.set_direction(4)
        elif self._direction == 4:
            return self.set_direction(8)
        elif self._direction == 6:
            return self.set_direction(2)
        elif self._direction == 8:
            return self.set_direction(6)

    def turn_left_90(self):
        if self._direction == 2:
            return self.set_direction(6)
        elif self._direction == 4:
            return self.set_direction(2)
        elif self._direction == 6:
            return self.set_direction(8)
        elif self._direction == 8:
            return self.set_direction(4)

    def turn_180(self):
        return self.set_direction(self.reverse_dir(self._direction))

    def turn_right_or_left_90(self):
        if rand(2) == 0:
            return self.turn_right_90()
        elif rand(2) == 1:
            return self.turn_left_90()

    def turn_random(self):
        return self.set_direction(2 + rand(4) * 2)

    def swap(self, character):
        new_x = character.x()
        new_y = character.y()
        character.moveto(self.x(), self.y())
        return self.moveto(new_x, new_y)
Game_Character = _reopen_class(Game_Character, _base_Game_Character)
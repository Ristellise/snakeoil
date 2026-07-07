# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, 'CanariAlternate_MoveSystems', True)
_base_Calt = globals().get('Calt', RubyObject)

class Calt(_base_Calt):
    DiagonalMovePlayer = True
    DiagonalMoveProhibition = 218
    DiagonalMoveSlide = 218
    DiagonalMoveOnlyKey = 'ALT'
    ChangeTurnModeKey = 'CTRL'
    DiagonalCharacterGraphic = False
    DiagonalNotStartNote = '\\\\[斜め向きでの起動不可\\\\]'
    DiagonalNotStartAllNote = '\\\\<斜め向きでの起動不可\\\\>'
    DiagonalNotStartReverse = False
    DiagonalCharacterName = RubyString('%s-X')
    DiagonalCharacterIndexName = RubyString('$%s-X-%s')
    DashDefaultDash = False
    DashDefaultWalk = 218
    PlayerImpossibleOperation = True
    MoveByInputProhibition = 218
    DiagonalMoveNatural = True
    DiagonalMoveNaturalTag = Array([])
Calt = _reopen_class(Calt, _base_Calt)
if _ruby_truthy(Calt.DiagonalMovePlayer):
    _base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

    class Game_CharacterBase(_base_Game_CharacterBase):

        def character_diagonal(self):
            return False
    Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):

        def move_by_input(self):
            if _ruby_truthy(not self.movable_is() or g.game_map.interpreter().running_is()):
                return
            if _ruby_truthy(g.game_switches[Calt.DiagonalMoveProhibition]):
                return self.move_4_way()
            else:
                return self.move_8_way()

        def move_4_way(self):
            if _ruby_truthy(Calt.ChangeTurnModeKey and Input.press_is(Calt.ChangeTurnModeKey)):
                if _ruby_truthy(Input.dir4() > 0):
                    return self.set_direction(Input.dir4())
            elif _ruby_truthy(Input.dir4() > 0):
                return self.move_straight(Input.dir4())

        def move_8_way(self):
            if _ruby_truthy(Calt.ChangeTurnModeKey and Input.press_is(Calt.ChangeTurnModeKey)):
                if _ruby_truthy(self.character_diagonal()):
                    if _ruby_truthy(Input.dir8() > 0):
                        if _ruby_truthy(Calt.DiagonalMoveOnlyKey and Input.press_is(Calt.DiagonalMoveOnlyKey)):
                            if _ruby_truthy(Input.dir8() % 2 == 1):
                                return self.set_direction(Input.dir8())
                        else:
                            return self.set_direction(Input.dir8())
                elif _ruby_truthy(Input.dir4() > 0):
                    return self.set_direction(Input.dir4())
            elif _ruby_truthy((d := Input.dir8()) > 0):
                if d == 1:
                    return self.move_diagonal_select(4, 2)
                elif d == 3:
                    return self.move_diagonal_select(6, 2)
                elif d == 7:
                    return self.move_diagonal_select(4, 8)
                elif d == 9:
                    return self.move_diagonal_select(6, 8)
                elif not _ruby_truthy(Calt.DiagonalMoveOnlyKey and Input.press_is(Calt.DiagonalMoveOnlyKey)):
                    return self.move_straight(d)

        def move_diagonal_select(self, horz, vert):
            if _ruby_truthy(g.game_switches[Calt.DiagonalMoveSlide] or (Calt.DiagonalMoveOnlyKey and Input.press_is(Calt.DiagonalMoveOnlyKey))):
                return self.move_diagonal(horz, vert)
            else:
                return self.move_diagonal_slide(horz, vert)

        def move_succeed_slide_is(self):
            if _ruby_truthy(self._move_succeed):
                return True
            if _ruby_truthy(g.game_map.any_event_starting_is()):
                return True
            if _ruby_truthy(g.game_map.interpreter().running_is()):
                return True
            return False

        def move_diagonal_slide(self, horz, vert, turn_ok=True):
            old_direction = self._direction
            if _ruby_truthy(Calt.DiagonalCharacterGraphic):
                self.move_diagonal(horz, vert, turn_ok)
            else:
                self.move_diagonal(horz, vert)
            new_direction = self._direction
            if not _ruby_truthy(self.move_succeed_slide_is()):
                if _ruby_truthy(old_direction == 2 or old_direction == 8):
                    direction1 = horz
                    direction2 = vert
                elif _ruby_truthy(old_direction == 4 or old_direction == 6):
                    direction1 = vert
                    direction2 = horz
                else:
                    direction1 = vert
                    direction2 = horz
                if _ruby_truthy(self.passable_is(self.x(), self.y(), direction1)):
                    return self.move_straight(direction1, turn_ok)
                elif _ruby_truthy(self.passable_is(self.x(), self.y(), direction2)):
                    return self.move_straight(direction2, turn_ok)
                else:
                    self.move_straight(direction1, turn_ok)
                    if not _ruby_truthy(self.move_succeed_slide_is()):
                        self.move_straight(direction2, turn_ok)
                    if not _ruby_truthy(self.move_succeed_slide_is()):
                        self._direction = new_direction
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
if _ruby_truthy(Calt.DiagonalCharacterGraphic):
    _base_Game_Map = globals().get('Game_Map', RubyObject)

    class Game_Map(_base_Game_Map):
        x_with_direction_MoveSystems = locals().get('x_with_direction') or getattr(_base_Game_Map, 'x_with_direction', None)

        def x_with_direction(self, x, d):
            if _ruby_truthy(d % 2 == 1 and d != 5):
                d = 4 if _ruby_truthy(d == 1 or d == 7) else 6
            return self.x_with_direction_MoveSystems(x, d)
        y_with_direction_MoveSystems = locals().get('y_with_direction') or getattr(_base_Game_Map, 'y_with_direction', None)

        def y_with_direction(self, y, d):
            if _ruby_truthy(d % 2 == 1 and d != 5):
                d = 2 if _ruby_truthy(d == 1 or d == 3) else 8
            return self.y_with_direction_MoveSystems(y, d)
        round_x_with_direction_MoveSystems = locals().get('round_x_with_direction') or getattr(_base_Game_Map, 'round_x_with_direction', None)

        def round_x_with_direction(self, x, d):
            if _ruby_truthy(d % 2 == 1 and d != 5):
                d = 4 if _ruby_truthy(d == 1 or d == 7) else 6
            return self.round_x_with_direction_MoveSystems(x, d)
        round_y_with_direction_MoveSystems = locals().get('round_y_with_direction') or getattr(_base_Game_Map, 'round_y_with_direction', None)

        def round_y_with_direction(self, y, d):
            if _ruby_truthy(d % 2 == 1 and d != 5):
                d = 2 if _ruby_truthy(d == 1 or d == 3) else 8
            return self.round_y_with_direction_MoveSystems(y, d)
        passable_MoveSystems_is = locals().get('passable_is') or getattr(_base_Game_Map, 'passable_is', None)

        def passable_is(self, x, y, d, *args):
            if _ruby_truthy(d % 2 == 1 and d != 5):
                horz = 4 if _ruby_truthy(d == 1 or d == 7) else 6
                vert = 2 if _ruby_truthy(d == 1 or d == 3) else 8
                x2 = self.round_x_with_direction(x, horz)
                y2 = self.round_y_with_direction(y, vert)
                return (self.passable_MoveSystems_is(x, y, vert, *args) and self.passable_MoveSystems_is(x, y2, 10 - vert, *args)) and self.passable_MoveSystems_is(x, y2, horz, *args) or ((self.passable_MoveSystems_is(x, y, horz, *args) and self.passable_MoveSystems_is(x2, y, 10 - horz, *args)) and self.passable_MoveSystems_is(x2, y, vert, *args))
            else:
                return self.passable_MoveSystems_is(x, y, d, *args)
    Game_Map = _reopen_class(Game_Map, _base_Game_Map)
    _base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

    class Game_CharacterBase(_base_Game_CharacterBase):
        attr_reader('character_diagonal')
        init_public_members_MoveSystems = locals().get('init_public_members') or getattr(_base_Game_CharacterBase, 'init_public_members', None)

        def init_public_members(self):
            self.init_public_members_MoveSystems()
            self._character_diagonal = False

        def direction_diagonal_is(self, d=None):
            if d is None:
                d = self._direction
            return d % 2 == 1 and d != 5

        def set_character_diagonal(self, flag):
            self._character_diagonal = flag
            if not _ruby_truthy(self._character_diagonal):
                if _ruby_truthy(self.direction_diagonal_is()):
                    self._direction = 8 if _ruby_truthy(self._direction > 5) else 2
                if _ruby_truthy(self.direction_diagonal_is(self._prelock_direction)):
                    self._prelock_direction = 8 if _ruby_truthy(self._prelock_direction > 5) else 2

        def set_direction(self, d):
            if _ruby_truthy(self.character_diagonal() or not self.direction_diagonal_is(d)):
                if _ruby_truthy(not self._direction_fix and d != 0):
                    self._direction = d
            elif _ruby_truthy(not self._direction_fix and d != 0):
                self._direction = 8 if _ruby_truthy(d > 5) else 2
            elif True:
                pass
            self._stop_count = 0
        passable_MoveSystems_is = locals().get('passable_is') or getattr(_base_Game_CharacterBase, 'passable_is', None)

        def passable_is(self, x, y, d):
            if _ruby_truthy(self.direction_diagonal_is(d)):
                horz = 4 if _ruby_truthy(d == 1 or d == 7) else 6
                vert = 2 if _ruby_truthy(d == 1 or d == 3) else 8
                return self.diagonal_passable_is(x, y, horz, vert)
            else:
                return self.passable_MoveSystems_is(x, y, d)
        move_straight_MoveSystems = locals().get('move_straight') or getattr(_base_Game_CharacterBase, 'move_straight', None)

        def move_straight(self, d, turn_ok=True):
            if _ruby_truthy(self.direction_diagonal_is(d)):
                horz = 4 if _ruby_truthy(d == 1 or d == 7) else 6
                vert = 2 if _ruby_truthy(d == 1 or d == 3) else 8
                return self.move_diagonal(horz, vert, turn_ok)
            else:
                return self.move_straight_MoveSystems(d, turn_ok)

        def move_diagonal(self, horz, vert, turn_ok=True):
            self._move_succeed = self.diagonal_passable_is(self.x(), self.y(), horz, vert)
            if _ruby_truthy(self._move_succeed):
                self.set_direction_diagonal(horz, vert)
                self._x = g.game_map.round_x_with_direction(self._x, horz)
                self._y = g.game_map.round_y_with_direction(self._y, vert)
                self._real_x = g.game_map.x_with_direction(self._x, self.reverse_dir(horz))
                self._real_y = g.game_map.y_with_direction(self._y, self.reverse_dir(vert))
                return self.increase_steps()
            elif _ruby_truthy(turn_ok):
                self.set_direction_diagonal(horz, vert)
                if _ruby_truthy(self.character_diagonal()):
                    return self.check_event_trigger_touch_front()
            elif True:
                pass

        def set_direction_diagonal(self, horz, vert):
            if _ruby_truthy(self.character_diagonal()):
                d = (1 if _ruby_truthy(vert == 2) else 7) if _ruby_truthy(horz == 4) else 3 if _ruby_truthy(vert == 2) else 9
                return self.set_direction(d)
            else:
                if _ruby_truthy(self._direction == self.reverse_dir(horz)):
                    self.set_direction(horz)
                if _ruby_truthy(self._direction == self.reverse_dir(vert)):
                    return self.set_direction(vert)
    Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
    _base_Game_Character = globals().get('Game_Character', Game_CharacterBase)

    class Game_Character(_base_Game_Character):

        def set_diagonal_distance_xy_from(self, sx, sy):
            sxabs = abs(sx)
            syabs = abs(sy)
            if _ruby_truthy((sx == 0 or sy == 0) or abs(sxabs - syabs) * 2 >= sxabs + syabs):
                if _ruby_truthy(sxabs > syabs):
                    return self.set_direction(4 if _ruby_truthy(sx > 0) else 6)
                elif _ruby_truthy(sy != 0):
                    return self.set_direction(8 if _ruby_truthy(sy > 0) else 2)
                elif True:
                    pass
            else:
                return self.set_direction_diagonal(4 if _ruby_truthy(sx > 0) else 6, 8 if _ruby_truthy(sy > 0) else 2)
        jump_MoveSystems = locals().get('jump') or getattr(_base_Game_Character, 'jump', None)

        def jump(self, x_plus, y_plus):
            self.jump_MoveSystems(x_plus, y_plus)
            if _ruby_truthy(self.character_diagonal()):
                return self.set_diagonal_distance_xy_from(-x_plus, -y_plus)
        move_toward_character_MoveSystems = locals().get('move_toward_character') or getattr(_base_Game_Character, 'move_toward_character', None)

        def move_toward_character(self, character):
            if not _ruby_truthy(self.character_diagonal()):
                return self.move_toward_character_MoveSystems(character)
            sx = self.distance_x_from(character.x())
            sy = self.distance_y_from(character.y())
            if _ruby_truthy(sx == 0 or sy == 0):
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
            else:
                self.move_diagonal(4 if _ruby_truthy(sx > 0) else 6, 8 if _ruby_truthy(sy > 0) else 2)
                if _ruby_truthy(not self._move_succeed):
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
        move_away_from_character_MoveSystems = locals().get('move_away_from_character') or getattr(_base_Game_Character, 'move_away_from_character', None)

        def move_away_from_character(self, character):
            if not _ruby_truthy(self.character_diagonal()):
                return self.move_away_from_character_MoveSystems(character)
            sx = self.distance_x_from(character.x())
            sy = self.distance_y_from(character.y())
            if _ruby_truthy(sx == 0 or sy == 0):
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
            else:
                self.move_diagonal(6 if _ruby_truthy(sx > 0) else 4, 2 if _ruby_truthy(sy > 0) else 8)
                if _ruby_truthy(not self._move_succeed):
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
        turn_toward_character_MoveSystems = locals().get('turn_toward_character') or getattr(_base_Game_Character, 'turn_toward_character', None)

        def turn_toward_character(self, character):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_toward_character_MoveSystems(character)
            sx = self.distance_x_from(character.x())
            sy = self.distance_y_from(character.y())
            return self.set_diagonal_distance_xy_from(sx, sy)
        turn_away_from_character_MoveSystems = locals().get('turn_away_from_character') or getattr(_base_Game_Character, 'turn_away_from_character', None)

        def turn_away_from_character(self, character):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_away_from_character_MoveSystems(character)
            sx = self.distance_x_from(character.x())
            sy = self.distance_y_from(character.y())
            return self.set_diagonal_distance_xy_from(-sx, -sy)

        def turn_right_90(self):
            if self._direction == 2:
                return self.set_direction(4)
            elif self._direction == 4:
                return self.set_direction(8)
            elif self._direction == 6:
                return self.set_direction(2)
            elif self._direction == 8:
                return self.set_direction(6)
            elif self._direction == 1:
                return self.set_direction(7)
            elif self._direction == 3:
                return self.set_direction(1)
            elif self._direction == 7:
                return self.set_direction(9)
            elif self._direction == 9:
                return self.set_direction(3)

        def turn_left_90(self):
            if self._direction == 2:
                return self.set_direction(6)
            elif self._direction == 4:
                return self.set_direction(2)
            elif self._direction == 6:
                return self.set_direction(8)
            elif self._direction == 8:
                return self.set_direction(4)
            elif self._direction == 1:
                return self.set_direction(3)
            elif self._direction == 3:
                return self.set_direction(9)
            elif self._direction == 7:
                return self.set_direction(1)
            elif self._direction == 9:
                return self.set_direction(7)

        def turn_right_45(self):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_right_90()
            if self._direction == 1:
                return self.set_direction(4)
            elif self._direction == 2:
                return self.set_direction(1)
            elif self._direction == 3:
                return self.set_direction(2)
            elif self._direction == 4:
                return self.set_direction(7)
            elif self._direction == 6:
                return self.set_direction(3)
            elif self._direction == 7:
                return self.set_direction(8)
            elif self._direction == 8:
                return self.set_direction(9)
            elif self._direction == 9:
                return self.set_direction(6)

        def turn_left_45(self):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_left_90()
            if self._direction == 1:
                return self.set_direction(2)
            elif self._direction == 2:
                return self.set_direction(3)
            elif self._direction == 3:
                return self.set_direction(6)
            elif self._direction == 4:
                return self.set_direction(1)
            elif self._direction == 6:
                return self.set_direction(9)
            elif self._direction == 7:
                return self.set_direction(4)
            elif self._direction == 8:
                return self.set_direction(7)
            elif self._direction == 9:
                return self.set_direction(8)

        def turn_right_135(self):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_right_90()
            if self._direction == 1:
                return self.set_direction(8)
            elif self._direction == 2:
                return self.set_direction(7)
            elif self._direction == 3:
                return self.set_direction(4)
            elif self._direction == 4:
                return self.set_direction(9)
            elif self._direction == 6:
                return self.set_direction(1)
            elif self._direction == 7:
                return self.set_direction(6)
            elif self._direction == 8:
                return self.set_direction(3)
            elif self._direction == 9:
                return self.set_direction(2)

        def turn_left_135(self):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_left_90()
            if self._direction == 1:
                return self.set_direction(6)
            elif self._direction == 2:
                return self.set_direction(9)
            elif self._direction == 3:
                return self.set_direction(8)
            elif self._direction == 4:
                return self.set_direction(3)
            elif self._direction == 6:
                return self.set_direction(7)
            elif self._direction == 7:
                return self.set_direction(2)
            elif self._direction == 8:
                return self.set_direction(1)
            elif self._direction == 9:
                return self.set_direction(4)

        def turn_right_or_left_45(self):
            if rand(2) == 0:
                return self.turn_right_45()
            elif rand(2) == 1:
                return self.turn_left_45()

        def turn_right_or_left_135(self):
            if rand(2) == 0:
                return self.turn_right_135()
            elif rand(2) == 1:
                return self.turn_left_135()
        turn_random_MoveSystems = locals().get('turn_random') or getattr(_base_Game_Character, 'turn_random', None)

        def turn_random(self):
            if not _ruby_truthy(self.character_diagonal()):
                return self.turn_random_MoveSystems()
            d = 1 + rand(8)
            if _ruby_truthy(d > 4):
                d += 1
            return self.set_direction(d)
        move_random_MoveSystems = locals().get('move_random') or getattr(_base_Game_Character, 'move_random', None)

        def move_random(self):
            if not _ruby_truthy(self.character_diagonal()):
                return self.move_random_MoveSystems()
            d = 1 + rand(8)
            if _ruby_truthy(d > 4):
                d += 1
            return self.move_straight(d, False)
    Game_Character = _reopen_class(Game_Character, _base_Game_Character)
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):

        def character_diagonal(self):
            if _ruby_truthy(self._vehicle_type == 'walk'):
                return self._character_diagonal
            return self._character_diagonal and self.vehicle().character_diagonal()

        def move_diagonal(self, horz, vert, turn_ok=True):
            if _ruby_truthy(self.diagonal_passable_is(self._x, self._y, horz, vert)):
                self._followers.move()
            return super().move_diagonal(horz, vert, turn_ok)
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
    _base_Game_Event = globals().get('Game_Event', Game_Character)

    class Game_Event(_base_Game_Event):
        attr_accessor('diagonal_dont_start')
        init_public_members_MoveSystems2 = locals().get('init_public_members') or getattr(_base_Game_Event, 'init_public_members', None)

        def init_public_members(self):
            self.init_public_members_MoveSystems2()
            self._diagonal_dont_start = False

        def diagonal_dont_start_is(self):
            event_result = self.event_note_include_is(Calt.DiagonalNotStartNote)
            whole_result = self.whole_note_include_is(Calt.DiagonalNotStartAllNote)
            return event_result ^ whole_result ^ Calt.DiagonalNotStartReverse
        setup_page_settings_MoveSystems = locals().get('setup_page_settings') or getattr(_base_Game_Event, 'setup_page_settings', None)

        def setup_page_settings(self):
            self.setup_page_settings_MoveSystems()
            self._diagonal_dont_start = self.diagonal_dont_start_is()
        if not _ruby_truthy(g.imported['CanariAlternate_EventEveryone']):
            start_MoveSystems = locals().get('start') or getattr(_base_Game_Event, 'start', None)

            def start(self):
                if _ruby_truthy(g.game_player.direction_diagonal_is() and self._diagonal_dont_start):
                    return
                return self.start_MoveSystems()
    Game_Event = _reopen_class(Game_Event, _base_Game_Event)
    _base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

    class Sprite_Character(_base_Sprite_Character):

        def update_bitmap(self):
            if _ruby_truthy(self.graphic_changed_is()):
                self._tile_id = self._character.tile_id()
                self._character_name = self._character.character_name()
                self._character_index = self._character.character_index()
                if _ruby_truthy(self._tile_id > 0):
                    self.set_tile_bitmap()
                    self._cross_character_name = None
                    self._character.set_character_diagonal(False)
                else:
                    self.set_character_bitmap()
                    self._cross_character_name = self.get_cross_character_name()
                self._cross_bitmap = False

        def get_cross_character_name(self):
            if _ruby_truthy(RE_MATCH(self._character_name, '^\\\\!?\\\\$.')):
                setting = Calt.DiagonalCharacterName
                cross_name = sprintf(setting, self._character_name)
            else:
                setting = Calt.DiagonalCharacterIndexName
                index = self._character.character_index()
                cross_name = sprintf(setting, self._character_name, index + 1)
            try:
                Cache.character(cross_name)
            except Exception:
                self._character.set_character_diagonal(False)
                return None
            self._character.set_character_diagonal(True)
            return cross_name

        def set_cross_character_bitmap(self):
            if not _ruby_truthy(self._cross_character_name):
                print(RubyString('エラー：斜め向き画像が存在しないキャラが斜め向きになっています！！'))
                return
            self.bitmap = Cache.character(self._cross_character_name)
            self._cw = self.bitmap().width() / 3
            self._ch = self.bitmap().height() / 4
            self.ox = self._cw / 2
            self.oy = self._ch

        def update_src_rect(self):
            if _ruby_truthy(self._tile_id == 0):
                d = self._character.direction()
                if _ruby_truthy(self._character.direction_diagonal_is()):
                    index = 0
                    if not _ruby_truthy(self._cross_bitmap):
                        self.set_cross_character_bitmap()
                        self._cross_bitmap = True
                    d = 2 if d == 1 else 4 if d == 7 else 6 if d == 3 else 8 if d == 9 else None
                else:
                    index = self._character.character_index()
                    if _ruby_truthy(self._cross_bitmap):
                        self.set_character_bitmap()
                        self._cross_bitmap = False
                pattern = self._character.pattern() if _ruby_truthy(self._character.pattern() < 3) else 1
                sx = (index % 4 * 3 + pattern) * self._cw
                sy = (index / 4 * 4 + (d - 2) / 2) * self._ch
                return self.src_rect().set(sx, sy, self._cw, self._ch)
    Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
if _ruby_truthy(Calt.DashDefaultDash):
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):

        def dash_is(self):
            if _ruby_truthy((self._move_route_forcing or g.game_map.disable_dash_is()) or self.vehicle()):
                return False
            return Input.press_is('C') ^ (not g.game_switches[Calt.DashDefaultWalk])
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
if _ruby_truthy(Calt.PlayerImpossibleOperation):
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):
        dash_MoveSystems_is = locals().get('dash_is') or getattr(_base_Game_Player, 'dash_is', None)

        def dash_is(self):
            if _ruby_truthy(g.game_switches[Calt.MoveByInputProhibition]):
                return False
            return self.dash_MoveSystems_is()
        move_by_input_MoveSystems = locals().get('move_by_input') or getattr(_base_Game_Player, 'move_by_input', None)

        def move_by_input(self):
            if _ruby_truthy(g.game_switches[Calt.MoveByInputProhibition]):
                return
            return self.move_by_input_MoveSystems()
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
if _ruby_truthy(Calt.DiagonalMoveNatural):
    _base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

    class Game_CharacterBase(_base_Game_CharacterBase):
        AutoTile_UpLeft = Hash({34: 'T', 35: 'T', 42: 'T', 43: 'T', 46: 'T'})
        AutoTile_UpRight = Hash({36: 'T', 37: 'T', 42: 'T', 45: 'T', 46: 'T'})
        AutoTile_DownLeft = Hash({40: 'T', 41: 'T', 43: 'T', 44: 'T', 46: 'T'})
        AutoTile_DownRight = Hash({38: 'T', 39: 'T', 44: 'T', 45: 'T', 46: 'T'})

        def diagonal_passable_is(self, x, y, horz, vert):
            x2 = g.game_map.round_x_with_direction(x, horz)
            y2 = g.game_map.round_y_with_direction(y, vert)
            route_vert = self.passable_is(x, y, vert) and self.passable_is(x, y2, horz)
            route_horz = self.passable_is(x, y, horz) and self.passable_is(x2, y, vert)
            if _ruby_truthy(route_vert and route_horz):
                return True
            if _ruby_truthy((((self.map_passable_is(x, y, horz) and self.map_passable_is(x, y, vert)) and self.map_passable_is(x2, y2, self.reverse_dir(horz))) and self.map_passable_is(x2, y2, self.reverse_dir(vert))) and (not self.collide_with_characters_is(x2, y2))):
                if _ruby_truthy(route_vert or self.passable_tile_is(x, y2, horz, vert, False)):
                    if _ruby_truthy(route_horz or self.passable_tile_is(x2, y, horz, vert, True)):
                        return True
            return False

        def passable_tile_is(self, x, y, horz, vert, route_horz=False):

            def _block_1279(tile_id):
                flag = g.game_map.tileset().flags()[tile_id]
                if _ruby_truthy(flag & 16 != 0):
                    raise NextFromBlock()
                if _ruby_truthy(tile_id.between_is(2048, 2815)):
                    if _ruby_truthy(Calt.DiagonalMoveNaturalTag.include_is(flag >> 12)):
                        return False
                    auto_id = (tile_id - 2048) % 48
                    auto_id_list = self.auto_id_list_A1_tile(horz, vert, route_horz)
                    if not _ruby_truthy(auto_id_list[auto_id]):
                        return False
                elif not _ruby_truthy(self.diagonal_passable_tile_is(flag, horz, vert, route_horz)):
                    if not _ruby_truthy(Calt.DiagonalMoveNaturalTag.include_is(flag >> 12)):
                        return False
                if _ruby_truthy(self.collide_with_characters_is(x, y)):
                    return False
                return True
            _RGSS.each(g.game_map.all_tiles(x, y), _block_1279)
            return False

        def auto_id_list_A1_tile(self, horz, vert, route_horz):
            if _ruby_truthy(horz == 4):
                if _ruby_truthy(vert == 2):
                    return self.AutoTile_DownRight if _ruby_truthy(route_horz) else self.AutoTile_UpLeft
                else:
                    return self.AutoTile_UpRight if _ruby_truthy(route_horz) else self.AutoTile_DownLeft
            elif _ruby_truthy(vert == 2):
                return self.AutoTile_DownLeft if _ruby_truthy(route_horz) else self.AutoTile_UpRight
            else:
                return self.AutoTile_UpLeft if _ruby_truthy(route_horz) else self.AutoTile_DownRight

        def diagonal_passable_tile_is(self, flag, horz, vert, route_horz):
            corner_flag = ((5 if _ruby_truthy(route_horz) else 10) if _ruby_truthy(vert == 2) else 12 if _ruby_truthy(route_horz) else 3) if horz == 4 else (3 if _ruby_truthy(route_horz) else 12) if _ruby_truthy(vert == 2) else 10 if _ruby_truthy(route_horz) else 5
            return True if _ruby_truthy(flag & corner_flag == 0) else False
    Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, 'CanariAlternate_RouteSearch', True)
_base_Calt = globals().get('Calt', RubyObject)

class Calt(_base_Calt):
    NOT_ENTER_REGION_ID = Array([4])
    SCAN_THROUGH_EVENT_NOTE = '\\\\[経路探索で無視\\\\]'
    SCAN_THROUGH_WHOLE_NOTE = '\\\\<経路探索で無視\\\\>'
Calt = _reopen_class(Calt, _base_Calt)
_base_Game_Character = globals().get('Game_Character', Game_CharacterBase)

class Game_Character(_base_Game_Character):
    LongSearchRate = 0.1
    cls_route_search_frame = 0
    cls_give_up_rate = LongSearchRate

    def route_search(self, argument=Hash({})):
        gx, gy, gz = self.get_goal_coordinate(argument)
        diagonal = argument['diagonal'] if _ruby_truthy(argument['diagonal'] != None) else False
        length = argument['length'] if _ruby_truthy(argument['length'] != None) else 25
        wait = argument['wait'] if _ruby_truthy(argument['wait'] != None) else 6
        near = argument['near'] if _ruby_truthy(argument['near'] != None) else 0
        fail = argument['fail'] if _ruby_truthy(argument['fail'] != None) else True
        give_up = argument['give_up'] if _ruby_truthy(argument['give_up'] != None) else False
        manual = argument['manual'] if _ruby_truthy(argument['manual'] != None) else False
        region = argument['region'] if _ruby_truthy(argument['region'] != None) else Calt.NOT_ENTER_REGION_ID
        try:
            self._routing_object = self._routing_object or Route_Search(self)
        except Exception:
            self._routing_object = Route_Search(self)
        self._routing_object.not_enter_region_id = region
        self._routing_object.limit_search_count = self.get_give_up(give_up)
        self._routing_object.always_collide_through = False
        self._routing_object.ending_collide_distance = near - 1 if _ruby_truthy(near != 0) else 0
        self._routing_object.ending_through_distance = near - 1
        self._routing_object.diagonal = diagonal
        self._routing_object.active_collide_through = 60
        distance = self._routing_object.distance_xy(self._x, self._y, gx, gy)
        if _ruby_truthy(distance > length):
            return self.wait_search(wait, manual)
        if _ruby_truthy(distance <= near and (not ((gx == self._x and gy == self._y) and gz != self.z()))):
            return self.end_route_search()
        last_x, last_y, last_z = (self._x, self._y, self.z())
        last_route_list = self._route_list
        self._route_list = self._routing_object.a_star_search(gx, gy, gz)
        if _ruby_truthy(not self._route_list or self._route_list.empty_is()):
            self._route_list = None
            if not _ruby_truthy(fail):
                return self.wait_search(wait, manual)
            self.fail_move_random(diagonal, region)
            self.set_move_succeed(wait, last_x, last_y, last_z)
            if not _ruby_truthy(manual):
                self.continue_route_search()
            return
        if _ruby_truthy(self._route_list[0] == Array([gx, gy, gz])):
            self.route_list_to_move(self._route_list)
            self.set_move_succeed(wait, last_x, last_y, last_z)
            if not _ruby_truthy(manual):
                self.continue_route_search()
            return
        new_route_list = self._route_list
        self._routing_object.limit_search_count = self.get_give_up(give_up)
        self._route_list = self._routing_object.reuse_route_list(last_route_list, 5, gx, gy, gz)
        if _ruby_truthy(not self._route_list or self._route_list.empty_is()):
            self._route_list = None
            if not _ruby_truthy(fail):
                return self.wait_search(wait, manual)
            self._route_list = new_route_list
            self.route_list_to_move(self._route_list)
            self.set_move_succeed(wait, last_x, last_y, last_z)
            if not _ruby_truthy(manual):
                self.continue_route_search()
            return
        if _ruby_truthy(self._route_list[0] == Array([gx, gy, gz])):
            self.route_list_to_move(self._route_list)
            self.set_move_succeed(wait, last_x, last_y, last_z)
            if not _ruby_truthy(manual):
                self.continue_route_search()
            return
        if not _ruby_truthy(fail):
            self._route_list = None
            self.wait_search(wait, manual)
            return
        old_x = self._route_list[0][0]
        old_y = self._route_list[0][1]
        old_distance = self._routing_object.distance_xy(old_x, old_y, gx, gy)
        new_x = new_route_list[0][0]
        new_y = new_route_list[0][1]
        new_distance = self._routing_object.distance_xy(new_x, new_y, gx, gy)
        if _ruby_truthy(old_distance >= new_distance):
            self._route_list = new_route_list
        self.route_list_to_move(self._route_list)
        self.set_move_succeed(wait, last_x, last_y, last_z)
        if not _ruby_truthy(manual):
            self.continue_route_search()
        return

    def get_goal_coordinate(self, argument):
        if _ruby_truthy(argument['x'] and argument['y']):
            return Array([argument['x'], argument['y'], argument['z'] or 0])
        character = argument['char']
        if _ruby_truthy(not character and (id := argument['char_id'])):
            character = self if id == 0 else g.game_player if id == -1 else g.game_map.events()[id] or self
        else:
            character = g.game_player
        return Array([character.x(), character.y(), character.z()])

    def wait_search(self, wait, manual):
        if _ruby_truthy(wait):
            self._wait_count = wait
            manual
            self.end_route_search()
            return self.continue_route_search()
        else:
            self._wait_count = 0
            return self.end_route_search()

    def end_route_search(self):
        self._move_succeed = True

    def continue_route_search(self):
        self._move_succeed = True
        self._move_route_index -= 1

    def route_list_to_move(self, route_list):
        dx = self.distance_x_from(route_list[-1][0])
        dy = self.distance_y_from(route_list[-1][1])
        if _ruby_truthy(dx == 0):
            dy == 0
            dy < 0
            self.move_straight(2)
            return self.move_straight(8)
        elif _ruby_truthy(dx < 0):
            dy == 0
            self.move_straight(6)
            dy < 0
            self.move_diagonal(6, 2)
            return self.move_diagonal(6, 8)
        else:
            dy == 0
            self.move_straight(4)
            dy < 0
            self.move_diagonal(4, 2)
            return self.move_diagonal(4, 8)

    def set_move_succeed(self, wait, last_x, last_y, last_z):
        if _ruby_truthy((last_x != self._x or last_y != self._y) or last_z != self.z()):
            self._move_succeed = True
        else:
            self._move_succeed = False
            self._wait_count = wait or 6
            if _ruby_truthy(self._route_list):
                return self._route_list.push(Array([self._x, self._y, self.z()]))

    def get_give_up(self, give_up):
        if _ruby_truthy(give_up):
            return give_up
        if _ruby_truthy(self.cls_route_search_frame != Graphics.frame_count()):
            self.cls_give_up_rate = self.LongSearchRate
            self.cls_route_search_frame = Graphics.frame_count()
        if _ruby_truthy(rand(10000) < 10000 * self.cls_give_up_rate):
            self.cls_give_up_rate = 0
            result = 10 + rand(140)
        else:
            self.cls_give_up_rate *= self.cls_give_up_rate / (1.0 - self.cls_give_up_rate)
            result = 10
        return result

    def fail_move_random(self, diagonal, region):
        if _ruby_truthy(diagonal and rand(2) == 0):
            horz = 4 if _ruby_truthy(rand(2) == 0) else 6
            vert = 2 if _ruby_truthy(rand(2) == 0) else 8
            nx = g.game_map.round_x_with_direction(self._x, horz)
            ny = g.game_map.round_y_with_direction(self._y, vert)
            if _ruby_truthy(region.include_is(g.game_map.region_id(nx, ny))):
                return
            self.move_diagonal(horz, vert)
            return
        if _ruby_truthy(rand(2) == 0):
            horz = 4 if _ruby_truthy(rand(2) == 0) else 6
            nx = g.game_map.round_x_with_direction(self._x, horz)
            if _ruby_truthy(region.include_is(g.game_map.region_id(nx, self._y))):
                return
            return self.move_straight(horz)
        else:
            vert = 2 if _ruby_truthy(rand(2) == 0) else 8
            ny = g.game_map.round_y_with_direction(self._y, vert)
            if _ruby_truthy(region.include_is(g.game_map.region_id(self._x, ny))):
                return
            return self.move_straight(vert)
Game_Character = _reopen_class(Game_Character, _base_Game_Character)
_base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

class Game_CharacterBase(_base_Game_CharacterBase):
    cls_active_collide_through = False
    cls_collide_through = False
    cls_search_diagonal = False

    def set_active_collide_through(self, arg):
        self.cls_active_collide_through = arg

    def set_collide_through(self, arg):
        self.cls_collide_through = arg

    def set_search_diagonal(self, arg):
        self.cls_search_diagonal = arg
    attr_reader('stopwatch')

    def z(self):
        return 0
    init_public_members_RouteSearch = locals().get('init_public_members') or getattr(_base_Game_CharacterBase, 'init_public_members', None)

    def init_public_members(self):
        self.init_public_members_RouteSearch()
        self._stopwatch = float('inf')
        self._movement_record = Array([Array([None, None, None])])
    init_private_members_RouteSearch = locals().get('init_private_members') or getattr(_base_Game_CharacterBase, 'init_private_members', None)

    def init_private_members(self):
        self.init_private_members_RouteSearch()
        self._scan_through_event = False
    update_RouteSearch = locals().get('update') or getattr(_base_Game_CharacterBase, 'update', None)

    def update(self):
        self.update_RouteSearch()
        return self.update_stopwatch()

    def update_stopwatch(self):
        if _ruby_truthy(self._movement_record[-1] != Array([self.x(), self.y(), self.z()])):
            if _ruby_truthy(len(self._movement_record) > 1):
                self._stopwatch = 0
            self._movement_record.push(Array([self.x(), self.y(), self.z()]))
            if _ruby_truthy(len(self._movement_record) > 10):
                return self._movement_record.shift()
        elif _ruby_truthy(not self.moving_is()):
            self._stopwatch += 1
        elif True:
            pass
    pos_RouteSearch_is = locals().get('pos_is') or getattr(_base_Game_CharacterBase, 'pos_is', None)

    def pos_is(self, *args):
        if _ruby_truthy(self.cls_collide_through and (not self.tile_is() or (self._scan_through_event and (not self.cls_search_diagonal)))):
            return False
        if _ruby_truthy(self.cls_active_collide_through and (self._stopwatch <= self.cls_active_collide_through and (not self.tile_is()) or (self._scan_through_event and (not self.cls_search_diagonal)))):
            return False
        return self.pos_RouteSearch_is(*args)
Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):

    def get_scan_through_event_note(self):
        event_result = self.event_note_include_is(Calt.SCAN_THROUGH_EVENT_NOTE)
        whole_result = self.whole_note_include_is(Calt.SCAN_THROUGH_WHOLE_NOTE)
        return event_result ^ whole_result
    setup_note_settings_RouteSearch = locals().get('setup_note_settings') or getattr(_base_Game_Event, 'setup_note_settings', None)

    def setup_note_settings(self):
        self.setup_note_settings_RouteSearch()
        self._scan_through_event = self.get_scan_through_event_note()
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Route_Search = globals().get('Route_Search', RubyObject)

class Route_Search(_base_Route_Search):

    def init_base_instance(self, character):
        self._character = character
        self._x, self._y, self._z = (0, 0, 0)
        self._sx, self._sy, self._sz = (0, 0, 0)
        self._gx, self._gy, self._gz = (0, 0, 0)
        self._diagonal = False
        self._collide_through = False
        self._active_collide_through = 60

    def distance_x(self, start_x, end_x):
        result = end_x - start_x
        if not _ruby_truthy(g.game_map.loop_horizontal_is() and abs(result) > g.game_map.width() / 2):
            return result
        return result + (g.game_map.width() if _ruby_truthy(result < 0) else -g.game_map.width())

    def distance_y(self, start_y, end_y):
        result = end_y - start_y
        if not _ruby_truthy(g.game_map.loop_vertical_is() and abs(result) > g.game_map.height() / 2):
            return result
        return result + (g.game_map.height() if _ruby_truthy(result < 0) else -g.game_map.height())

    def distance_z(self, start_z, end_z):
        return end_z - start_z

    def distance_xy(self, start_x, start_y, end_x, end_y):
        if _ruby_truthy(self._diagonal):
            return Array([abs(self.distance_x(start_x, end_x)), abs(self.distance_y(start_y, end_y))]).max()
        else:
            return abs(self.distance_x(start_x, end_x)) + abs(self.distance_y(start_y, end_y))

    def character_x(self):
        return self._character.x()

    def character_y(self):
        return self._character.y()

    def character_z(self):
        return self._character.z()

    def xyz_to_z(self, x, y, z):
        return z

    def not_enter_coordinate_is(self, x, y, z):
        return self.not_enter_region_id().include_is(g.game_map.region_id(x, y))

    def end_coordinate_is(self, x, y, z):
        return (x == self._gx and y == self._gy) and z == self._gz

    def ending_distance_is(self, x, y, z, distance):
        if _ruby_truthy((x == self._gx and y == self._gy) and z != self._gz):
            return False
        if _ruby_truthy(self.distance_xy(x, y, self._gx, self._gy) > distance):
            return False
        return True

    def passable_is(self, d):
        self._character.active_collide_through = self._active_collide_through
        self._character.collide_through = self._collide_through
        self._character.search_diagonal = False
        result = self.base_passable_is('passable?', d)
        self._character.collide_through = False
        self._character.active_collide_through = False
        return result

    def diagonal_passable_is(self, horz, vert):
        self._character.active_collide_through = self._active_collide_through
        self._character.collide_through = self._collide_through
        self._character.search_diagonal = True
        result = self.base_passable_is('diagonal_passable?', horz, vert)
        self._character.collide_through = False
        self._character.active_collide_through = False
        return result

    def base_passable_is(self, name, *d):
        return self._character.send(name, self._x, self._y, *d)
Route_Search = _reopen_class(Route_Search, _base_Route_Search)
_base_Route_Search = globals().get('Route_Search', RubyObject)

class Route_Search(_base_Route_Search):
    X = 0
    Y = 1
    Z = 2
    RANK_A = 0
    RANK_B = 1
    RANK_C = 2
    PARENT = 3
    LENGTH = 4
    attr_accessor('not_enter_region_id')
    attr_accessor('limit_search_count')
    attr_accessor('always_collide_through')
    attr_accessor('ending_collide_distance')
    attr_accessor('ending_through_distance')
    attr_accessor('diagonal')
    attr_accessor('active_collide_through')

    def __init__(self, character):
        self.init_base_instance(character)
        self._parent = Array([None, None, None])
        self._past_distance = 0
        self._open_list = Hash({})
        self._close_list = Hash({})
        self._limit_search_count = 100
        self._always_collide_through = False
        self._ending_collide_distance = 0
        self._ending_through_distance = 0

    def a_star_search(self, gx, gy, gz=0):
        self.init_process(gx, gy, gz)
        return self.main_process()

    def init_process(self, gx, gy, gz):
        self._x, self._y, self._z = (self.character_x(), self.character_y(), self.character_z())
        self._sx, self._sy, self._sz = (self._x, self._y, self._z)
        self._gx, self._gy, self._gz = (gx, gy, gz)
        self._open_list = Hash({Array([self._sx, self._sy, self._sz]): self.create_node(self._sx, self._sy, self._sz, Array([None, None, None]), 0)})
        self._close_list = Hash({})

    def main_process(self):
        count = 0
        while not _ruby_truthy(self._open_list.empty_is()):
            node, coordinate = self.get_best_node(self._open_list)
            if _ruby_truthy(self.end_coordinate_is(*coordinate)):
                return self.create_route_list(node, coordinate)
            if _ruby_truthy((count := (count + 1)) > self._limit_search_count):
                return self.create_estimate_list()
            _aset(self._close_list, coordinate, self._open_list.delete(coordinate))
            self._x, self._y, self._z = coordinate
            self._parent = node[self.PARENT]
            self._past_distance = node[self.LENGTH] + 1
            down = g.game_map.round_y(self._y + 1)
            up = g.game_map.round_y(self._y - 1)
            right = g.game_map.round_x(self._x + 1)
            left = g.game_map.round_x(self._x - 1)
            self.open_list_add(self._x, down, 2)
            self.open_list_add(self._x, up, 8)
            self.open_list_add(right, self._y, 6)
            self.open_list_add(left, self._y, 4)
            if _ruby_truthy(self._diagonal):
                self.open_list_add_diagonal(right, down, 6, 2)
                self.open_list_add_diagonal(left, down, 4, 2)
                self.open_list_add_diagonal(right, up, 6, 8)
                self.open_list_add_diagonal(left, up, 4, 8)
        return False

    def create_node(self, x, y, z, parent, length):
        dx = abs(self.distance_x(x, self._gx))
        dy = abs(self.distance_y(y, self._gy))
        rank_a = length + dx + dy
        rank_b = Math.sqrt(dx ** 2 + dy ** 2)
        rank_c = abs(self.distance_z(z, self._gz))
        return Array([rank_a, rank_b, rank_c, parent, length])

    def get_best_node(self, hash_list, compare='node_a_better?'):
        best_node = Array([float('inf'), float('inf'), float('inf')])
        best_coordinate = None

        def _block_1296(coordinate, node):
            if _ruby_truthy(self.send(compare, best_node, node)):
                raise NextFromBlock()
            best_node = node
            best_coordinate = coordinate
        _RGSS.each(hash_list, _block_1296)
        return (best_node, best_coordinate)

    def node_a_better_is(self, node_a, node_b):
        if _ruby_truthy(node_a[self.RANK_A] < node_b[self.RANK_A]):
            return True
        if _ruby_truthy(node_a[self.RANK_A] > node_b[self.RANK_A]):
            return False
        if _ruby_truthy(node_a[self.RANK_B] < node_b[self.RANK_B]):
            return True
        if _ruby_truthy(node_a[self.RANK_B] > node_b[self.RANK_B]):
            return False
        if _ruby_truthy(node_a[self.RANK_C] < node_b[self.RANK_C]):
            return True
        if _ruby_truthy(node_a[self.RANK_C] > node_b[self.RANK_C]):
            return False
        return True

    def open_list_add(self, nx, ny, d):
        if _ruby_truthy(self._parent[self.X] == nx and self._parent[self.Y] == ny):
            return
        nz = self.xyz_to_z(nx, ny, self._z)
        result = self.exception_decision_is(nx, ny, nz)
        if _ruby_truthy(result == False):
            return
        if _ruby_truthy(result == None):
            self._collide_through = self.collide_through_is(nx, ny, nz)
            if _ruby_truthy(not self.passable_is(d)):
                return
        return self.open_list_add_node(nx, ny, nz)

    def open_list_add_diagonal(self, nx, ny, horz, vert):
        if _ruby_truthy(self._parent[self.X] == nx and self._parent[self.Y] == ny):
            return
        nz = self.xyz_to_z(nx, ny, self._z)
        result = self.exception_decision_is(nx, ny, nz)
        if _ruby_truthy(result == False):
            return
        if _ruby_truthy(result == None):
            self._collide_through = self.collide_through_is(nx, ny, nz)
            if _ruby_truthy(not self.diagonal_passable_is(horz, vert)):
                return
        return self.open_list_add_node(nx, ny, nz)

    def exception_decision_is(self, x, y, z):
        if _ruby_truthy(self.not_enter_coordinate_is(x, y, z)):
            return False
        if _ruby_truthy(self.ending_distance_is(x, y, z, self._ending_through_distance)):
            return True
        return None

    def collide_through_is(self, x, y, z):
        if _ruby_truthy(self._always_collide_through):
            return True
        if _ruby_truthy(self.ending_distance_is(x, y, z, self._ending_collide_distance)):
            return True
        return False

    def open_list_add_node(self, nx, ny, nz):
        next_coordinate = Array([nx, ny, nz])
        if ((old_node := self._close_list[next_coordinate]), old_node is not None and old_node is not False)[1]:
            if _ruby_truthy(old_node[self.LENGTH] > self._past_distance):
                _aset(self._open_list, next_coordinate, self._close_list.delete(next_coordinate))
                self.update_node(old_node)
            return
        if ((old_node := self._open_list[next_coordinate]), old_node is not None and old_node is not False)[1]:
            if _ruby_truthy(old_node[self.LENGTH] > self._past_distance):
                self.update_node(old_node)
            return
        return _aset(self._open_list, next_coordinate, self.create_node(*next_coordinate, Array([self._x, self._y, self._z]), self._past_distance))

    def update_node(self, old_node):
        old_node[self.RANK_A] += self._past_distance - old_node[self.LENGTH]
        _aset(old_node, self.PARENT, Array([self._x, self._y, self._z]))
        return _aset(old_node, self.LENGTH, self._past_distance)

    def create_route_list(self, node, coordinate):
        parent = node[self.PARENT]
        route_list = Array([])
        while _ruby_truthy(parent != Array([None, None, None])):
            route_list.push(coordinate)
            parent = self._close_list[(coordinate := parent)][self.PARENT]
        return route_list

    def create_estimate_list(self):
        open_node, open_coordinate = self.get_best_node(self._open_list, 'estimate_node_a_better?')
        close_node, close_coordinate = self.get_best_node(self._close_list, 'estimate_node_a_better?')
        if _ruby_truthy(self.estimate_node_a_better_is(open_node, close_node)):
            return self.create_route_list(open_node, open_coordinate)
        else:
            return self.create_route_list(close_node, close_coordinate)

    def estimate_node_a_better_is(self, node_a, node_b):
        if _ruby_truthy(node_a[self.RANK_B] < node_b[self.RANK_B]):
            return True
        if _ruby_truthy(node_a[self.RANK_B] > node_b[self.RANK_B]):
            return False
        if _ruby_truthy(node_a[self.RANK_C] < node_b[self.RANK_C]):
            return True
        if _ruby_truthy(node_a[self.RANK_C] > node_b[self.RANK_C]):
            return False
        return True

    def reuse_route_list(self, route_list, reuse_distance, gx, gy, gz=0):
        if not _ruby_truthy(route_list):
            return False
        self._sx, self._sy, self._sz = (self.character_x(), self.character_y(), self.character_z())
        if not ((index := route_list.index(Array([self._sx, self._sy, self._sz]))), index is not None and index is not False)[1]:
            return False

        def _block_1297():
            return route_list.pop()
        _RGSS.times(len(route_list) - index, _block_1297)
        if _ruby_truthy(route_list.empty_is()):
            return False
        self._gx, self._gy, self._gz = (gx, gy, gz)
        if ((index := route_list.index(Array([self._gx, self._gy, self._gz]))), index is not None and index is not False)[1]:

            def _block_1298():
                return route_list.shift()
            _RGSS.times(index, _block_1298)
            if not _ruby_truthy(self.route_list_valid_is(route_list)):
                return False
            return route_list
        else:
            if not _ruby_truthy(self.ending_distance_is(*route_list[0], reuse_distance)):
                return False
            if not _ruby_truthy(self.route_list_valid_is(route_list)):
                return False
            return self.reuse_search(route_list)

    def route_list_valid_is(self, route_list):
        self._x, self._y, self._z = (self._sx, self._sy, self._sz)

        def _block_1299(coordinate):
            nx, ny, nz = coordinate
            result = self.exception_decision_is(nx, ny, nz)
            if _ruby_truthy(result == False):
                return False
            if _ruby_truthy(result == None):
                self._collide_through = self.collide_through_is(nx, ny, nz)
                if _ruby_truthy(nx == self._x):
                    if not _ruby_truthy(None if _ruby_truthy(ny == self._y) else self.passable_is(2) if _ruby_truthy(ny > self._y) else self.passable_is(8)):
                        return False
                elif _ruby_truthy(nx > self._x):
                    if not _ruby_truthy(self.passable_is(6) if _ruby_truthy(ny == self._y) else self.diagonal_passable_is(6, 2) if _ruby_truthy(ny > self._y) else self.diagonal_passable_is(6, 8)):
                        return False
                elif not _ruby_truthy(self.passable_is(4) if _ruby_truthy(ny == self._y) else self.diagonal_passable_is(4, 2) if _ruby_truthy(ny > self._y) else self.diagonal_passable_is(4, 8)):
                    return False
            self._x, self._y, self._z = (nx, ny, nz)
        _RGSS.each(route_list.reverse(), _block_1299)
        return True

    def reuse_search(self, route_list):
        self.init_process(self._gx, self._gy, self._gz)
        parent = Array([self._sx, self._sy, self._sz])

        def _block_1300(coordinate):
            _aset(self._open_list, coordinate, self.create_node(*coordinate, parent, 0))
            parent = coordinate
        _RGSS.each(route_list.reverse(), _block_1300)
        self._close_list = self._open_list.dup()
        return self.main_process()
Route_Search = _reopen_class(Route_Search, _base_Route_Search)
if _ruby_truthy(g.imported['CanariAlternate_Multilayer']):
    _base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

    class Game_CharacterBase(_base_Game_CharacterBase):

        def z(self):
            return self.current_floor()
    Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
    _base_Route_Search = globals().get('Route_Search', RubyObject)

    class Route_Search(_base_Route_Search):
        DummyEvent = Game_CharacterBase()

        def xyz_to_z(self, x, y, z):
            return g.game_map.floor_xy(x, y, z)

        def not_enter_coordinate_is(self, x, y, z):
            return self.not_enter_region_id().include_is(g.game_map.region_id(x, y, z))

        def base_passable_is(self, name, *d):
            self.DummyEvent.current_floor = self._z
            return g.game_map.temp_execute(self.DummyEvent)
    Route_Search = _reopen_class(Route_Search, _base_Route_Search)
# Transpiled by SnakeOil
_base_Game_Player = globals().get('Game_Player', Game_Character)

class Game_Player(_base_Game_Player):
    attr_reader('followers')

    def __init__(self):
        super().__init__()
        self._vehicle_type = 'walk'
        self._vehicle_getting_on = False
        self._vehicle_getting_off = False
        self._followers = Game_Followers(self)
        self._transparent = g.data_system.opt_transparent()
        self.clear_transfer_info()

    def clear_transfer_info(self):
        self._transferring = False
        self._new_map_id = 0
        self._new_x = 0
        self._new_y = 0
        self._new_direction = 0

    def refresh(self):
        self._character_name = self.actor().character_name() if _ruby_truthy(self.actor()) else RubyString('')
        self._character_index = self.actor().character_index() if _ruby_truthy(self.actor()) else 0
        return self._followers.refresh()

    def actor(self):
        return g.game_party.battle_members()[0]

    def stopping_is(self):
        if _ruby_truthy(self._vehicle_getting_on or self._vehicle_getting_off):
            return False
        return super().stopping_is()

    def reserve_transfer(self, map_id, x, y, d=2):
        self._transferring = True
        self._new_map_id = map_id
        self._new_x = x
        self._new_y = y
        self._new_direction = d

    def transfer_is(self):
        return self._transferring

    def perform_transfer(self):
        if _ruby_truthy(self.transfer_is()):
            self.set_direction(self._new_direction)
            if _ruby_truthy(self._new_map_id != g.game_map.map_id()):
                g.game_map.setup(self._new_map_id)
                g.game_map.autoplay()
            self.moveto(self._new_x, self._new_y)
            return self.clear_transfer_info()

    def map_passable_is(self, x, y, d):
        if self._vehicle_type == 'boat':
            return g.game_map.boat_passable_is(x, y)
        elif self._vehicle_type == 'ship':
            return g.game_map.ship_passable_is(x, y)
        elif self._vehicle_type == 'airship':
            pass
        else:
            return super().map_passable_is(x, y, d)

    def vehicle(self):
        return g.game_map.vehicle(self._vehicle_type)

    def in_boat_is(self):
        return self._vehicle_type == 'boat'

    def in_ship_is(self):
        return self._vehicle_type == 'ship'

    def in_airship_is(self):
        return self._vehicle_type == 'airship'

    def normal_walk_is(self):
        return self._vehicle_type == 'walk' and (not self._move_route_forcing)

    def dash_is(self):
        if _ruby_truthy(self._move_route_forcing):
            return False
        if _ruby_truthy(g.game_map.disable_dash_is()):
            return False
        if _ruby_truthy(self.vehicle()):
            return False
        return Input.press_is('A')

    def debug_through_is(self):
        return g.TEST and Input.press_is('CTRL')

    def collide_is(self, x, y):
        return not self._through and (self.pos_is(x, y) or self.followers().collide_is(x, y))

    def center_x(self):
        return (Graphics.width() / 32 - 1) / 2.0

    def center_y(self):
        return (Graphics.height() / 32 - 1) / 2.0

    def center(self, x, y):
        return g.game_map.set_display_pos(x - self.center_x(), y - self.center_y())

    def moveto(self, x, y):
        super().moveto(x, y)
        self.center(x, y)
        self.make_encounter_count()
        if _ruby_truthy(self.vehicle()):
            self.vehicle().refresh()
        return self._followers.synchronize(x, y, self.direction())

    def increase_steps(self):
        super().increase_steps()
        if _ruby_truthy(self.normal_walk_is()):
            return g.game_party.increase_steps()

    def make_encounter_count(self):
        n = g.game_map.encounter_step()
        self._encounter_count = rand(n) + rand(n) + 1

    def make_encounter_troop_id(self):
        encounter_list = Array([])
        weight_sum = 0

        def _block_956(encounter):
            if not _ruby_truthy(self.encounter_ok_is(encounter)):
                raise NextFromBlock()
            encounter_list.push(encounter)
            weight_sum += encounter.weight()
        _RGSS.each(g.game_map.encounter_list(), _block_956)
        if _ruby_truthy(weight_sum > 0):
            value = rand(weight_sum)

            def _block_957(encounter):
                value -= encounter.weight()
                if _ruby_truthy(value < 0):
                    return encounter.troop_id()
            _RGSS.each(encounter_list, _block_957)
        return 0

    def encounter_ok_is(self, encounter):
        if _ruby_truthy(encounter.region_set().empty_is()):
            return True
        if _ruby_truthy(encounter.region_set().include_is(self.region_id())):
            return True
        return False

    def encounter(self):
        if _ruby_truthy(g.game_map.interpreter().running_is()):
            return False
        if _ruby_truthy(g.game_system.encounter_disabled()):
            return False
        if _ruby_truthy(self._encounter_count > 0):
            return False
        self.make_encounter_count()
        troop_id = self.make_encounter_troop_id()
        if not _ruby_truthy(g.data_troops[troop_id]):
            return False
        BattleManager.setup(troop_id)
        BattleManager.on_encounter()
        return True

    def start_map_event(self, x, y, triggers, normal):

        def _block_958(event):
            if _ruby_truthy(event.trigger_in_is(triggers) and event.normal_priority_is() == normal):
                return event.start()
        return _RGSS.each(g.game_map.events_xy(x, y), _block_958)

    def check_event_trigger_here(self, triggers):
        return self.start_map_event(self._x, self._y, triggers, False)

    def check_event_trigger_there(self, triggers):
        x2 = g.game_map.round_x_with_direction(self._x, self._direction)
        y2 = g.game_map.round_y_with_direction(self._y, self._direction)
        self.start_map_event(x2, y2, triggers, True)
        if _ruby_truthy(g.game_map.any_event_starting_is()):
            return
        if not _ruby_truthy(g.game_map.counter_is(x2, y2)):
            return
        x3 = g.game_map.round_x_with_direction(x2, self._direction)
        y3 = g.game_map.round_y_with_direction(y2, self._direction)
        return self.start_map_event(x3, y3, triggers, True)

    def check_event_trigger_touch(self, x, y):
        return self.start_map_event(x, y, Array([1, 2]), True)

    def move_by_input(self):
        if _ruby_truthy(not self.movable_is() or g.game_map.interpreter().running_is()):
            return
        if _ruby_truthy(Input.dir4() > 0):
            return self.move_straight(Input.dir4())

    def movable_is(self):
        if _ruby_truthy(self.moving_is()):
            return False
        if _ruby_truthy(self._move_route_forcing or self._followers.gathering_is()):
            return False
        if _ruby_truthy(self._vehicle_getting_on or self._vehicle_getting_off):
            return False
        if _ruby_truthy(g.game_message.busy_is() or g.game_message.visible()):
            return False
        if _ruby_truthy(self.vehicle() and (not self.vehicle().movable_is())):
            return False
        return True

    def update(self):
        last_real_x = self._real_x
        last_real_y = self._real_y
        last_moving = self.moving_is()
        self.move_by_input()
        super().update()
        self.update_scroll(last_real_x, last_real_y)
        self.update_vehicle()
        if not _ruby_truthy(self.moving_is()):
            self.update_nonmoving(last_moving)
        return self._followers.update()

    def update_scroll(self, last_real_x, last_real_y):
        ax1 = g.game_map.adjust_x(last_real_x)
        ay1 = g.game_map.adjust_y(last_real_y)
        ax2 = g.game_map.adjust_x(self._real_x)
        ay2 = g.game_map.adjust_y(self._real_y)
        if _ruby_truthy(ay2 > ay1 and ay2 > self.center_y()):
            g.game_map.scroll_down(ay2 - ay1)
        if _ruby_truthy(ax2 < ax1 and ax2 < self.center_x()):
            g.game_map.scroll_left(ax1 - ax2)
        if _ruby_truthy(ax2 > ax1 and ax2 > self.center_x()):
            g.game_map.scroll_right(ax2 - ax1)
        if _ruby_truthy(ay2 < ay1 and ay2 < self.center_y()):
            return g.game_map.scroll_up(ay1 - ay2)

    def update_vehicle(self):
        if _ruby_truthy(self._followers.gathering_is()):
            return
        if not _ruby_truthy(self.vehicle()):
            return
        if _ruby_truthy(self._vehicle_getting_on):
            return self.update_vehicle_get_on()
        elif _ruby_truthy(self._vehicle_getting_off):
            return self.update_vehicle_get_off()
        else:
            return self.vehicle().sync_with_player()

    def update_vehicle_get_on(self):
        if _ruby_truthy(not self._followers.gathering_is() and (not self.moving_is())):
            self._direction = self.vehicle().direction()
            self._move_speed = self.vehicle().speed()
            self._vehicle_getting_on = False
            self._transparent = True
            if _ruby_truthy(self.in_airship_is()):
                self._through = True
            return self.vehicle().get_on()

    def update_vehicle_get_off(self):
        if _ruby_truthy(not self._followers.gathering_is() and self.vehicle().altitude() == 0):
            self._vehicle_getting_off = False
            self._vehicle_type = 'walk'
            self._transparent = False

    def update_nonmoving(self, last_moving):
        if _ruby_truthy(g.game_map.interpreter().running_is()):
            return
        if _ruby_truthy(last_moving):
            g.game_party.on_player_walk()
            if _ruby_truthy(self.check_touch_event()):
                return
        if _ruby_truthy(self.movable_is() and Input.trigger_is('C')):
            if _ruby_truthy(self.get_on_off_vehicle()):
                return
            if _ruby_truthy(self.check_action_event()):
                return
        if _ruby_truthy(last_moving):
            return self.update_encounter()

    def update_encounter(self):
        if _ruby_truthy(g.TEST and Input.press_is('CTRL')):
            return
        if _ruby_truthy(g.game_party.encounter_none_is()):
            return
        if _ruby_truthy(self.in_airship_is()):
            return
        if _ruby_truthy(self._move_route_forcing):
            return
        self._encounter_count -= self.encounter_progress_value()

    def encounter_progress_value(self):
        value = 2 if _ruby_truthy(g.game_map.bush_is(self._x, self._y)) else 1
        if _ruby_truthy(g.game_party.encounter_half_is()):
            value *= 0.5
        if _ruby_truthy(self.in_ship_is()):
            value *= 0.5
        return value

    def check_touch_event(self):
        if _ruby_truthy(self.in_airship_is()):
            return False
        self.check_event_trigger_here(Array([1, 2]))
        return g.game_map.setup_starting_event()

    def check_action_event(self):
        if _ruby_truthy(self.in_airship_is()):
            return False
        self.check_event_trigger_here(Array([0]))
        if _ruby_truthy(g.game_map.setup_starting_event()):
            return True
        self.check_event_trigger_there(Array([0, 1, 2]))
        return g.game_map.setup_starting_event()

    def get_on_off_vehicle(self):
        if _ruby_truthy(self.vehicle()):
            return self.get_off_vehicle()
        else:
            return self.get_on_vehicle()

    def get_on_vehicle(self):
        front_x = g.game_map.round_x_with_direction(self._x, self._direction)
        front_y = g.game_map.round_y_with_direction(self._y, self._direction)
        if _ruby_truthy(g.game_map.boat().pos_is(front_x, front_y)):
            self._vehicle_type = 'boat'
        if _ruby_truthy(g.game_map.ship().pos_is(front_x, front_y)):
            self._vehicle_type = 'ship'
        if _ruby_truthy(g.game_map.airship().pos_is(self._x, self._y)):
            self._vehicle_type = 'airship'
        if _ruby_truthy(self.vehicle()):
            self._vehicle_getting_on = True
            if not _ruby_truthy(self.in_airship_is()):
                self.force_move_forward()
            self._followers.gather()
        return self._vehicle_getting_on

    def get_off_vehicle(self):
        if _ruby_truthy(self.vehicle().land_ok_is(self._x, self._y, self._direction)):
            if _ruby_truthy(self.in_airship_is()):
                self.set_direction(2)
            self._followers.synchronize(self._x, self._y, self._direction)
            self.vehicle().get_off()
            if not _ruby_truthy(self.in_airship_is()):
                self.force_move_forward()
                self._transparent = False
            self._vehicle_getting_off = True
            self._move_speed = 4
            self._through = False
            self.make_encounter_count()
            self._followers.gather()
        return self._vehicle_getting_off

    def force_move_forward(self):
        self._through = True
        self.move_forward()
        self._through = False

    def on_damage_floor_is(self):
        return g.game_map.damage_floor_is(self._x, self._y) and (not self.in_airship_is())

    def move_straight(self, d, turn_ok=True):
        if _ruby_truthy(self.passable_is(self._x, self._y, d)):
            self._followers.move()
        return super().move_straight(d, turn_ok)

    def move_diagonal(self, horz, vert):
        if _ruby_truthy(self.diagonal_passable_is(self._x, self._y, horz, vert)):
            self._followers.move()
        return super().move_diagonal(horz, vert)
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
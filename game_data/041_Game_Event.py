# Transpiled by SnakeOil
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    attr_reader('trigger')
    attr_reader('list')
    attr_reader('starting')

    def __init__(self, map_id, event):
        super().__init__()
        self._map_id = map_id
        self._event = event
        self._id = self._event.id()
        self.moveto(self._event.x(), self._event.y())
        self.refresh()

    def init_public_members(self):
        super().init_public_members()
        self._trigger = 0
        self._list = None
        self._starting = False

    def init_private_members(self):
        super().init_private_members()
        self._move_type = 0
        self._erased = False
        self._page = None

    def collide_with_characters_is(self, x, y):
        return super().collide_with_characters_is() or self.collide_with_player_characters_is(x, y)

    def collide_with_player_characters_is(self, x, y):
        return self.normal_priority_is() and g.game_player.collide_is(x, y)

    def lock(self):
        if not _ruby_truthy(self._locked):
            self._prelock_direction = self._direction
            self.turn_toward_player()
            self._locked = True

    def unlock(self):
        if _ruby_truthy(self._locked):
            self._locked = False
            return self.set_direction(self._prelock_direction)

    def update_stop(self):
        super().update_stop()
        if not _ruby_truthy(self._move_route_forcing):
            return self.update_self_movement()

    def update_self_movement(self):
        if _ruby_truthy(self.near_the_screen_is() and self._stop_count > self.stop_count_threshold()):
            if self._move_type == 1:
                return self.move_type_random()
            elif self._move_type == 2:
                return self.move_type_toward_player()
            elif self._move_type == 3:
                return self.move_type_custom()

    def near_the_screen_is(self, dx=12, dy=8):
        ax = g.game_map.adjust_x(self._real_x) - Graphics.width() / 2 / 32
        ay = g.game_map.adjust_y(self._real_y) - Graphics.height() / 2 / 32
        return ((ax >= -dx and ax <= dx) and ay >= -dy) and ay <= dy

    def stop_count_threshold(self):
        return 30 * (5 - self._move_frequency)

    def move_type_random(self):
        if rand(6) in range(0, 1 + 1):
            return self.move_random()
        elif rand(6) in range(2, 4 + 1):
            return self.move_forward()
        elif rand(6) == 5:
            self._stop_count = 0

    def move_type_toward_player(self):
        if _ruby_truthy(self.near_the_player_is()):
            if rand(6) in range(0, 3 + 1):
                return self.move_toward_player()
            elif rand(6) == 4:
                return self.move_random()
            elif rand(6) == 5:
                return self.move_forward()
        else:
            return self.move_random()

    def near_the_player_is(self):
        sx = abs(self.distance_x_from(g.game_player.x()))
        sy = abs(self.distance_y_from(g.game_player.y()))
        return sx + sy < 20

    def move_type_custom(self):
        return self.update_routine_move()

    def clear_starting_flag(self):
        self._starting = False

    def empty_is(self):
        return not self._list or len(self._list) <= 1

    def trigger_in_is(self, triggers):
        return triggers.include_is(self._trigger)

    def start(self):
        if _ruby_truthy(self.empty_is()):
            return
        self._starting = True
        if _ruby_truthy(self.trigger_in_is(Array([0, 1, 2]))):
            return self.lock()

    def erase(self):
        self._erased = True
        return self.refresh()

    def refresh(self):
        new_page = None if _ruby_truthy(self._erased) else self.find_proper_page()
        if _ruby_truthy(not new_page or new_page != self._page):
            return self.setup_page(new_page)

    def find_proper_page(self):

        def _block_970(page):
            return self.conditions_met_is(page)
        return self._event.pages().reverse().find(_block_970)

    def conditions_met_is(self, page):
        c = page.condition()
        if _ruby_truthy(c.switch1_valid()):
            if not _ruby_truthy(g.game_switches[c.switch1_id()]):
                return False
        if _ruby_truthy(c.switch2_valid()):
            if not _ruby_truthy(g.game_switches[c.switch2_id()]):
                return False
        if _ruby_truthy(c.variable_valid()):
            if _ruby_truthy(g.game_variables[c.variable_id()] < c.variable_value()):
                return False
        if _ruby_truthy(c.self_switch_valid()):
            key = Array([self._map_id, self._event.id(), c.self_switch_ch()])
            if _ruby_truthy(g.game_self_switches[key] != True):
                return False
        if _ruby_truthy(c.item_valid()):
            item = g.data_items[c.item_id()]
            if not _ruby_truthy(g.game_party.has_item_is(item)):
                return False
        if _ruby_truthy(c.actor_valid()):
            actor = g.game_actors[c.actor_id()]
            if not _ruby_truthy(g.game_party.members().include_is(actor)):
                return False
        return True

    def setup_page(self, new_page):
        self._page = new_page
        if _ruby_truthy(self._page):
            self.setup_page_settings()
        else:
            self.clear_page_settings()
        self.update_bush_depth()
        self.clear_starting_flag()
        return self.check_event_trigger_auto()

    def clear_page_settings(self):
        self._tile_id = 0
        self._character_name = RubyString('')
        self._character_index = 0
        self._move_type = 0
        self._through = True
        self._trigger = None
        self._list = None
        self._interpreter = None

    def setup_page_settings(self):
        self._tile_id = self._page.graphic().tile_id()
        self._character_name = self._page.graphic().character_name()
        self._character_index = self._page.graphic().character_index()
        if _ruby_truthy(self._original_direction != self._page.graphic().direction()):
            self._direction = self._page.graphic().direction()
            self._original_direction = self._direction
            self._prelock_direction = 0
        if _ruby_truthy(self._original_pattern != self._page.graphic().pattern()):
            self._pattern = self._page.graphic().pattern()
            self._original_pattern = self._pattern
        self._move_type = self._page.move_type()
        self._move_speed = self._page.move_speed()
        self._move_frequency = self._page.move_frequency()
        self._move_route = self._page.move_route()
        self._move_route_index = 0
        self._move_route_forcing = False
        self._walk_anime = self._page.walk_anime()
        self._step_anime = self._page.step_anime()
        self._direction_fix = self._page.direction_fix()
        self._through = self._page.through()
        self._priority_type = self._page.priority_type()
        self._trigger = self._page.trigger()
        self._list = self._page.list()
        self._interpreter = Game_Interpreter() if _ruby_truthy(self._trigger == 4) else None

    def check_event_trigger_touch(self, x, y):
        if _ruby_truthy(g.game_map.interpreter().running_is()):
            return
        if _ruby_truthy(self._trigger == 2 and g.game_player.pos_is(x, y)):
            if _ruby_truthy(not self.jumping_is() and self.normal_priority_is()):
                return self.start()

    def check_event_trigger_auto(self):
        if _ruby_truthy(self._trigger == 3):
            return self.start()

    def update(self):
        super().update()
        self.check_event_trigger_auto()
        if not _ruby_truthy(self._interpreter):
            return
        if not _ruby_truthy(self._interpreter.running_is()):
            self._interpreter.setup(self._list, self._event.id())
        return self._interpreter.update()
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
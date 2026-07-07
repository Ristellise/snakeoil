# Transpiled by SnakeOil
_base_SymbolEncount = globals().get('SymbolEncount', RubyObject)

class SymbolEncount(_base_SymbolEncount):
    FOLLOWER_CONTACT = True
    SYMBOL_SETTING_LIST = Hash({0: Array([0, 0, 1, 3, 0, 5, 2, 3.5, 5, 5, 1, Array([1, 3])]), 1: Array([99, 2, 1, 3, 0, 6, 2, 4, 3, 5, 1, Array([])]), 2: Array([99, 2, 1, 4, 0, 6, 2, 4, 3, 5, 1, Array([])]), 3: Array([99, 0, 0, 0, 1, 5, 0, 0, 0, 0, 0, Array([])])})
SymbolEncount = _reopen_class(SymbolEncount, _base_SymbolEncount)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('シンボルエンカウント補助'), True)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def stealth_obj_count(self):

        def _block_1335(line):
            if _ruby_truthy(RE_MATCH(line, 'ステルス:(\\\\d+)')):
                return int(g.group_1)
        return self.note().each_line(_block_1335)
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_BattleManager = globals().get('BattleManager', object)

class BattleManager(_base_BattleManager):
    attr_writer('run_event')
    _run_event = None
    _symbol_encount_setup = locals().get('setup') or getattr(_base_BattleManager, 'setup', None)

    @_classmethod
    def setup(self, troop_id, can_escape=True, can_lose=False):
        self._symbol_encount_setup(troop_id, can_escape, can_lose)
        return self.set_battle_condition()

    @_classmethod
    def set_battle_condition(self):
        if _ruby_truthy(self._run_event and self._run_event.symbol_encount()):
            self._run_event.set_contact_condition()
            if self._run_event.contact_condition() == 1:
                self._preemptive = True
                _aset(g.game_variables, 1, 1)
            elif self._run_event.contact_condition() == 2:
                self._surprise = True
                _aset(g.game_variables, 1, 2)
        self._run_event = None
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def use_item(self, item):
        self.stealth_effect(item)
        return super().use_item(item)

    def stealth_effect(self, item):
        result = item.stealth_obj_count()
        if _ruby_truthy(result > 0):
            g.game_player.stealth_count = result
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):

    def get_player_level(self, type):
        if type == 0:
            return self.members().inject(0) / len(self.members())
        elif type == 1:

            def _block_1336(actor):
                return actor.level()
            return self.members().max_by(_block_1336)
        elif type == 2:
            return g.game_party.members().first().level()
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Game_Character = globals().get('Game_Character', Game_CharacterBase)

class Game_Character(_base_Game_Character):
    _symbol_init_private_members = locals().get('init_private_members') or getattr(_base_Game_Character, 'init_private_members', None)

    def init_private_members(self):
        self._symbol_init_private_members()
        self._origin_opacity = self._opacity
    _symbol_process_move_command = locals().get('process_move_command') or getattr(_base_Game_Character, 'process_move_command', None)

    def process_move_command(self, command):
        params = command.parameters()
        if _ruby_truthy(command.code() == self.ROUTE_CHANGE_OPACITY):
            self._origin_opacity = params[0]
        return self._symbol_process_move_command(command)

    def positional_relationship(self, character):
        if _ruby_truthy(character.real_x() == self.real_x()):
            return character.real_y() > self.real_y()
        elif _ruby_truthy(character.real_y() == self.real_y()):
            return character.real_x() > self.real_x()

    def update_symbol_opacity(self):
        pass
    _symbol_opacity_update = locals().get('update') or getattr(_base_Game_Character, 'update', None)

    def update(self):
        self._symbol_opacity_update()
        return self.update_symbol_opacity()
Game_Character = _reopen_class(Game_Character, _base_Game_Character)
_base_Game_Player = globals().get('Game_Player', Game_Character)

class Game_Player(_base_Game_Player):
    attr_writer('stealth_count')

    def init_public_members(self):
        super().init_public_members()
        return self.reset_stealth()

    def reset_stealth(self):
        self._stealth_count = 0

    def stealth_is(self):
        return self._stealth_count == 0
    _increase_stealth_count = locals().get('increase_steps') or getattr(_base_Game_Player, 'increase_steps', None)

    def increase_steps(self):
        self._increase_stealth_count()
        if _ruby_truthy(self.stealth_is()):
            self._stealth_count -= 1

    def update_symbol_opacity(self):
        if _ruby_truthy(self.stealth_is() and (not g.game_map.interpreter().running_is())):
            self._opacity = 128
        else:
            self._opacity = self._origin_opacity
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Follower = globals().get('Game_Follower', Game_Character)

class Game_Follower(_base_Game_Follower):
    attr_reader('member_index')
Game_Follower = _reopen_class(Game_Follower, _base_Game_Follower)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    include(lambda: SymbolEncount)
    attr_reader('symbol_encount')
    attr_reader('contact_condition')
    _symbol_encount_ini = locals().get('init_private_members') or getattr(_base_Game_Event, 'init_private_members', None)

    def init_private_members(self):
        self._symbol_encount_ini()
        return self.init_symbol_encount()
    _symbol_encount_setup_page = locals().get('setup_page') or getattr(_base_Game_Event, 'setup_page', None)

    def setup_page(self, new_page):
        self.init_symbol_encount()
        return self._symbol_encount_setup_page(new_page)

    def init_symbol_encount(self):
        self._forming = False
        self._symbol_encount = False
        self._symbol_away_level = 0
        self._symbol_away_level_type = 0
        self._reaction_distance = 0
        self._reaction_distance_with_dash = 0
        self._nonreaction_move_type = 0
        self._visibility_distance = 0
        self._reaction_before_speed = 0
        self._reaction_after_speed = 0
        self._reaction_before_speed = 0
        self._reaction_after_frequency = 0
        self._reaction_balloon_id = 0
        self._unpassable_region = Array([])
        self._contact_index = -1
        self._contact_condition = 0

    def enable_symbol_encount(self, id):
        data = self.SYMBOL_SETTING_LIST[id]
        self._symbol_encount = True
        self._symbol_away_level = data[0]
        self._symbol_away_level_type = data[1]
        self._reaction_distance = data[2]
        self._reaction_distance_with_dash = data[3]
        self._nonreaction_move_type = data[4]
        self._visibility_distance = data[5]
        self._reaction_before_speed = data[6]
        self._reaction_after_speed = data[7]
        self._reaction_before_frequency = data[8]
        self._reaction_after_frequency = data[9]
        self._reaction_balloon_id = data[10]
        self._unpassable_region = data[11].dup()

    def passable_is(self, x, y, d):
        if _ruby_truthy(self._symbol_encount):
            x2 = g.game_map.round_x_with_direction(x, d)
            y2 = g.game_map.round_y_with_direction(y, d)
            if _ruby_truthy(self._unpassable_region.include_is(g.game_map.region_id(x2, y2))):
                return False
        return super().passable_is(x, y, d)

    def lock(self):
        if not _ruby_truthy(self._locked):
            self._prelock_direction = self._direction
            if not _ruby_truthy(self._symbol_encount):
                self.turn_toward_player()
            self._locked = True

    def player_level(self):
        return g.game_party.get_player_level(self._symbol_away_level_type)

    def distance_from_player(self):
        return abs(self.distance_x_from(g.game_player.x())) + abs(self.distance_y_from(g.game_player.y()))

    def distance_from_character(self, character):
        return abs(self.distance_x_from(character.x())) + abs(self.distance_y_from(character.y()))

    def reaction_distance(self):
        if _ruby_truthy(self._forming):
            return self._reaction_distance_with_dash + 1
        elif _ruby_truthy(g.game_player.dash_is() and g.game_player.moving_is()):
            return self._reaction_distance_with_dash
        else:
            return self._reaction_distance

    def active_symbol_encount_is(self):
        if _ruby_truthy(g.game_map.interpreter().running_is()):
            pass
        elif _ruby_truthy(self._erased or g.game_player.stealth_is()):
            self._forming = False

    def direction_as_player_is(self):
        return self.direction() == g.game_player.direction()

    def contact_is(self, character):
        return self.distance_from_character(character) <= 1

    def reaction_is(self):
        return self.distance_from_player() <= self.reaction_distance()

    def away_is(self):
        return self.player_level() > self._symbol_away_level

    def set_contact_condition(self):
        self._contact_index = -1
        self._contact_condition = 0
        if _ruby_truthy(self.contact_is(g.game_player)):
            self._contact_index = 0
        elif _ruby_truthy(self.FOLLOWER_CONTACT):

            def _block_1337(follower):
                if _ruby_truthy(self.contact_is(follower)):
                    self._contact_index = follower.member_index()
            _RGSS.each(g.game_player.followers().visible_folloers(), _block_1337)
        elif True:
            pass
        if _ruby_truthy(self._contact_index == 0):
            self._contact_condition = self.direction_and_positional()
        elif _ruby_truthy(len(g.game_player.followers().visible_folloers()) == self._contact_index):
            self._contact_condition = 2
        else:
            self._contact_condition = 0

    def direction_and_positional(self):
        position = self.positional_relationship(g.game_player)
        if _ruby_truthy(position == -1):
            pass
        elif self.direction() == 2:
            self.direction_as_player_is()
            return position == 0
        elif self.direction() == 4:
            self.direction_as_player_is()
            return position == 2
        elif self.direction() == 6:
            self.direction_as_player_is()
            return position == 3
        elif self.direction() == 8:
            self.direction_as_player_is()
            return position == 1
        else:
            pass
    _symbol_encount_trigger = locals().get('check_event_trigger_touch') or getattr(_base_Game_Event, 'check_event_trigger_touch', None)

    def check_event_trigger_touch(self, x, y):
        if _ruby_truthy(self._symbol_encount and self.FOLLOWER_CONTACT):
            if not _ruby_truthy(g.game_map.interpreter().running_is()):
                if _ruby_truthy(self._trigger == 2 and self.collide_with_player_characters_is(x, y)):
                    if not _ruby_truthy(self.jumping_is()):
                        return self.start()
        else:
            return self._symbol_encount_trigger(x, y)

    def start_forming(self):
        self._move_speed = self._reaction_after_speed
        self._move_frequency = self._reaction_after_frequency
        if not _ruby_truthy(self._reaction_balloon_id == 0):
            Audio.se_play(RubyString('Audio/SE/Decision1'), 50, 150)
            self._balloon_id = self._reaction_balloon_id

    def end_forming(self):
        self._move_speed = self._reaction_before_speed
        self._move_frequency = self._reaction_before_frequency

    def reaction_movement(self):
        self._move_speed = self._reaction_after_speed
        self._move_frequency = self._reaction_after_frequency
        if _ruby_truthy(self._symbol_away_level == 0):
            return self.move_type_toward_player()
        elif _ruby_truthy(self.away_is()):
            return self.move_away_from_player()
        else:
            return self.move_type_toward_player()

    def nonreaction_movement(self):
        self._move_speed = self._reaction_before_speed
        self._move_frequency = self._reaction_before_frequency
        if self._nonreaction_move_type == 0:
            return self.move_type_random()
        elif self._nonreaction_move_type == 1:
            pass
    _update_with_symbol = locals().get('update') or getattr(_base_Game_Event, 'update', None)

    def update(self):
        if _ruby_truthy((self._symbol_encount and self._wait_count <= 0) and (not self._move_route_forcing)):
            self.update_symbol_reaction()
        return self._update_with_symbol()

    def update_symbol_reaction(self):
        if _ruby_truthy(self.active_symbol_encount_is()):
            if _ruby_truthy(not self._forming and self.reaction_is()):
                self.start_forming()
            elif _ruby_truthy(self._forming and (not self.reaction_is())):
                self.end_forming()
            elif True:
                pass
            self._forming = self.reaction_is()

    def update_symbol_opacity(self):
        if _ruby_truthy(self._visibility_distance == 0):
            self._opacity = self._origin_opacity
        else:
            self._opacity = self._origin_opacity - 50 * (self.distance_from_player() - self._visibility_distance)
    _update_self_movement_with_symbol = locals().get('update_self_movement') or getattr(_base_Game_Event, 'update_self_movement', None)

    def update_self_movement(self):
        if _ruby_truthy(self._symbol_encount):
            if _ruby_truthy(self.near_the_screen_is() and self._stop_count > self.stop_count_threshold()):
                return self.update_symbol_movement()
        else:
            return self._update_self_movement_with_symbol()

    def update_symbol_movement(self):
        if _ruby_truthy(self.near_the_screen_is() and self._stop_count > self.stop_count_threshold()):
            if _ruby_truthy(self.active_symbol_encount_is()):
                self._forming
                self.reaction_movement()
                return self.nonreaction_movement()
            else:
                return self.nonreaction_movement()
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    _command_301_with_symbol_encount = locals().get('command_301') or getattr(_base_Game_Interpreter, 'command_301', None)

    def command_301(self):
        if not _ruby_truthy(g.game_party.in_battle()):
            BattleManager.run_event = g.game_map.events()[self._event_id]
            return self._command_301_with_symbol_encount()

    def reset_stealth(self):
        return g.game_player.reset_stealth()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
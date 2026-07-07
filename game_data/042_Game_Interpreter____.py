# Transpiled by SnakeOil
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    attr_reader('map_id')
    attr_reader('event_id')

    def __init__(self, depth=0):
        self._depth = depth
        self.check_overflow()
        self.clear()

    def check_overflow(self):
        if _ruby_truthy(self._depth >= 100):
            msgbox(Vocab.EventOverflow)
            return exit

    def clear(self):
        self._map_id = 0
        self._event_id = 0
        self._list = None
        self._index = 0
        self._branch = Hash({})
        self._fiber = None

    def setup(self, list, event_id=0):
        self.clear()
        self._map_id = g.game_map.map_id()
        self._event_id = event_id
        self._list = list
        return self.create_fiber()

    def create_fiber(self):
        if _ruby_truthy(self._list):
            self._fiber = Fiber()

    def marshal_dump(self):
        self._depth
        self._map_id
        self._event_id
        self._list
        self._index + 1
        return self._branch

    def marshal_load(self, obj):
        self._depth, self._map_id, self._event_id, self._list, self._index, self._branch = obj
        return self.create_fiber()

    def same_map_is(self):
        return self._map_id == g.game_map.map_id()

    def setup_reserved_common_event(self):
        if _ruby_truthy(g.game_temp.common_event_reserved_is()):
            self.setup(g.game_temp.reserved_common_event().list())
            return g.game_temp.clear_common_event()

    def run(self):
        self.wait_for_message()
        while _ruby_truthy(self._list[self._index]):
            self.execute_command()
            self._index += 1
        Fiber.yield_()
        self._fiber = None

    def running_is(self):
        return self._fiber != None

    def update(self):
        if _ruby_truthy(self._fiber):
            return self._fiber.resume()

    def iterate_actor_id(self, param, _yield_block=None):
        if _ruby_truthy(param == 0):

            def _block_971(actor):
                return _yield_block(actor)
            return _RGSS.each(g.game_party.members(), _block_971)
        else:
            actor = g.game_actors[param]
            if _ruby_truthy(actor):
                return _yield_block(actor)

    def iterate_actor_var(self, param1, param2, _yield_block=None):
        if _ruby_truthy(param1 == 0):

            def _block_972(actor):
                return _yield_block(actor)
            return self.iterate_actor_id(param2, _block_972)
        else:

            def _block_973(actor):
                return _yield_block(actor)
            return self.iterate_actor_id(g.game_variables[param2], _block_973)

    def iterate_actor_index(self, param, _yield_block=None):
        if _ruby_truthy(param < 0):

            def _block_974(actor):
                return _yield_block(actor)
            return _RGSS.each(g.game_party.members(), _block_974)
        else:
            actor = g.game_party.members()[param]
            if _ruby_truthy(actor):
                return _yield_block(actor)

    def iterate_enemy_index(self, param, _yield_block=None):
        if _ruby_truthy(param < 0):

            def _block_975(enemy):
                return _yield_block(enemy)
            return _RGSS.each(g.game_troop.members(), _block_975)
        else:
            enemy = g.game_troop.members()[param]
            if _ruby_truthy(enemy):
                return _yield_block(enemy)

    def iterate_battler(self, param1, param2, _yield_block=None):
        if _ruby_truthy(g.game_party.in_battle()):
            if _ruby_truthy(param1 == 0):

                def _block_976(enemy):
                    return _yield_block(enemy)
                return self.iterate_enemy_index(param2, _block_976)
            else:

                def _block_977(actor):
                    return _yield_block(actor)
                return self.iterate_actor_id(param2, _block_977)

    def screen(self):
        g.game_party.in_battle()
        g.game_troop.screen()
        return g.game_map.screen()

    def execute_command(self):
        command = self._list[self._index]
        self._params = command.parameters()
        self._indent = command.indent()
        method_name = RubyString(f'command_{command.code()}')
        if _ruby_truthy(self.respond_to_is(method_name)):
            return self.send(method_name)

    def command_skip(self):
        while _ruby_truthy(self._list[self._index + 1].indent() > self._indent):
            self._index += 1

    def next_event_code(self):
        return self._list[self._index + 1].code()

    def get_character(self, param):
        if _ruby_truthy(g.game_party.in_battle()):
            pass
        elif _ruby_truthy(param < 0):
            pass
        else:
            events = g.game_map.events() if _ruby_truthy(self.same_map_is()) else Hash({})
            return events[param if _ruby_truthy(param > 0) else self._event_id]

    def operate_value(self, operation, operand_type, operand):
        value = operand if _ruby_truthy(operand_type == 0) else g.game_variables[operand]
        operation == 0
        value
        return value

    def wait(self, duration):

        def _block_978():
            return Fiber.yield_()
        return _RGSS.times(duration, _block_978)

    def wait_for_message(self):
        while _ruby_truthy(g.game_message.busy_is()):
            Fiber.yield_()

    def command_101(self):
        self.wait_for_message()
        g.game_message.face_name = self._params[0]
        g.game_message.face_index = self._params[1]
        g.game_message.background = self._params[2]
        g.game_message.position = self._params[3]
        while _ruby_truthy(self.next_event_code() == 401):
            self._index += 1
            g.game_message.add(self._list[self._index].parameters()[0])
        if self.next_event_code() == 102:
            self._index += 1
            self.setup_choices(self._list[self._index].parameters())
        elif self.next_event_code() == 103:
            self._index += 1
            self.setup_num_input(self._list[self._index].parameters())
        elif self.next_event_code() == 104:
            self._index += 1
            self.setup_item_choice(self._list[self._index].parameters())
        return self.wait_for_message()

    def command_102(self):
        self.wait_for_message()
        self.setup_choices(self._params)
        while _ruby_truthy(g.game_message.choice_is()):
            Fiber.yield_()

    def setup_choices(self, params):

        def _block_979(s):
            return g.game_message.choices().push(s)
        _RGSS.each(params[0], _block_979)
        g.game_message.choice_cancel_type = params[1]
        g.game_message.choice_proc = Proc()

    def command_402(self):
        if _ruby_truthy(self._branch[self._indent] != self._params[0]):
            return self.command_skip()

    def command_403(self):
        if _ruby_truthy(self._branch[self._indent] != 4):
            return self.command_skip()

    def command_103(self):
        self.wait_for_message()
        self.setup_num_input(self._params)
        while _ruby_truthy(g.game_message.num_input_is()):
            Fiber.yield_()

    def setup_num_input(self, params):
        g.game_message.num_input_variable_id = params[0]
        g.game_message.num_input_digits_max = params[1]

    def command_104(self):
        self.wait_for_message()
        self.setup_item_choice(self._params)
        while _ruby_truthy(g.game_message.item_choice_is()):
            Fiber.yield_()

    def setup_item_choice(self, params):
        g.game_message.item_choice_variable_id = params[0]

    def command_105(self):
        while _ruby_truthy(g.game_message.visible()):
            Fiber.yield_()
        g.game_message.scroll_mode = True
        g.game_message.scroll_speed = self._params[0]
        g.game_message.scroll_no_fast = self._params[1]
        while _ruby_truthy(self.next_event_code() == 405):
            self._index += 1
            g.game_message.add(self._list[self._index].parameters()[0])
        return self.wait_for_message()

    def command_108(self):
        self._comments = Array([self._params[0]])
        while _ruby_truthy(self.next_event_code() == 408):
            self._index += 1
            self._comments.push(self._list[self._index].parameters()[0])

    def command_111(self):
        result = False
        if self._params[0] == 0:
            result = g.game_switches[self._params[1]] == (self._params[2] == 0)
        elif self._params[0] == 1:
            value1 = g.game_variables[self._params[1]]
            if _ruby_truthy(self._params[2] == 0):
                value2 = self._params[3]
            else:
                value2 = g.game_variables[self._params[3]]
            if self._params[4] == 0:
                result = value1 == value2
            elif self._params[4] == 1:
                result = value1 >= value2
            elif self._params[4] == 2:
                result = value1 <= value2
            elif self._params[4] == 3:
                result = value1 > value2
            elif self._params[4] == 4:
                result = value1 < value2
            elif self._params[4] == 5:
                result = value1 != value2
        elif self._params[0] == 2:
            if _ruby_truthy(self._event_id > 0):
                key = Array([self._map_id, self._event_id, self._params[1]])
                result = g.game_self_switches[key] == (self._params[2] == 0)
        elif self._params[0] == 3:
            if _ruby_truthy(g.game_timer.working_is()):
                if _ruby_truthy(self._params[2] == 0):
                    result = g.game_timer.sec() >= self._params[1]
                else:
                    result = g.game_timer.sec() <= self._params[1]
        elif self._params[0] == 4:
            actor = g.game_actors[self._params[1]]
            if _ruby_truthy(actor):
                if self._params[2] == 0:
                    result = g.game_party.members().include_is(actor)
                elif self._params[2] == 1:
                    result = actor.name() == self._params[3]
                elif self._params[2] == 2:
                    result = actor.class_id() == self._params[3]
                elif self._params[2] == 3:
                    result = actor.skill_learn_is(g.data_skills[self._params[3]])
                elif self._params[2] == 4:
                    result = actor.weapons().include_is(g.data_weapons[self._params[3]])
                elif self._params[2] == 5:
                    result = actor.armors().include_is(g.data_armors[self._params[3]])
                elif self._params[2] == 6:
                    result = actor.state_is(self._params[3])
        elif self._params[0] == 5:
            enemy = g.game_troop.members()[self._params[1]]
            if _ruby_truthy(enemy):
                if self._params[2] == 0:
                    result = enemy.alive_is()
                elif self._params[2] == 1:
                    result = enemy.state_is(self._params[3])
        elif self._params[0] == 6:
            character = self.get_character(self._params[1])
            if _ruby_truthy(character):
                result = character.direction() == self._params[2]
        elif self._params[0] == 7:
            if self._params[2] == 0:
                result = g.game_party.gold() >= self._params[1]
            elif self._params[2] == 1:
                result = g.game_party.gold() <= self._params[1]
            elif self._params[2] == 2:
                result = g.game_party.gold() < self._params[1]
        elif self._params[0] == 8:
            result = g.game_party.has_item_is(g.data_items[self._params[1]])
        elif self._params[0] == 9:
            result = g.game_party.has_item_is(g.data_weapons[self._params[1]], self._params[2])
        elif self._params[0] == 10:
            result = g.game_party.has_item_is(g.data_armors[self._params[1]], self._params[2])
        elif self._params[0] == 11:
            result = Input.press_is(self._params[1])
        elif self._params[0] == 12:
            result = self.eval(self._params[1])
        elif self._params[0] == 13:
            result = g.game_player.vehicle() == g.game_map.vehicles()[self._params[1]]
        _aset(self._branch, self._indent, result)
        if _ruby_truthy(not self._branch[self._indent]):
            return self.command_skip()

    def command_411(self):
        if _ruby_truthy(self._branch[self._indent]):
            return self.command_skip()

    def command_112(self):
        pass

    def command_413(self):
        while not _ruby_truthy(self._list[self._index].indent() == self._indent):
            self._index -= 1

    def command_113(self):

        def _block_980():
            self._index += 1
            if _ruby_truthy(self._index >= len(self._list) - 1):
                return
            if _ruby_truthy(self._list[self._index].code() == 413 and self._list[self._index].indent() < self._indent):
                return
        return loop(_block_980)

    def command_115(self):
        self._index = len(self._list)

    def command_117(self):
        common_event = g.data_common_events[self._params[0]]
        if _ruby_truthy(common_event):
            child = Game_Interpreter(self._depth + 1)
            child.setup(common_event.list(), self._event_id if _ruby_truthy(self.same_map_is()) else 0)
            return child.run()

    def command_118(self):
        pass

    def command_119(self):
        label_name = self._params[0]

        def _block_981(i):
            if _ruby_truthy(self._list[i].code() == 118 and self._list[i].parameters()[0] == label_name):
                self._index = i
                return
        return _RGSS.times(len(self._list), _block_981)

    def command_121(self):

        def _block_982(i):
            return _aset(g.game_switches, i, self._params[2] == 0)
        return _RGSS.each(range(self._params[0], self._params[1] + 1), _block_982)

    def command_122(self):
        value = 0
        if self._params[3] == 0:
            value = self._params[4]
        elif self._params[3] == 1:
            value = g.game_variables[self._params[4]]
        elif self._params[3] == 2:
            value = self._params[4] + rand(self._params[5] - self._params[4] + 1)
        elif self._params[3] == 3:
            value = self.game_data_operand(self._params[4], self._params[5], self._params[6])
        elif self._params[3] == 4:
            value = self.eval(self._params[4])

        def _block_983(i):
            return self.operate_variable(i, self._params[2], value)
        return _RGSS.each(range(self._params[0], self._params[1] + 1), _block_983)

    def game_data_operand(self, type, param1, param2):
        if type == 0:
            return g.game_party.item_number(g.data_items[param1])
        elif type == 1:
            return g.game_party.item_number(g.data_weapons[param1])
        elif type == 2:
            return g.game_party.item_number(g.data_armors[param1])
        elif type == 3:
            actor = g.game_actors[param1]
            if _ruby_truthy(actor):
                if param2 == 0:
                    return actor.level()
                elif param2 == 1:
                    return actor.exp()
                elif param2 == 2:
                    return actor.hp()
                elif param2 == 3:
                    return actor.mp()
                elif param2 in range(4, 11 + 1):
                    return actor.param(param2 - 4)
        elif type == 4:
            enemy = g.game_troop.members()[param1]
            if _ruby_truthy(enemy):
                if param2 == 0:
                    return enemy.hp()
                elif param2 == 1:
                    return enemy.mp()
                elif param2 in range(2, 9 + 1):
                    return enemy.param(param2 - 2)
        elif type == 5:
            character = self.get_character(param1)
            if _ruby_truthy(character):
                if param2 == 0:
                    return character.x()
                elif param2 == 1:
                    return character.y()
                elif param2 == 2:
                    return character.direction()
                elif param2 == 3:
                    return character.screen_x()
                elif param2 == 4:
                    return character.screen_y()
        elif type == 6:
            actor = g.game_party.members()[param1]
            return actor.id() if _ruby_truthy(actor) else 0
        elif type == 7:
            if param1 == 0:
                return g.game_map.map_id()
            elif param1 == 1:
                return len(g.game_party.members())
            elif param1 == 2:
                return g.game_party.gold()
            elif param1 == 3:
                return g.game_party.steps()
            elif param1 == 4:
                return Graphics.frame_count() / Graphics.frame_rate()
            elif param1 == 5:
                return g.game_timer.sec()
            elif param1 == 6:
                return g.game_system.save_count()
            elif param1 == 7:
                return g.game_system.battle_count()
        return 0

    def operate_variable(self, variable_id, operation_type, value):
        try:
            if operation_type == 0:
                _aset(g.game_variables, variable_id, value)
            elif operation_type == 1:
                g.game_variables[variable_id] += value
            elif operation_type == 2:
                g.game_variables[variable_id] -= value
            elif operation_type == 3:
                g.game_variables[variable_id] *= value
            elif operation_type == 4:
                g.game_variables[variable_id] /= value
            elif operation_type == 5:
                g.game_variables[variable_id] %= value
        except Exception:
            _aset(g.game_variables, variable_id, 0)

    def command_123(self):
        if _ruby_truthy(self._event_id > 0):
            key = Array([self._map_id, self._event_id, self._params[0]])
            return _aset(g.game_self_switches, key, self._params[1] == 0)

    def command_124(self):
        if _ruby_truthy(self._params[0] == 0):
            return g.game_timer.start(self._params[1] * Graphics.frame_rate())
        else:
            return g.game_timer.stop()

    def command_125(self):
        value = self.operate_value(self._params[0], self._params[1], self._params[2])
        return g.game_party.gain_gold(value)

    def command_126(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])
        return g.game_party.gain_item(g.data_items[self._params[0]], value)

    def command_127(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])
        return g.game_party.gain_item(g.data_weapons[self._params[0]], value, self._params[4])

    def command_128(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])
        return g.game_party.gain_item(g.data_armors[self._params[0]], value, self._params[4])

    def command_129(self):
        actor = g.game_actors[self._params[0]]
        if _ruby_truthy(actor):
            if _ruby_truthy(self._params[1] == 0):
                if _ruby_truthy(self._params[2] == 1):
                    g.game_actors[self._params[0]].setup(self._params[0])
                return g.game_party.add_actor(self._params[0])
            else:
                return g.game_party.remove_actor(self._params[0])

    def command_132(self):
        g.game_system.battle_bgm = self._params[0]

    def command_133(self):
        g.game_system.battle_end_me = self._params[0]

    def command_134(self):
        g.game_system.save_disabled = self._params[0] == 0

    def command_135(self):
        g.game_system.menu_disabled = self._params[0] == 0

    def command_136(self):
        g.game_system.encounter_disabled = self._params[0] == 0
        return g.game_player.make_encounter_count()

    def command_137(self):
        g.game_system.formation_disabled = self._params[0] == 0

    def command_138(self):
        g.game_system.window_tone = self._params[0]

    def command_201(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        while _ruby_truthy(g.game_player.transfer_is() or g.game_message.visible()):
            Fiber.yield_()
        if _ruby_truthy(self._params[0] == 0):
            map_id = self._params[1]
            x = self._params[2]
            y = self._params[3]
        else:
            map_id = g.game_variables[self._params[1]]
            x = g.game_variables[self._params[2]]
            y = g.game_variables[self._params[3]]
        g.game_player.reserve_transfer(map_id, x, y, self._params[4])
        g.game_temp.fade_type = self._params[5]
        while _ruby_truthy(g.game_player.transfer_is()):
            Fiber.yield_()
        g.game_actors[30].tp = 0

    def command_202(self):
        if _ruby_truthy(self._params[1] == 0):
            map_id = self._params[2]
            x = self._params[3]
            y = self._params[4]
        else:
            map_id = g.game_variables[self._params[2]]
            x = g.game_variables[self._params[3]]
            y = g.game_variables[self._params[4]]
        vehicle = g.game_map.vehicles()[self._params[0]]
        if _ruby_truthy(vehicle):
            return vehicle.set_location(map_id, x, y)

    def command_203(self):
        character = self.get_character(self._params[0])
        if _ruby_truthy(character):
            if _ruby_truthy(self._params[1] == 0):
                character.moveto(self._params[2], self._params[3])
            elif _ruby_truthy(self._params[1] == 1):
                new_x = g.game_variables[self._params[2]]
                new_y = g.game_variables[self._params[3]]
                character.moveto(new_x, new_y)
            else:
                character2 = self.get_character(self._params[2])
                if _ruby_truthy(character2):
                    character.swap(character2)
            if _ruby_truthy(self._params[4] > 0):
                return character.set_direction(self._params[4])

    def command_204(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        while _ruby_truthy(g.game_map.scrolling_is()):
            Fiber.yield_()
        return g.game_map.start_scroll(self._params[0], self._params[1], self._params[2])

    def command_205(self):
        if _ruby_truthy(g.game_map.need_refresh()):
            g.game_map.refresh()
        character = self.get_character(self._params[0])
        if _ruby_truthy(character):
            character.force_move_route(self._params[1])
            if _ruby_truthy(self._params[1].wait()):
                while _ruby_truthy(character.move_route_forcing()):
                    Fiber.yield_()

    def command_206(self):
        return g.game_player.get_on_off_vehicle()

    def command_211(self):
        g.game_player.transparent = self._params[0] == 0

    def command_212(self):
        character = self.get_character(self._params[0])
        if _ruby_truthy(character):
            character.animation_id = self._params[1]
            if _ruby_truthy(self._params[2]):
                while _ruby_truthy(character.animation_id() > 0):
                    Fiber.yield_()

    def command_213(self):
        character = self.get_character(self._params[0])
        if _ruby_truthy(character):
            character.balloon_id = self._params[1]
            if _ruby_truthy(self._params[2]):
                while _ruby_truthy(character.balloon_id() > 0):
                    Fiber.yield_()

    def command_214(self):
        if _ruby_truthy(self.same_map_is() and self._event_id > 0):
            return g.game_map.events()[self._event_id].erase()

    def command_216(self):
        g.game_player.followers().visible = self._params[0] == 0
        return g.game_player.refresh()

    def command_217(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        g.game_player.followers().gather()
        while not _ruby_truthy(g.game_player.followers().gather_is()):
            Fiber.yield_()

    def command_221(self):
        while _ruby_truthy(g.game_message.visible()):
            Fiber.yield_()
        self.screen().start_fadeout(10)
        return self.wait(10)

    def command_222(self):
        while _ruby_truthy(g.game_message.visible()):
            Fiber.yield_()
        self.screen().start_fadein(10)
        return self.wait(10)

    def command_223(self):
        self.screen().start_tone_change(self._params[0], self._params[1])
        if _ruby_truthy(self._params[2]):
            return self.wait(self._params[1])

    def command_224(self):
        self.screen().start_flash(self._params[0], self._params[1])
        if _ruby_truthy(self._params[2]):
            return self.wait(self._params[1])

    def command_225(self):
        self.screen().start_shake(self._params[0], self._params[1], self._params[2])
        if _ruby_truthy(self._params[2]):
            return self.wait(self._params[1])

    def command_230(self):
        return self.wait(self._params[0])

    def command_231(self):
        if _ruby_truthy(self._params[3] == 0):
            x = self._params[4]
            y = self._params[5]
        else:
            x = g.game_variables[self._params[4]]
            y = g.game_variables[self._params[5]]
        return self.screen().pictures()[self._params[0]].show(self._params[1], self._params[2], x, y, self._params[6], self._params[7], self._params[8], self._params[9])

    def command_232(self):
        if _ruby_truthy(self._params[3] == 0):
            x = self._params[4]
            y = self._params[5]
        else:
            x = g.game_variables[self._params[4]]
            y = g.game_variables[self._params[5]]
        self.screen().pictures()[self._params[0]].move(self._params[2], x, y, self._params[6], self._params[7], self._params[8], self._params[9], self._params[10])
        if _ruby_truthy(self._params[11]):
            return self.wait(self._params[10])

    def command_233(self):
        return self.screen().pictures()[self._params[0]].rotate(self._params[1])

    def command_234(self):
        self.screen().pictures()[self._params[0]].start_tone_change(self._params[1], self._params[2])
        if _ruby_truthy(self._params[3]):
            return self.wait(self._params[2])

    def command_235(self):
        return self.screen().pictures()[self._params[0]].erase()

    def command_236(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        self.screen().change_weather(self._params[0], self._params[1], self._params[2])
        if _ruby_truthy(self._params[3]):
            return self.wait(self._params[2])

    def command_241(self):
        return self._params[0].play()

    def command_242(self):
        return RPG.BGM.fade(self._params[0] * 1000)

    def command_243(self):
        return g.game_system.save_bgm()

    def command_244(self):
        return g.game_system.replay_bgm()

    def command_245(self):
        return self._params[0].play()

    def command_246(self):
        return RPG.BGS.fade(self._params[0] * 1000)

    def command_249(self):
        return self._params[0].play()

    def command_250(self):
        return self._params[0].play()

    def command_251(self):
        return RPG.SE.stop()

    def command_261(self):
        while _ruby_truthy(g.game_message.visible()):
            Fiber.yield_()
        Fiber.yield_()
        name = self._params[0]
        if not _ruby_truthy(name.empty_is()):
            return Graphics.play_movie(RubyString('Movies/') + name)

    def command_281(self):
        g.game_map.name_display = self._params[0] == 0

    def command_282(self):
        return g.game_map.change_tileset(self._params[0])

    def command_283(self):
        return g.game_map.change_battleback(self._params[0], self._params[1])

    def command_284(self):
        return g.game_map.change_parallax(self._params[0], self._params[1], self._params[2], self._params[3], self._params[4])

    def command_285(self):
        if _ruby_truthy(self._params[2] == 0):
            x = self._params[3]
            y = self._params[4]
        else:
            x = g.game_variables[self._params[3]]
            y = g.game_variables[self._params[4]]
        if self._params[1] == 0:
            value = g.game_map.terrain_tag(x, y)
        elif self._params[1] == 1:
            value = g.game_map.event_id_xy(x, y)
        elif self._params[1] in range(2, 4 + 1):
            value = g.game_map.tile_id(x, y, self._params[1] - 2)
        else:
            value = g.game_map.region_id(x, y)
        return _aset(g.game_variables, self._params[0], value)

    def command_301(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        if _ruby_truthy(self._params[0] == 0):
            troop_id = self._params[1]
        elif _ruby_truthy(self._params[0] == 1):
            troop_id = g.game_variables[self._params[1]]
        else:
            troop_id = g.game_player.make_encounter_troop_id()
        if _ruby_truthy(g.data_troops[troop_id]):
            BattleManager.setup(troop_id, self._params[2], self._params[3])
            BattleManager.event_proc = Proc()
            g.game_player.make_encounter_count()
            SceneManager.call(Scene_Battle)
        return Fiber.yield_()

    def command_601(self):
        if _ruby_truthy(self._branch[self._indent] != 0):
            return self.command_skip()

    def command_602(self):
        if _ruby_truthy(self._branch[self._indent] != 1):
            return self.command_skip()

    def command_603(self):
        if _ruby_truthy(self._branch[self._indent] != 2):
            return self.command_skip()

    def command_302(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        goods = Array([self._params])
        while _ruby_truthy(self.next_event_code() == 605):
            self._index += 1
            goods.push(self._list[self._index].parameters())
        SceneManager.call(Scene_Shop)
        SceneManager.scene().prepare(goods, self._params[4])
        return Fiber.yield_()

    def command_303(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        if _ruby_truthy(g.data_actors[self._params[0]]):
            SceneManager.call(Scene_Name)
            SceneManager.scene().prepare(self._params[0], self._params[1])
            return Fiber.yield_()

    def command_311(self):
        value = self.operate_value(self._params[2], self._params[3], self._params[4])

        def _block_984(actor):
            if _ruby_truthy(actor.dead_is()):
                raise NextFromBlock()
            actor.change_hp(value, self._params[5])
            if _ruby_truthy(actor.dead_is()):
                return actor.perform_collapse_effect()
        self.iterate_actor_var(self._params[0], self._params[1], _block_984)
        if _ruby_truthy(g.game_party.all_dead_is()):
            return SceneManager.goto(Scene_Gameover)

    def command_312(self):
        value = self.operate_value(self._params[2], self._params[3], self._params[4])

        def _block_985(actor):
            actor.mp += value
        return self.iterate_actor_var(self._params[0], self._params[1], _block_985)

    def command_313(self):

        def _block_986(actor):
            already_dead = actor.dead_is()
            if _ruby_truthy(self._params[2] == 0):
                actor.add_state(self._params[3])
            else:
                actor.remove_state(self._params[3])
            if _ruby_truthy(actor.dead_is() and (not already_dead)):
                return actor.perform_collapse_effect()
        return self.iterate_actor_var(self._params[0], self._params[1], _block_986)

    def command_314(self):

        def _block_987(actor):
            return actor.recover_all()
        return self.iterate_actor_var(self._params[0], self._params[1], _block_987)

    def command_315(self):
        value = self.operate_value(self._params[2], self._params[3], self._params[4])

        def _block_988(actor):
            return actor.change_exp(actor.exp() + value, self._params[5])
        return self.iterate_actor_var(self._params[0], self._params[1], _block_988)

    def command_316(self):
        value = self.operate_value(self._params[2], self._params[3], self._params[4])

        def _block_989(actor):
            return actor.change_level(actor.level() + value, self._params[5])
        return self.iterate_actor_var(self._params[0], self._params[1], _block_989)

    def command_317(self):
        value = self.operate_value(self._params[3], self._params[4], self._params[5])

        def _block_990(actor):
            return actor.add_param(self._params[2], value)
        return self.iterate_actor_var(self._params[0], self._params[1], _block_990)

    def command_318(self):

        def _block_991(actor):
            if _ruby_truthy(self._params[2] == 0):
                return actor.learn_skill(self._params[3])
            else:
                return actor.forget_skill(self._params[3])
        return self.iterate_actor_var(self._params[0], self._params[1], _block_991)

    def command_319(self):
        actor = g.game_actors[self._params[0]]
        if _ruby_truthy(actor):
            return actor.change_equip_by_id(self._params[1], self._params[2])

    def command_320(self):
        actor = g.game_actors[self._params[0]]
        if _ruby_truthy(actor):
            actor.name = self._params[1]

    def command_321(self):
        actor = g.game_actors[self._params[0]]
        if _ruby_truthy(actor and g.data_classes[self._params[1]]):
            return actor.change_class(self._params[1])

    def command_322(self):
        actor = g.game_actors[self._params[0]]
        if _ruby_truthy(actor):
            actor.set_graphic(self._params[1], self._params[2], self._params[3], self._params[4])
        return g.game_player.refresh()

    def command_323(self):
        vehicle = g.game_map.vehicles()[self._params[0]]
        if _ruby_truthy(vehicle):
            return vehicle.set_graphic(self._params[1], self._params[2])

    def command_324(self):
        actor = g.game_actors[self._params[0]]
        if _ruby_truthy(actor):
            actor.nickname = self._params[1]

    def command_331(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])

        def _block_992(enemy):
            if _ruby_truthy(enemy.dead_is()):
                return
            enemy.change_hp(value, self._params[4])
            if _ruby_truthy(enemy.dead_is()):
                return enemy.perform_collapse_effect()
        return self.iterate_enemy_index(self._params[0], _block_992)

    def command_332(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])

        def _block_993(enemy):
            enemy.mp += value
        return self.iterate_enemy_index(self._params[0], _block_993)

    def command_333(self):

        def _block_994(enemy):
            already_dead = enemy.dead_is()
            if _ruby_truthy(self._params[1] == 0):
                enemy.add_state(self._params[2])
            else:
                enemy.remove_state(self._params[2])
            if _ruby_truthy(enemy.dead_is() and (not already_dead)):
                return enemy.perform_collapse_effect()
        return self.iterate_enemy_index(self._params[0], _block_994)

    def command_334(self):

        def _block_995(enemy):
            return enemy.recover_all()
        return self.iterate_enemy_index(self._params[0], _block_995)

    def command_335(self):

        def _block_996(enemy):
            enemy.appear()
            return g.game_troop.make_unique_names()
        return self.iterate_enemy_index(self._params[0], _block_996)

    def command_336(self):

        def _block_997(enemy):
            enemy.transform(self._params[1])
            return g.game_troop.make_unique_names()
        return self.iterate_enemy_index(self._params[0], _block_997)

    def command_337(self):

        def _block_998(enemy):
            if _ruby_truthy(enemy.alive_is()):
                enemy.animation_id = self._params[1]
        return self.iterate_enemy_index(self._params[0], _block_998)

    def command_339(self):

        def _block_999(battler):
            if _ruby_truthy(battler.death_state_is()):
                raise NextFromBlock()
            battler.force_action(self._params[2], self._params[3])
            BattleManager.force_action(battler)
            while _ruby_truthy(BattleManager.action_forced_is()):
                Fiber.yield_()
        return self.iterate_battler(self._params[0], self._params[1], _block_999)

    def command_340(self):
        BattleManager.abort()
        return Fiber.yield_()

    def command_351(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        SceneManager.call(Scene_Menu)
        Window_MenuCommand.init_command_position()
        return Fiber.yield_()

    def command_352(self):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        SceneManager.call(Scene_Save)
        return Fiber.yield_()

    def command_353(self):
        SceneManager.goto(Scene_Gameover)
        return Fiber.yield_()

    def command_354(self):
        SceneManager.goto(Scene_Title)
        return Fiber.yield_()

    def command_355(self):
        script = self._list[self._index].parameters()[0] + RubyString('')
        while _ruby_truthy(self.next_event_code() == 655):
            self._index += 1
            script += self._list[self._index].parameters()[0] + RubyString('')
        return self.eval(script)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
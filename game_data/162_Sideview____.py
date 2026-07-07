# Transpiled by SnakeOil
_base_SideView = globals().get('SideView', RubyObject)

class SideView(_base_SideView):
    attr_accessor('x')
    attr_accessor('y')
    attr_accessor('z')
    attr_accessor('h')
    attr_accessor('j')
    attr_accessor('c')
    attr_accessor('ox')
    attr_accessor('oy')
    attr_accessor('oy_adjust')
    attr_accessor('angle')
    attr_accessor('zoom_x')
    attr_accessor('zoom_y')
    attr_accessor('pattern_w')
    attr_accessor('pattern_h')
    attr_accessor('sx')
    attr_accessor('sy')
    attr_accessor('pattern_type')
    attr_accessor('pattern_time')
    attr_accessor('graphic_name')
    attr_accessor('graphic_file_index')
    attr_accessor('graphic_index')
    attr_accessor('cw')
    attr_accessor('ch')
    attr_accessor('shadow_visible')
    attr_accessor('weapon_visible')
    attr_accessor('wait')
    attr_accessor('weapon_index')
    attr_accessor('weapon_end')
    attr_accessor('force_action')
    attr_accessor('target_battler')
    attr_accessor('second_targets')
    attr_accessor('m_a_targets')
    attr_accessor('individual_targets')
    attr_accessor('effect_data')
    attr_accessor('anime_id')
    attr_accessor('anime_move_id')
    attr_accessor('mirror')
    attr_accessor('opacity')
    attr_accessor('opacity_data')
    attr_accessor('set_damage')
    attr_accessor('m_a_data')
    attr_accessor('m_a_starter')
    attr_accessor('action_end')
    attr_accessor('damage_anime_data')
    attr_accessor('anime_no_mirror')
    attr_accessor('anime_horming')
    attr_accessor('anime_camera_zoom')
    attr_accessor('anime_plus_z')
    attr_accessor('derivation_skill_id')
    attr_accessor('immortal')
    attr_accessor('mirage')
    attr_accessor('balloon_data')
    attr_accessor('timing')
    attr_accessor('timing_targets')
    attr_accessor('color_set')
    attr_accessor('color')
    attr_accessor('change_up')
    attr_accessor('hit')
    attr_accessor('add_state')
    attr_accessor('counter_id')
    attr_accessor('reflection_id')
    attr_accessor('result_damage')
    attr_accessor('active')
    attr_accessor('anime_off')
    attr_accessor('command_action')
    attr_accessor('base_x')
    attr_accessor('base_y')
    attr_accessor('base_h')
    attr_accessor('max_pattern_w')
    attr_accessor('max_pattern_h')
    attr_reader('collapse')
    attr_reader('picture')

    def __init__(self, battler):
        self._battler = battler
        self.reset()

    def reset(self):
        self._x = 0
        self._y = 0
        self._z = 0
        self._h = 0
        self._j = 0
        self._c = 0
        self._jump = Array([])
        self._curve = Array([])
        self._ox = 0
        self._oy = 0
        self._oy_adjust = 0
        self._z_plus = 0
        self._move_time = 0
        self._angle = 0
        self._angle_time = 0
        self._zoom_x = 1
        self._zoom_y = 1
        self._zoom_time = 0
        self._pattern_w = 0
        self._pattern_h = 0
        self._sx = 0
        self._sy = 0
        self._pattern_type = 0
        self._pattern_time = 0
        self._pattern_rest_time = 0
        self._graphic_name = RubyString('')
        self._graphic_file_index = RubyString('')
        self._graphic_index = 0
        self._cw = 0
        self._ch = 0
        self._shadow_visible = False
        self._weapon_visible = True
        self._wait = 0
        self._weapon_index = Array([])
        self._weapon_end = True
        self._full_action = Array([])
        self._action = Array([])
        self._force_action = RubyString('')
        self._target_battler = Array([])
        self._second_targets = Array([])
        self._individual_targets = Array([])
        self._m_a_targets = Array([])
        self._effect_data = Array([])
        self._anime_id = Array([])
        self._anime_move_id = Array([])
        self._opacity = 255
        self._opacity_data = Array([])
        self._set_damage = False
        self._m_a_data = Array([])
        self._m_a_starter = Array([])
        self._action_end = False
        self._damage_anime_data = Array([])
        self._anime_no_mirror = False
        self._anime_horming = False
        self._anime_camera_zoom = False
        self._anime_plus_z = True
        self._derivation_skill_id = 0
        self._immortal = False
        self._mirage = Array([])
        self._play_data = Array([])
        self._balloon_data = Array([])
        self._picture = False
        self._timing = Array([])
        self._timing_targets = Array([])
        self._color_set = Array([])
        self._color = Array([])
        self._change_up = False
        self._non_motion = False
        self._graphics_change = False
        self._hit = Array([])
        self._add_state = Array([])
        self._collapse = False
        self._counter_id = 0
        self._reflection_id = 0
        self._result_damage = Array([0, 0])
        self._active = False
        self._anime_off = False
        self._command_action = False
        self._base_x = 0
        self._base_y = 0
        self._base_z = 0
        self._base_h = 0
        self._max_pattern_w = 0
        self._max_pattern_h = 0
        self._pattern_kind = 0
        self._pattern_count = 0
        self._move_time = 0
        self._mirror = False
        if _ruby_truthy(self._pre_change_data != None):
            self._battler.set_graphic(self._pre_change_data[0], self._pre_change_data[1], self._pre_change_data[2], self._pre_change_data[3])
        self._pre_change_data = None

    def setup(self, bitmap_width, bitmap_height, first_action_flag):
        if _ruby_truthy(first_action_flag):
            self.reset()
        self.set_data()
        if _ruby_truthy(not self._graphics_change):
            self.set_base_position()
        self.set_graphics(bitmap_width, bitmap_height)
        self.set_target()
        if _ruby_truthy(self._graphics_change):
            self.setup_graphics_change()
        if _ruby_truthy(first_action_flag):
            return self.first_battler_anime_set()

    def set_data(self):
        if _ruby_truthy(self._battler == None):
            return
        if _ruby_truthy(self._battler.actor_is()):
            self._graphic_name = self._battler.character_name()
            self._graphic_index = self._battler.character_index()
        else:
            self._graphic_name = self._battler.battler_name()
            self._graphic_index = 0
        self._max_pattern_w = self.max_pattern()[0]
        self._max_pattern_h = self.max_pattern()[1]

    def set_base_position(self, moment_set=True):
        self.mirroring_reset()
        if _ruby_truthy(self._battler.actor_is()):
            data = N03.ACTOR_POSITION[self._battler.index()].dup()
            if _ruby_truthy(not self._mirror):
                self._base_x = data[0] * 100
            if _ruby_truthy(self._mirror):
                self._base_x = (Graphics.width() - data[0]) * 100
        else:
            data = Array([self._battler.screen_x(), self._battler.screen_y(), 0]).dup()
            if _ruby_truthy(not g.sv_camera.mirror()):
                self._base_x = data[0] * 100
            if _ruby_truthy(g.sv_camera.mirror()):
                self._base_x = (Graphics.width() - data[0]) * 100
        self._base_y = data[1] * 100
        self._base_h = data[2] * 100
        self._base_z = self._y
        if _ruby_truthy(not moment_set):
            return
        self._x = self._base_x
        self._y = self._base_y
        self._z = self._base_z

    def set_graphics(self, bitmap_width, bitmap_height):
        sign = self._graphic_name['^[\\\\!\\\\$].']
        if _ruby_truthy(sign and sign.include_is(RubyString('$'))):
            self._cw = bitmap_width / self._max_pattern_w
            self._ch = bitmap_height / self._max_pattern_h
        elif _ruby_truthy(self._max_pattern_w == 1 and self._max_pattern_h == 1):
            self._cw = bitmap_width
            self._ch = bitmap_height
        else:
            self._cw = bitmap_width / (self._max_pattern_w * 4)
            self._ch = bitmap_height / (self._max_pattern_h * 2)
        self._ox = self._cw / 2
        self._oy = self._ch
        self._sx = (self._graphic_index % 4 * self._max_pattern_w + self._pattern_w) * self._cw
        self._sy = (self._graphic_index / 4 * self._max_pattern_h + self._pattern_h) * self._ch

    def set_target(self, target=None):
        self._target_battler = target
        if _ruby_truthy(target == None):
            self._target_battler = Array([self._battler])
        self._second_targets = self._target_battler

    def setup_graphics_change(self):
        self._graphics_change = False
        self._sx = (self._graphic_index % 4 * self._max_pattern_w + self._pattern_w) * self._cw
        self._sy = (self._graphic_index / 4 * self._max_pattern_h + self._pattern_h) * self._ch

    def first_battler_anime_set(self):

        def _block_1132():
            self.update()
            if _ruby_truthy(self._action_data == None):
                raise BreakFromBlock()
            if _ruby_truthy(self._action_data[0] == RubyString('motion')):
                raise BreakFromBlock()
            if _ruby_truthy(self._action_data[0] == RubyString('move') and self._action_data[8] != RubyString('')):
                raise BreakFromBlock()
            if _ruby_truthy(self._full_action == Array([])):
                raise BreakFromBlock()
        loop(_block_1132)
        if _ruby_truthy(self._battler.movable_is()):
            return self.start_action(self.first_action())

    def start_action(self, kind=None):
        if _ruby_truthy(self._event_fix and g.game_troop.interpreter().running_is()):
            return
        if _ruby_truthy(self._wait > 0 and kind == None):
            self._wait -= 1
            return self._wait
        if _ruby_truthy(kind != None):
            self.action_setup(False)
        self.set_action(kind)
        if _ruby_truthy(self._action == None):
            self._action = kind
        if _ruby_truthy(self._action == None):
            self.action_terminate()
        self._action_data = N03.ACTION[self._action]
        return self.next_action()

    def action_setup(self, reset=True):
        self._event_fix = False
        self._set_damage = False
        self._action_end = False
        self._balloon_data = Array([])
        self._loop_act = Array([])
        if _ruby_truthy(reset):
            self.angle_reset()
        if _ruby_truthy(reset):
            self.zoom_reset()
        if _ruby_truthy(reset):
            self.opacity_reset()
        self._curve = Array([])
        self._c = 0
        return self.convert_jump()

    def action_terminate(self):
        if _ruby_truthy(self._mirage_end):
            self._mirage = Array([])
        self.mirroring_reset()
        self._picture = False
        self._individual_targets = Array([])
        if _ruby_truthy(self._active):
            self.action_setup()
        if _ruby_truthy(not self._active):
            self.action_setup(False)
        if _ruby_truthy(not self._non_motion):
            self.stand_by_action()
        return self.next_battler()

    def set_action(self, kind=None):
        full_act = N03.FULLACTION[kind]
        if _ruby_truthy(full_act != None):
            self._full_action = full_act.dup()
        self._action = self._full_action.shift()
        full_act2 = N03.FULLACTION[self._action]
        if _ruby_truthy(full_act2 != None):
            self._full_action = full_act2.dup() + self._full_action

    def next_action(self):
        self._wait = 0
        if _ruby_truthy((self._action != None and self._action_data == None) and N03.FULLACTION[self._action] == None):
            self.eval(self._action)
        if _ruby_truthy(self._wait == 0 and self._action_data == None):
            self._wait = int(self._action)
        if _ruby_truthy(self._wait < 0):
            self._wait = rand(abs(self._wait) + 1)
        return self.action_play()

    def stand_by_action(self):
        stand_by_act = self.normal()
        if _ruby_truthy(self._battler.hp() <= self._battler.mhp() / 3):
            stand_by_act = self.pinch()
        if _ruby_truthy(self._battler.states()[0] != None and self.state(self._battler.states()[0].id()) != None):
            stand_by_act = self.state(self._battler.states()[0].id())
        if _ruby_truthy(self._command_action and self.command() != None):
            stand_by_act = self.command()
        self.set_action(stand_by_act)
        if _ruby_truthy(self._action == None):
            self._action = stand_by_act

    def start_force_action(self):
        if _ruby_truthy(self._active):
            return
        self.start_action(self._force_action)
        self._force_action = RubyString('')

    def add_action(self, kind):
        return self._full_action.push(kind)

    def unshift_action(self, kind):
        return self._full_action.unshift(kind)

    def update(self):
        self.start_action()
        if _ruby_truthy(self._force_action != RubyString('')):
            self.start_force_action()
        self.update_pattern()
        self.update_move()
        if _ruby_truthy(self._angle_time != 0):
            self.update_angle()
        if _ruby_truthy(self._zoom_time != 0):
            self.update_zoom()
        if _ruby_truthy(self._opacity_data != Array([])):
            return self.update_opacity()

    def update_pattern(self):
        if _ruby_truthy(self._pattern_rest_time != 0):
            self._pattern_rest_time -= 1
            return self._pattern_rest_time
        if _ruby_truthy(self._max_pattern_w == 1 and self._max_pattern_h == 1):
            return
        self._pattern_rest_time = self._pattern_time
        if _ruby_truthy(self._pattern_kind > 0):
            self._pattern_start = 0
            self._pattern_end = self._max_pattern_w - 1
        elif _ruby_truthy(self._pattern_kind < 0):
            self._pattern_start = self._max_pattern_w - 1
            self._pattern_end = 0
        elif True:
            pass
        if _ruby_truthy(self._pattern_w == self._pattern_end and self._pattern_kind != 0):
            self._pattern_count += 1
        if abs(self._pattern_type) == 1 or abs(self._pattern_type) == 3:
            if _ruby_truthy(self._pattern_count != 0 and self._pattern_type == 1):
                self._pattern_kind = 0
            if _ruby_truthy(self._pattern_count != 0 and self._pattern_type == -1):
                self._pattern_kind = 0
            if _ruby_truthy(self._pattern_count != 0 and self._pattern_type == 3):
                self._pattern_kind = 1
            if _ruby_truthy(self._pattern_count != 0 and self._pattern_type == -3):
                self._pattern_kind = -1
            if _ruby_truthy(self._pattern_count != 0 and abs(self._pattern_type) == 3):
                self._pattern_w = self._pattern_start - self._pattern_kind
            self._pattern_count = 0
        elif abs(self._pattern_type) == 2 or abs(self._pattern_type) == 4:
            if _ruby_truthy(self._pattern_count == 1 and self._pattern_type == 2):
                self._pattern_kind = -1
            if _ruby_truthy(self._pattern_count == 1 and self._pattern_type == -2):
                self._pattern_kind = 1
            if _ruby_truthy(self._pattern_count == 2 and self._pattern_type == 2):
                self._pattern_kind = 0
            if _ruby_truthy(self._pattern_count == 2 and self._pattern_type == -2):
                self._pattern_kind = 0
            if _ruby_truthy(self._pattern_count == 1 and self._pattern_type == 4):
                self._pattern_kind = -1
            if _ruby_truthy(self._pattern_count == 1 and self._pattern_type == -4):
                self._pattern_kind = 1
            if _ruby_truthy(self._pattern_count == 2 and self._pattern_type == 4):
                self._pattern_kind = 1
            if _ruby_truthy(self._pattern_count == 2 and self._pattern_type == -4):
                self._pattern_kind = -1
            if _ruby_truthy(self._pattern_count == 2):
                self._pattern_count = 0
        self._pattern_w += 1 * self._pattern_kind
        self._sx = (self._graphic_index % 4 * self._max_pattern_w + self._pattern_w) * self._cw

    def update_move(self):
        self._z = self._y / 100 + self._z_plus
        if _ruby_truthy(self._move_time == 0):
            return
        if _ruby_truthy(self._horming_move):
            self.target_position_set()
        self._x = (self._x * (self._move_time - 1) + self._target_x) / self._move_time
        self._y = (self._y * (self._move_time - 1) + self._target_y) / self._move_time
        if _ruby_truthy(self._move_h != None):
            self._h = (self._h * (self._move_time - 1) + self._target_h) / self._move_time
        if _ruby_truthy(self._curve[self._move_time - 1] != None):
            self._c += self._curve[self._move_time - 1]
        if _ruby_truthy(self._jump[self._move_time - 1] != None):
            self._j += self._jump[self._move_time - 1]
        self._move_time -= 1
        if _ruby_truthy(self._move_time == 0):
            return self.convert_jump()

    def target_position_set(self):
        target_position = N03.get_targets_position(self._move_targets, self._horming_move)
        self._target_x = target_position[0] + self._move_x
        self._target_y = target_position[1] + self._move_y
        if _ruby_truthy(self._move_h != None):
            self._target_h = target_position[2] + self._move_h

    def update_angle(self):
        self._angle += self._angling
        self._angle_time -= 1
        if _ruby_truthy(self._angle_time != 0):
            return
        if _ruby_truthy(self._angle_data[4] == 0):
            return self.angle_reset()
        if _ruby_truthy(self._angle_data[4] == 2):
            return self.angling(self._angle_data)

    def update_zoom(self):
        self._zoom_x += self._zooming_x
        self._zoom_y += self._zooming_y
        self._zoom_time -= 1
        if _ruby_truthy(self._zoom_time != 0):
            return
        if _ruby_truthy(self._zoom_data[4] == 0):
            return self.zoom_reset()
        if _ruby_truthy(self._zoom_data[4] == 2):
            return self.zooming(self._zoom_data)

    def update_opacity(self):
        self._opacity += self._opacity_data[2]
        self._opacity_data[0] -= 1
        if _ruby_truthy(self._opacity_data[0] != 0):
            return
        if _ruby_truthy(not self._opacity_data[5]):
            return
        self._opacity_data[2] *= -1
        return _aset(self._opacity_data, 0, self._opacity_data[1])

    def action_play(self):
        if _ruby_truthy(self._action_data == None):
            return
        action = self._action_data[0]
        if _ruby_truthy(action == RubyString('mirror')):
            return self.mirroring()
        if _ruby_truthy(action == RubyString('mirage')):
            return self.mirage_set()
        if _ruby_truthy(action == RubyString('angle')):
            return self.angling()
        if _ruby_truthy(action == RubyString('zoom')):
            return self.zooming()
        if _ruby_truthy(action == RubyString('opacity')):
            return self.set_opacity()
        if _ruby_truthy(action == RubyString('motion')):
            return self.battler_anime()
        if _ruby_truthy(action == RubyString('move')):
            return self.move()
        if _ruby_truthy(action == RubyString('wp')):
            return self.weapon_anime(Array([self._action_data]))
        if _ruby_truthy(action == RubyString('m_a')):
            return self.move_anime()
        if _ruby_truthy(action == RubyString('collapse') or action == RubyString('no_collapse')):
            return self.set_play_data()
        if _ruby_truthy(action == RubyString('anime')):
            return self.battle_anime()
        if _ruby_truthy(action == RubyString('camera')):
            return self.camera()
        if _ruby_truthy(action == RubyString('shake')):
            return self.shake()
        if _ruby_truthy(action == RubyString('color')):
            return self.color_effect()
        if _ruby_truthy(action == RubyString('ts')):
            return self.transition()
        if _ruby_truthy(action == RubyString('balloon')):
            return self.balloon_anime()
        if _ruby_truthy(action == RubyString('pic')):
            return self.picture_set()
        if _ruby_truthy(action == RubyString('sta')):
            return self.state_set()
        if _ruby_truthy(action == RubyString('fps')):
            return self.fps()
        if _ruby_truthy(action == RubyString('change')):
            return self.graphics_change()
        if _ruby_truthy(action == RubyString('der')):
            return self.derivating_skill()
        if _ruby_truthy(action == RubyString('sound')):
            return self.sound()
        if _ruby_truthy(action == RubyString('movie')):
            return self.movie()
        if _ruby_truthy(action == RubyString('switch')):
            return self.switches()
        if _ruby_truthy(action == RubyString('variable')):
            return self.variable()
        if _ruby_truthy(action == RubyString('n_1')):
            return self.nece_1()
        if _ruby_truthy(action == RubyString('n_2')):
            return self.nece_2()
        if _ruby_truthy(action == RubyString('n_3')):
            return self.nece_3()
        if _ruby_truthy(action == RubyString('n_4')):
            return self.nece_4()
        if _ruby_truthy(action == RubyString('n_5')):
            return self.nece_5()
        if _ruby_truthy(action == RubyString('n_6')):
            return self.nece_6()
        if _ruby_truthy(action == RubyString('n_7')):
            return self.nece_7()
        if _ruby_truthy(action == RubyString('s_t')):
            return self.second_targets_set()
        if _ruby_truthy(action == RubyString('common')):
            return self.call_common_event()
        if _ruby_truthy(action == RubyString('anime_off')):
            return True
        if _ruby_truthy(action == RubyString('battle_end')):
            return BattleManager.process_abort()
        if _ruby_truthy(action == RubyString('graphics_freeze')):
            return Graphics
        if _ruby_truthy(action == RubyString('damage_anime')):
            return self.damage_anime()
        if _ruby_truthy(action == RubyString('weapon_off')):
            return False
        if _ruby_truthy(action == RubyString('weapon_on')):
            return True
        if _ruby_truthy(action == RubyString('non_motion')):
            return True
        if _ruby_truthy(action == RubyString('non_motion_cancel')):
            return False
        if _ruby_truthy(action == RubyString('change_base_position')):
            return self.change_base_position()
        if _ruby_truthy(action == RubyString('set_base_position')):
            return self.set_base_position(False)
        if _ruby_truthy(action == RubyString('force_action')):
            return self.force_act()
        if _ruby_truthy(action == RubyString('force_action2')):
            return self.force_act2()
        if _ruby_truthy(action == RubyString('individual_start')):
            return self.individual_start()
        if _ruby_truthy(action == RubyString('individual_end')):
            return self.individual_end()
        if _ruby_truthy(action == RubyString('loop_start')):
            return self.loop_start()
        if _ruby_truthy(action == RubyString('loop_end')):
            return self.loop_end()
        if _ruby_truthy(action == RubyString('only_action_on')):
            return self.only_action_on()
        if _ruby_truthy(action == RubyString('only_action_off')):
            return self.only_action_off()
        if _ruby_truthy(action == RubyString('next_battler')):
            return self.next_battler()
        if _ruby_truthy(action == RubyString('set_change')):
            return self.set_change()
        return self.eval(self._action_data[0])

    def mirroring(self):
        self._mirror = not self._mirror

    def mirroring_reset(self):
        self._mirror = False
        if _ruby_truthy(not self._battler.actor_is() and N03.ENEMY_MIRROR):
            self.mirroring()
        if _ruby_truthy(g.sv_camera.mirror()):
            return self.mirroring()

    def mirage_set(self):
        self._mirage = self._action_data.dup()
        self._mirage_end = self._mirage[3]
        if _ruby_truthy(self._mirage[1] == 0):
            self._mirage = Array([])

    def angling(self, data=None):
        if data is None:
            data = self._action_data
        self._angle_data = data.dup()
        self._oy = self._ch / 2
        self._oy_adjust = self._ch * 50
        self._angle_time = data[1]
        start_angle = data[2] * N03.mirror_num(self._mirror)
        end_angle = data[3] * N03.mirror_num(self._mirror)
        if _ruby_truthy(self._angle_time <= 0):
            self._angle_time = 1
        self._angling = (end_angle - start_angle) / self._angle_time
        self._angle = (end_angle - start_angle) % self._angle_time + start_angle

    def angle_reset(self):
        self._oy = self._ch
        self._angle = self._angle_time = self._oy_adjust = 0

    def zooming(self, data=None):
        if data is None:
            data = self._action_data
        self._zoom_data = data.dup()
        self._zoom_time = data[1]
        start_zoom_x = data[2][0]
        start_zoom_y = data[2][1]
        end_zoom_x = data[3][0]
        end_zoom_y = data[3][1]
        if _ruby_truthy(self._zoom_time <= 0):
            self._zoom_time = 1
        self._zooming_x = (end_zoom_x - start_zoom_x) / self._zoom_time
        self._zooming_y = (end_zoom_y - start_zoom_y) / self._zoom_time
        self._zoom_x = start_zoom_x
        self._zoom_y = start_zoom_y

    def zoom_reset(self):
        self._zoom_x = self._zoom_y = 1
        self._zoom_time = 0

    def set_opacity(self):
        data = self._action_data.dup()
        self._opacity = data[2]
        opacity_move = (data[3] - data[2]) / data[1]
        self._opacity_data = Array([data[1], data[1], opacity_move, data[4], data[5], data[6]])
        if _ruby_truthy(data[7]):
            self._wait = data[1]
        if _ruby_truthy(data[6] and data[7]):
            self._wait *= 2

    def opacity_reset(self):
        self._opacity = 255
        if _ruby_truthy(self._battler.hidden_is()):
            self._opacity = 0
        self._opacity_data = Array([])

    def battler_anime(self, anime_data=None):
        if _ruby_truthy(anime_data == None):
            anime_data = self._action_data.dup()
        if _ruby_truthy(not self.graphic_fix()):
            self._graphic_file_index = anime_data[1]
        self._pattern_h = anime_data[2]
        self._pattern_w = anime_data[3]
        if _ruby_truthy(self._max_pattern_w == 1):
            self._pattern_h = 0
        if _ruby_truthy(self._max_pattern_h == 1):
            self._pattern_w = 0
        self._pattern_type = anime_data[4]
        self._pattern_time = anime_data[5]
        self._pattern_rest_time = anime_data[5]
        self._pattern_count = 0
        self._pattern_kind = 1
        if _ruby_truthy(self._pattern_type < 0):
            self._pattern_kind = -1
        if _ruby_truthy(self._pattern_type == 0):
            self._pattern_kind = 0
        self._sx = (self._graphic_index % 4 * self._max_pattern_w + self._pattern_w) * self._cw
        self._sy = (self._graphic_index / 4 * self._max_pattern_h + self._pattern_h) * self._ch
        self._z_plus = anime_data[6]
        if _ruby_truthy(anime_data[7]):
            self._wait = self.set_anime_wait()
        self._shadow_visible = anime_data[8]
        return self.weapon_anime(anime_data)

    def set_anime_wait(self):
        if _ruby_truthy(self._pattern_type > 0):
            pattern_time_a = self._max_pattern_w - abs(self._pattern_w)
        elif _ruby_truthy(self._pattern_type < 0):
            pattern_time_a = abs(self._pattern_w) + 1
        elif _ruby_truthy(self._pattern_type == 0):
            return self._pattern_time
        if self._pattern_type == 1 or self._pattern_type == -1 or self._pattern_type == 3 or (self._pattern_type == -3):
            return pattern_time_a * self._pattern_time
        elif self._pattern_type == 2 or self._pattern_type == -2 or self._pattern_type == 4 or (self._pattern_type == -4):
            return pattern_time_a * self._pattern_time + (self._max_pattern_w - 2) * self._pattern_time

    def move(self):
        self._move_targets = N03.get_targets(abs(self._action_data[1]), self._battler)
        if _ruby_truthy(self._move_targets == Array([])):
            return
        if _ruby_truthy(abs(self._action_data[1]) == 7):
            self._move_targets = Array([self._battler])
        self._move_x = self._action_data[2] * 100 * N03.mirror_num(self._mirror)
        self._move_y = self._action_data[3] * 100
        if _ruby_truthy(self._action_data[4] != None):
            self._move_h = self._action_data[4] * 100
        if _ruby_truthy(self._action_data[4] == None):
            self._move_h = None
        if _ruby_truthy(N03.ACTION[self._action_data[8]] != None):
            self.battler_anime(N03.ACTION[self._action_data[8]].dup())
        self._horming_move = True
        if _ruby_truthy(self._action_data[1] < 0 or abs(self._action_data[1]) == 7):
            self._horming_move = False
        self.target_position_set()
        target_position = Array([self._target_x, self._target_y, self._target_z])
        distanse_move = self._action_data[5] > 0
        self._move_time = N03.distanse_calculation(abs(self._action_data[5]), target_position, Array([self._x, self._y, self._z]), distanse_move)
        self._wait = self._move_time
        self.curve()
        self.jump()
        if _ruby_truthy(self._move_time == 0):
            self._move_time = 1
        if _ruby_truthy(not self._move_targets or self._move_targets.include_is(self._battler)):
            self._horming_move = False
        if _ruby_truthy(self._move_time == 1):
            return self.update_move()

    def curve(self):
        self._c = 0
        if _ruby_truthy(self._action_data[6] == 0):
            return
        self._curve = N03.parabola(Array([self._action_data[6], -self._action_data[6]]), self._move_time, 100, 4)

    def jump(self):
        self.convert_jump()
        if _ruby_truthy(self._action_data[7] == Array([0, 0])):
            return
        self._jump = N03.parabola(self._action_data[7].dup(), self._move_time, 100)

    def convert_jump(self):
        self._h += self._j
        self._j = 0
        self._jump = Array([])

    def battle_anime(self):
        data = self._action_data.dup()
        targets = N03.get_targets(data[2], self._battler)
        if _ruby_truthy(targets == Array([])):
            return
        if _ruby_truthy(self._mirror):
            _aset(data, 8, not data[8])
        self._set_damage = data[5]
        _aset(self._damage_anime_data, 0, N03.get_attack_anime_id(data[1], self._battler))
        _aset(self._damage_anime_data, 1, data[8])
        _aset(self._damage_anime_data, 2, data[7])
        _aset(self._damage_anime_data, 3, data[6])
        _aset(self._damage_anime_data, 4, data[9])
        if _ruby_truthy(data[4]):
            self._wait = N03.get_anime_time(self._damage_anime_data[0]) - 2
        self._wait /= 2
        if _ruby_truthy(self._set_damage):
            return
        for target in targets:
            self.display_anime(targets, target, data)

    def weapon_anime(self, anime_data):
        self._weapon_end = True
        for i in range(9, len(anime_data)):
            if _ruby_truthy(anime_data[i] != RubyString('')):
                self.set_effect_data(anime_data[i])

    def move_anime(self):
        self._m_a_starter = Array([])
        self._m_a_targets = Array([])
        starters = N03.get_targets(self._action_data[2], self._battler)
        targets = N03.get_targets(self._action_data[3], self._battler)
        if _ruby_truthy(starters == Array([]) or targets == Array([])):
            return
        if _ruby_truthy(starters != None and self._action_data[2] < 0):
            single_start = True
        if _ruby_truthy(self._action_data[1][0] != 0 and g.data_animations[N03.get_attack_anime_id(self._action_data[1][0], self._battler)].position() == 3):
            single_start = True
        if _ruby_truthy(single_start):
            starters = Array([starters[0]])
        if _ruby_truthy(targets != None and self._action_data[3] < 0):
            single_end = True
        if _ruby_truthy(self._action_data[1][1] != 0 and g.data_animations[N03.get_attack_anime_id(self._action_data[1][1], self._battler)].position() == 3):
            single_end = True
        if _ruby_truthy(single_end):
            targets = Array([targets[0]])
        se_flag = True
        for starter in starters:
            for target in targets:
                data = self._action_data.dup()
                _aset(data, 17, se_flag)
                self._effect_data.push(data)
                self._m_a_targets.push(target)
                self._m_a_starter.push(starter)
                se_flag = False

    def set_effect_data(self, data=None):
        if data is None:
            data = self._action
        action_data = N03.ACTION[data]
        if _ruby_truthy(action_data == None):
            return
        return self._effect_data.push(action_data.dup())

    def set_play_data(self, data=None):
        if data is None:
            data = self._action_data
        self._play_data = data.dup()

    def display_anime(self, targets, target, data):
        if _ruby_truthy(not N03.first_of_all_screen_anime(data[1], target, targets)):
            return
        target.animation_id = N03.get_attack_anime_id(data[1], self._battler)
        target.animation_mirror = data[8]
        target.sv().anime_horming = data[3]
        target.sv().anime_camera_zoom = data[6]
        target.sv().anime_no_mirror = data[7]
        target.sv().anime_plus_z = data[9]

    def reset_anime_data(self):
        self._anime_no_mirror = False
        self._anime_horming = False
        self._anime_camera_zoom = False
        self._timing_targets = Array([])
        self._anime_plus_z = True

    def camera(self):
        data = self._action_data.dup()
        N03.camera(self._battler, data)
        if _ruby_truthy(data[5]):
            self._wait = data[4]

    def shake(self):
        data = self._action_data.dup()
        g.sv_camera.shake(data[1], data[2], data[3])
        if _ruby_truthy(data[4]):
            self._wait = data[3]

    def color_effect(self):
        if self._action_data[1] == 0 or self._action_data[1] == 1 or self._action_data[1] == 2 or (self._action_data[1] == 3) or (self._action_data[1] == 4) or (self._action_data[1] == 5):
            targets = N03.get_targets(self._action_data[1], self._battler)
        elif self._action_data[1] == 6:
            screen = True
        elif self._action_data[1] == 7:
            targets = Array([self._battler]) + self._target_battler
        elif self._action_data[1] == 8:
            screen = True
            targets = g.game_troop.members() + g.game_party.battle_members() - Array([self._battler])
        elif self._action_data[1] == 9:
            screen = True
            targets = g.game_troop.members() + g.game_party.battle_members() - Array([self._battler]) - self._target_battler
        elif self._action_data[1] == 10:
            screen = True
            targets = g.game_troop.members() + g.game_party.battle_members()
        if _ruby_truthy(screen == None and targets == Array([])):
            return
        if _ruby_truthy(targets):
            for target in targets:
                target.sv().color_set = self._action_data[2]
        if _ruby_truthy(self._action_data[3]):
            self._wait = self._action_data[2][4]
        if _ruby_truthy(not screen):
            return
        _aset(g.sv_camera.color_set(), 1, self._action_data[2])
        return _aset(g.sv_camera.color_set(), 2, self._action_data[2])

    def transition(self):
        return g.sv_camera.perform_transition(self._action_data)

    def balloon_anime(self):
        self._balloon_data = self._action_data.dup()

    def picture_set(self):
        self._picture = True
        return self.set_effect_data()

    def state_set(self):
        targets = N03.get_targets(self._action_data[1], self._battler)
        if _ruby_truthy(targets == Array([])):
            return
        if self._action_data[2] == 1:
            targets = Array([targets[rand(len(targets))]])
        elif self._action_data[2] == 2:
            if _ruby_truthy(targets.include_is(self._battler)):
                targets -= self._battler
        for target in targets:
            for id in self._action_data[4]:
                if _ruby_truthy(self._action_data[3] == RubyString('+')):
                    target.add_state(id)
                if _ruby_truthy(self._action_data[3] == RubyString('-')):
                    target.remove_state(id)

    def fps(self):
        Graphics.frame_rate = self._action_data[1]
        return self.start_action()

    def graphics_change(self):
        self._graphics_change = True
        if _ruby_truthy(not self._battler.actor_is()):
            return self._battler.graphics_change(self._action_data[3])
        if _ruby_truthy(self._pre_change_data == None and (not self._action_data[1])):
            self._pre_change_data = Array([self._battler.character_name(), self._battler.character_index(), self._battler.face_name(), self._battler.face_index()])
        if _ruby_truthy(self._action_data[4] == Array([])):
            face_name = self._battler.face_name()
            face_index = self._battler.face_index()
        else:
            face_name = self._action_data[4][1]
            face_index = self._action_data[4][0]
        return self._battler.set_graphic(self._action_data[3], self._action_data[2], face_name, face_index)

    def derivating_skill(self):
        if _ruby_truthy(not self._action_data[1] and (not self._battler.skill_learn_is(g.data_skills[self._action_data[3]]))):
            return
        if _ruby_truthy(not self._action_data[2] and (not self._battler.skill_cost_payable_is(g.data_skills[self._action_data[3]]))):
            return
        self._derivation_skill_id = self._action_data[3]
        self._full_action = Array([])

    def sound(self):
        pitch = self._action_data[2]
        vol = self._action_data[3]
        name = self._action_data[4]
        if self._action_data[1] == RubyString('se'):
            return Audio.se_play(RubyString('Audio/SE/') + name, vol, pitch)
        elif self._action_data[1] == RubyString('bgm'):
            if _ruby_truthy(self._action_data[4] == RubyString('')):
                name = RPG.BGM.last().name()
            return Audio.bgm_play(RubyString('Audio/BGM/') + name, vol, pitch)
        elif self._action_data[1] == RubyString('bgs'):
            if _ruby_truthy(self._action_data[4] == RubyString('')):
                name = RPG.BGS.last().name()
            return Audio.bgs_play(RubyString('Audio/BGS/') + name, vol, pitch)

    def movie(self):
        return Graphics.play_movie(RubyString('Movies/') + self._action_data[1])

    def switches(self):
        for id in self._action_data[1]:
            if _ruby_truthy(id > 0):
                _aset(g.game_switches, id, True)
            if _ruby_truthy(id < 0):
                _aset(g.sv_camera.switches(), abs(id), True)
        for id in self._action_data[2]:
            if _ruby_truthy(id > 0):
                _aset(g.game_switches, id, False)
            if _ruby_truthy(id < 0):
                _aset(g.sv_camera.switches(), abs(id), False)
        return g.sv_camera.program_check()

    def variable(self):
        operand = self._action_data[3]
        if _ruby_truthy(self._action_data[3] < 0):
            operand = g.game_variables[abs(self._action_data[3])]
        if self._action_data[2] == 0:
            return _aset(g.game_variables, self._action_data[1], operand)
        elif self._action_data[2] == 1:
            g.game_variables[self._action_data[1]] += operand
        elif self._action_data[2] == 2:
            g.game_variables[self._action_data[1]] -= operand
        elif self._action_data[2] == 3:
            g.game_variables[self._action_data[1]] *= operand
        elif self._action_data[2] == 4:
            g.game_variables[self._action_data[1]] /= operand
        elif self._action_data[2] == 5:
            g.game_variables[self._action_data[1]] %= operand

    def nece_1(self):
        if _ruby_truthy(self._action_data[1] > 0):
            judgment = g.game_switches[self._action_data[1]] == self._action_data[2]
        if _ruby_truthy(self._action_data[1] < 0):
            judgment = g.sv_camera.switches()[abs(self._action_data[1])] == self._action_data[2]
        return self.action_diverging(judgment, self._action_data[3])

    def nece_2(self):
        variable = g.game_variables[self._action_data[1]]
        num = self._action_data[2]
        if _ruby_truthy(num < 0):
            num = g.game_variables[abs(self._action_data[2])]
        if self._action_data[3] == 0:
            judgment = variable == num
        elif self._action_data[3] == 1:
            judgment = variable < num
        elif self._action_data[3] == 2:
            judgment = variable > num
        return self.action_diverging(judgment, self._action_data[4])

    def nece_3(self):
        targets = N03.get_targets(self._action_data[1], self._battler)
        if _ruby_truthy(targets == Array([])):
            return
        member_num = self._action_data[4]
        if _ruby_truthy(self._action_data[4] == 0 and len(targets) > 1):
            member_num = len(targets)
        hit_count = 0
        miss_count = 0
        for target in targets:
            if _ruby_truthy(target.state_is(self._action_data[2])):
                hit_count += 1
            if _ruby_truthy(not target.state_is(self._action_data[2])):
                miss_count += 1
        if self._action_data[3] == 0:
            judgment = hit_count >= member_num
        elif self._action_data[3] == 1:
            judgment = miss_count >= member_num
        return self.action_diverging(judgment, self._action_data[5])

    def nece_4(self):
        targets = N03.get_targets(self._action_data[1], self._battler)
        if _ruby_truthy(targets == Array([])):
            return
        member_num = self._action_data[4]
        if _ruby_truthy(self._action_data[4] == 0 and len(targets) > 1):
            member_num = len(targets)
        hit_count = 0
        miss_count = 0
        for target in targets:
            if _ruby_truthy(target.skill_learn_is(g.data_skills[self._action_data[2]]) and target.skill_conditions_met_is(g.data_skills[self._action_data[2]])):
                hit_count += 1
            if _ruby_truthy(not target.skill_learn_is(g.data_skills[self._action_data[2]]) or not target.skill_conditions_met_is(g.data_skills[self._action_data[2]])):
                miss_count += 1
        if self._action_data[3] == 0:
            judgment = hit_count >= member_num
        elif self._action_data[3] == 1:
            judgment = miss_count >= member_num
        return self.action_diverging(judgment, self._action_data[5])

    def nece_5(self):
        targets = N03.get_targets(self._action_data[1], self._battler)
        if _ruby_truthy(targets == Array([])):
            return
        member_num = self._action_data[5]
        if _ruby_truthy(self._action_data[5] == 0 and len(targets) > 1):
            member_num = len(targets)
        hit_count = 0
        for target in targets:
            if _ruby_truthy(target.comparison_parameter(Array([self._action_data[2], self._action_data[3], self._action_data[4]]))):
                hit_count += 1
        judgment = hit_count >= member_num
        return self.action_diverging(judgment, self._action_data[6])

    def nece_6(self):
        targets = N03.get_targets(self._action_data[1], self._battler)
        if _ruby_truthy(targets == Array([])):
            return
        member_num = self._action_data[5]
        if _ruby_truthy(self._action_data[5] == 0 and len(targets) > 1):
            member_num = len(targets)
        hit_count = 0
        miss_count = 0
        for target in targets:
            if _ruby_truthy(target.comparison_equip(Array([self._action_data[2], self._action_data[3]]))):
                hit_count += 1
            if _ruby_truthy(not target.comparison_equip(Array([self._action_data[2], self._action_data[3]]))):
                miss_count += 1
        if self._action_data[4] == 0:
            judgment = hit_count >= member_num
        elif self._action_data[4] == 1:
            judgment = miss_count >= member_num
        return self.action_diverging(judgment, self._action_data[6])

    def nece_7(self):
        judgment = self.eval(self._action_data[2])
        return self.action_diverging(judgment, self._action_data[1])

    def action_diverging(self, judgment, kind):
        result = 0
        if _ruby_truthy(judgment):
            if _ruby_truthy(kind == 1):
                result = 1
            if _ruby_truthy(kind == 2):
                result = 2
        elif _ruby_truthy(kind == 0):
            result = 1
        if _ruby_truthy(result == 2):
            return Array([])
        if _ruby_truthy(result == 1):
            self._full_action.shift()
        self.set_action()
        self._action_data = N03.ACTION[self._action]
        return self.next_action()

    def second_targets_set(self):
        targets = N03.get_targets(self._action_data[1], self._battler)
        for target in targets:
            if _ruby_truthy(self._action_data[2][1] == 1 and target.index() != self._action_data[2][0]):
                targets.delete(target)
            if _ruby_truthy(self._action_data[2][1] == 2 and target.index() == abs(self._action_data[2][0])):
                targets.delete(target)
            if _ruby_truthy(self._action_data[3] > 0 and target.id() != self._action_data[3]):
                targets.delete(target)
            if _ruby_truthy(self._action_data[3] < 0 and target.id() == abs(self._action_data[3])):
                targets.delete(target)
            if _ruby_truthy(self._action_data[4] > 0 and (not target.state_is(self._action_data[4]))):
                targets.delete(target)
            if _ruby_truthy(self._action_data[4] < 0 and target.state_is(abs(self._action_data[4]))):
                targets.delete(target)
            if _ruby_truthy(self._action_data[5] > 0 and (not target.skill_conditions_met_is(g.data_skills[self._action_data[5]]))):
                targets.delete(target)
            if _ruby_truthy(self._action_data[5] < 0 and target.skill_conditions_met_is(g.data_skills[abs(self._action_data[5])])):
                targets.delete(target)
            if _ruby_truthy(not target.comparison_parameter(self._action_data[6])):
                targets.delete(target)
            if _ruby_truthy(not self._action_data[7][1].include_is(0) and (not target.comparison_equip(self._action_data[7]))):
                targets.delete(target)
        if _ruby_truthy(len(targets) == 0):
            return Array([])
        if self._action_data[8] == 1:
            targets = Array([targets[rand(len(targets))]])
        elif self._action_data[8] == 2:
            targets.delete(self._battler)
        if _ruby_truthy(len(targets) == 0):
            return Array([])
        self._second_targets = targets
        if self._action_data[9] == 0:
            return
        elif self._action_data[9] == 1:
            self.set_play_data(Array([RubyString('second_targets_set')]))
        elif self._action_data[9] == 2:
            self.set_play_data(Array([RubyString('targets_set')]))
        self._wait += 1

    def call_common_event(self):
        g.game_temp.reserve_common_event(self._action_data[1])
        g.sv_camera.event = True
        self._event_fix = self._action_data[2]

    def damage_anime(self, delay_time=12):
        self.anime(N03.get_attack_anime_id(-3, self._battler), (wait := True))
        self.action_play()
        self._wait -= delay_time
        return self._full_action.unshift(RubyString("eval('@damage_anime_data = []\r\n    @set_damage = true')"))

    def normal_collapse(self):
        self._collapse = True
        return

    def change_base_position(self):
        self._base_x = self._x
        self._base_y = self._y
        self._base_h = self._h

    def force_act(self):
        return self.target(self._full_action.shift())

    def force_act2(self):
        return self.target2(self._full_action.shift())

    def individual_start(self):
        self._individual_targets = self._target_battler.dup()
        self._remain_targets = self._target_battler.dup()
        self._target_battler = Array([self._individual_targets[0]])
        self._individual_act = self._full_action.dup()

    def individual_end(self):
        self._individual_targets.shift()
        for target in self._individual_targets:
            if _ruby_truthy(target.dead_is()):
                self._individual_targets.shift()
        if _ruby_truthy(len(self._individual_targets) == 0):
            return self._remain_targets
        self._full_action = self._individual_act.dup()
        self._target_battler = Array([self._individual_targets[0]])

    def loop_start(self):
        self._loop_act = self._full_action.dup()

    def loop_end(self):
        if _ruby_truthy(self._loop_act != Array([])):
            self._full_action = self._loop_act.dup()

    def next_battler(self):
        self._action_end = True
        self._active = False

    def set_change(self):
        self._change_up = True

    def play_data(self):
        data = self._play_data
        self._play_data = Array([])
        return data

    def anime(self, anime_id, wait=True):
        self._action_data = Array([RubyString('anime'), anime_id, 1, False, wait, False, True, False])

    def anime_me(self, anime_id, wait=True):
        self._action_data = Array([RubyString('anime'), anime_id, 0, False, wait, False, True, False])

    def se(self, file, pitch=100):
        self._action_data = Array([RubyString('sound'), RubyString('se'), pitch, 100, file])

    def target(self, act):
        for target in self._target_battler:
            target.sv().force_action = act

    def target2(self, act):
        for target in self._second_targets:
            target.sv().force_action = act

    def delay(self, time):
        self._wait = self._battler.index() * time

    def id(self):
        if _ruby_truthy(self._battler.actor_is()):
            return self._battler.id()
        return -self._battler.id()

    def critical_is(self):
        return self._battler.result().critical()

    def recovery_is(self):
        recovery = False
        if _ruby_truthy(self._battler.result().hp_damage() < 0):
            recovery = True
        if _ruby_truthy(self._battler.result().mp_damage() < 0):
            recovery = True
        if _ruby_truthy(self._battler.result().tp_damage() < 0):
            recovery = True
        return recovery

    def damage_skill_id(self):
        return self._damage_skill_id

    def damage_item_id(self):
        return self._damage_item_id

    def weapon_id(self):
        if _ruby_truthy(not self._battler.weapons()[0]):
            return 0
        return self._battler.weapons()[0].id()

    def weapon_type(self):
        if _ruby_truthy(not self._battler.weapons()[0]):
            return 0
        return self._battler.weapons()[0].wtype_id()

    def shield_is(self):
        for armor in self._battler.armors():
            if _ruby_truthy(armor != None and armor.etype_id() == 1):
                return True
        return False

    def damage_zero_is(self):
        return (self._battler.result().hp_damage() == 0 and self._battler.result().mp_damage() == 0) and self._battler.result().tp_damage() == 0

    def skill_id(self):
        if _ruby_truthy(self._counter_id != 0):
            return self._counter_id
        if _ruby_truthy(self._battler.current_action() == None or self._battler.current_action().item() == None):
            return 0
        if _ruby_truthy(isinstance(self._battler.current_action().item(), RPG.Item)):
            return 0
        return self._battler.current_action().item().id()

    def skill_type(self):
        if _ruby_truthy(self.skill_id() == 0):
            return 0
        return g.data_skills[self.skill_id()].stype_id()

    def skill_name(self):
        if _ruby_truthy(self.skill_id() == 0):
            return RubyString('')
        return g.data_skills[self.skill_id()].name()

    def item_id(self):
        if _ruby_truthy(self._battler.current_action() == None or self._battler.current_action().item() == None):
            return 0
        return self._battler.current_action().item().id()

    def attack_action(self, item):
        if _ruby_truthy(isinstance(item, RPG.Skill)):
            return self.skill_action()
        return self.item_action()

    def damage_action_base(self, item):
        self._damage_skill_id = 0
        self._damage_item_id = 0
        if _ruby_truthy(isinstance(item, RPG.Skill)):
            self._damage_skill_id = item.id()
        if _ruby_truthy(isinstance(item, RPG.Item)):
            self._damage_item_id = item.id()

    def damage_action(self, attacker, item):
        self.damage_action_base(item)
        act = self.damage(attacker)
        if _ruby_truthy(self._active):
            return
        if _ruby_truthy(act != None):
            return self.start_action(act)

    def evasion_action(self, attacker, item):
        self.damage_action_base(item)
        act = self.evasion(attacker)
        if _ruby_truthy(self._active):
            return
        if _ruby_truthy(act != None):
            return self.start_action(act)

    def miss_action(self, attacker, item):
        self.damage_action_base(item)
        act = self.miss(attacker)
        if _ruby_truthy(self._active):
            return
        if _ruby_truthy(act != None):
            return self.start_action(act)

    def flash_action(self):
        return RubyString('閃き')
SideView = _reopen_class(SideView, _base_SideView)
_base_N03 = globals().get('N03', RubyObject)

class N03(_base_N03):

    @_classmethod
    def get_enemy_unit(self, battler):
        if _ruby_truthy(battler.actor_is()):
            return g.game_troop
        return g.game_party

    @_classmethod
    def get_party_unit(self, battler):
        if _ruby_truthy(battler.actor_is()):
            return g.game_party
        return g.game_troop

    @_classmethod
    def get_anime_time(self, anime_id):
        if _ruby_truthy(anime_id <= 0):
            return 0
        return g.data_animations[anime_id].frame_max() * 4

    @_classmethod
    def get_attack_anime_id(self, kind, battler):
        if _ruby_truthy(kind == -3 and battler.sv().counter_id() != 0):
            return g.data_skills[battler.sv().counter_id()].animation_id()
        if kind == -1:
            anime_id = battler.atk_animation_id1()
        elif kind == -2:
            anime_id = battler.atk_animation_id2()
        elif kind == -3:
            if _ruby_truthy(battler.current_action() != None):
                if _ruby_truthy(battler.current_action().item() != None):
                    anime_id = battler.current_action().item().animation_id()
        else:
            anime_id = kind
        if anime_id == -1:
            anime_id = battler.atk_animation_id1()
        elif anime_id == -2:
            anime_id = battler.atk_animation_id2()
        if _ruby_truthy(anime_id):
            return anime_id
        return 0

    @_classmethod
    def set_damage_anime_data(self, targets, target, data):
        if _ruby_truthy(not self.first_of_all_screen_anime(data[0], target, targets)):
            return
        target.animation_id = data[0]
        target.animation_mirror = data[1]
        target.sv().anime_no_mirror = data[2]
        target.sv().anime_camera_zoom = data[3]
        target.sv().anime_plus_z = data[4]

    @_classmethod
    def get_targets(self, kind, battler):
        if abs(kind) == 0:
            return Array([battler]).dup()
        elif abs(kind) == 1:
            return battler.sv().target_battler().dup()
        elif abs(kind) == 2:
            return self.get_enemy_unit(battler).members().dup()
        elif abs(kind) == 3:
            return self.get_party_unit(battler).members().dup()
        elif abs(kind) == 4:
            return g.game_troop.members().dup() + g.game_party.battle_members().dup()
        elif abs(kind) == 5:
            return battler.sv().second_targets().dup()

    @_classmethod
    def get_targets_position(self, targets, horming, m_a=None):
        if _ruby_truthy(targets == None and (not g.sv_camera.mirror())):
            return Array([0, 0, 0])
        if _ruby_truthy(targets == None and g.sv_camera.mirror()):
            return Array([Graphics.width(), 0, 0])
        x = y = h = 0
        for i in range(0, len(targets)):
            if _ruby_truthy(not horming):
                x += targets[i].sv().base_x()
            if _ruby_truthy(not horming):
                y += targets[i].sv().base_y()
            if _ruby_truthy(not horming):
                h += targets[i].sv().base_h()
            if _ruby_truthy(horming):
                x += targets[i].sv().x()
            if _ruby_truthy(horming):
                y += targets[i].sv().y()
            if _ruby_truthy(horming):
                h += targets[i].sv().h()
            if _ruby_truthy(m_a == 0):
                y -= targets[i].sv().ch() * 100
            if _ruby_truthy(m_a == 1):
                y -= targets[i].sv().ch() * 50
        return Array([x / len(targets), y / len(targets), h / len(targets)])

    @_classmethod
    def distanse_calculation(self, time, target_position, self_position, distanse_move):
        if _ruby_truthy(not distanse_move):
            return time
        distanse_x = self_position[0] - target_position[0]
        if _ruby_truthy(target_position[0] > self_position[0]):
            distanse_x = target_position[0] - self_position[0]
        distanse_y = self_position[1] - target_position[1]
        if _ruby_truthy(target_position[1] > self_position[1]):
            distanse_y = target_position[1] - self_position[1]
        if _ruby_truthy(self_position[2] != None and target_position[2] != None):
            distanse_h = self_position[2] - target_position[2]
            if _ruby_truthy(target_position[2] > self_position[2]):
                distanse_h = target_position[2] - self_position[2]
        else:
            distanse_h = 0
        distanse = Array([distanse_x, distanse_y, distanse_h]).max()
        return distanse / (time * 100) + 1

    @_classmethod
    def parabola(self, data, time, size, type=1):
        move_data = data
        move_data[0] *= size
        move_data[1] *= size
        move = Array([])
        move_d = Array([])
        for i in range(0, time / 2):
            _aset(move, i, move_data[0])
            _aset(move_d, i, move_data[1])
            _aset(move_data, 0, move_data[0] * type / (1 + type))
            _aset(move_data, 1, move_data[1] * type / (1 + type))
        move = move + move_d.reverse_bang()
        move.reverse_bang()
        adjust = move.inject(0)
        if _ruby_truthy(data[0] == data[1] and adjust != 0):
            move[len(move) - 1] += adjust
        if _ruby_truthy(time % 2 != 0):
            move.unshift(0)
        return move

    @_classmethod
    def mirror_num(self, mirror):
        if _ruby_truthy(not mirror):
            return 1
        return -1

    @_classmethod
    def camera(self, battler, data):
        if _ruby_truthy(not battler):
            battler = g.game_party.battle_members()[0]
        cx = data[2][0] * 100
        cy = data[2][1] * 100
        if _ruby_truthy(data[1] == 6):
            return g.sv_camera.move(cx, cy, data[3], data[4], True)
        targets = self.get_targets(data[1], battler)
        if _ruby_truthy(targets == None or targets == Array([])):
            return
        position = self.get_targets_position(targets, True)
        return g.sv_camera.move(position[0], position[1] - position[2], data[3], data[4], False)

    @_classmethod
    def immortaling(self):
        for member in g.game_party.battle_members() + g.game_troop.members():
            if _ruby_truthy(member.state_is(N03.IMMORTAL_ID)):
                member.sv().immortal = True
            member.add_state(N03.IMMORTAL_ID)
        return True

    @_classmethod
    def unimmortaling(self):
        for member in g.game_party.battle_members() + g.game_troop.members():
            if _ruby_truthy(member.dead_is()):
                continue
            if _ruby_truthy(not member.state_is(N03.IMMORTAL_ID) and member.sv().immortal()):
                member.sv().immortal = False
            if _ruby_truthy(member.sv().immortal()):
                continue
            member.remove_state(N03.IMMORTAL_ID)
            if _ruby_truthy(member.hp() != 0):
                continue
            member.add_state(1)
            member.perform_collapse_effect()
            member.sv().action_terminate()
        return False

    @_classmethod
    def derived_skill(self, battler):
        battler.force_action(battler.sv().derivation_skill_id(), -2)
        return BattleManager.unshift_action_battlers(battler)

    @_classmethod
    def set_damage(self, battler, hp_damage, mp_damage):
        battler.result().hp_damage = hp_damage
        battler.result().mp_damage = mp_damage

    @_classmethod
    def targets_alive_is(self, targets):
        if _ruby_truthy(targets == Array([])):
            return False
        for target in targets:
            if _ruby_truthy(not target.dead_is()):
                return True
        return False

    @_classmethod
    def s_targets(self, battler):
        battler.sv().target_battler = battler.sv().second_targets()
        return battler.sv().second_targets()

    @_classmethod
    def targets_set(self, battler):
        battler.sv().second_targets = battler.current_action().make_targets().compact()
        battler.sv().target_battler = battler.sv().second_targets()

    @_classmethod
    def first_of_all_screen_anime(self, anime_id, target, targets):
        anime = g.data_animations[anime_id]
        if _ruby_truthy(not anime):
            return False
        if _ruby_truthy(anime.position() != 3):
            return True
        if _ruby_truthy(anime.position() == 3 and target != targets[0]):
            return False
        targets.delete(target)
        target.sv().timing_targets = targets
        return True

    @_classmethod
    def dead_attack_is(self, battler, item):
        for state in battler.atk_states():
            if _ruby_truthy(state == battler.death_state_id()):
                return True
        for effect in item.effects():
            if _ruby_truthy(effect.code() == 21 and effect.data_id() == battler.death_state_id()):
                return True
        return False
N03 = _reopen_class(N03, _base_N03)
_base_Sprite_Weapon = globals().get('Sprite_Weapon', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Weapon(_base_Sprite_Weapon):
    attr_reader('index')
    attr_reader('battler')
    attr_reader('move_time')
    attr_reader('through')
    attr_reader('action_end')
    attr_reader('action_end_cancel')
    attr_reader('hit_position')
    attr_accessor('hit_anime_id')

    def __init__(self, viewport, index, battler):
        super().__init__(viewport)
        self._index = index
        self._battler = battler
        self._position_x = self._position_y = 0
        self._o = 0
        self._real_x = self._real_y = 0
        self._mirror = self._battler.sv().mirror()
        self.reset()
        self.set_action()

    def reset(self):
        self._z_plus = 0
        self._weapon_data = Array([])
        self._move_data = Array([])
        self._move_x = 0
        self._move_y = 0
        self._orbit = Array([])
        self._through = False
        self._distanse_move = False
        self._weapon_width = 0
        self._weapon_height = 0
        self._anime_time = 0
        self._anime_position = 1
        self._move_time = 0
        self._hit_anime_id = 0
        self._move_anime = True
        self._action_end = False
        self._action_end_cancel = False
        return self.reset_position()

    def set_action(self):
        if _ruby_truthy(self._battler.sv().effect_data() == Array([])):
            return
        if _ruby_truthy(self._battler.sv().effect_data()[0][0] == RubyString('wp')):
            self.weapon_anime()
        if _ruby_truthy(self._battler.sv().effect_data()[0][0] == RubyString('m_a')):
            self.move_anime()
        return self._battler.sv().effect_data().shift()

    def weapon_anime(self):
        self._weapon_data = self._battler.sv().effect_data()[0].dup()
        self.set_graphics()
        self.set_ox()
        return self.set_weapon_move()

    def move_anime(self):
        self._move_data = self._battler.sv().effect_data()[0].dup()
        self._target_battler = Array([self._battler.sv().m_a_targets().shift()])
        if _ruby_truthy(self._move_data[3] < 0):
            self._target_battler = N03.get_targets(self._move_data[3], self._battler)
        self.set_move()
        if _ruby_truthy(self._move_data[16] == RubyString('')):
            return
        weapon_data = N03.ACTION[self._move_data[16]]
        if _ruby_truthy(weapon_data == None):
            return
        self._weapon_data = weapon_data.dup()
        self.set_graphics()
        self.set_ox()
        return self.set_weapon_move()

    def set_graphics(self):
        if _ruby_truthy(self._weapon_data[13] != RubyString('')):
            self.bitmap = Cache.character(self._weapon_data[13]).dup()
            self._weapon_width = self.bitmap().width()
            self._weapon_height = self.bitmap().height()
            return
        weapon = self._battler.weapons()[0]
        if _ruby_truthy(self._weapon_data[10]):
            weapon = None
            for armor in self._battler.armors():
                if _ruby_truthy(isinstance(armor, RPG.Armor) and armor.etype_id() == 1):
                    break
            if _ruby_truthy(not weapon):
                weapon = self._battler.weapons()[1]
        if _ruby_truthy(weapon == None):
            return
        file_index = self._weapon_data[12]
        if _ruby_truthy(self._weapon_data[1] == 0):
            icon_index = weapon.icon_index()
            self.bitmap = Cache.system(RubyString('Iconset') + file_index).dup()
            self.src_rect().set(icon_index % 16 * 24, icon_index / 16 * 24, 24, 24)
            self._weapon_width = self._weapon_height = 24
        else:
            if _ruby_truthy(isinstance(weapon, RPG.Weapon)):
                file_name = self._battler.sv().weapon_graphic(weapon.id(), weapon.wtype_id())
            if _ruby_truthy(isinstance(weapon, RPG.Armor)):
                file_name = self._battler.sv().shield_graphic(weapon.id(), weapon.atype_id())
            self.bitmap = Cache.character(file_name + file_index).dup()
            self._weapon_width = self.bitmap().width()
            self._weapon_height = self.bitmap().height()
            if _ruby_truthy(self._weapon_data[1] == 1):
                return
            self._weapon_width /= self._battler.sv().max_pattern()[0]

    def set_ox(self):
        if _ruby_truthy(self._mirror):
            if self._weapon_data[6] == 1:
                _aset(self._weapon_data, 6, 2)
            elif self._weapon_data[6] == 2:
                _aset(self._weapon_data, 6, 1)
            elif self._weapon_data[6] == 3:
                _aset(self._weapon_data, 6, 4)
            elif self._weapon_data[6] == 4:
                _aset(self._weapon_data, 6, 3)
        if self._weapon_data[6] == 0:
            self.ox = self._weapon_width / 2
            self.oy = self._weapon_height / 2
        elif self._weapon_data[6] == 1:
            self.ox = 0
            self.oy = 0
        elif self._weapon_data[6] == 2:
            self.ox = self._weapon_width
            self.oy = 0
        elif self._weapon_data[6] == 3:
            self.ox = 0
            self.oy = self._weapon_height
        elif self._weapon_data[6] == 4:
            self.ox = self._weapon_width
            self.oy = self._weapon_height
        elif self._weapon_data[6] == 5:
            self.ox = self._weapon_width / 2
            self.oy = self._weapon_height

    def set_battler_position(self):
        self._position_x = self._battler.sv().x() + self._weapon_data[3][0] * N03.mirror_num(self._mirror) * 100
        self._position_y = self._battler.sv().y() - self._battler.sv().h() - self._battler.sv().j() - self._battler.sv().c() - self._battler.sv().oy_adjust() + self._weapon_data[3][1] * 100
        return self.reset_position()

    def reset_position(self):
        self._real_x = self._position_x / 100
        self._real_y = self._position_y / 100
        self._real_zoom_x = 1
        self._real_zoom_y = 1

    def set_animation(self, anime_id):
        if _ruby_truthy(g.data_animations[anime_id] == None):
            return
        self._anime_position = g.data_animations[anime_id].position()
        self._horming = True
        if _ruby_truthy(self._anime_position == 3):
            self._horming = False
        self._anime_camera_zoom = True
        self._anime_no_mirror = False
        self.start_animation(g.data_animations[anime_id], self._mirror)
        timings = g.data_animations[anime_id].timings()

    def set_hit_animation(self, position_data, hit_anime_id, target):
        if _ruby_truthy(g.data_animations[hit_anime_id] == None):
            return
        self._real_x = position_data[0]
        self._real_y = position_data[1]
        self._position_x = position_data[0] * 100
        self._position_y = position_data[1] * 100
        self.z = position_data[2]
        self._z_plus = 1000
        self._action_end = False
        self._horming = True
        self.set_animation(hit_anime_id)
        self._anime_time = g.data_animations[hit_anime_id].frame_max() * 4
        self._timing_targets = Array([target])
        self._move_time = self._hit_anime_id = 0
        self._weapon_data = Array([])

    def timing_battler_set(self, target):
        return self._timing_targets.push(target)

    def set_weapon_move(self):
        if _ruby_truthy(self._move_time == 0):
            self.set_battler_position()
        if _ruby_truthy(self._z_plus == 0 and self._weapon_data[9]):
            self._z_plus = 50
        self.z = self._battler.sv().z() + self._z_plus
        if _ruby_truthy(self._weapon_data[7]):
            self._mirror = not self._mirror
        self.mirror = self._mirror
        self.set_pattern()
        if _ruby_truthy(self._max_pattern == 1):
            self._max_pattern = 2
        self._weapon_move_data = Array([])
        self._weapon_angle_data = Array([])
        self._weapon_zoom_data = Array([])
        num = N03.mirror_num(self._mirror)
        for i in range(0, self._max_pattern):
            move_data_x = self._weapon_data[2][0] * num * 100 * i / (self._max_pattern - 1)
            move_data_y = self._weapon_data[2][1] * 100 * i / (self._max_pattern - 1)
            move_angle = self._weapon_data[4] * num + (self._weapon_data[5] * num - self._weapon_data[4] * num) * i / (self._max_pattern - 1)
            move_zoom_x = 1 + (self._weapon_data[8][0] - 1) * i / (self._max_pattern - 1)
            move_zoom_y = 1 + (self._weapon_data[8][1] - 1) * i / (self._max_pattern - 1)
            self._weapon_move_data.push(Array([move_data_x, move_data_y]))
            self._weapon_angle_data.push(move_angle)
            self._weapon_zoom_data.push(Array([move_zoom_x, move_zoom_y]))

    def set_pattern(self):
        if _ruby_truthy(self._weapon_data[11] == -1):
            if _ruby_truthy(self._battler.sv().pattern_type() != 0):
                return self._battler.sv().max_pattern()[0]
            self._count = self._battler.sv().pattern_time()
            self._max_count = self._battler.sv().pattern_time()
            self._max_pattern = self._battler.sv().max_pattern()[0]
            self._repeat = False
        else:
            self._count = self._weapon_data[11][0]
            self._max_count = self._weapon_data[11][0]
            self._max_pattern = self._weapon_data[11][1]
            self._repeat = self._weapon_data[11][2]
        self._pattern = 0

    def set_move(self):
        if _ruby_truthy(g.data_animations[self._move_data[1][0]] != None and g.data_animations[self._move_data[1][0]].position() != 3):
            self.set_animation(self._move_data[1][0])
        self._anime_camera_zoom = self._move_data[13]
        self._loop = self._move_data[14]
        if _ruby_truthy(self._move_data[1][0] == 0):
            self._loop = False
        self._anime_no_mirror = self._move_data[15]
        self._se_flag = self._move_data[17]
        self.start_position()
        if _ruby_truthy(self._move_data[9]):
            self._z_plus = 1000
        self._timing_targets = self._target_battler
        self._move_x = self._move_data[5][0] * 100 * N03.mirror_num(self._mirror)
        self._move_y = self._move_data[5][1] * 100
        if _ruby_truthy(self._move_data[6] > 0):
            self._distanse_move = True
        self._move_time = abs(self._move_data[6])
        if _ruby_truthy(self._move_time == 0):
            if _ruby_truthy(g.data_animations[self._move_data[1][0]]):
                self._move_time = g.data_animations[self._move_data[1][0]].frame_max() * 4
            if _ruby_truthy(not g.data_animations[self._move_data[1][0]]):
                self._move_time = 1
            self._distanse_move = False
        if _ruby_truthy(self._move_data[7] == 1):
            self._through = True
        self._auto_through_flag = False
        if _ruby_truthy(self._move_data[7] == 0):
            self._auto_through_flag = True
        if _ruby_truthy(self._target_battler == None):
            self._target_x = self._move_x * 100
            if _ruby_truthy(self._mirror):
                self._target_x = (Graphics.width() - self._move_x) * 100
            self._target_y = self._move_y * 100
        else:
            self.move_data_set()
        self._move_time = self.distanse_calculation(self._move_time, self._target_x, self._target_y)
        self.orbit()
        if _ruby_truthy(self._move_data[10][0]):
            self._battler.sv().wait = self._move_time - 1
        self._move_horming = self._move_data[12]

    def distanse_calculation(self, time, target_x, target_y):
        if _ruby_truthy(not self._distanse_move):
            return time
        distanse_x = self._position_x - self._target_x
        if _ruby_truthy(self._target_x > self._position_x):
            distanse_x = self._target_x - self._position_x
        distanse_y = self._position_y - self._target_y
        if _ruby_truthy(self._target_y > self._position_y):
            distanse_y = self._target_y - self._position_y
        distanse = Array([distanse_x, distanse_y]).max()
        return distanse / (time * 100) + 1

    def move_data_set(self):
        if _ruby_truthy(self._target_battler == None):
            return
        position = N03.get_targets_position(self._target_battler, True, self._anime_position)
        self._target_x = position[0] + self._move_x
        self._target_y = position[1] - position[2] + self._move_y

    def start_position(self):
        starter = Array([self._battler.sv().m_a_starter().shift()])
        if _ruby_truthy(self._move_data[2] < 0):
            starter = N03.get_targets(self._move_data[2], self._battler)
        position = Array([0, 0])
        if _ruby_truthy(starter != None):
            position = N03.get_targets_position(starter, True, self._anime_position)
        self._position_x = position[0] + self._move_data[4][0] * 100
        self._position_y = position[1] + position[2] + self._move_data[4][1] * 100
        self._position_z = self._position_y

    def orbit(self):
        orbit_data = self._move_data[8].dup()
        orbit_data[0] *= 100
        orbit_data[1] *= 100
        orbit_d = Array([])
        for i in range(0, self._move_time / 2):
            _aset(self._orbit, i, orbit_data[0])
            orbit_data[0] /= 2
            _aset(orbit_d, i, orbit_data[1])
            orbit_data[1] /= 2
        self._orbit = self._orbit + orbit_d.reverse_bang()
        return self._orbit.reverse_bang()

    def update(self):
        if _ruby_truthy(self._anime_time != 0):
            self.update_hit_anime()
        if _ruby_truthy(self._move_time != 0):
            self.update_move()
        if _ruby_truthy(self._weapon_data != Array([])):
            self.update_weapon_move()
        self.update_position()
        self.update_color()
        self.visible = self._battler.sv().weapon_visible()
        return super().update()

    def update_hit_anime(self):
        self._anime_time -= 1
        if _ruby_truthy(self._anime_time == 0):
            self._action_end = True

    def update_move(self):
        if _ruby_truthy(self._move_horming and (not self._hit_position)):
            self.move_data_set()
        if _ruby_truthy(self._move_time == 1 and (not self._hit_position)):
            self.through_set(self._move_time, self._target_x, self._target_y)
        if _ruby_truthy(self._orbit[self._move_time - 1] != None):
            self._o += self._orbit[self._move_time - 1]
        self._position_x = (self._position_x * (self._move_time - 1) + self._target_x) / self._move_time
        self._position_y = (self._position_y * (self._move_time - 1) + self._target_y) / self._move_time + self._o
        self.reset_position()
        if _ruby_truthy(self._loop and (not self.animation_is())):
            self.set_animation(self._move_data[1][0])
        self._move_time -= 1
        if _ruby_truthy(self._move_time != 0):
            return
        if _ruby_truthy(not self._action_end_cancel):
            self._action_end = True

    def update_weapon_move(self):
        pattern = self.update_pattern()
        if _ruby_truthy(self._move_time == 0 and (not self._action_end_cancel)):
            self.set_battler_position()
        self._real_x = self._position_x / 100 + self._weapon_move_data[pattern][0] / 100
        self._real_y = self._position_y / 100 + self._weapon_move_data[pattern][1] / 100
        self._real_zoom_x = self._weapon_zoom_data[pattern][0]
        self._real_zoom_y = self._weapon_zoom_data[pattern][1]
        self.angle = self._weapon_angle_data[pattern]
        if _ruby_truthy(self._weapon_data[1] == 2):
            return self.src_rect().set(self._weapon_width * pattern, 0, self._weapon_width, self._weapon_height)

    def update_pattern(self):
        if _ruby_truthy(self._count == None):
            return self._battler.sv().pattern_w()
        self._count -= 1
        if _ruby_truthy(self._count != 0):
            return self._pattern
        self._count = self._max_count
        self._pattern += 1
        if _ruby_truthy(not self._repeat and self._pattern == self._max_pattern):
            self._pattern = self._max_pattern - 1
        elif _ruby_truthy(self._pattern == self._max_pattern):
            self._pattern = 0
        elif True:
            pass
        return self._pattern

    def update_position(self):
        self.x = (self._real_x - g.sv_camera.x()) * g.sv_camera.convert() / 1000
        self.y = (self._real_y - g.sv_camera.y()) * g.sv_camera.convert() / 1000
        if not _ruby_truthy(self._battler.sv().h() != 0 and self._weapon_data != Array([])):
            self.x += g.sv_camera.sx() / 100
        if not _ruby_truthy(self._battler.sv().h() != 0 and self._weapon_data != Array([])):
            self.y += g.sv_camera.sy() / 100
        self.z = self._battler.sv().z() + self._z_plus - 10
        self.zoom_x = self._real_zoom_x * g.sv_camera.zoom()
        self.zoom_y = self._real_zoom_y * g.sv_camera.zoom()
        if _ruby_truthy(self._battler.sv().opacity_data()[4]):
            self.opacity = self._battler.sv().opacity()

    def through_set(self, time, target_x, target_y):
        self._hit_anime_id = N03.get_attack_anime_id(self._move_data[1][1], self._battler)
        if _ruby_truthy(self._move_data[10][1]):
            self._battler.sv().wait = N03.get_anime_time(self._hit_anime_id)
        moving_x = (target_x / 100 - self._position_x / 100) / time
        moving_y = (target_y / 100 - self._position_y / 100) / time
        if _ruby_truthy(moving_x < 0):
            goal_x = g.sv_camera.max_left() - 100
        if _ruby_truthy(moving_x > 0):
            goal_x = Graphics.width() + g.sv_camera.max_right() + 100
        if _ruby_truthy(moving_y < 0):
            goal_y = g.sv_camera.max_top() - 100
        if _ruby_truthy(moving_y > 0):
            goal_y = Graphics.height() + g.sv_camera.max_bottom() + 100
        if _ruby_truthy(goal_x == None and goal_y == None):
            time = 0
            self.reset_position()
        else:
            time = self.move_calculation(moving_x, moving_y, goal_x, goal_y)
        target_x = self._position_x + moving_x * time * 100
        target_y = self._position_y + moving_y * time * 100
        self._pre_data = Array([time, target_x, target_y])
        self._battler.sv().m_a_data().push(Array([self._move_data[11], self._target_battler, self._index, self._auto_through_flag, Array([])]))
        self._action_end_cancel = True
        self._hit_position = Array([self._real_x, self._real_y, self.z()])

    def move_calculation(self, moving_x, moving_y, goal_x, goal_y):
        move_x = self._position_x / 100
        move_y = self._position_y / 100
        time = 0

        def _block_1133():
            move_x += moving_x
            move_y += moving_y
            time += 1
            if _ruby_truthy(moving_x < 0 and move_x < goal_x):
                return time
            if _ruby_truthy(moving_x > 0 and move_x > goal_x):
                return time
            if _ruby_truthy(moving_y < 0 and move_y < goal_y):
                return time
            if _ruby_truthy(moving_y > 0 and move_y > goal_y):
                return time
        return loop(_block_1133)

    def through_change(self):
        self._action_end_cancel = False
        self._through = True
        self._move_time = self._pre_data[0]
        self._target_x = self._pre_data[1]
        self._target_y = self._pre_data[2]
        self._pre_data = None

    def animation_process_timing(self, timing):
        if _ruby_truthy(not self._timing_targets):
            return
        se_flag = True
        if _ruby_truthy(self._se_flag != None):
            se_flag = self._se_flag
        for target in self._timing_targets:
            target.sv().timing().push(Array([se_flag, timing.dup()]))
            if _ruby_truthy(self._animation.position() == 3):
                se_flag = False

    def update_color(self):
        if _ruby_truthy(self._battler.sv().color() == Array([])):
            return
        return self.color().set(self._battler.sv().color()[0], self._battler.sv().color()[1], self._battler.sv().color()[2], self._battler.sv().color()[3])

    def dispose(self):
        super().dispose()
        if _ruby_truthy(self.bitmap() != None):
            return self.bitmap().dispose()
Sprite_Weapon = _reopen_class(Sprite_Weapon, _base_Sprite_Weapon)
_base_Sprite_Battle_Picture = globals().get('Sprite_Battle_Picture', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Battle_Picture(_base_Sprite_Battle_Picture):
    attr_accessor('action_end')

    def __init__(self, viewport=None):
        super().__init__(viewport)
        self._action_end = False
        self.ox = 0

    def set(self, battler):
        self._battler = battler
        self._data = self._battler.sv().effect_data().shift()
        self._time = self._data[4]
        self._mirror = g.sv_camera.mirror()
        if _ruby_truthy(not self._data[8]):
            self._mirror = False
        self.opacity = self._data[6][0]
        if _ruby_truthy(self._data[2] != Array([])):
            self._s_x = self._data[2][0]
        if _ruby_truthy(self._data[2] != Array([]) and self._mirror):
            self._s_x = Graphics.width() - self._data[2][0]
        if _ruby_truthy(self._data[2] != Array([])):
            self._s_y = self._data[2][1]
        if _ruby_truthy(self._data[3] != Array([])):
            self._e_x = self._data[3][0]
        if _ruby_truthy(self._data[3] != Array([]) and self._mirror):
            self._e_x = Graphics.width() - self._data[3][0]
        if _ruby_truthy(self._data[3] != Array([])):
            self._e_y = self._data[3][1]
        if _ruby_truthy(self._data[2] == Array([])):
            self._s_x = self.x()
        if _ruby_truthy(self._data[2] == Array([])):
            self._s_y = self.y()
        if _ruby_truthy(self._data[3] == Array([])):
            self._e_x = self.x()
        if _ruby_truthy(self._data[3] == Array([])):
            self._e_y = self.y()
        self.x = self._s_x
        self.y = self._s_y
        if _ruby_truthy(self._time == 0):
            return True
        self._move_x = (self._e_x * 1.0 - self._s_x) / self._time
        self._move_y = (self._e_y * 1.0 - self._s_y) / self._time
        self.z = self._data[5]
        if _ruby_truthy(self._data[7] != Array([])):
            return self.set_plane(battler)
        if _ruby_truthy(not self.bitmap() or self._data[9] != RubyString('')):
            self.bitmap = Cache.picture(self._data[9])
        if _ruby_truthy(not self.bitmap()):
            return True
        self.mirror = self._mirror
        if _ruby_truthy(self._mirror):
            self.ox = self.bitmap().width()

    def set_plane(self, battler):
        if _ruby_truthy(not self._viewport):
            self._viewport = Viewport(self._data[2][0], self._data[2][1], self._data[7][0], self._data[7][1])
        viewport = self._viewport
        if _ruby_truthy(not self._plane):
            self._plane = Plane(viewport)
        if _ruby_truthy(not self._plane.bitmap() or self._data[9] != RubyString('')):
            self._plane.bitmap = Cache.picture(self._data[9])
        if _ruby_truthy(not self._plane.bitmap()):
            return True
        self._plane.ox = self._data[7][0]
        self._plane.oy = self._data[7][1]
        self._plane.opacity = self._data[6][0]
        if _ruby_truthy(self._data[2] == self._data[3]):
            self._move_x = self._remain_move[0]
        if _ruby_truthy(self._data[2] == self._data[3]):
            self._move_y = self._remain_move[1]
        self._remain_move = Array([self._move_x, self._move_y])

    def update(self):
        if _ruby_truthy(not self._battler.sv().picture()):
            self._action_end = True
        if _ruby_truthy(self._time == 0):
            return
        if _ruby_truthy(self._action_end):
            return
        self._time -= 1
        if _ruby_truthy(self._plane):
            return self.plane_update()
        super().update()
        self.x += self._move_x
        self.y += self._move_y
        self.opacity += self._data[6][1]
        if _ruby_truthy(self._time != 1):
            return
        self.x = self._e_x
        self.y = self._e_y
        self._time = 0

    def plane_update(self):
        self._plane.ox += self._move_x
        self._plane.oy += self._move_y
        self._plane.opacity += self._data[6][1]
        if _ruby_truthy(self._time == 0):
            self._time = self._data[4]

    def dispose(self):
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
        if _ruby_truthy(self._plane):
            self._plane.dispose()
        if _ruby_truthy(self._viewport):
            self._viewport.dispose()
        return super().dispose()
Sprite_Battle_Picture = _reopen_class(Sprite_Battle_Picture, _base_Sprite_Battle_Picture)
_base_Sprite_Back_Picture = globals().get('Sprite_Back_Picture', globals().get('Plane', _RGSS.Plane))

class Sprite_Back_Picture(_base_Sprite_Back_Picture):
    attr_accessor('action_end')

    def __init__(self, viewport, index=None):
        super().__init__(viewport)
        self._index = index
        self._real_x = 0
        self._real_y = 0
        self._real_opacity = 0
        self._move_x = 0
        self._move_y = 0
        self._move_opacity = 0
        self._time = 0
        self._switche = 0
        self._action_end = False

    def setup(self, data):
        self.bitmap = Cache.picture(data[9])
        self.z = data[6]
        self._switche = data[1]
        mirror = g.sv_camera.mirror()
        if _ruby_truthy(not data[8]):
            mirror = False
        self._move_x = data[3][0]
        if _ruby_truthy(mirror):
            self._move_x *= -1
        self._move_y = data[3][1]
        self._time = data[4]
        if _ruby_truthy(self._time == 0):
            self._time = -1
        self._real_opacity = (data[5][0] + 1) * 100
        self._move_opacity = data[5][1]
        self._start_opacity = data[5][0]
        self._shake_ok = data[7]

    def update(self):
        if _ruby_truthy(self._time != 0):
            self.update_picture()
        self.ox = g.sv_camera.x() - self._real_x
        self.oy = g.sv_camera.y() - self._real_y
        if _ruby_truthy(self._shake_ok):
            self.ox -= g.sv_camera.sx() / 100
            self.oy -= g.sv_camera.sy() / 100
        self.ox *= g.sv_camera.zoom()
        self.oy *= g.sv_camera.zoom()
        self.zoom_x = self._zoom_x * g.sv_camera.zoom()
        self.zoom_y = self._zoom_y * g.sv_camera.zoom()
        self.opacity = self._real_opacity / 100
        if _ruby_truthy(self.opacity() == 255 or self.opacity() <= self._start_opacity):
            self._move_opacity *= -1
        self._switche
        if _ruby_truthy(self._switche > 0 and (not g.game_switches[self._switche])):
            self._action_end = True
        if _ruby_truthy(self._switche < 0 and (not g.sv_camera.switches()[abs(self._switche)])):
            self._action_end = True

    def update_picture(self):
        self._real_x += self._move_x / 100
        self._real_y += self._move_y / 100
        if _ruby_truthy(self._real_x >= self.bitmap().width() or self._real_x <= -self.bitmap().width()):
            self._real_x = 0
        if _ruby_truthy(self._real_y >= self.bitmap().height() or self._real_y <= -self.bitmap().height()):
            self._real_y = 0
        self._zoom_x = 1
        self._zoom_y = 1
        self._real_opacity += self._move_opacity
        self._time -= 1
        if _ruby_truthy(self._time < -100):
            self._time = -1
Sprite_Back_Picture = _reopen_class(Sprite_Back_Picture, _base_Sprite_Back_Picture)
_base_Sprite_Damage = globals().get('Sprite_Damage', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Damage(_base_Sprite_Damage):
    attr_reader('action_end')

    def __init__(self, viewport, battler=None):
        super().__init__(viewport)
        self._battler = battler
        self._time = 0
        if _ruby_truthy(not self._battler):
            return True
        self._direction = -1
        if _ruby_truthy(self._battler.actor_is()):
            self._direction *= -1
        if _ruby_truthy(g.sv_camera.mirror()):
            self._direction *= -1
        self.set_state()
        self.set_damage()
        self.update()

    def set_state(self):
        if _ruby_truthy(not N03.STATE_POP):
            return
        states = self._battler.result().added_state_objects()
        if _ruby_truthy(self._battler.result().hp_damage() != 0):
            states.delete(g.data_states[self._battler.death_state_id()])
        if _ruby_truthy(states == Array([])):
            return
        if _ruby_truthy(self._battler.sv().add_state() == self._battler.result().added_state_objects()):
            return
        self._battler.sv().add_state = states.dup()
        self._st = Array([])
        self._st_base = Array([])
        for i in range(0, len(states)):
            _aset(self._st, i, Sprite())
            self.bitmap_state(self._st[i], states[i])
            _aset(self._st_base, i, Array([]))
            _aset(self._st_base[i], 0, self._direction * (-20 + 5 * i) + self._battler.sv().x() / 100)
            _aset(self._st_base[i], 1, -40 - self._state_height * i + (self._battler.sv().y() - self._battler.sv().h() - self._battler.sv().j() - self._battler.sv().oy_adjust()) / 100)
            self._st[i].z = 1000 + i
            self._st[i].opacity = 0
        self._time = self._pop_time = 80

    def bitmap_state(self, state, state_object):
        name = state_object.name()
        state.bitmap = Cache.system(RubyString('Iconset')).dup()
        state.src_rect().set(state_object.icon_index() % 16 * 24, state_object.icon_index() / 16 * 24, 24, 24)
        self._state_height = 24

    def hit_count(self):
        for i in range(0, len(self._battler.sv().hit())):
            if _ruby_truthy(self._battler.sv().hit()[i] == None):
                self._hit = i
                return self._hit
        self._hit = len(self._battler.sv().hit())
        return self._battler.sv().hit().push(self._hit)

    def set_damage(self):
        if _ruby_truthy(not N03.DAMAGE_POP):
            return True
        if _ruby_truthy(self._battler.result().hp_damage() != 0):
            damage = self._battler.result().hp_damage()
        if _ruby_truthy(self._battler.result().hp_drain() != 0):
            damage = self._battler.result().hp_drain()
        if _ruby_truthy(self._battler.result().mp_damage() != 0):
            damage = self._battler.result().mp_damage()
        if _ruby_truthy(self._battler.result().mp_drain() != 0):
            damage = self._battler.result().mp_drain()
        if _ruby_truthy(self._battler.result().tp_damage() != 0):
            damage = self._battler.result().tp_damage()
        if _ruby_truthy(not damage or damage == 0):
            if _ruby_truthy(self._st == None):
                self._action_end = True
            return
        self.hit_count()
        if _ruby_truthy(damage > 0):
            file = N03.DAMAGE_PLUS
        if _ruby_truthy(damage < 0):
            file = N03.DAMAGE_MINUS
        if _ruby_truthy(self._battler.result().mp_damage() != 0):
            add_file = N03.DAMAGE_MP
        if _ruby_truthy(self._battler.result().tp_damage() != 0):
            add_file = N03.DAMAGE_TP
        adjust_x = N03.DAMAGE_ADJUST
        self._num = Array([])
        self._num_base = Array([])
        damage = abs(damage)
        max_num = len(str(damage))
        if _ruby_truthy(add_file != None):
            max_num += 1
        for i in range(0, max_num):
            _aset(self._num, i, Sprite())
            if _ruby_truthy(add_file != None and i == max_num - 1):
                self._num[i].bitmap = Cache.system(add_file)
                cw = damage % (10 * 10 ** i) / 10 ** i
                if _ruby_truthy(sw == None):
                    sw = 0
            else:
                self._num[i].bitmap = Cache.system(file)
                cw = damage % (10 * 10 ** i) / 10 ** i
                sw = self._num[i].bitmap().width() / 10
                self._num[i].src_rect().set(cw * sw, 0, sw, self._num[i].bitmap().height())
            _aset(self._num_base, i, Array([]))
            _aset(self._num_base[i], 0, (sw + adjust_x) * i * -1 + self._battler.sv().x() / 100)
            _aset(self._num_base[i], 1, -(self._num[i].bitmap().height() / 3) - i * 2 - self._hit * 2 + (self._battler.sv().y() - self._battler.sv().h() - self._battler.sv().j() - self._battler.sv().oy_adjust()) / 100)
            if _ruby_truthy(add_file != None and i == max_num - 1):
                self._num_base[i][0] -= self._num[i].bitmap().width() / 2 - adjust_x
            self._num[i].z = 1000 + i + self._hit * 10
        self._time = self._pop_time = 80

    def update(self):
        if _ruby_truthy(self._time == 0):
            return
        if _ruby_truthy(self._st != None):
            for i in range(0, len(self._st)):
                self.update_state_move(self._st[i], i)
        if _ruby_truthy(self._num != None):
            for i in range(0, len(self._num)):
                self.update_num_move(self._num[i], i)
        self._time -= 1
        if _ruby_truthy(self._time == 0):
            self._action_end = True

    def update_state_move(self, state, index):
        min = self._pop_time - index * 2
        if self._time in range(min - 15, min + 1):
            self._st_base[index][0] += self._direction
            state.opacity += 25
        elif self._time in range(min - 80, min - 50 + 1):
            self._st_base[index][0] += self._direction
            state.opacity -= 25
        state.x = (self._st_base[index][0] - g.sv_camera.x()) * g.sv_camera.zoom()
        state.y = (self._st_base[index][1] - g.sv_camera.y()) * g.sv_camera.zoom()

    def update_num_move(self, num, index):
        min = self._pop_time - index * 2
        if self._time in range(min - 1, min + 1):
            self._num_base[index][0] += self._direction * self._hit
            self._num_base[index][1] -= 5 + self._hit * 2
        elif self._time in range(min - 3, min - 2 + 1):
            self._num_base[index][0] += self._direction * self._hit
            self._num_base[index][1] -= 4 + self._hit * 2
        elif self._time in range(min - 6, min - 4 + 1):
            self._num_base[index][0] += self._direction
            self._num_base[index][1] -= 3 + self._hit * 2
        elif self._time in range(min - 14, min - 7 + 1):
            self._num_base[index][0] += self._direction
            self._num_base[index][1] += 2
        elif self._time in range(min - 17, min - 15 + 1):
            self._num_base[index][1] -= 2 + self._hit * 2
        elif self._time in range(min - 23, min - 18 + 1):
            self._num_base[index][1] += 1
        elif self._time in range(min - 27, min - 24 + 1):
            self._num_base[index][1] -= 1
        elif self._time in range(min - 30, min - 28 + 1):
            self._num_base[index][1] += 1
        elif self._time in range(min - 33, min - 31 + 1):
            self._num_base[index][1] -= 1
        elif self._time in range(min - 36, min - 34 + 1):
            self._num_base[index][1] += 1
        num.x = (self._num_base[index][0] - g.sv_camera.x()) * g.sv_camera.zoom()
        num.y = (self._num_base[index][1] - g.sv_camera.y()) * g.sv_camera.zoom()
        num.opacity = 256 - (12 - self._time) * 32
        if _ruby_truthy(self._time == 0):
            num.visible = False

    def dispose(self):
        if _ruby_truthy(self._hit):
            _aset(self._battler.sv().hit(), self._hit, None)
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
        if _ruby_truthy(self._num != None):
            for i in range(0, len(self._num)):
                self._num[i].dispose()
        if _ruby_truthy(self._st != None):
            for i in range(0, len(self._st)):
                self._st[i].dispose()
        return super().dispose()
Sprite_Damage = _reopen_class(Sprite_Damage, _base_Sprite_Damage)
_base_Window_Skill_name = globals().get('Window_Skill_name', Window_Base)

class Window_Skill_name(_base_Window_Skill_name):

    def __init__(self, text):
        super().__init__(0, 0, Graphics.width(), self.line_height() + self.standard_padding() * 2)
        self.draw_text(4, 0, Graphics.width() - 64, self.line_height(), text, 1)
Window_Skill_name = _reopen_class(Window_Skill_name, _base_Window_Skill_name)
_base_Spriteset_Sideview = globals().get('Spriteset_Sideview', RubyObject)

class Spriteset_Sideview(_base_Spriteset_Sideview):

    def __init__(self, viewport):
        self._viewport = viewport
        self._weapons = Array([])
        self._pictures = Array([])
        self._back_pic = Array([])
        self._damage = Array([])
        g.sv_camera.setup()
        N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始前')].dup())

    def update(self):
        self.update_battler_data()
        self.update_damage()
        self.update_pictures()
        self.update_back_pic()
        return self.update_weapons()

    def update_battler_data(self):
        for battler in g.game_party.battle_members() + g.game_troop.members():
            if _ruby_truthy(battler.sv().weapon_end()):
                self.weapon_end(battler)
            if _ruby_truthy(battler.sv().effect_data() == Array([])):
                continue
            for effect_data in battler.sv().effect_data():
                self.set_effects(battler, effect_data)

    def update_damage(self):
        for i in range(0, len(self._damage)):
            if _ruby_truthy(self._damage[i] == None):
                continue
            if _ruby_truthy(self._damage[i] != None):
                self._damage[i].update()
            if _ruby_truthy(not self._damage[i].action_end()):
                continue
            self._damage[i].dispose()
            _aset(self._damage, i, None)

    def update_pictures(self):
        for i in range(0, len(self._pictures)):
            if _ruby_truthy(self._pictures[i] == None):
                continue
            if _ruby_truthy(self._pictures[i] != None):
                self._pictures[i].update()
            if _ruby_truthy(not self._pictures[i].action_end()):
                continue
            self._pictures[i].dispose()
            _aset(self._pictures, i, None)

    def update_back_pic(self):
        if _ruby_truthy(g.sv_camera.program_picture() != Array([])):
            self.set_back_pic()
        for i in range(0, len(self._back_pic)):
            if _ruby_truthy(self._back_pic[i] == None):
                continue
            if _ruby_truthy(self._back_pic[i] != None):
                self._back_pic[i].update()
            if _ruby_truthy(not self._back_pic[i].action_end()):
                continue
            self._back_pic[i].dispose()
            _aset(self._back_pic, i, None)

    def update_weapons(self):
        for i in range(0, len(self._weapons)):
            if _ruby_truthy(self._weapons[i] == None):
                continue
            if _ruby_truthy(self._weapons[i] != None):
                self._weapons[i].update()
            if _ruby_truthy(not self._weapons[i].action_end()):
                continue
            self._weapons[i].dispose()
            _aset(self._weapons, i, None)

    def set_damage_pop(self, target):
        for i in range(0, len(self._damage)):
            if _ruby_truthy(self._damage[i] != None):
                continue
            return Sprite_Damage(self._viewport, target)
        return self._damage.push(Sprite_Damage(self._viewport, target))

    def set_back_pic(self):
        for data in g.sv_camera.program_picture():
            if _ruby_truthy(self._back_pic[data[2]] != None):
                self._back_pic[data[2]].dispose()
                _aset(self._back_pic, data[2], None)
            _aset(self._back_pic, data[2], Sprite_Back_Picture(self._viewport, data[2]))
            self._back_pic[data[2]].setup(data)
        g.sv_camera.program_picture = Array([])

    def set_effects(self, battler, effect_data):
        if effect_data[0] == RubyString('pic'):
            return self.set_pictures(battler, effect_data)
        elif effect_data[0] == RubyString('wp'):
            return self.set_weapons(battler, True)
        elif effect_data[0] == RubyString('m_a'):
            return self.set_weapons(battler, False)

    def set_pictures(self, battler, effect_data):
        if _ruby_truthy(self._pictures[effect_data[1]] == None):
            _aset(self._pictures, effect_data[1], Sprite_Battle_Picture())
        return self._pictures[effect_data[1]].set(battler)

    def set_weapons(self, battler, weapon_flag, test=True):
        for i in range(0, len(self._weapons)):
            if _ruby_truthy(self._weapons[i] != None):
                continue
            _aset(self._weapons, i, Sprite_Weapon(self._viewport, i, battler))
            if _ruby_truthy(weapon_flag):
                battler.sv().weapon_index().push(i)
            return i
        self._weapons.push(Sprite_Weapon(self._viewport, len(self._weapons), battler))
        if _ruby_truthy(weapon_flag):
            battler.sv().weapon_index().push(len(self._weapons) - 1)
        return len(self._weapons) - 1

    def weapon_end(self, battler):
        battler.sv().weapon_end = False
        for index in battler.sv().weapon_index():
            weapon_index = battler.sv().weapon_index().shift()
            if _ruby_truthy(self._weapons[weapon_index] != None):
                self._weapons[weapon_index].dispose()
            _aset(self._weapons, weapon_index, None)
        return battler.sv().weapon_index().compact_bang()

    def set_hit_animation(self, battler, weapon_index, hit_targets, miss):
        weapon = self._weapons[weapon_index]
        for target in hit_targets:
            if _ruby_truthy(self._hit_index != None):
                continue
            self._hit_index = self.set_weapons(battler, False, False)
            self._weapons[self._hit_index].set_hit_animation(weapon.hit_position(), weapon.hit_anime_id(), target)
        self._hit_index = None
        if _ruby_truthy(not weapon.through() and (not miss)):
            self._weapons[weapon_index].dispose()
            return _aset(self._weapons, weapon_index, None)
        else:
            return self._weapons[weapon_index].through_change()

    def reset_sideview(self):
        g.sv_camera.reset()
        for member in g.game_troop.members() + g.game_party.battle_members():
            member.sv().reset()

    def dispose(self):
        self.dispose_effects(self._weapons)
        self.dispose_effects(self._pictures)
        self.dispose_effects(self._back_pic)
        self.dispose_effects(self._damage)
        return self.reset_sideview()

    def dispose_effects(self, effects):
        for i in range(0, len(effects)):
            if _ruby_truthy(effects[i] != None):
                effects[i].dispose()
            _aset(effects, i, None)
Spriteset_Sideview = _reopen_class(Spriteset_Sideview, _base_Spriteset_Sideview)
_base_Sprite_Battle_Back = globals().get('Sprite_Battle_Back', globals().get('Plane', _RGSS.Plane))

class Sprite_Battle_Back(_base_Sprite_Battle_Back):

    def __init__(self, viewport, index, battleback_name=None):
        super().__init__(viewport)
        self._index = index
        if _ruby_truthy(self._index == 1):
            data = N03.FLOOR1_DATA[battleback_name]
            if _ruby_truthy(data == None):
                data = N03.FLOOR1_DATA[RubyString('全Battlebacks1')]
        elif _ruby_truthy(self._index == 2):
            data = N03.FLOOR2_DATA[battleback_name]
            if _ruby_truthy(data == None):
                data = N03.FLOOR2_DATA[RubyString('全Battlebacks2')]
        elif True:
            pass
        data = data.dup()
        self._adjust_position = data[0]
        self._zoom_x = data[1][0] / 100.0
        self._zoom_y = data[1][1] / 100.0
        self._shake_on = data[2]
        if _ruby_truthy(data[3] > 0):
            _aset(g.game_switches, data[3], True)
        if _ruby_truthy(data[3] < 0):
            _aset(g.sv_camera.switches(), abs(data[3]), True)
        self.reset_scroll()
        self.reset_back_data(battleback_name)

    def reset_scroll(self):
        self._scroll_x = 0
        self._scroll_y = 0
        self._move_x = 0
        self._move_y = 0

    def reset_back_data(self, battleback_name):
        self._back_data = Array([])
        self._active_data = Array([RubyString('scroll'), 0, self._move_x, self._move_y, False, battleback_name, RubyString('')])
        return self.start_back_data(self._active_data)

    def set_graphics(self, new_bitmap):
        self.bitmap = new_bitmap
        self._base_x = (self.bitmap().width() * self._zoom_x - Graphics.width()) / 2 + self._adjust_position[0]
        self._base_y = (self.bitmap().height() * self._zoom_y - Graphics.height()) / 2 + self._adjust_position[1]
        max_top = 0
        max_bottom = self.bitmap().height() * self._zoom_y - Graphics.height()
        max_left = 0
        max_right = self.bitmap().width() * self._zoom_x - Graphics.width()
        exist = True
        if _ruby_truthy(self.bitmap().height() == 32 and self.bitmap().width() == 32):
            exist = False
        return g.sv_camera.setting(self._index, Array([max_top, max_bottom, max_left, max_right, self._base_x, self._base_y, exist]))

    def update(self):
        if _ruby_truthy(not self.bitmap()):
            return
        self.update_back_data()
        if not _ruby_truthy(self._move_x == 0 and self._move_y == 0):
            self.update_scroll()
        self.update_color()
        self.update_position()
        if _ruby_truthy(self._bt_back != None):
            self.update_back_adjust()
        if _ruby_truthy(((self._bt_back == None and (not self._active_data[10])) and self._scroll_x == 0) and self._scroll_y == 0):
            return self.create_back_adjust()

    def update_back_data(self):
        if _ruby_truthy(self._active_data[1] > 0 and (not g.game_switches[self._active_data[1]])):
            delete = True
        if _ruby_truthy(self._active_data[1] < 0 and (not g.sv_camera.switches()[abs(self._active_data[1])])):
            delete = True
        if _ruby_truthy(not delete):
            return
        for i in range(0, len(self._back_data)):
            if _ruby_truthy(self._back_data[i][1] > 0 and (not g.game_switches[self._back_data[i][1]])):
                _aset(self._back_data, i, None)
            if _ruby_truthy(self._back_data[i][1] < 0 and (not g.sv_camera.switches()[abs(self._back_data[i][1])])):
                _aset(self._back_data, i, None)
        self._back_data.compact_bang()
        return self.next_back_data()

    def next_back_data(self):
        if _ruby_truthy(self._active_data[11] != None):
            self._back_data.delete(self._active_data[11])
        if _ruby_truthy(self._active_data[11] != None):
            self._back_data.push(self._active_data[11])
        self._active_data = None
        data = self._back_data.pop()
        if _ruby_truthy(len(self._back_data) == 0):
            self._back_data = Array([self._active_data])
        return self.start_back_data(data)

    def start_back_data(self, data):
        if _ruby_truthy(self.back_data_remain(data)):
            return
        self.bt_back_dispose()
        pre_active_data = self._active_data
        if _ruby_truthy(self._active_data != None):
            _aset(self._active_data, 8, Array([self._back_name, self._move_x, self._move_y, self._scroll_x, self._scroll_y]))
        if _ruby_truthy(self._active_data != None):
            self._back_data.push(self._active_data)
        self._active_data = data.dup()
        if _ruby_truthy(self._active_data[5] == RubyString('')):
            _aset(self._active_data, 5, self._back_name)
        if _ruby_truthy(self._active_data[9] == None):
            _aset(self._active_data, 9, self.set_back_adjust())
        if _ruby_truthy(self._active_data[8] == None and self._active_data[9][0] == False):
            self.back_data_scroll_on()
        if _ruby_truthy(self._active_data[8] != None):
            self.set_remain_back_data()
        if _ruby_truthy(self._active_data[9][0] == False):
            self.create_back(self._active_data[5])
        if _ruby_truthy(self._active_data[10]):
            self.create_back_adjust()
        if _ruby_truthy(pre_active_data and self._active_data[7] == False):
            return _aset(self._active_data, 11, pre_active_data)

    def back_data_remain(self, data):
        remain = False
        if _ruby_truthy(((data[6] != RubyString('') and self._active_data != None) and self._active_data[9] != None) and self._active_data[9][0] != False):
            remain = True
        if _ruby_truthy(self._active_data != None and self._active_data[7] == False):
            remain = True
        if _ruby_truthy(not remain):
            return remain
        self._remain = True
        self._back_data.push(data)
        return remain

    def set_back_adjust(self):
        bt_adjust = Array([])
        sign = -1
        if _ruby_truthy(self._active_data[6] == RubyString('')):
            if _ruby_truthy(self._active_data[3][0] == 0 and self._active_data[3][1] == 0):
                self.reset_scroll()
            bt_adjust = Array([False, False, 0, 0])
            return bt_adjust
        elif _ruby_truthy(self._move_x != 0 or self._active_data[3][0] != 0):
            if _ruby_truthy(self._move_x < 0):
                sign = 1
            _aset(bt_adjust, 0, Array([self.bitmap().width() * self._zoom_x * sign, 0]))
            _aset(bt_adjust, 1, Array([self.bitmap().width() * self._zoom_x * sign * 2, 0]))
        elif _ruby_truthy(self._move_y != 0 or self._active_data[3][1] != 0):
            if _ruby_truthy(self._move_y < 0):
                sign = 1
            _aset(bt_adjust, 0, Array([0, self.bitmap().height() * self._zoom_y * sign]))
            _aset(bt_adjust, 1, Array([0, self.bitmap().height() * self._zoom_y * sign * 2]))
        else:
            if _ruby_truthy(self._active_data[3][0] == 0 and self._active_data[3][1] == 0):
                self.reset_scroll()
            bt_adjust = Array([False, False, 0, 0])
            return bt_adjust
        _aset(bt_adjust, 2, Array([bt_adjust[0][0], bt_adjust[0][1]]))
        return bt_adjust

    def back_data_scroll_on(self):
        mirror = g.sv_camera.mirror()
        if _ruby_truthy(not self._active_data[4]):
            mirror = False
        self._move_x = self._active_data[3][0]
        if _ruby_truthy(mirror):
            self._move_x *= -1
        self._move_y = self._active_data[3][1]

    def set_remain_back_data(self):
        if _ruby_truthy(self._move_x != 0 or self._move_y != 0):
            return self.back_data_scroll_on()
        self.create_back(self._active_data[8][0])
        self._move_x = self._active_data[8][1]
        self._move_y = self._active_data[8][2]
        self._scroll_x = self._active_data[8][3]
        self._scroll_y = self._active_data[8][4]

    def create_back(self, back_name):
        if _ruby_truthy(back_name == self._back_name or back_name == RubyString('')):
            return
        if _ruby_truthy(self._index == 1):
            self.bitmap = Cache.battleback1(back_name)
        if _ruby_truthy(self._index == 2):
            self.bitmap = Cache.battleback2(back_name)
        self._back_name = back_name

    def create_back_adjust(self):
        if _ruby_truthy(self._active_data[9][0] == False):
            return
        _aset(self._active_data, 10, True)
        mirror = g.sv_camera.mirror()
        if _ruby_truthy(not self._active_data[4]):
            mirror = False
        self._bt_back = Array([])
        _aset(self._bt_back, 0, Sprite(self.viewport()))
        if _ruby_truthy(self._index == 1):
            self._bt_back[0].bitmap = Cache.battleback1(self._active_data[6])
        if _ruby_truthy(self._index == 2):
            self._bt_back[0].bitmap = Cache.battleback2(self._active_data[6])
        self._bt_back[0].mirror = mirror
        _aset(self._bt_back, 1, Sprite(self.viewport()))
        if _ruby_truthy(self._index == 1):
            self._bt_back[1].bitmap = Cache.battleback1(self._active_data[5])
        if _ruby_truthy(self._index == 2):
            self._bt_back[1].bitmap = Cache.battleback2(self._active_data[5])
        self._bt_back[1].mirror = mirror

    def update_scroll(self):
        self._scroll_x += self._move_x
        self._scroll_y += self._move_y
        if _ruby_truthy(self._scroll_x / 100 >= self.bitmap().width() * self._zoom_x or self._scroll_x / 100 <= -self.bitmap().width() * self._zoom_x):
            self._scroll_x = 0
        if _ruby_truthy(self._scroll_y / 100 >= self.bitmap().height() * self._zoom_y or self._scroll_y / 100 <= -self.bitmap().height() * self._zoom_y):
            self._scroll_y = 0

    def update_color(self):
        if _ruby_truthy(g.sv_camera.color_set()[self._index] != None):
            self.color_set()
        if _ruby_truthy(self._color_data == None):
            return
        self._color_data[4] -= 1
        if _ruby_truthy(self._color_data[4] == 0 and self._color_data[5] != 0):
            _aset(self._color_data, 4, self._color_data[5])
            _aset(self._color_data, 5, 0)
            _aset(self._color_data, 6, Array([0, 0, 0, 0]))
        elif _ruby_truthy(self._color_data[4] == 0):
            self._remain_color_data = self._color_data
            return None
        elif True:
            pass
        for i in range(0, 3 + 1):
            _aset(self._color_data, i, (self._color_data[i] * (self._color_data[4] - 1) + self._color_data[6][i]) / self._color_data[4])
        return self.color().set(self._color_data[0], self._color_data[1], self._color_data[2], self._color_data[3])

    def update_position(self):
        self.ox = g.sv_camera.x() + self._base_x - self._scroll_x / 100
        self.oy = g.sv_camera.y() + self._base_y - self._scroll_y / 100
        if _ruby_truthy(self._shake_on):
            self.ox -= g.sv_camera.sx() / 100
        if _ruby_truthy(self._shake_on):
            self.oy -= g.sv_camera.sy() / 100
        self.zoom_x = self._zoom_x * g.sv_camera.zoom()
        self.zoom_y = self._zoom_y * g.sv_camera.zoom()
        self.ox *= g.sv_camera.zoom()
        self.oy *= g.sv_camera.zoom()
        self.z = self._index * 10

    def update_back_adjust(self):
        if _ruby_truthy(self._scroll_x == 0):
            _aset(self._active_data[9][0], 0, 0)
        if _ruby_truthy(self._scroll_y == 0):
            _aset(self._active_data[9][0], 1, 0)
        if _ruby_truthy(self._scroll_x == 0):
            self._active_data[9][1][0] -= self._active_data[9][2][0]
        if _ruby_truthy(self._scroll_y == 0):
            self._active_data[9][1][1] -= self._active_data[9][2][1]
        for i in range(0, len(self._bt_back)):
            self._bt_back[i].x = -self.ox() + self._active_data[9][i][0] * g.sv_camera.zoom()
            self._bt_back[i].y = -self.oy() + self._active_data[9][i][1] * g.sv_camera.zoom()
            self._bt_back[i].zoom_x = self.zoom_x()
            self._bt_back[i].zoom_y = self.zoom_y()
            self._bt_back[i].z = self.z() + 1
            if _ruby_truthy(self._color_data != None):
                self._bt_back[i].color().set(self._color_data[0], self._color_data[1], self._color_data[2], self._color_data[3])
        if _ruby_truthy(self._active_data[9][0][0] == 0 and self._active_data[9][0][1] == 0):
            self.back_data_scroll_on()
        if not _ruby_truthy(self._active_data[9][1][0] == 0 and self._active_data[9][1][1] == 0):
            return
        self.bt_back_dispose()
        self.create_back(self._active_data[5])
        _aset(self._active_data[9], 0, False)
        if _ruby_truthy(self._remain and len(self._back_data) != 1):
            self.next_back_data()
        self._remain = False

    def color_set(self):
        set = g.sv_camera.color_set()[self._index]
        _aset(g.sv_camera.color_set(), self._index, None)
        if _ruby_truthy(set[4] == 0):
            _aset(set, 4, 1)
        if _ruby_truthy(self._remain_color_data == None):
            self._remain_color_data = Array([0, 0, 0, 0])
        self._color_data = self._remain_color_data
        _aset(self._color_data, 4, set[4])
        _aset(self._color_data, 5, set[5])
        return _aset(self._color_data, 6, set)

    def bt_back_dispose(self):
        if _ruby_truthy(self._bt_back != None):
            for i in range(0, len(self._bt_back)):
                self._bt_back[i].dispose()
        self._bt_back = None

    def dispose(self):
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
        self.bt_back_dispose()
        return super().dispose()
Sprite_Battle_Back = _reopen_class(Sprite_Battle_Back, _base_Sprite_Battle_Back)
_base_Battle_Camera = globals().get('Battle_Camera', RubyObject)

class Battle_Camera(_base_Battle_Camera):
    attr_reader('sx')
    attr_reader('sy')
    attr_reader('max_top')
    attr_reader('max_bottom')
    attr_reader('max_left')
    attr_reader('max_right')
    attr_accessor('switches')
    attr_accessor('color_set')
    attr_accessor('wait')
    attr_accessor('win_wait')
    attr_accessor('mirror')
    attr_accessor('program_scroll')
    attr_accessor('program_picture')
    attr_accessor('event')

    def __init__(self):
        self._switches = Array([])
        self._max_data = Array([])
        self._color_set = Array([])
        self._wait = 0
        self._win_wait = False
        self._mirror = False
        self._event = False
        self.setup()

    def x(self):
        return self._x / 100

    def y(self):
        return self._y / 100

    def zoom(self):
        return self._zoom * 0.001

    def convert(self):
        return self._zoom

    def setup(self):
        self._x = 0
        self._y = 0
        self._sx = 0
        self._sy = 0
        self._zoom = 1000
        self._time = 0
        self._shake_time = 0
        return self.program_setup()

    def reset(self):
        self._switches = Array([])
        self._max_data = Array([])
        self._color_set = Array([])
        self._wait = 0
        self._win_wait = False
        self._mirror = False
        return self.program_setup(False)

    def program_setup(self, check=True):
        self._played_program = Array([])
        self._program_switch = Array([])
        self._program_sound = Array([])
        self._program_scroll = Array([])
        self._program_se = Array([])
        self._program_shake = Array([])
        self._program_color = Array([])
        self._program_picture = Array([])
        self._program_base = N03.BATTLE_PROGRAM.values().dup()
        if _ruby_truthy(check):
            return self.program_check()

    def program_check(self):
        for data in self._program_base:
            if _ruby_truthy(self.program_start_is(data) and (not self._played_program.include_is(data))):
                self._played_program.push(data.dup())
                if _ruby_truthy(data[0] == RubyString('scroll')):
                    self._program_scroll.push(data.dup())
                if _ruby_truthy(data[0] == RubyString('kpic')):
                    self._program_picture.push(data.dup())
                if _ruby_truthy(data[0] == RubyString('sound')):
                    self.start_sound(data.dup())
                if _ruby_truthy(data[0] == RubyString('switch')):
                    self.start_program_switch(data.dup())
                if _ruby_truthy(data[0] == RubyString('keep_se')):
                    self.start_program_se(data.dup())
                if _ruby_truthy(data[0] == RubyString('keep_sk')):
                    self.start_program_shake(data.dup())
                if _ruby_truthy(data[0] == RubyString('keep_c')):
                    self.start_program_color(data.dup())
            else:
                if _ruby_truthy(not self.program_start_is(data)):
                    self._played_program.delete(data)
                if _ruby_truthy(data[0] == RubyString('scroll')):
                    self._program_scroll.delete(data)
                if _ruby_truthy(data[0] == RubyString('kpic')):
                    self._program_picture.delete(data)
                if _ruby_truthy(data[0] == RubyString('switch')):
                    self._program_switch.delete(data)
                if _ruby_truthy(data[0] == RubyString('sound')):
                    self._program_sound.delete(data)
                if _ruby_truthy(data[0] == RubyString('keep_se')):
                    self._program_se.delete(data)
                if _ruby_truthy(data[0] == RubyString('keep_sk')):
                    self._program_shake.delete(data)
                if _ruby_truthy(data[0] == RubyString('keep_c')):
                    self._program_color.delete(data)

    def program_start_is(self, data):
        start = False
        if _ruby_truthy(g.game_switches[abs(data[1])] and data[1] > 0):
            start = True
        if _ruby_truthy(self._switches[abs(data[1])] and data[1] < 0):
            start = True
        return start

    def start_program_switch(self, data):
        _aset(data, 4, data[4] + rand(data[5] + 1))
        if _ruby_truthy(data[4] <= 0):
            _aset(data, 4, 1)
        return self._program_switch.push(data)

    def update_program_switch(self):
        for data in self._program_switch:
            data[4] -= 1
            if _ruby_truthy(data[1] > 0 and (not g.game_switches[data[1]])):
                continue
            if _ruby_truthy(data[1] < 0 and (not self._switches[abs(data[1])])):
                continue
            if _ruby_truthy(data[4] != 0):
                continue
            for id in data[2]:
                if _ruby_truthy(id > 0):
                    _aset(g.game_switches, id, True)
                if _ruby_truthy(id < 0):
                    _aset(self._switches, abs(id), True)
            for id in data[3]:
                if _ruby_truthy(id > 0):
                    _aset(g.game_switches, id, False)
                if _ruby_truthy(id < 0):
                    _aset(self._switches, abs(id), False)
            self._program_switch.delete(data)
            self.program_check()

    def start_sound(self, data):
        self._program_sound.push(data)
        name = data[5]
        if data[2] == RubyString('se'):
            return Audio.se_play(RubyString('Audio/SE/') + name, data[4], data[3])
        elif data[2] == RubyString('bgm'):
            if _ruby_truthy(data[5] == RubyString('')):
                name = RPG.BGM.last().name()
            return Audio.bgm_play(RubyString('Audio/BGM/') + name, data[4], data[3])
        elif data[2] == RubyString('bgs'):
            if _ruby_truthy(data[5] == RubyString('')):
                name = RPG.BGS.last().name()
            return Audio.bgs_play(RubyString('Audio/BGS/') + name, data[4], data[3])

    def start_program_se(self, data):
        _aset(data, 3, Array([data[2], data[3]]))
        _aset(data, 2, data[3][0] + rand(data[3][1] + 1))
        self._program_se.push(data)
        if _ruby_truthy(data[6]):
            return Audio.se_play(RubyString('Audio/SE/') + data[7], data[5], data[4])

    def update_program_se(self):
        for data in self._program_se:
            data[2] -= 1
            if _ruby_truthy(data[1] > 0 and (not g.game_switches[data[1]])):
                continue
            if _ruby_truthy(data[1] < 0 and (not self._switches[abs(data[1])])):
                continue
            if _ruby_truthy(data[2] != 0):
                continue
            Audio.se_play(RubyString('Audio/SE/') + data[7], data[5], data[4])
            _aset(data, 2, data[3][0] + rand(data[3][1] + 1))

    def start_program_shake(self, data):
        _aset(data, 3, Array([data[2], data[3]]))
        _aset(data, 2, data[3][0] + rand(data[3][1] + 1))
        self._program_shake.push(data)
        if _ruby_truthy(data[7]):
            return self.shake(data[4], data[5], data[6])

    def update_program_shake(self):
        for data in self._program_shake:
            data[2] -= 1
            if _ruby_truthy(data[1] > 0 and (not g.game_switches[data[1]])):
                continue
            if _ruby_truthy(data[1] < 0 and (not self._switches[abs(data[1])])):
                continue
            if _ruby_truthy(data[2] != 0):
                continue
            self.shake(data[4], data[5], data[6])
            _aset(data, 2, data[3][0] + rand(data[3][1] + 1))

    def start_program_color(self, data):
        _aset(data, 3, Array([data[2], data[3]]))
        _aset(data, 2, data[3][0] + rand(data[3][1] + 1))
        if _ruby_truthy(data[4] == 0 or data[4] == 4):
            _aset(data, 7, True)
        if data[4] == 1:
            _aset(data, 4, g.game_troop.members())
        elif data[4] == 2:
            _aset(data, 4, g.game_party.battle_members())
        elif data[4] == 3 or data[4] == 4:
            _aset(data, 4, g.game_troop.members() + g.game_party.battle_members())
        else:
            _aset(data, 4, Array([]))
        self._program_color.push(data)
        if _ruby_truthy(not data[6]):
            return
        if _ruby_truthy(data[4] != Array([])):
            for target in data[4]:
                target.sv().color_set = data[5]
        if _ruby_truthy(data[7]):
            _aset(self._color_set, 1, data[5])
        if _ruby_truthy(data[7]):
            return _aset(self._color_set, 2, data[5])

    def update_program_color(self):
        for data in self._program_color:
            data[2] -= 1
            if _ruby_truthy(data[1] > 0 and (not g.game_switches[data[1]])):
                continue
            if _ruby_truthy(data[1] < 0 and (not self._switches[abs(data[1])])):
                continue
            if _ruby_truthy(data[2] != 0):
                continue
            if _ruby_truthy(data[4] != Array([])):
                for target in data[4]:
                    target.sv().color_set = data[5]
            if _ruby_truthy(data[7]):
                _aset(self._color_set, 1, data[5])
            if _ruby_truthy(data[7]):
                _aset(self._color_set, 2, data[5])
            _aset(data, 2, data[3][0] + rand(data[3][1] + 1))

    def perform_transition(self, data):
        return Graphics.transition(data[2], RubyString('Graphics/Pictures/') + data[3], data[1])

    def setting(self, index, data):
        _aset(self._max_data, index - 1, data)
        if _ruby_truthy(index != 2):
            return
        self.setup()
        self._center_x = (Graphics.width() / 2 + N03.CAMERA_POSITION[0]) * 100
        self._center_y = (Graphics.height() / 2 + N03.CAMERA_POSITION[1]) * 100
        self._max_top = Array([self._max_data[0][5], self._max_data[1][5]]).min() * -1
        self._max_bottom = Array([self._max_data[0][1], self._max_data[1][1]]).min() + self._max_top
        self._max_left = Array([self._max_data[0][4], self._max_data[1][4]]).min() * -1
        self._max_right = Array([self._max_data[0][3], self._max_data[1][3]]).min() + self._max_left
        if _ruby_truthy(not self._max_data[1][6]):
            exist_data = self._max_data[0]
        if _ruby_truthy(not self._max_data[0][6]):
            exist_data = self._max_data[1]
        if _ruby_truthy(exist_data != None):
            self._max_top = exist_data[5] * -1
        if _ruby_truthy(exist_data != None):
            self._max_bottom = exist_data[1] + self._max_top
        if _ruby_truthy(exist_data != None):
            self._max_left = exist_data[4] * -1
        if _ruby_truthy(exist_data != None):
            self._max_right = exist_data[3] + self._max_left
        if _ruby_truthy(not self._max_data[1][6] and (not self._max_data[0][6])):
            self._max_top = self._max_bottom = self._max_left = self._max_right = 0
        self._max_width = self._max_right - self._max_left + Graphics.width()
        self._max_height = self._max_bottom - self._max_top + Graphics.height()
        max_zoom_x = 100 * Graphics.width() / self._max_width
        max_zoom_y = 100 * Graphics.height() / self._max_height
        self._max_zoom_out = Array([max_zoom_x, max_zoom_y]).max()

    def move(self, target_x, target_y, zoom, time, screen=True):
        self._target_zoom = Array([zoom * 0.01, self._max_zoom_out * 0.01]).max()
        if _ruby_truthy(screen and self._mirror):
            target_x *= -1
        if _ruby_truthy(screen and self._target_zoom != 1):
            target_x = target_x + self._center_x
            target_y = target_y + self._center_y
        adjust_x = self._center_x * (self._target_zoom - 1) / (self._target_zoom ** 2 - self._target_zoom)
        adjust_y = self._center_y * (self._target_zoom - 1) / (self._target_zoom ** 2 - self._target_zoom)
        if _ruby_truthy(adjust_x.nan_is()):
            adjust_x = 0
        if _ruby_truthy(adjust_y.nan_is()):
            adjust_y = 0
        if _ruby_truthy(not screen and adjust_x == 0):
            adjust_x = self._center_x
        if _ruby_truthy(not screen and adjust_y == 0):
            adjust_y = self._center_y
        self._target_x = target_x - int(adjust_x)
        self._target_y = target_y - int(adjust_y)
        self._target_zoom = int(self._target_zoom * 1000)
        self._zoom = int(self._zoom)
        self.limit_test()
        if _ruby_truthy(time != 0):
            return abs(time)
        self._time = 1
        return self.update()

    def limit_test(self):
        new_width = self._max_width * self._target_zoom / 1000
        new_height = self._max_height * self._target_zoom / 1000
        new_max_right = self._max_right - (self._max_width - new_width)
        new_max_bottom = self._max_bottom - (self._max_height - new_height)
        if _ruby_truthy(self._target_x < self._max_left * 100):
            self._target_x = self._max_left * 100
        if _ruby_truthy(self._target_x > new_max_right * 100):
            self._target_x = new_max_right * 100
        if _ruby_truthy(self._target_y < self._max_top * 100):
            self._target_y = self._max_top * 100
        if _ruby_truthy(self._target_y > new_max_bottom * 100):
            self._target_y = new_max_bottom * 100

    def shake(self, power, speed, time):
        self._shake_x = power[0] * 100
        self._shake_y = power[1] * 100
        self._power_time_base = self._power_time = speed
        self._shake_time = time
        return self.update_shake()

    def update_shake(self):
        self._sx = (self._sx * (self._power_time - 1) + self._shake_x) / self._power_time
        self._sy = (self._sy * (self._power_time - 1) + self._shake_y) / self._power_time
        self._power_time -= 1
        self._shake_time -= 1
        if _ruby_truthy(self._shake_time == 0):
            return 0
        if _ruby_truthy(self._power_time != 0):
            return
        self._power_time = self._power_time_base
        self._shake_x = self._shake_x * -4 / 5
        self._shake_y = self._shake_y * -4 / 5

    def update(self):
        if _ruby_truthy(self._shake_time != 0):
            self.update_shake()
        self.update_program()
        if _ruby_truthy(self._time == 0):
            return
        self._x = (self._x * (self._time - 1) + self._target_x) / self._time
        self._y = (self._y * (self._time - 1) + self._target_y) / self._time
        self._zoom = (self._zoom * (self._time - 1) + self._target_zoom) / self._time
        self._time -= 1

    def update_program(self):
        if _ruby_truthy(self._program_switch != Array([])):
            self.update_program_switch()
        if _ruby_truthy(self._program_se != Array([])):
            self.update_program_se()
        if _ruby_truthy(self._program_shake != Array([])):
            self.update_program_shake()
        if _ruby_truthy(self._program_color != Array([])):
            return self.update_program_color()
Battle_Camera = _reopen_class(Battle_Camera, _base_Battle_Camera)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    update_basic_scene_battle_n03 = locals().get('update_basic') or getattr(_base_Scene_Battle, 'update_basic', None)

    def update_basic(self):
        self.update_basic_scene_battle_n03()
        g.sv_camera.update()
        if _ruby_truthy(g.sv_camera.win_wait()):
            g.sv_camera.wait = N03.TURN_END_WAIT + 1
        return self.camera_wait()

    def camera_wait(self):
        if _ruby_truthy(g.sv_camera.event()):
            self.process_event()
        if _ruby_truthy(g.sv_camera.event()):
            g.sv_camera.event = False
        while _ruby_truthy(g.sv_camera.wait() != 0):
            Graphics.update()
            Input.update()
            self.update_all_windows()
            g.game_timer.update()
            g.game_troop.update()
            g.sv_camera.update()
            self._spriteset.update()
            self.update_info_viewport()
            self.update_message_open()
            if _ruby_truthy(g.sv_camera.wait() > 0):
                g.sv_camera.wait -= 1
            if _ruby_truthy(g.sv_camera.wait() == 0 and self._spriteset.effect_is()):
                g.sv_camera.wait = 1
            if _ruby_truthy(g.sv_camera.win_wait() and g.sv_camera.wait() == 0):
                BattleManager.victory()

    def set_camera_wait(self, time):
        g.sv_camera.wait = time
        return self.camera_wait()

    def wait_for_effect(self):
        pass
    turn_start_scene_battle_n03 = locals().get('turn_start') or getattr(_base_Scene_Battle, 'turn_start', None)

    def turn_start(self):
        self.turn_start_scene_battle_n03()
        return N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始後')].dup())
    turn_end_scene_battle_n03 = locals().get('turn_end') or getattr(_base_Scene_Battle, 'turn_end', None)

    def turn_end(self):
        self.turn_end_scene_battle_n03()
        for member in g.game_troop.members() + g.game_party.members():
            N03.set_damage(member, member.sv().result_damage()[0], member.sv().result_damage()[1])
            member.sv().result_damage = Array([0, 0])
            if _ruby_truthy(member.result().hp_damage() != 0 or member.result().mp_damage() != 0):
                self._spriteset.set_damage_pop(member)
        self.set_camera_wait(N03.TURN_END_WAIT)
        if _ruby_truthy(g.game_party.inputable_is()):
            N03.camera(None, N03.BATTLE_CAMERA[RubyString('ターン開始前')].dup())
        return self._log_window.clear()

    def use_item(self):
        item = self._subject.current_action().item()
        self.display_item(item)
        self._subject.use_item(item)
        self.refresh_status()
        self._targets = self._subject.current_action().make_targets().compact()
        if _ruby_truthy(len(self._targets) == 0):
            self._targets = Array([self._subject])
        self.set_substitute(item)
        for time in _RGSS.times(item.repeats()):
            self.play_sideview(self._targets, item)
        self.end_reaction(item)
        return self.display_end_item()

    def display_item(self, item):
        if _ruby_truthy(N03.BATTLE_LOG):
            return self._log_window.display_use_item(self._subject, item)
        self._log_window.off()
        _aset(g.game_switches, 156, True)
        if not _ruby_truthy(N03.NO_DISPLAY_SKILL_ID.include_is(item.id()) and isinstance(item, RPG.Skill)):
            self._skill_name_window = Window_Skill_name(item.name())

    def display_end_item(self):
        if _ruby_truthy(self._skill_name_window != None):
            self._skill_name_window.dispose()
        self._skill_name_window = None
        if _ruby_truthy(self._subject.sv().derivation_skill_id() == 0):
            self.set_camera_wait(N03.ACTION_END_WAIT)
        if _ruby_truthy(N03.BATTLE_LOG):
            self._log_window.clear()
        return _aset(g.game_switches, 156, False)

    def end_reaction(self, item):
        if _ruby_truthy(self._substitute != None):
            self.end_substitute()
        if _ruby_truthy(self._reflection_data != None):
            self.set_reflection(item)
        if _ruby_truthy(self._counter_attacker != None):
            return self.set_counter_attack()

    def invoke_counter_attack(self, target, item):
        if _ruby_truthy(self._subject.sv().counter_id() != 0):
            return
        if _ruby_truthy(self._counter_attacker == None):
            self._counter_attacker = Array([])
        if _ruby_truthy(not target.movable_is()):
            return self.apply_item_effects(self.apply_substitute(target, item), item)
        if _ruby_truthy(N03.BATTLE_LOG):
            self._log_window.add_text(sprintf(Vocab.CounterAttack, target.name()))
        target.sv().counter_id = target.sv().counter_skill_id()
        return self._counter_attacker.push(target)

    def invoke_magic_reflection(self, target, item):
        if _ruby_truthy(self._subject.sv().reflection_id() != 0):
            return
        if _ruby_truthy(N03.BATTLE_LOG):
            self._log_window.add_text(sprintf(Vocab.MagicReflection, target.name()))
        target.sv().reflection_id = target.sv().reflection_anime_id()

    def apply_substitute(self, target, item):
        if _ruby_truthy(self._substitute == None):
            return target
        if _ruby_truthy(not self.check_substitute(target, item)):
            return target
        return self._substitute

    def set_substitute(self, item):
        self._substitute = N03.get_enemy_unit(self._subject).substitute_battler()
        if _ruby_truthy(self._substitute == None):
            return
        s_targets = Array([])
        for i in range(0, len(self._targets)):
            if _ruby_truthy(self._targets[i] == self._substitute):
                continue
            if _ruby_truthy(not self.check_substitute(self._targets[i], item)):
                continue
            self._log_window.add_text(sprintf(Vocab.Substitute, self._substitute.name(), self._targets[i].name()))
            self._targets[i].sv().start_action(self._targets[i].sv().substitute_receiver_start_action())
            s_targets.push(self._targets[i])
            _aset(self._targets, i, self._substitute)
        if _ruby_truthy(s_targets == Array([])):
            return None
        self._substitute.sv().set_target(s_targets)
        return self._substitute.sv().start_action(self._substitute.sv().substitute_start_action())

    def end_substitute(self):
        for member in self._substitute.sv().target_battler():
            member.sv().start_action(member.sv().substitute_receiver_end_action())
        self._substitute.sv().start_action(self._substitute.sv().substitute_end_action())
        self._substitute = None

    def set_counter_attack(self):
        pre_subject = self._subject
        for attacker in self._counter_attacker:
            self._subject = attacker
            item = g.data_skills[attacker.sv().counter_skill_id()]
            self.play_sideview(Array([pre_subject]), item)
        for attacker in self._counter_attacker:
            attacker.sv().counter_id = 0
        self._subject = pre_subject
        self._counter_attacker = None

    def set_reflection(self, item):
        self._log_window.back_to(1)
        for data in self._reflection_data:
            self._subject.sv().damage_action(self._subject, item)
            N03.set_damage_anime_data(Array([self._subject]), self._subject, data)
            self.apply_item_effects(self._subject, item)
            self._spriteset.set_damage_pop(self._subject)
        self.set_camera_wait(N03.get_anime_time(self._reflection_data[0][0]))
        self._reflection_data = None

    def play_sideview(self, targets, item):
        self._subject.sv().set_target(targets)
        if _ruby_truthy(self._subject.sv().attack_action(item) == None):
            return
        if _ruby_truthy(not self._subject.movable_is()):
            return
        if _ruby_truthy((item.scope() != 9 and item.scope() != 10) and (not N03.targets_alive_is(targets))):
            return
        self._subject.sv().start_action(self._subject.sv().attack_action(item))
        if _ruby_truthy(self._subject.flash_flg()):
            self._subject.sv().unshift_action(self._subject.sv().flash_action())
        self._subject.sv().active = True
        self._subject.sv().command_action = False

        def _block_1134():
            self.update_basic()
            data = self._subject.sv().play_data()
            if _ruby_truthy(data[0] == RubyString('second_targets_set')):
                self._targets = N03.s_targets(self._subject)
            if _ruby_truthy(data[0] == RubyString('targets_set')):
                N03.targets_set(self._subject)
            if _ruby_truthy(data[0] == RubyString('no_collapse') and (not N03.dead_attack_is(self._subject, item))):
                self._immortal = N03.immortaling()
            if _ruby_truthy(data[0] == RubyString('collapse')):
                self._immortal = N03.unimmortaling()
            if _ruby_truthy(self._subject.sv().m_a_data() != Array([])):
                raise NextFromBlock()
            if _ruby_truthy(self._subject.sv().set_damage()):
                self.set_damage(item)
            if _ruby_truthy(self._subject.sv().derivation_skill_id() != 0):
                raise BreakFromBlock()
            if _ruby_truthy(self._subject.sv().action_end() or self._subject.hidden_is()):
                raise BreakFromBlock()
        loop(_block_1134)
        if _ruby_truthy(self._immortal):
            self._immortal = N03.unimmortaling()

    def set_damage(self, item):
        targets = self._targets
        if _ruby_truthy(len(self._subject.sv().individual_targets()) != 0):
            targets = Array([self._subject.sv().individual_targets()[0]])
        for target in targets:
            self.damage_anime(targets.dup(), target, item)
        self._subject.sv().damage = False
        self._subject.sv().damage_anime_data = Array([])

    def damage_anime(self, targets, target, item):
        if _ruby_truthy(self._log_window.line_number() == 5):
            self._log_window.back_to(1)
        if _ruby_truthy((item.scope() != 9 and item.scope() != 10) and target.dead_is()):
            return
        self._miss = False
        self.invoke_item(target, item)
        if _ruby_truthy(target.result().missed()):
            target.sv().miss_action(self._subject, item)
            return True
        elif _ruby_truthy(target.result().evaded() or target.sv().counter_id() != 0):
            target.sv().evasion_action(self._subject, item)
            return True
        elif _ruby_truthy(target.sv().reflection_id() != 0):
            N03.set_damage_anime_data(targets, target, Array([target.sv().reflection_id(), False, False, True]))
            target.sv().reflection_id = 0
            if _ruby_truthy(self._reflection_data == None):
                self._reflection_data = Array([])
            return self._reflection_data.push(Array([N03.get_attack_anime_id(-3, self._subject), False, False, True]))
        elif True:
            pass
        target.sv().damage_action(self._subject, item)
        if _ruby_truthy(target != self._subject):
            N03.set_damage(self._subject, -target.result().hp_drain(), -target.result().mp_drain())
        self._spriteset.set_damage_pop(target)
        if _ruby_truthy(target != self._subject and self._subject.result().hp_damage() != 0 or self._subject.result().mp_damage() != 0):
            self._spriteset.set_damage_pop(self._subject)
        if _ruby_truthy(self._subject.sv().damage_anime_data() != Array([])):
            return N03.set_damage_anime_data(targets, target, self._subject.sv().damage_anime_data())

    def set_move_anime(self, item):
        for data in self._subject.sv().m_a_data():
            self._subject.sv().damage_anime_data = data[4]
            hit_targets = Array([])
            for target in data[1]:
                if _ruby_truthy(data[0]):
                    self.damage_anime(data[1], target, item)
                if _ruby_truthy(not self._miss):
                    hit_targets.push(target)
            if _ruby_truthy(not data[3]):
                self._miss = False
            self._spriteset.set_hit_animation(self._subject, data[2], hit_targets, self._miss)
        self._subject.sv().damage = False
        self._subject.sv().m_a_data = Array([])
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):

    @_classmethod
    def create_game_objects(self):
        g.game_temp = Game_Temp()
        g.game_system = Game_System()
        g.game_timer = Game_Timer()
        g.game_message = Game_Message()
        g.game_switches = Game_Switches()
        g.game_variables = Game_Variables()
        g.game_self_switches = Game_SelfSwitches()
        g.game_actors = Game_Actors()
        g.game_party = Game_Party()
        g.game_troop = Game_Troop()
        g.game_map = Game_Map()
        g.game_player = Game_Player()
        g.sv_camera = Battle_Camera()
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def on_encounter(self):
        self._preemptive = rand < self.rate_preemptive()
        self._surprise = rand < self.rate_surprise() and (not self._preemptive)
        if _ruby_truthy(N03.BACK_ATTACK):
            g.sv_camera.mirror = self._surprise

    @_classmethod
    def process_victory(self):
        g.sv_camera.win_wait = True

    @_classmethod
    def victory(self):
        g.sv_camera.win_wait = False
        N03.camera(None, N03.BATTLE_CAMERA[RubyString('戦闘終了時')].dup())
        for member in g.game_party.members():
            if _ruby_truthy(member.movable_is()):
                member.sv().start_action(member.sv().win())
        self.play_battle_end_me()
        self.replay_bgm_and_bgs()
        g.game_message.add(sprintf(Vocab.Victory, g.game_party.name()))
        self.display_exp()
        self.gain_gold()
        self.gain_drop_items()
        self.gain_exp()
        SceneManager.return_()
        self.battle_end(0)
        return True

    @_classmethod
    def process_escape(self):
        g.game_message.add(sprintf(Vocab.EscapeStart, g.game_party.name()))
        success = True if _ruby_truthy(self._preemptive) else rand < self._escape_ratio
        Sound.play_escape()
        if _ruby_truthy(success):
            self.process_abort()
            for member in g.game_party.members():
                if _ruby_truthy(member.movable_is()):
                    member.sv().start_action(member.sv().escape())
        else:
            self._escape_ratio += 0.1
            g.game_message.add(RubyString('\\.') + Vocab.EscapeFailure)
            g.game_party.clear_actions()
            for member in g.game_party.members():
                if _ruby_truthy(member.movable_is()):
                    member.sv().start_action(member.sv().escape_ng())
        self.wait_for_message()
        return success

    @_classmethod
    def next_command(self):
        while not _ruby_truthy(self.actor().inputable_is()):
            if _ruby_truthy(not self.actor() or not self.actor().next_command()):
                g.game_party.battle_members()[self._actor_index].sv().command_action = True
                self._actor_index += 1
                if _ruby_truthy(self._actor_index >= len(g.game_party.members())):
                    for member in g.game_party.battle_members().reverse():
                        if _ruby_truthy(member.inputable_is()):
                            break
                    return False
        if _ruby_truthy(self.actor() != None and self.actor().inputable_is()):
            self.actor().sv().start_action(self.actor().sv().command_b())
        if _ruby_truthy(self.pre_actor()):
            if _ruby_truthy(self.pre_actor() != None and self.pre_actor().inputable_is()):
                self.pre_actor().sv().start_action(self.pre_actor().sv().command_a())
        return True

    @_classmethod
    def prior_command(self):
        while not _ruby_truthy(self.actor().inputable_is()):
            if _ruby_truthy(not self.actor() or not self.actor().prior_command()):
                g.game_party.battle_members()[self._actor_index].sv().command_action = False
                self._actor_index -= 1
                if _ruby_truthy(self._actor_index < 0):
                    for member in g.game_party.battle_members():
                        if _ruby_truthy(member.inputable_is()):
                            break
                    return False
        if _ruby_truthy(self.actor().inputable_is()):
            self.actor().make_actions()
        if _ruby_truthy(self.actor().inputable_is()):
            self.actor().sv().start_action(self.actor().sv().command_b())
        if _ruby_truthy(self.after_actor() != None and self.after_actor().inputable_is()):
            self.after_actor().sv().start_action(self.after_actor().sv().command_a())
        return True

    @_classmethod
    def pre_actor(self):
        if _ruby_truthy(self._actor_index == 0):
            return
        return g.game_party.members()[self._actor_index - 1]

    @_classmethod
    def after_actor(self):
        return g.game_party.members()[self._actor_index + 1]

    @_classmethod
    def unshift_action_battlers(self, battler):
        return self._action_battlers.unshift(battler)
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    attr_reader('sv')
    attr_accessor('flash_flg')
    initialize_game_battler_n03 = locals().get('__init__') or getattr(_base_Game_Battler, '__init__', None)

    def __init__(self):
        self.initialize_game_battler_n03()
        self._sv = SideView(self)
    remove_current_action_game_battler_n03 = locals().get('remove_current_action') or getattr(_base_Game_Battler, 'remove_current_action', None)

    def remove_current_action(self):
        if _ruby_truthy(self._sv.derivation_skill_id() != 0):
            return 0
        return self.remove_current_action_game_battler_n03()
    on_turn_end_game_battler_n03 = locals().get('on_turn_end') or getattr(_base_Game_Battler, 'on_turn_end', None)

    def on_turn_end(self):
        self.on_turn_end_game_battler_n03()
        self._sv.add_state = Array([])
        self._sv.result_damage = Array([self._result.hp_damage(), self._result.mp_damage()])

    def comparison_parameter(self, data):
        if _ruby_truthy(data[0][0] == 0):
            return True
        kind = data[0]
        num = data[1]
        select = data[2]
        if kind == 1:
            par = self.level()
        elif kind == 2:
            par = self.mhp()
        elif kind == 3:
            par = self.mmp()
        elif kind == 4:
            par = self.hp()
        elif kind == 5:
            par = self.mp()
        elif kind == 6:
            par = self.tp()
        elif kind == 7:
            par = self.atk()
        elif kind == 8:
            par = self.def_()
        elif kind == 9:
            par = self.mat()
        elif kind == 10:
            par = self.mdf()
        elif kind == 11:
            par = self.agi()
        elif kind == 12:
            par = self.luk()
        if _ruby_truthy(num < 0):
            if kind == 4:
                num = self.mhp() * num / 100
            elif kind == 5:
                num = self.mmp() * num / 100
            elif kind == 6:
                num = self.max_tp() * num / 100
            num = abs(num)
        if select == 0:
            return par == num
        elif select == 1:
            return par < num
        elif select == 2:
            return par > num

    def comparison_equip(self, data):
        kind = data[0]
        if _ruby_truthy(kind == 0):
            items = self.weapons()
        if _ruby_truthy(kind == 1):
            items = self.armors()
        for item in items:
            for id in data[1]:
                if _ruby_truthy((id > 0 and isinstance(item, RPG.Weapon)) and item == g.data_weapons[abs(id)]):
                    return True
                if _ruby_truthy((id > 0 and isinstance(item, RPG.Armor)) and item == g.data_armors[abs(id)]):
                    return True
                if _ruby_truthy((id < 0 and isinstance(item, RPG.Weapon)) and item.wtype_id() == abs(id)):
                    return True
                if _ruby_truthy((id < 0 and isinstance(item, RPG.Armor)) and item.stype_id() == abs(id)):
                    return True
        return False
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    attr_reader('actor_id')

    def id(self):
        return self._actor_id

    def use_sprite_is(self):
        return True

    def perform_damage_effect(self):
        if _ruby_truthy(not N03.ACTOR_DAMAGE):
            return
        g.game_troop.screen().start_shake(5, 5, 10)
        self._sprite_effect_type = 'blink'
        return Sound.play_actor_damage()
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):
    attr_reader('enemy_id')

    def id(self):
        return self._enemy_id

    def level(self):
        return self._sv.level()

    def perform_damage_effect(self):
        if _ruby_truthy(not N03.ENEMY_DAMAGE):
            return
        self._sprite_effect_type = 'blink'
        return Sound.play_enemy_damage()

    def weapons(self):
        weapon1 = g.data_weapons[self._sv.enemy_weapon1_id()]
        weapon2 = g.data_weapons[self._sv.enemy_weapon2_id()]
        return Array([weapon1, weapon2])

    def armors(self):
        return Array([g.data_armors[self._sv.enemy_shield_id()]])

    def dual_wield_is(self):
        return g.data_weapons[self._sv.enemy_weapon2_id()] != None

    def graphics_change(self, battler_name):
        self._battler_name = battler_name

    def atk_animation_id1(self):
        if _ruby_truthy(self.weapons()[0]):
            return self.weapons()[0].animation_id()
        return 0 if _ruby_truthy(self.weapons()[1]) else 1

    def atk_animation_id2(self):
        return self.weapons()[1].animation_id() if _ruby_truthy(self.weapons()[1]) else 0
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):

    def update_animation_position_horming(self):
        if _ruby_truthy(self._action_end_cancel):
            return
        if _ruby_truthy(self._horming):
            self.ani_ox_set()
        camera_zoom = g.sv_camera.zoom()
        if _ruby_truthy(self._move_anime):
            camera_zoom = 1
        kind = 1
        if _ruby_truthy(self._ani_mirror and (not self._anime_no_mirror)):
            kind = -1
        cell_data = self._animation.frames()[self._animation.frame_max() - (self._ani_duration + self._ani_rate - 1) / self._ani_rate].cell_data()
        for i in range(0, 15 + 1):
            if _ruby_truthy(self._ani_sprites[i] != None and cell_data[i, 1] != None):
                self._ani_sprites[i].x = (self._ani_ox + cell_data[i, 1] * kind - g.sv_camera.x()) * camera_zoom
            if _ruby_truthy(self._ani_sprites[i] != None and cell_data[i, 2] != None):
                self._ani_sprites[i].y = (self._ani_oy + cell_data[i, 2] - g.sv_camera.y()) * camera_zoom

    def ani_ox_set(self):
        if _ruby_truthy(not SceneManager.scene_is_is(Scene_Battle)):
            self._real_x = self.x()
            self._real_y = self.y()
        self._ani_ox = self._real_x - self.ox() + self.width() / 2
        self._ani_oy = self._real_y - self.oy() + self.height() / 2
        if _ruby_truthy(self._animation.position() == 0):
            self._ani_oy -= self.height() / 2
        if _ruby_truthy(self._animation.position() == 2):
            self._ani_oy += self.height() / 2
    update_animation_sprite_base_n03 = locals().get('update_animation') or getattr(_base_Sprite_Base, 'update_animation', None)

    def update_animation(self):
        if _ruby_truthy((self.animation_is() and SceneManager.scene_is_is(Scene_Battle)) and self._animation.position() != 3):
            self.update_animation_position_horming()
        return self.update_animation_sprite_base_n03()

    def set_animation_origin(self):
        if _ruby_truthy(self._animation.position() != 3):
            return self.ani_ox_set()
        if _ruby_truthy(self.viewport() == None):
            self._ani_ox = Graphics.width() / 2
            self._ani_oy = Graphics.height() / 2
        else:
            self._ani_ox = self.viewport().rect().width() / 2
            self._ani_oy = self.viewport().rect().height() / 2

    def animation_set_sprites(self, frame):
        camera_zoom = 1
        if _ruby_truthy((self._anime_camera_zoom and self._animation.position() != 3) and SceneManager.scene_is_is(Scene_Battle)):
            camera_zoom = g.sv_camera.zoom()
        camera_x = g.sv_camera.x()
        camera_y = g.sv_camera.y()
        if _ruby_truthy(self._animation.position() == 3 or not SceneManager.scene_is_is(Scene_Battle)):
            camera_x = camera_y = 0
        plus_z = 5
        if _ruby_truthy(self._animation.position() == 3):
            plus_z = 1000
        if _ruby_truthy(self._plus_z != None and self._plus_z == False):
            plus_z = -17
        if _ruby_truthy((self._plus_z != None and self._plus_z == False) and self._animation.position() == 3):
            plus_z = -self.z() + 10
        cell_data = frame.cell_data()

        def _block_1135(sprite, i):
            if not _ruby_truthy(sprite):
                raise NextFromBlock()
            pattern = cell_data[i, 0]
            if _ruby_truthy(not pattern or pattern < 0):
                sprite.visible = False
                raise NextFromBlock()
            sprite.bitmap = self._ani_bitmap1 if _ruby_truthy(pattern < 100) else self._ani_bitmap2
            sprite.visible = True
            sprite.src_rect().set(pattern % 5 * 192, pattern % 100 / 5 * 192, 192, 192)
            if _ruby_truthy(self._ani_mirror and (not self._anime_no_mirror)):
                sprite.x = (self._ani_ox - cell_data[i, 1] - camera_x) * camera_zoom
                sprite.y = (self._ani_oy + cell_data[i, 2] - camera_y) * camera_zoom
                sprite.angle = 360 - cell_data[i, 4]
                sprite.mirror = cell_data[i, 5] == 0
            else:
                sprite.x = (self._ani_ox + cell_data[i, 1] - camera_x) * camera_zoom
                sprite.y = (self._ani_oy + cell_data[i, 2] - camera_y) * camera_zoom
                sprite.angle = cell_data[i, 4]
                sprite.mirror = cell_data[i, 5] == 1
            sprite.z = self.z() + plus_z + i
            sprite.ox = 96
            sprite.oy = 96
            sprite.zoom_x = cell_data[i, 3] * camera_zoom / 100.0
            sprite.zoom_y = cell_data[i, 3] * camera_zoom / 100.0
            sprite.opacity = cell_data[i, 6] * self.opacity() / 255.0
            sprite.blend_type = cell_data[i, 7]
        return self._ani_sprites.each_with_index(_block_1135)

    def set(self, battler, horming, camera_zoom, no_mirror):
        self._battler = battler
        self._next = True
        self.bitmap = Bitmap(self._battler.sv().cw(), self._battler.sv().ch())
        self.ox = self.bitmap().width() / 2
        self.oy = self.bitmap().height()
        self._horming = horming
        self._anime_camera_zoom = camera_zoom
        self._anime_no_mirror = no_mirror
        return self._battler.sv().reset_anime_data()

    def set_position(self, z, zoom_x, zoom_y, real_x, real_y):
        self.z = z
        self.zoom_x = zoom_x
        self.zoom_y = zoom_y
        self._real_x = real_x
        self._real_y = real_y

    def other_process_timing(self, timing):
        se_flag = True
        if _ruby_truthy(self._se_flag != None):
            se_flag = self._se_flag
        return self._battler.sv().timing().push(Array([se_flag, timing.dup()]))

    def target_battler_process_timing(self, timing):
        for target in self._timing_targets:
            target.sv().timing().push(Array([False, timing.dup()]))
    animation_process_timing_sprite_base_n03 = locals().get('animation_process_timing') or getattr(_base_Sprite_Base, 'animation_process_timing', None)

    def animation_process_timing(self, timing):
        if _ruby_truthy(self._timing_targets and self._timing_targets != Array([])):
            self.target_battler_process_timing(timing)
        if _ruby_truthy(self._next != None):
            return self.other_process_timing(timing)
        return self.animation_process_timing_sprite_base_n03(timing)
    dispose_animation_sprite_base_n03 = locals().get('dispose_animation') or getattr(_base_Sprite_Base, 'dispose_animation', None)

    def dispose_animation(self):
        return self.dispose_animation_sprite_base_n03()
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):
    attr_accessor('removing')
    initialize_sprite_battler_n03 = locals().get('__init__') or getattr(_base_Sprite_Battler, '__init__', None)

    def __init__(self, viewport, battler=None):
        self.initialize_sprite_battler_n03(viewport, battler)
        self._real_x = self._real_y = 0
        if _ruby_truthy(self._battler != None):
            self.update_bitmap()

    def start_animation(self, animation, mirror=False):
        if _ruby_truthy(self.animation_is()):
            return self.next_animation(animation, mirror)
        self._animation = animation
        if _ruby_truthy(self._animation):
            self._horming = self._battler.sv().anime_horming()
            self._anime_camera_zoom = self._battler.sv().anime_camera_zoom()
            self._anime_no_mirror = self._battler.sv().anime_no_mirror()
            self._timing_targets = self._battler.sv().timing_targets()
            self._plus_z = self._battler.sv().anime_plus_z()
            self._battler.sv().reset_anime_data()
            self._ani_mirror = mirror
            self.set_animation_rate()
            self._ani_duration = self._animation.frame_max() * self._ani_rate + 1
            self.load_animation_bitmap()
            self.make_animation_sprites()
            return self.set_animation_origin()

    def next_animation(self, animation, mirror):
        if _ruby_truthy(self._next_anime == None):
            self._next_anime = Array([])
        self._next_anime.push(Sprite_Base(self.viewport()))
        self._next_anime[len(self._next_anime) - 1].set(self.battler(), self._battler.sv().anime_horming(), self._battler.sv().anime_camera_zoom(), self._battler.sv().anime_no_mirror())
        self._next_anime[len(self._next_anime) - 1].set_position(self.z(), self.zoom_x(), self.zoom_y(), self._real_x, self._real_y)
        return self._next_anime[len(self._next_anime) - 1].start_animation(animation, mirror)

    def create_shadow(self):
        self.reset_shadow()
        if _ruby_truthy(self._battler.sv().shadow() == False):
            return
        if _ruby_truthy(self._shadow == None):
            self._shadow = Sprite(self.viewport())
        self._shadow.bitmap = Cache.character(self._battler.sv().shadow())
        self._shadow.ox = self._shadow.bitmap().width() / 2
        self._shadow.oy = self._shadow.bitmap().height() / 2

    def reset_shadow(self):
        if _ruby_truthy(self._shadow == None):
            return
        self._shadow.dispose()
        self._shadow = None

    def update_bitmap(self):
        if _ruby_truthy(not self._battler.actor_is()):
            self.update_bitmap_enemy()
        if _ruby_truthy(self._battler.actor_is()):
            self.update_bitmap_actor()
        if _ruby_truthy(self._battler != None):
            self.update_src_rect()
        if _ruby_truthy(self._battler != None):
            return self.update_color()

    def update_bitmap_enemy(self):
        if _ruby_truthy(self._battler.battler_name() != self._battler_name or self._battler.battler_hue() != self._battler_hue):
            self._battler_name = self._battler.battler_name()
            self._battler_hue = self._battler.battler_hue()
            self._battler_graphic_file_index = self._battler.sv().graphic_file_index()
            self._graphic_mirror_flag = self._battler.sv().graphic_mirror_flag()
            self.bitmap = Cache.battler(self._battler_name + self._battler_graphic_file_index, self._battler_hue)
            self._battler.sv().setup(self.bitmap().width(), self.bitmap().height(), self._battler_id != self._battler.id())
            self.create_shadow()
            self.init_visibility()
            self._battler_id = self._battler.id()

    def update_bitmap_actor(self):
        if _ruby_truthy(self._battler.character_name() != self._battler_name or self._battler.character_index() != self._battler_index):
            self._battler_name = self._battler.character_name()
            self._battler_index = self._battler.character_index()
            self._battler_graphic_file_index = self._battler.sv().graphic_file_index()
            self._graphic_mirror_flag = self._battler.sv().graphic_mirror_flag()
            self.bitmap = Cache.character(self._battler_name + self._battler_graphic_file_index)
            self._battler.sv().setup(self.bitmap().width(), self.bitmap().height(), self._battler_id != self._battler.id())
            self.create_shadow()
            self.init_visibility()
            self._battler_id = self._battler.id()

    def init_visibility(self):
        self._battler_visible = self._battler.alive_is()
        if _ruby_truthy(self._battler.sv().state(1) != RubyString('敵コラプス')):
            self._battler_visible = True
        if _ruby_truthy(self._battler.hidden_is()):
            self._battler_visible = False
        if not _ruby_truthy(self._battler_visible):
            self._battler.sv().opacity = 0
        if not _ruby_truthy(self._battler_visible):
            self.opacity = 0
        if _ruby_truthy(self._battler_visible):
            self.opacity = 255
        self._battler.sv().weapon_visible = self._battler_visible

    def update_src_rect(self):
        if _ruby_truthy(self._battler.sv().collapse()):
            return
        if _ruby_truthy(self._battler_graphic_file_index != self._battler.sv().graphic_file_index()):
            self._battler_graphic_file_index = self._battler.sv().graphic_file_index()
            if _ruby_truthy(self._battler.actor_is()):
                self.bitmap = Cache.character(self._battler_name + self._battler_graphic_file_index)
            if _ruby_truthy(not self._battler.actor_is()):
                self.bitmap = Cache.battler(self._battler_name + self._battler_graphic_file_index, self._battler_hue)
            self._battler.sv().set_graphics(self.bitmap().width(), self.bitmap().height())
        if _ruby_truthy(self._battler.sv().anime_off()):
            self.anime_off()
        self.src_rect().set(self._battler.sv().sx(), self._battler.sv().sy(), self._battler.sv().cw(), self._battler.sv().ch())
        if _ruby_truthy(self._battler_visible):
            self.opacity = self._battler.sv().opacity()
        if _ruby_truthy(self._battler and self._battler.sv().timing() != Array([])):
            return self.set_process_timing(self._battler.sv().timing())

    def update_position(self):
        self._real_x = self._battler.sv().x() / 100
        self._real_y = (self._battler.sv().y() - self._battler.sv().h() - self._battler.sv().j() - self._battler.sv().c() - self._battler.sv().oy_adjust()) / 100
        self.x = self._real_x - g.sv_camera.x()
        self.y = self._real_y - g.sv_camera.y()
        self.z = self._battler.sv().z() - self._battler.sv().c() / 100
        if _ruby_truthy(self._battler.sv().h() <= 0):
            self.x += g.sv_camera.sx() / 100
            self.y += g.sv_camera.sy() / 100
        self.x *= g.sv_camera.zoom()
        self.y *= g.sv_camera.zoom()

    def update_origin(self):
        if _ruby_truthy(not self.bitmap() or self._battler.sv().collapse()):
            return
        self.ox = self._battler.sv().ox()
        self.oy = self._battler.sv().oy()
        self.angle = self._battler.sv().angle()
        self.zoom_x = self._battler.sv().zoom_x() * g.sv_camera.zoom()
        self.zoom_y = self._battler.sv().zoom_y() * g.sv_camera.zoom()
        if _ruby_truthy(not self._graphic_mirror_flag):
            self.mirror = self._battler.sv().mirror()
        if _ruby_truthy(self._graphic_mirror_flag):
            self.mirror = not self._battler.sv().mirror()

    def update_shadow(self):
        self._shadow.visible = self._battler.sv().shadow_visible()
        if _ruby_truthy(self._battler.sv().opacity_data()[3]):
            self._shadow.opacity = self._battler.sv().opacity()
        if _ruby_truthy(not self._battler.sv().opacity_data()[3]):
            self._shadow.opacity = self.opacity()
        self._shadow.x = self._real_x - g.sv_camera.x()
        self._shadow.y = (self._battler.sv().y() - self._battler.sv().c()) / 100 - 20 - g.sv_camera.y()
        self._shadow.z = self._battler.sv().z() - 10
        self._shadow.zoom_x = g.sv_camera.zoom()
        self._shadow.zoom_y = g.sv_camera.zoom()
        self._shadow.x += g.sv_camera.sx() / 100
        self._shadow.y += g.sv_camera.sy() / 100
        self._shadow.x *= g.sv_camera.zoom()
        self._shadow.y *= g.sv_camera.zoom()
        if _ruby_truthy(self._color_data != None):
            return self._shadow.color().set(self._color_data[0], self._color_data[1], self._color_data[2], self._color_data[3])

    def update_balloon(self):
        if _ruby_truthy(self._battler.sv().balloon_data() == Array([]) and self._balloon):
            self._balloon_data = Array([])
            self._balloon.dispose()
            return None
        elif _ruby_truthy(self._battler.sv().balloon_data() != Array([]) and self._battler.sv().balloon_data() != self._balloon_data):
            self._balloon_data = self._battler.sv().balloon_data()
            self._balloon = Sprite(self.viewport())
            self._balloon.bitmap = Cache.system(RubyString('Balloon'))
            self._balloon.zoom_x = self._balloon_data[3]
            self._balloon.zoom_y = self._balloon_data[3]
            if _ruby_truthy(self._battler.sv().mirror()):
                self._balloon.ox = 32
            self._balloon.oy = 16
            self._balloon_count = 0
        elif True:
            pass
        if _ruby_truthy(not self._balloon):
            return
        self._balloon.opacity = self.opacity()
        self._balloon.x = self.x()
        self._balloon.y = self.y() - self._battler.sv().ch() * g.sv_camera.zoom()
        self._balloon.z = self.z() + 20
        if _ruby_truthy(self._balloon_count % self._balloon_data[2] == 0):
            self._balloon.src_rect().set(32 + self._balloon_count / self._balloon_data[2] * 32, self._balloon_data[1] * 32, 32, 32)
        if _ruby_truthy(self._color_data != None):
            self._balloon.color().set(self._color_data[0], self._color_data[1], self._color_data[2], self._color_data[3])
        self._balloon_count += 1
        if _ruby_truthy(self._balloon_count == self._balloon_data[2] * 7):
            self._balloon_count = 0

    def update_color(self):
        if _ruby_truthy(self._battler.sv().color_set() != Array([])):
            self.color_set()
        if _ruby_truthy(self._color_data == None):
            return
        self._color_data[4] -= 1
        if _ruby_truthy(self._color_data[4] == 0 and self._color_data[5] != 0):
            _aset(self._color_data, 4, self._color_data[5])
            _aset(self._color_data, 5, 0)
            _aset(self._color_data, 6, Array([0, 0, 0, 0]))
        elif _ruby_truthy(self._color_data[4] == 0):
            self._remain_color_data = self._color_data
            self._battler.sv().color = self._color_data.dup()
            return None
        elif True:
            pass
        for i in range(0, 3 + 1):
            _aset(self._color_data, i, (self._color_data[i] * (self._color_data[4] - 1) + self._color_data[6][i]) / self._color_data[4])
        self._battler.sv().color = self._color_data.dup()
        return self.color().set(self._color_data[0], self._color_data[1], self._color_data[2], self._color_data[3])

    def update_mirage(self):
        if _ruby_truthy(self._battler.sv().mirage() == Array([]) and self._mirages):
            self._mirage_data = Array([])
            for mirage in self._mirages:
                mirage.dispose()
            return None
        elif _ruby_truthy(self._battler.sv().mirage() != Array([]) and self._battler.sv().mirage() != self._mirage_data):
            self._mirage_data = self._battler.sv().mirage()
            self._mirages = Array([])
            for i in range(0, self._mirage_data[1]):
                _aset(self._mirages, i, Sprite(self.viewport()))
            self._mirage_count = 0
        elif True:
            pass
        if _ruby_truthy(not self._mirages):
            return
        self._mirage_count += 1
        if _ruby_truthy(self._mirage_count == self._mirage_data[2] * len(self._mirages)):
            self._mirage_count = 0
        for i in range(0, len(self._mirages)):
            if _ruby_truthy(self._mirage_count == 1 + i * self._mirage_data[2]):
                self.mirage_body(self._mirages[i], self._mirage_data[4])

    def mirage_body(self, body, opacity):
        body.bitmap = self.bitmap().dup()
        body.x = self.x()
        body.y = self.y()
        body.ox = self.ox()
        body.oy = self.oy()
        body.z = self.z() - 20
        body.mirror = self.mirror()
        body.angle = self.angle()
        body.opacity = opacity * self.opacity() / 255
        body.zoom_x = self.zoom_x()
        body.zoom_y = self.zoom_y()
        body.src_rect().set(self._battler.sv().sx(), self._battler.sv().sy(), self._battler.sv().cw(), self._battler.sv().ch())
        if _ruby_truthy(self._color_data != None):
            return body.color().set(self._color_data[0], self._color_data[1], self._color_data[2], self._color_data[3])

    def update_next_anime(self):
        if _ruby_truthy(not self._next_anime):
            return
        for anime in self._next_anime:
            anime.update()
            if _ruby_truthy(self._horming):
                anime.set_position(self.z(), self.zoom_x(), self.zoom_y(), self._real_x, self._real_y)
            if _ruby_truthy(not anime.animation_is()):
                anime.dispose()
            if _ruby_truthy(not anime.animation_is()):
                self._next_anime.delete(anime)
    update_sprite_battler_n03 = locals().get('update') or getattr(_base_Sprite_Battler, 'update', None)

    def update(self):
        if _ruby_truthy(self._battler):
            self._battler.sv().update()
        self.update_sprite_battler_n03()
        self.update_next_anime()
        if _ruby_truthy(self._battler and self._shadow):
            self.update_shadow()
        if _ruby_truthy(self._battler):
            self.update_mirage()
        if _ruby_truthy(self._battler):
            self.update_balloon()
        if _ruby_truthy((self._battler and self._removing) and self._battler.sv().change_up()):
            return self.update_remove()

    def anime_off(self):
        self._battler.sv().anime_off = False
        self.dispose_animation()
        if _ruby_truthy(self._next_anime):
            for anime in self._next_anime:
                anime.dispose_animation()

    def remove(self):
        self._battler.sv().start_action(self._battler.sv().remove_action())
        g.sv_camera.wait = 40
        self._battler.sv().add_action(RubyString("eval('set_change')"))
        self._removing = True

    def update_remove(self):
        self._battler.sv().change_up = False
        self._removing = False
        self._battler = None

    def join(self, join_battler):
        g.sv_camera.wait = 30
        self._battler = join_battler
        self._battler_name = self._battler.character_name()
        self._battler_index = self._battler.character_index()
        self._battler_graphic_file_index = self._battler.sv().graphic_file_index()
        self.bitmap = Cache.character(self._battler_name)
        self._battler.sv().setup(self.bitmap().width(), self.bitmap().height(), True)
        self.create_shadow()
        return self.init_visibility()

    def revert_to_normal(self):
        self.blend_type = 0
        self.opacity = 255
    update_collapse_sprite_battler_n03 = locals().get('update_collapse') or getattr(_base_Sprite_Battler, 'update_collapse', None)

    def update_collapse(self):
        if _ruby_truthy(self._battler.sv().state(1) != RubyString('敵コラプス')):
            return
        self.update_collapse_sprite_battler_n03()
        self._battler.sv().weapon_visible = False

    def update_boss_collapse(self):
        if _ruby_truthy(self._effect_duration >= self._battler.sv().ch()):
            self._effect_duration = self._battler.sv().ch()
        alpha = self._effect_duration * 120 / self._battler.sv().ch()
        self.ox = self._battler.sv().cw() / 2 + self._effect_duration % 2 * 4 - 2
        self.blend_type = 1
        self.color().set(255, 255, 255, 255 - alpha)
        self.opacity = alpha
        self.src_rect().y -= 1
        if _ruby_truthy(self._effect_duration % 20 == 19):
            return Sound.play_boss_collapse2()

    def set_process_timing(self, timing_data):
        for data in timing_data:
            self.set_timing(data[0], data[1])
        self._battler.sv().timing = Array([])

    def set_timing(self, se_flag, data):
        self._ani_rate = 4
        if _ruby_truthy(se_flag):
            data.se().play()
        if data.flash_scope() == 1:
            return self.flash(data.flash_color(), data.flash_duration() * self._ani_rate)
        elif data.flash_scope() == 2:
            if _ruby_truthy(self.viewport()):
                return self.viewport().flash(data.flash_color(), data.flash_duration() * self._ani_rate)
        elif data.flash_scope() == 3:
            return self.flash(None, data.flash_duration() * self._ani_rate)

    def color_set(self):
        set = self._battler.sv().color_set()
        self._battler.sv().color_set = Array([])
        if _ruby_truthy(set[4] == 0):
            _aset(set, 4, 1)
        if _ruby_truthy(self._remain_color_data == None):
            self._remain_color_data = Array([0, 0, 0, 0])
        self._color_data = self._remain_color_data
        _aset(self._color_data, 4, set[4])
        _aset(self._color_data, 5, set[5])
        return _aset(self._color_data, 6, set)
    dispose_sprite_battler_n03 = locals().get('dispose') or getattr(_base_Sprite_Battler, 'dispose', None)

    def dispose(self):
        self.dispose_sprite_battler_n03()
        if _ruby_truthy(self._shadow != None):
            self._shadow.dispose()
        if _ruby_truthy(self._balloon != None):
            self._balloon.dispose()
        if _ruby_truthy(self._mirages != None):
            for mirage in self._mirages:
                mirage.dispose()
        if _ruby_truthy(self._next_anime):
            for anime in self._next_anime:
                anime.dispose()
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):

    def create_battleback1(self):
        self._back1_sprite = Sprite_Battle_Back(self._viewport1, 1, self.battleback1_name())
        if _ruby_truthy(self.battleback1_name() != None):
            self._back1_sprite.set_graphics(self.battleback1_bitmap())
        self._back1_sprite.z = 0

    def create_battleback2(self):
        self._back2_sprite = Sprite_Battle_Back(self._viewport1, 2, self.battleback2_name())
        if _ruby_truthy(self.battleback2_name() != None):
            self._back2_sprite.set_graphics(self.battleback2_bitmap())
        self._back2_sprite.z = 1

    def create_actors(self):
        self._actor_sprites = Array([])
        for i in range(0, g.game_party.max_battle_members()):
            _aset(self._actor_sprites, i, Sprite_Battler(self._viewport1, g.game_party.members()[i]))
        self._effect_sprites = Spriteset_Sideview(self._viewport1)

    def update_actors(self):

        def _block_1136(sprite, i):
            if _ruby_truthy(sprite.battler() == None and sprite.battler() != g.game_party.members()[i]):
                self.sprite_join(g.game_party.members()[i], sprite)
            if _ruby_truthy((sprite.battler() != None and (not sprite.removing())) and sprite.battler() != g.game_party.members()[i]):
                sprite.remove()
            return sprite.update()
        self._actor_sprites.each_with_index(_block_1136)
        self._effect_sprites.update()
        return self.update_program()

    def sprite_join(self, member, sprite):
        for sp in self._actor_sprites:
            if _ruby_truthy(member == sp.battler() and (not sp.battler().sv().change_up())):
                sp.update_remove()
        return sprite.join(member)

    def update_program(self):
        if _ruby_truthy(g.sv_camera.program_scroll() == Array([])):
            return
        for data in g.sv_camera.program_scroll():
            if _ruby_truthy(data[2] == 1):
                self._back1_sprite.start_back_data(data)
            if _ruby_truthy(data[2] == 2):
                self._back2_sprite.start_back_data(data)
        g.sv_camera.program_scroll = Array([])

    def set_hit_animation(self, battler, weapon_index, hit_targets, miss):
        return self._effect_sprites.set_hit_animation(battler, weapon_index, hit_targets, miss)

    def set_damage_pop(self, target):
        return self._effect_sprites.set_damage_pop(target)
    dispose_spriteset_battle_n03 = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        self.dispose_spriteset_battle_n03()
        return self._effect_sprites.dispose()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):

    def wait(self):
        pass

    def wait_and_clear(self):
        g.sv_camera.wait = 10

    def display_action_results(self, target, item):
        if _ruby_truthy(target.result().used()):
            last_line_number = self.line_number()
            self.display_critical(target, item)
            self.display_damage(target, item)
            self.display_affected_status(target, item)
            self.display_failure(target, item)
        if _ruby_truthy(not N03.BATTLE_LOG):
            return self.off()

    def off(self):
        self._back_sprite.visible = self.visible = False
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    command_121_game_interpreter_n03 = locals().get('command_121') or getattr(_base_Game_Interpreter, 'command_121', None)

    def command_121(self):
        self.command_121_game_interpreter_n03()
        return g.sv_camera.program_check()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
# Transpiled by SnakeOil
_base_Viewport = globals().get('Viewport', RubyObject)

class Viewport(_base_Viewport):

    def disposed_is(self):
        self.visible()
        return False
        RGSSError
        return True
Viewport = _reopen_class(Viewport, _base_Viewport)
_base_Bitmap = globals().get('Bitmap', RubyObject)

class Bitmap(_base_Bitmap):
    if not _ruby_truthy(g.CAO_SP):
        _cao_sp_gradient_fill_rect = locals().get('gradient_fill_rect') or getattr(_base_Bitmap, 'gradient_fill_rect', None)

    def gradient_fill_rect(self, *args):
        if _ruby_truthy(range(6, 7 + 1) == len(args)):
            x, y, width, height, color1, color2, vertical = args
            rect = Rect(x, y, width, height)
            self._cao_sp_gradient_fill_rect(rect, color1, color2, vertical)
        else:
            self._cao_sp_gradient_fill_rect(*args)
        self.error()
        return self.raise_(self.error().class_(), self.error().message(), caller.first())
Bitmap = _reopen_class(Bitmap, _base_Bitmap)
_base_Window_Base = globals().get('Window_Base', RubyObject)

class Window_Base(_base_Window_Base):

    def convert_escape_characters(self, text):
        result = str(text).clone()

        def _block_1084():
            pass
        result.gsub_bang('\\\\r\\\\n', _block_1084)

        def _block_1085():
            pass
        result.gsub_bang('\\\\\\\\', _block_1085)

        def _block_1086():
            pass
        result.gsub_bang('\\\\e\\\\e', _block_1086)

        def _block_1087():
            return g.game_variables[int(g.group_1)]
        result.gsub_bang('\\\\eV\\\\[(\\\\d+)\\\\]', _block_1087)

        def _block_1088():
            return g.game_variables[int(g.group_1)]
        result.gsub_bang('\\\\eV\\\\[(\\\\d+)\\\\]', _block_1088)

        def _block_1089():
            return self.actor_name(int(g.group_1))
        result.gsub_bang('\\\\eN\\\\[(\\\\d+)\\\\]', _block_1089)

        def _block_1090():
            return self.party_member_name(int(g.group_1))
        result.gsub_bang('\\\\eP\\\\[(\\\\d+)\\\\]', _block_1090)

        def _block_1091():
            return Vocab.currency_unit()
        result.gsub_bang('\\\\eG', _block_1091)
        return result
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def command_225(self):
        self.screen().start_shake(self._params[0], self._params[1], self._params[2])
        if _ruby_truthy(self._params[3]):
            return self.wait(self._params[2])
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Enemy = globals().get('Game_Enemy', RubyObject)

class Game_Enemy(_base_Game_Enemy):

    def conditions_met_turns_is(self, param1, param2):
        n = g.game_troop.turn_count() + 1
        if _ruby_truthy(param2 == 0):
            return n == param1
        else:
            return (n > 0 and n >= param1) and n % param2 == param1 % param2
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):

    def targets_for_friends(self):
        if _ruby_truthy(self.item().for_user_is()):
            return Array([self.subject()])
        elif _ruby_truthy(self.item().for_dead_friend_is()):
            if not _ruby_truthy(self.item().for_one_is()):
                return self.friends_unit().dead_members()
            if _ruby_truthy(self._target_index < 0):
                return Array([self.friends_unit().random_dead_target()])
            return Array([self.friends_unit().smooth_dead_target(self._target_index)])
        elif _ruby_truthy(self.item().for_friend_is()):
            if not _ruby_truthy(self.item().for_one_is()):
                return self.friends_unit().alive_members()
            if _ruby_truthy(self._target_index < 0):
                return Array([self.friends_unit().random_target()])
            return Array([self.friends_unit().smooth_target(self._target_index)])
        elif True:
            pass
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_Game_Enemy = globals().get('Game_Enemy', RubyObject)

class Game_Enemy(_base_Game_Enemy):

    def on_battle_end(self):
        pass
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Window_SaveFile = globals().get('Window_SaveFile', RubyObject)

class Window_SaveFile(_base_Window_SaveFile):

    def draw_playtime(self, x, y, width, align):
        header = DataManager.load_header(self._file_index)
        if not _ruby_truthy(header):
            return
        return self.draw_text(x, y, width, self.line_height(), header['playtime_s'], align)
Window_SaveFile = _reopen_class(Window_SaveFile, _base_Window_SaveFile)
_base_Game_Battler = globals().get('Game_Battler', RubyObject)

class Game_Battler(_base_Game_Battler):

    def item_cnt(self, user, item):
        if not _ruby_truthy(self.alive_is()):
            return 0
        if not _ruby_truthy(item.physical_is()):
            return 0
        if not _ruby_truthy(self.opposite_is(user)):
            return 0
        return self.cnt()

    def item_mrf(self, user, item):
        if not _ruby_truthy(self.alive_is()):
            return 0
        if not _ruby_truthy(item.magical_is()):
            return 0
        return self.mrf()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Scene_Battle = globals().get('Scene_Battle', RubyObject)

class Scene_Battle(_base_Scene_Battle):
    _cao_sp_invoke_item = locals().get('invoke_item') or getattr(_base_Scene_Battle, 'invoke_item', None)

    def invoke_item(self, target, item):
        if _ruby_truthy(self._subject.dead_is()):
            return
        return self._cao_sp_invoke_item(target, item)
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Sprite_Base = globals().get('Sprite_Base', RubyObject)

class Sprite_Base(_base_Sprite_Base):

    def animation_set_sprites(self, frame):
        cell_data = frame.cell_data()

        def _block_1092(sprite, i):
            if not _ruby_truthy(sprite):
                raise NextFromBlock()
            pattern = cell_data[i, 0]
            if _ruby_truthy(not pattern or pattern < 0):
                sprite.visible = False
                raise NextFromBlock()
            sprite.bitmap = self._ani_bitmap1 if _ruby_truthy(pattern < 100) else self._ani_bitmap2
            sprite.visible = True
            sprite.src_rect().set(pattern % 5 * 192, pattern % 100 / 5 * 192, 192, 192)
            if _ruby_truthy(self._ani_mirror):
                sprite.x = self._ani_ox - cell_data[i, 1]
                sprite.y = self._ani_oy + cell_data[i, 2]
                sprite.angle = 360 - cell_data[i, 4]
                sprite.mirror = cell_data[i, 5] == 0
            else:
                sprite.x = self._ani_ox + cell_data[i, 1]
                sprite.y = self._ani_oy + cell_data[i, 2]
                sprite.angle = cell_data[i, 4]
                sprite.mirror = cell_data[i, 5] == 1
            sprite.z = self.z() + 300 + i
            sprite.ox = 96
            sprite.oy = 96
            sprite.zoom_x = cell_data[i, 3] / 100.0
            sprite.zoom_y = cell_data[i, 3] / 100.0
            sprite.opacity = cell_data[i, 6]
            sprite.blend_type = cell_data[i, 7]
        return self._ani_sprites.each_with_index(_block_1092)
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Game_Actor = globals().get('Game_Actor', RubyObject)

class Game_Actor(_base_Game_Actor):

    def skill_conditions_met_is(self, skill):
        if not _ruby_truthy(super().skill_conditions_met_is()):
            return False
        if not _ruby_truthy((Array([0]) + self.added_skill_types()).include_is(skill.stype_id())):
            return False
        return True
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):

    def update_all_windows(self):

        def _block_1093(varname):
            ivar = self.instance_variable_get(varname)
            if _ruby_truthy(isinstance(ivar, Window) and (not ivar.disposed_is())):
                return ivar.update()
        return _RGSS.each(self.instance_variables(), _block_1093)
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def command_402(self):
        if _ruby_truthy(self._branch[self._indent] == self._params[0]):
            return self._branch.delete(self._indent)
        else:
            return self.command_skip()

    def command_403(self):
        if _ruby_truthy(self._branch[self._indent] == 4):
            return self._branch.delete(self._indent)
        else:
            return self.command_skip()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Player = globals().get('Game_Player', RubyObject)

class Game_Player(_base_Game_Player):

    def jump(self, x_plus, y_plus):
        self._followers.reserve_jump(self.x(), self.y(), x_plus, y_plus)
        return super().jump(x_plus, y_plus)

    def reserved_jump_count(self):
        pass
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Follower = globals().get('Game_Follower', RubyObject)

class Game_Follower(_base_Game_Follower):

    def reserve_jump(self, x, y, x_plus, y_plus):
        self._jump_route = (self._jump_route or Array([])) << Array([x, y, x_plus, y_plus])

    def reserved_jump_count(self):
        return len(self._jump_route) if _ruby_truthy(self._jump_route) else 0

    def jump_point_is(self):
        if _ruby_truthy(self._jump_route == None):
            return False
        if _ruby_truthy(self._jump_route.empty_is()):
            return False
        if _ruby_truthy(self._jump_route.first()[0] != self._x):
            return False
        if _ruby_truthy(self._jump_route.first()[1] != self._y):
            return False
        return True

    def chase_preceding_character(self):
        if not _ruby_truthy(self.stopping_is()):
            return
        if _ruby_truthy(self.jump_point_is()):
            self.jump(self._jump_route.first()[2], self._jump_route.first()[3])
            return self._jump_route.shift()
        else:
            if _ruby_truthy(self._preceding_character.reserved_jump_count() < self.reserved_jump_count()):
                sx = self.distance_x_from(self._jump_route.first()[0])
                sy = self.distance_y_from(self._jump_route.first()[1])
            else:
                sx = self.distance_x_from(self._preceding_character.x())
                sy = self.distance_y_from(self._preceding_character.y())
            if _ruby_truthy(sx != 0 and sy != 0):
                return self.move_diagonal(4 if _ruby_truthy(sx > 0) else 6, 8 if _ruby_truthy(sy > 0) else 2)
            elif _ruby_truthy(sx != 0):
                return self.move_straight(4 if _ruby_truthy(sx > 0) else 6)
            elif _ruby_truthy(sy != 0):
                return self.move_straight(8 if _ruby_truthy(sy > 0) else 2)
            elif True:
                pass
Game_Follower = _reopen_class(Game_Follower, _base_Game_Follower)
_base_Game_Followers = globals().get('Game_Followers', RubyObject)

class Game_Followers(_base_Game_Followers):

    def reserve_jump(self, x, y, x_plus, y_plus):
        self.move()

        def _block_1094(follower, index):
            return follower.reserve_jump(x, y, x_plus, y_plus)
        return self._data.each_with_index(_block_1094)
Game_Followers = _reopen_class(Game_Followers, _base_Game_Followers)
_base_Sprite = globals().get('Sprite', RubyObject)

class Sprite(_base_Sprite):
    if not _ruby_truthy(g.CAO_SP):
        set__cao_sp_angle = locals().get('set_angle') or getattr(_base_Sprite, 'set_angle', None)

    def set_angle(self, value):
        self._cao_sp_angle = value % 360
Sprite = _reopen_class(Sprite, _base_Sprite)
_base_Sprite_Picture = globals().get('Sprite_Picture', RubyObject)

class Sprite_Picture(_base_Sprite_Picture):
    _cao_sp_dispose = locals().get('dispose') or getattr(_base_Sprite_Picture, 'dispose', None)

    def dispose(self):
        if _ruby_truthy(self._picture.name().empty_is()):
            screen = (g.game_troop if _ruby_truthy(g.game_party.in_battle()) else g.game_map).screen()
            pictures = screen.instance_variable_get('@pictures')
            _aset(pictures.instance_variable_get('@data'), self._picture.number(), None)
        return self._cao_sp_dispose()
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)
_base_Window_Base = globals().get('Window_Base', RubyObject)

class Window_Base(_base_Window_Base):

    def obtain_escape_code(self, text):
        return text.slice_bang('^[\\\\$\\\\.\\\\|\\\\^!><\\\\{\\\\}\\\\\\\\]|^[A-Z]+') or RubyString('')
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_Base = globals().get('Window_Base', RubyObject)

class Window_Base(_base_Window_Base):

    def delete_special_characters(self, text):
        text.gsub_bang('\\\\e[\\\\$\\\\.\\\\|\\\\^!><\\\\{\\\\}\\\\\\\\]', RubyString(''))
        text.gsub_bang('\\\\e[A-Z](?:\\\\[.*?\\\\])?', RubyString(''))
        return text.delete_bang(RubyString(''))
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_ChoiceList = globals().get('Window_ChoiceList', RubyObject)

class Window_ChoiceList(_base_Window_ChoiceList):

    def max_choice_width(self):
        return g.game_message.choices().collect().max()
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def command_331(self):
        value = self.operate_value(self._params[1], self._params[2], self._params[3])

        def _block_1095(enemy):
            if _ruby_truthy(enemy.dead_is()):
                raise NextFromBlock()
            enemy.change_hp(value, self._params[4])
            if _ruby_truthy(enemy.dead_is()):
                return enemy.perform_collapse_effect()
        return self.iterate_enemy_index(self._params[0], _block_1095)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
g.CAO_SP = True
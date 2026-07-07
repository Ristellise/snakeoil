# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, RubyString('CanariAlternate_Jump_Follower'), True)
if _ruby_truthy(g.imported[RubyString('CanariAlternate_Jump_Follower')]):
    _base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

    class Game_CharacterBase(_base_Game_CharacterBase):
        _moveto_calt = locals().get('moveto') or getattr(_base_Game_CharacterBase, 'moveto', None)

        def moveto(self, x, y):
            self._jump_count = 0
            return self._moveto_calt(x, y)
    Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):
        attr_writer('jump_point')
        attr_reader('jump_count')

        def jump_point(self):
            try:
                self._jump_point = self._jump_point or Array([])
            except Exception:
                self._jump_point = Array([])
            return self._jump_point
        _perform_transfer_calt = locals().get('perform_transfer') or getattr(_base_Game_Player, 'perform_transfer', None)

        def perform_transfer(self):
            if _ruby_truthy(self.transfer_is()):
                self._jump_point = Array([])
            return self._perform_transfer_calt()
        if _ruby_truthy(g.imported[RubyString('CanariAlternate_Overwrite_Follower')]):
            _follow_disable_calt = locals().get('follow_disable') or getattr(_base_Game_Player, 'follow_disable', None)

            def follow_disable(self):
                self._follow_disable_calt()
                self._jump_point = Array([])

        def jump_judge(self, x_plus, y_plus):
            return x_plus != 0 or y_plus != 0
        _jump_calt = locals().get('jump') or getattr(_base_Game_Player, 'jump', None)

        def jump(self, x_plus, y_plus):
            if _ruby_truthy(len(self.jump_point()) == 0):
                self._duplication = True
            if _ruby_truthy(self.jump_judge(x_plus, y_plus)):
                self._followers.move()
            self._jump_calt(x_plus, y_plus)
            if _ruby_truthy(g.imported[RubyString('CanariAlternate_Overwrite_Follower')]):
                if _ruby_truthy(self._followers.follow_disable()):
                    return
            if _ruby_truthy(self._followers.visible_last_follower_index() == 0):
                return
            if _ruby_truthy(self.jump_judge(x_plus, y_plus)):
                return self._jump_point.push(Array([1, self._x, self._y]))
        _dash_calt_is = locals().get('dash_is') or getattr(_base_Game_Player, 'dash_is', None)

        def dash_is(self):
            if _ruby_truthy(len(self.jump_point()) > 0 or self._followers.visible_folloers().any_is()):
                if _ruby_truthy(g.imported[RubyString('CanariAlternate_Overwrite_Follower')]):
                    if not _ruby_truthy(self._followers.follow_disable()):
                        return False
                else:
                    return False
            return self._dash_calt_is()
        _update_calt = locals().get('update') or getattr(_base_Game_Player, 'update', None)

        def update(self):
            if _ruby_truthy(len(self.jump_point()) > 0):
                if _ruby_truthy(self.moving_is() and (not self._duplication)):
                    self._followers.move()
                if _ruby_truthy(self._duplication):
                    self._duplication = False
            return self._update_calt()

        def move_speed_formula(self):
            return 2 ** self.get_move_speed()

        def real_move_frame(self):
            return 256 / self.move_speed_formula()

        def get_move_speed(self):
            return self._move_speed

        def jump_frame_formula(self, cnt, char):

            def _block_1280(i):
                if _ruby_truthy(self.jump_point()[i][0] == char.member_index()):
                    px = self.jump_point()[i][1] - cnt[1]
                    py = self.jump_point()[i][2] - cnt[2]
                    cnt[0] += 2 * (10 + Math.sqrt(px * px + py * py).round() - self.get_move_speed())
                    _aset(cnt, 1, self.jump_point()[i][1])
                    return _aset(cnt, 2, self.jump_point()[i][2])
            _RGSS.times(len(self.jump_point()), _block_1280)
            sx = char.preceding_character().x() - cnt[1]
            sy = char.preceding_character().y() - cnt[2]
            if _ruby_truthy(char.member_index() > 1):
                if _ruby_truthy(sx != 0 or sy != 0):
                    cnt[0] += self.real_move_frame()
                    _aset(cnt, 1, char.preceding_character().x())
                    _aset(cnt, 2, char.preceding_character().y())
                cnt = self.jump_frame_formula(cnt, char.preceding_character())
            elif _ruby_truthy(sx != 0 or sy != 0):
                rx = char.preceding_character().real_x() - cnt[1]
                ry = char.preceding_character().real_y() - cnt[2]
                fx = abs(rx) / (self.move_speed_formula() / 256.0)
                fy = abs(ry) / (self.move_speed_formula() / 256.0)
                cnt[0] += fx if _ruby_truthy(fx > fy) else fy
            elif _ruby_truthy(char.preceding_character().jumping_is()):
                cnt[0] -= char.preceding_character().jump_count()
            elif True:
                pass
            return cnt

        def jump_follower_move_is(self, char):
            if _ruby_truthy(len(self.jump_point()) == 0):
                return True
            if not _ruby_truthy(self.moving_is()):
                self._duplication = True
            cnt = Array([0, char.x(), char.y()])
            if _ruby_truthy(char.jumping_is()):
                cnt[0] += char.jump_count()
            elif _ruby_truthy(char.moving_is()):
                rx = char.real_x() - cnt[1]
                ry = char.real_y() - cnt[2]
                fx = abs(rx) / (self.move_speed_formula() / 256.0)
                fy = abs(ry) / (self.move_speed_formula() / 256.0)
                cnt[0] += fx if _ruby_truthy(fx > fy) else fy
            elif True:
                pass
            cnt = self.jump_frame_formula(cnt, char)
            return True if _ruby_truthy(cnt[0] >= self.real_move_frame() * char.member_index()) else False
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
    _base_Game_Follower = globals().get('Game_Follower', Game_Character)

    class Game_Follower(_base_Game_Follower):
        attr_reader('preceding_character')
        attr_reader('member_index')
        attr_reader('jump_count')

        def chase_preceding_character(self):
            if not _ruby_truthy(self.moving_is()):
                if not _ruby_truthy(g.game_player.jump_follower_move_is(self)):
                    return
                sx = self.distance_x_from(self._preceding_character.x())
                sy = self.distance_y_from(self._preceding_character.y())
                if _ruby_truthy(len(g.game_player.jump_point()) > 0):
                    jp_exe = False
                    jpdel = False

                    def _block_1281(i):
                        if _ruby_truthy(g.game_player.jump_point()[i][0] == self._member_index and (not jp_exe)):
                            g.game_player.jump_point()[i][0] += 1
                            jp_exe = i
                            if _ruby_truthy(g.game_player.jump_point()[i][0] > g.game_player.followers().visible_last_follower_index()):
                                jpdel = i
                    _RGSS.times(len(g.game_player.jump_point()), _block_1281)
                    if _ruby_truthy(jp_exe):
                        x_plus = g.game_player.jump_point()[jp_exe][1] - self.x()
                        y_plus = g.game_player.jump_point()[jp_exe][2] - self.y()
                        self.jump(x_plus, y_plus)
                        if _ruby_truthy(jpdel):
                            g.game_player.jump_point().delete_at(jpdel)
                        return
                if _ruby_truthy((abs(sx) > 1 or abs(sy) > 1) and self._member_index > 1):
                    plan_x = self._x
                    plan_y = self._y
                    if _ruby_truthy(sx != 0 and sy != 0):
                        plan_x += -1 if _ruby_truthy(sx > 0) else 1
                        plan_y += -1 if _ruby_truthy(sy > 0) else 1
                    elif _ruby_truthy(sx != 0):
                        plan_x += -1 if _ruby_truthy(sx > 0) else 1
                    elif _ruby_truthy(sy != 0):
                        plan_y += -1 if _ruby_truthy(sy > 0) else 1
                    elif True:
                        pass
                    p_sx = self._preceding_character.distance_x_from(self._preceding_character.preceding_character().x())
                    p_sy = self._preceding_character.distance_y_from(self._preceding_character.preceding_character().y())
                    p_plan_x = self._preceding_character.x()
                    p_plan_y = self._preceding_character.y()
                    if _ruby_truthy(p_sx != 0 and p_sy != 0):
                        p_plan_x += -1 if _ruby_truthy(p_sx > 0) else 1
                        p_plan_y += -1 if _ruby_truthy(p_sy > 0) else 1
                    elif _ruby_truthy(p_sx != 0):
                        p_plan_x += -1 if _ruby_truthy(p_sx > 0) else 1
                    elif _ruby_truthy(p_sy != 0):
                        p_plan_y += -1 if _ruby_truthy(p_sy > 0) else 1
                    elif True:
                        pass
                    if _ruby_truthy(plan_x == p_plan_x and plan_y == p_plan_y):
                        if _ruby_truthy(abs(sx) > abs(sy)):
                            self.set_direction(4 if _ruby_truthy(sx > 0) else 6)
                        else:
                            self.set_direction(8 if _ruby_truthy(sy > 0) else 2)
                        return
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

        def visible_last_follower_index(self):
            v_folloers = self.visible_folloers()
            return 0 if _ruby_truthy(len(v_folloers) == 0) else v_folloers[-1].member_index()
    Game_Followers = _reopen_class(Game_Followers, _base_Game_Followers)
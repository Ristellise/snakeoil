# Transpiled by SnakeOil
_base_Game_Follower = globals().get('Game_Follower', Game_Character)

class Game_Follower(_base_Game_Follower):

    def __init__(self, member_index, preceding_character):
        super().__init__()
        self._member_index = member_index
        self._preceding_character = preceding_character
        self._transparent = g.data_system.opt_transparent()
        self._through = True

    def refresh(self):
        self._character_name = self.actor().character_name() if _ruby_truthy(self.visible_is()) else RubyString('')
        self._character_index = self.actor().character_index() if _ruby_truthy(self.visible_is()) else 0

    def actor(self):
        return g.game_party.battle_members()[self._member_index]

    def visible_is(self):
        return self.actor() and g.game_player.followers().visible()

    def update(self):
        self._move_speed = g.game_player.real_move_speed()
        self._transparent = g.game_player.transparent()
        self._walk_anime = g.game_player.walk_anime()
        self._step_anime = g.game_player.step_anime()
        self._direction_fix = g.game_player.direction_fix()
        self._opacity = g.game_player.opacity()
        self._blend_type = g.game_player.blend_type()
        return super().update()

    def chase_preceding_character(self):
        if not _ruby_truthy(self.moving_is()):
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

    def gather_is(self):
        return not self.moving_is() and self.pos_is(self._preceding_character.x(), self._preceding_character.y())
Game_Follower = _reopen_class(Game_Follower, _base_Game_Follower)
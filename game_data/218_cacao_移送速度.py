# Transpiled by SnakeOil
_base_Game_Player = globals().get('Game_Player', RubyObject)

class Game_Player(_base_Game_Player):
    PLAYER_SPEED_UP = 3
    ALWAYS_DASH = False
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Player = globals().get('Game_Player', Game_Character)

class Game_Player(_base_Game_Player):
    if _base_Game_Player.PLAYER_SPEED_UP == 1:
        SPEED_TABLE = Array([0.0, 0.01171875, 0.0234375, 0.046875, 0.09375, 0.1875, 0.375, 0.75])
    elif _base_Game_Player.PLAYER_SPEED_UP == 2:
        SPEED_TABLE = Array([0.0, 0.03125, 0.0625, 0.09375, 0.125, 0.25, 0.375, 0.5])
    elif _base_Game_Player.PLAYER_SPEED_UP == 3:
        SPEED_TABLE = Array([0.0, 0.01171875, 0.0234375, 0.046875, 0.125, 0.1875, 0.375, 0.75])
    else:
        SPEED_TABLE = Array(7, lambda i: 2 ** (i + 1) / 256.0).unshift(0.0)

    def dash_is(self):
        if _ruby_truthy(self._move_route_forcing):
            return False
        if _ruby_truthy(g.game_map.disable_dash_is()):
            return False
        if _ruby_truthy(self.vehicle()):
            return False
        return self.ALWAYS_DASH ^ Input.press_is('C')
    if _ruby_truthy(_base_Game_Player.PLAYER_SPEED_UP != 0):

        def distance_per_frame(self):
            return SPEED_TABLE[self.real_move_speed()]
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Follower = globals().get('Game_Follower', RubyObject)

class Game_Follower(_base_Game_Follower):

    def distance_per_frame(self):
        return self._preceding_character.distance_per_frame()
Game_Follower = _reopen_class(Game_Follower, _base_Game_Follower)
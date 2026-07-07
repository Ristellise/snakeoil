# Transpiled by SnakeOil
_base_SHAKE_Y = globals().get('SHAKE_Y', RubyObject)

class SHAKE_Y(_base_SHAKE_Y):
    MAP = True
    BATTLE = True
SHAKE_Y = _reopen_class(SHAKE_Y, _base_SHAKE_Y)
_base_Game_Screen = globals().get('Game_Screen', RubyObject)

class Game_Screen(_base_Game_Screen):

    def set_shake(self, v):
        self._shake = v
Game_Screen = _reopen_class(Game_Screen, _base_Game_Screen)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    update_viewports_y_shake = locals().get('update_viewports') or getattr(_base_Spriteset_Map, 'update_viewports', None)

    def update_viewports(self):
        if _ruby_truthy(SHAKE_Y.MAP and abs(g.game_party.shake_y()) % 3 != 0):
            self.shake_y()
        f = abs(g.game_party.shake_y()) == 2
        if _ruby_truthy(f or (g.game_party.shake_y() > 0 and rand(3) == 0)):
            lx = g.game_map.screen().shake()
            g.game_map.screen().shake = 0
        self.update_viewports_y_shake()
        if _ruby_truthy(f):
            g.game_map.screen().shake = lx

    def shake_y(self):
        if _ruby_truthy(g.game_party.shake_y() < 0):
            self._viewport1.oy = g.game_map.screen().shake()
        elif _ruby_truthy(rand(3) > 0):
            self._viewport1.oy = -g.game_map.screen().shake() if _ruby_truthy(rand(2) > 0) else g.game_map.screen().shake()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    update_viewports_y_shake = locals().get('update_viewports') or getattr(_base_Spriteset_Battle, 'update_viewports', None)

    def update_viewports(self):
        if _ruby_truthy(SHAKE_Y.BATTLE and abs(g.game_party.shake_y()) % 3 != 0):
            self.shake_y()
        f = abs(g.game_party.shake_y()) == 2
        if _ruby_truthy(f or (g.game_party.shake_y() > 0 and rand(3) == 0)):
            lx = g.game_troop.screen().shake()
            g.game_troop.screen().shake = 0
        self.update_viewports_y_shake()
        if _ruby_truthy(f):
            g.game_troop.screen().shake = lx

    def shake_y(self):
        if _ruby_truthy(g.game_party.shake_y() < 0):
            self._viewport1.oy = g.game_troop.screen().shake()
        elif _ruby_truthy(rand(3) > 0):
            self._viewport1.oy = -g.game_troop.screen().shake() if _ruby_truthy(rand(2) > 0) else g.game_troop.screen().shake()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def shake_type(self, n):
        g.game_party.shake_y = n
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):
    attr_accessor('shake_y')

    def shake_y(self):
        try:
            self._shake_y = self._shake_y or 0
        except Exception:
            self._shake_y = 0
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
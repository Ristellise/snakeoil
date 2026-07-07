# Transpiled by SnakeOil
_base_EX_LIGHT = globals().get('EX_LIGHT', RubyObject)

class EX_LIGHT(_base_EX_LIGHT):
    STEP_PT_DELETE = False
    ENCOUNT_DELETE = True
EX_LIGHT = _reopen_class(EX_LIGHT, _base_EX_LIGHT)
if _ruby_truthy(EX_LIGHT.STEP_PT_DELETE):
    _base_Game_Party = globals().get('Game_Party', Game_Unit)

    class Game_Party(_base_Game_Party):

        def on_player_walk(self):
            pass
    Game_Party = _reopen_class(Game_Party, _base_Game_Party)
if _ruby_truthy(EX_LIGHT.ENCOUNT_DELETE):
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):

        def update_encounter(self):
            pass
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
    _base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

    class Scene_Map(_base_Scene_Map):

        def update_encounter(self):
            pass
    Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
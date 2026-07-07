# Transpiled by SnakeOil
_base_TitleReset = globals().get('TitleReset', RubyObject)

class TitleReset(_base_TitleReset):
    TEM = True
    SYS = True
    TIM = True
    MES = True
    SWI = True
    VAR = True
    SEL = True
    ACT = True
    PAR = True
    TRO = True
    MAP = True
    PLA = True
TitleReset = _reopen_class(TitleReset, _base_TitleReset)
_base_Scene_Title = globals().get('Scene_Title', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Title(_base_Scene_Title):
    start_create_game_objects = locals().get('start') or getattr(_base_Scene_Title, 'start', None)

    def start(self):
        if _ruby_truthy(TitleReset.TEM):
            g.game_temp = Game_Temp()
        if _ruby_truthy(TitleReset.SYS):
            g.game_system = Game_System()
        if _ruby_truthy(TitleReset.TIM):
            g.game_timer = Game_Timer()
        if _ruby_truthy(TitleReset.MES):
            g.game_message = Game_Message()
        if _ruby_truthy(TitleReset.SWI):
            g.game_switches = Game_Switches()
        if _ruby_truthy(TitleReset.VAR):
            g.game_variables = Game_Variables()
        if _ruby_truthy(TitleReset.SEL):
            g.game_self_switches = Game_SelfSwitches()
        if _ruby_truthy(TitleReset.ACT):
            g.game_actors = Game_Actors()
        if _ruby_truthy(TitleReset.PAR):
            g.game_party = Game_Party()
        if _ruby_truthy(TitleReset.TRO):
            g.game_troop = Game_Troop()
        if _ruby_truthy(TitleReset.MAP):
            g.game_map = Game_Map()
        if _ruby_truthy(TitleReset.PLA):
            g.game_player = Game_Player()
        return self.start_create_game_objects()
Scene_Title = _reopen_class(Scene_Title, _base_Scene_Title)
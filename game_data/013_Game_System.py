# Transpiled by SnakeOil
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('save_disabled')
    attr_accessor('menu_disabled')
    attr_accessor('encounter_disabled')
    attr_accessor('formation_disabled')
    attr_accessor('battle_count')
    attr_reader('save_count')
    attr_reader('version_id')

    def __init__(self):
        self._save_disabled = False
        self._menu_disabled = False
        self._encounter_disabled = False
        self._formation_disabled = False
        self._battle_count = 0
        self._save_count = 0
        self._version_id = 0
        self._window_tone = None
        self._battle_bgm = None
        self._battle_end_me = None
        self._saved_bgm = None

    def japanese_is(self):
        return g.data_system.japanese()

    def window_tone(self):
        return self._window_tone or g.data_system.window_tone()

    def set_window_tone(self, window_tone):
        self._window_tone = window_tone

    def battle_bgm(self):
        return self._battle_bgm or g.data_system.battle_bgm()

    def set_battle_bgm(self, battle_bgm):
        self._battle_bgm = battle_bgm

    def battle_end_me(self):
        return self._battle_end_me or g.data_system.battle_end_me()

    def set_battle_end_me(self, battle_end_me):
        self._battle_end_me = battle_end_me

    def on_before_save(self):
        self._save_count += 1
        self._version_id = g.data_system.version_id()
        self._frames_on_save = Graphics.frame_count()
        self._bgm_on_save = RPG.BGM.last()
        self._bgs_on_save = RPG.BGS.last()

    def on_after_load(self):
        Graphics.frame_count = self._frames_on_save
        self._bgm_on_save.play()
        return self._bgs_on_save.play()

    def playtime(self):
        return Graphics.frame_count() / Graphics.frame_rate()

    def playtime_s(self):
        hour = self.playtime() / 60 / 60
        min = self.playtime() / 60 % 60
        sec = self.playtime() % 60
        return sprintf(RubyString('%02d:%02d:%02d'), hour, min, sec)

    def save_bgm(self):
        self._saved_bgm = RPG.BGM.last()

    def replay_bgm(self):
        if _ruby_truthy(self._saved_bgm):
            return self._saved_bgm.replay()
Game_System = _reopen_class(Game_System, _base_Game_System)
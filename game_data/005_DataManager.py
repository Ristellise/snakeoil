# Transpiled by SnakeOil
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):
    _last_savefile_index = 0

    @_classmethod
    def init(self):
        self._last_savefile_index = 0
        self.load_database()
        self.create_game_objects()
        if _ruby_truthy(g.BTEST):
            return self.setup_battle_test()

    @_classmethod
    def load_database(self):
        if _ruby_truthy(g.BTEST):
            return self.load_battle_test_database()
        else:
            self.load_normal_database()
            return self.check_player_location()

    @_classmethod
    def load_normal_database(self):
        g.data_actors = load_data(RubyString('Data/Actors.rvdata2'))
        g.data_classes = load_data(RubyString('Data/Classes.rvdata2'))
        g.data_skills = load_data(RubyString('Data/Skills.rvdata2'))
        g.data_items = load_data(RubyString('Data/Items.rvdata2'))
        g.data_weapons = load_data(RubyString('Data/Weapons.rvdata2'))
        g.data_armors = load_data(RubyString('Data/Armors.rvdata2'))
        g.data_enemies = load_data(RubyString('Data/Enemies.rvdata2'))
        g.data_troops = load_data(RubyString('Data/Troops.rvdata2'))
        g.data_states = load_data(RubyString('Data/States.rvdata2'))
        g.data_animations = load_data(RubyString('Data/Animations.rvdata2'))
        g.data_tilesets = load_data(RubyString('Data/Tilesets.rvdata2'))
        g.data_common_events = load_data(RubyString('Data/CommonEvents.rvdata2'))
        g.data_system = load_data(RubyString('Data/System.rvdata2'))
        g.data_mapinfos = load_data(RubyString('Data/MapInfos.rvdata2'))

    @_classmethod
    def load_battle_test_database(self):
        g.data_actors = load_data(RubyString('Data/BT_Actors.rvdata2'))
        g.data_classes = load_data(RubyString('Data/BT_Classes.rvdata2'))
        g.data_skills = load_data(RubyString('Data/BT_Skills.rvdata2'))
        g.data_items = load_data(RubyString('Data/BT_Items.rvdata2'))
        g.data_weapons = load_data(RubyString('Data/BT_Weapons.rvdata2'))
        g.data_armors = load_data(RubyString('Data/BT_Armors.rvdata2'))
        g.data_enemies = load_data(RubyString('Data/BT_Enemies.rvdata2'))
        g.data_troops = load_data(RubyString('Data/BT_Troops.rvdata2'))
        g.data_states = load_data(RubyString('Data/BT_States.rvdata2'))
        g.data_animations = load_data(RubyString('Data/BT_Animations.rvdata2'))
        g.data_tilesets = load_data(RubyString('Data/BT_Tilesets.rvdata2'))
        g.data_common_events = load_data(RubyString('Data/BT_CommonEvents.rvdata2'))
        g.data_system = load_data(RubyString('Data/BT_System.rvdata2'))

    @_classmethod
    def check_player_location(self):
        if _ruby_truthy(g.data_system.start_map_id() == 0):
            msgbox(Vocab.PlayerPosError)
            return exit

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

    @_classmethod
    def setup_new_game(self):
        self.create_game_objects()
        g.game_party.setup_starting_members()
        g.game_map.setup(g.data_system.start_map_id())
        g.game_player.moveto(g.data_system.start_x(), g.data_system.start_y())
        g.game_player.refresh()
        Graphics.frame_count = 0

    @_classmethod
    def setup_battle_test(self):
        g.game_party.setup_battle_test()
        BattleManager.setup(g.data_system.test_troop_id())
        return BattleManager.play_battle_bgm()

    @_classmethod
    def save_file_exists_is(self):
        return Dir.glob(RubyString('Save*.rvdata2')).empty_is()

    @_classmethod
    def savefile_max(self):
        return 16

    @_classmethod
    def make_filename(self, index):
        return sprintf(RubyString('Save%02d.rvdata2'), index + 1)

    @_classmethod
    def save_game(self, index):
        try:
            self.save_game_without_rescue(index)
        except Exception:
            self.delete_save_file(index)

    @_classmethod
    def load_game(self, index):
        return _rescue(lambda: self.load_game_without_rescue(index), False)

    @_classmethod
    def load_header(self, index):
        return _rescue(lambda: self.load_header_without_rescue(index), None)

    @_classmethod
    def save_game_without_rescue(self, index):

        def _block_834(file):
            g.game_system.on_before_save()
            Marshal.dump(self.make_save_header(), file)
            Marshal.dump(self.make_save_contents(), file)
            self._last_savefile_index = index
        File.open(self.make_filename(index), RubyString('wb'), _block_834)
        return True

    @_classmethod
    def load_game_without_rescue(self, index):

        def _block_835(file):
            Marshal.load(file)
            self.extract_save_contents(Marshal.load(file))
            self.reload_map_if_updated()
            self._last_savefile_index = index
        File.open(self.make_filename(index), RubyString('rb'), _block_835)
        return True

    @_classmethod
    def load_header_without_rescue(self, index):

        def _block_836(file):
            return Marshal.load(file)
        File.open(self.make_filename(index), RubyString('rb'), _block_836)
        return None

    @_classmethod
    def delete_save_file(self, index):
        return _rescue(lambda: File.delete(self.make_filename(index)), None)

    @_classmethod
    def make_save_header(self):
        header = Hash({})
        _aset(header, 'characters', g.game_party.characters_for_savefile())
        _aset(header, 'playtime_s', g.game_system.playtime_s())
        return header

    @_classmethod
    def make_save_contents(self):
        contents = Hash({})
        _aset(contents, 'system', g.game_system)
        _aset(contents, 'timer', g.game_timer)
        _aset(contents, 'message', g.game_message)
        _aset(contents, 'switches', g.game_switches)
        _aset(contents, 'variables', g.game_variables)
        _aset(contents, 'self_switches', g.game_self_switches)
        _aset(contents, 'actors', g.game_actors)
        _aset(contents, 'party', g.game_party)
        _aset(contents, 'troop', g.game_troop)
        _aset(contents, 'map', g.game_map)
        _aset(contents, 'player', g.game_player)
        return contents

    @_classmethod
    def extract_save_contents(self, contents):
        g.game_system = contents['system']
        g.game_timer = contents['timer']
        g.game_message = contents['message']
        g.game_switches = contents['switches']
        g.game_variables = contents['variables']
        g.game_self_switches = contents['self_switches']
        g.game_actors = contents['actors']
        g.game_party = contents['party']
        g.game_troop = contents['troop']
        g.game_map = contents['map']
        g.game_player = contents['player']

    @_classmethod
    def reload_map_if_updated(self):
        if _ruby_truthy(g.game_system.version_id() != g.data_system.version_id()):
            g.game_map.setup(g.game_map.map_id())
            g.game_player.center(g.game_player.x(), g.game_player.y())
            return g.game_player.make_encounter_count()

    @_classmethod
    def savefile_time_stamp(self, index):
        return _rescue(lambda: File.mtime(self.make_filename(index)), Time.at(0))

    @_classmethod
    def latest_savefile_index(self):

        def _block_837(i):
            return self.savefile_time_stamp(i)
        return _RGSS.times(self.savefile_max()).max_by(_block_837)

    @_classmethod
    def last_savefile_index(self):
        return self._last_savefile_index
DataManager = _reopen_class(DataManager, _base_DataManager)
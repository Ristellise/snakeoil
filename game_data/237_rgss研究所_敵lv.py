# Transpiled by SnakeOil
if _ruby_truthy(g.rgsslab == None):
    g.rgsslab = Hash({})
_aset(g.rgsslab, RubyString('敵レベル実装'), True)
if _ruby_truthy(g.rgsslab[RubyString('敵レベル実装')]):
    _base_RGSSLAB = globals().get('RGSSLAB', RubyObject)

    class RGSSLAB(_base_RGSSLAB):
        pass
    RGSSLAB = _reopen_class(RGSSLAB, _base_RGSSLAB)
    _base_RGSSLAB = globals().get('RGSSLAB', RubyObject)

    class RGSSLAB(_base_RGSSLAB):
        _base_Enemy_Level = getattr(_base_RGSSLAB, 'Enemy_Level', RubyObject)

        class Enemy_Level(_base_Enemy_Level):
            TYPE = RubyString('個別指定')
            MAX_LEVEL = 999
            NAME_FLAG = True
            NAME_STRING = RubyString(' Lv.')
            INVISIBLE_STRING = RubyString('???')
            INVISIBLE_NOTE = RubyString('レベルを隠す')
            VISIBLE_SW_NOTE = RubyString('スイッチ番号：')
            VISIBLE_TURN_NOTE = RubyString('ターン数：')
            VISIBLE_STATE_NOTE = RubyString('ステートID：')
            HIDE_NOTE = RubyString('レベル非表示')
    _base_RGSSLAB = globals().get('RGSSLAB', RubyObject)

    class RGSSLAB(_base_RGSSLAB):
        _base_Enemy_Level = getattr(_base_RGSSLAB, 'Enemy_Level', RubyObject)

        class Enemy_Level(_base_Enemy_Level):
            MATERIAL_NAME = RubyString('敵レベル実装')
            VERSION = 1
            RELEASE = 20120521
    _base_Game_System = globals().get('Game_System', RubyObject)

    class Game_System(_base_Game_System):
        attr_accessor('rgsslab033')
        enemy_level_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

        def __init__(self):
            self.enemy_level_initialize()
            self._rgsslab033 = RgssLab_033()
    Game_System = _reopen_class(Game_System, _base_Game_System)
    _base_RgssLab_033 = globals().get('RgssLab_033', RubyObject)

    class RgssLab_033(_base_RgssLab_033):
        RGSSLAB_033 = RGSSLAB.Enemy_Level
        attr_accessor('name_flag')
        attr_reader('enemy_list')
        attr_accessor('max_level')
        attr_accessor('fix')
        attr_accessor('level_type')

        def __init__(self):
            self._name_flag = self.RGSSLAB_033.NAME_FLAG
            self._enemy_list = self.RGSSLAB_033_01.LIST.dup() if _ruby_truthy(g.rgsslab[RubyString('敵レベル実装・個別指定')]) else Hash({})
            self._max_level = self.RGSSLAB_033.MAX_LEVEL
            self._fix = 1
            self._level_type = self.RGSSLAB_033.TYPE
    RgssLab_033 = _reopen_class(RgssLab_033, _base_RgssLab_033)
    _base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

    class Game_Enemy(_base_Game_Enemy):
        RGSSLAB_033 = RGSSLAB.Enemy_Level
        attr_reader('level')

        def __init__(self, index, enemy_id):
            super().__init__()
            self._index = index
            self._enemy_id = enemy_id
            enemy = g.data_enemies[self._enemy_id]
            self._original_name = enemy.name()
            self._letter = RubyString('')
            self._plural = False
            self._screen_x = 0
            self._screen_y = 0
            self._battler_name = enemy.battler_name()
            self._battler_hue = enemy.battler_hue()
            if _ruby_truthy(g.rgsslab[RubyString('敵レベル実装')]):
                self.enemy_level_initialize()
            self._hp = self.mhp()
            self._mp = self.mmp()
            if _ruby_truthy(g.rgsslab[RubyString('アイテムスティール')]):
                self.item_steal_initialize()
            if _ruby_truthy(g.rgsslab[RubyString('所持金スティール')]):
                self.gold_steal_initialize()
            if _ruby_truthy(g.rgsslab[RubyString('パラメータの追加')]):
                self.append_parameter_initialize()

        def enemy_level_initialize(self):
            self._level = self.initial_level()
            return self.level_correct()

        def initial_level(self):
            if g.game_system.rgsslab033().level_type() == RubyString('個別指定'):
                return self.initial_individual_designation()
            elif g.game_system.rgsslab033().level_type() == RubyString('平均'):
                return self.initial_average()
            elif g.game_system.rgsslab033().level_type() == RubyString('最大'):
                return self.initial_max()
            elif g.game_system.rgsslab033().level_type() == RubyString('最小'):
                return self.initial_min()
            elif g.game_system.rgsslab033().level_type() == RubyString('ランダム'):
                return self.initial_random()
            elif g.game_system.rgsslab033().level_type() == RubyString('無効'):
                return 1
            elif g.game_system.rgsslab033().level_type() == RubyString('固定'):
                return Array([Array([g.game_system.rgsslab033().fix(), 1]).max(), g.game_system.rgsslab033().max_level()]).min()
            else:
                return 1

        def initial_individual_designation(self):
            if not _ruby_truthy(g.rgsslab[RubyString('敵レベル実装・個別指定')]):
                return 1
            return g.game_system.rgsslab033().enemy_list()[self._enemy_id] if _ruby_truthy(g.game_system.rgsslab033().enemy_list()[self._enemy_id]) else 1

        def initial_average(self):
            n = 0
            for i in range(0, len(g.game_party.members())):
                n += g.game_party.members()[i].level()
            return Array([Array([n / len(g.game_party.members()), 1]).max(), g.game_system.rgsslab033().max_level()]).min()

        def initial_max(self):
            return Array([Array([g.game_party.highest_level(), 1]).max(), g.game_system.rgsslab033().max_level()]).min()

        def initial_min(self):
            result = 0
            for i in range(0, len(g.game_party.members())):
                if _ruby_truthy(i == 0):
                    result = g.game_party.members()[i].level()
                    continue
                if _ruby_truthy(result > g.game_party.members()[i].level()):
                    result = g.game_party.members()[i].level()
            return Array([Array([result, 1]).max(), g.game_system.rgsslab033().max_level()]).min()

        def initial_random(self):
            return rand(g.game_system.rgsslab033().max_level() + 1)

        def level_correct(self):
            if _ruby_truthy(self._level < 1):
                self._level = 1
            elif _ruby_truthy(g.game_system.rgsslab033().max_level() < 1):
                return
            elif _ruby_truthy(g.game_system.rgsslab033().max_level() < self._level):
                self._level = g.game_system.rgsslab033().max_level()
                self._hp = Array([self._hp, self.mhp()]).min()
                self._mp = Array([self._mp, self.mmp()]).min()
                if _ruby_truthy(g.rgsslab[RubyString('パラメータの追加')]):
                    return self.max_check()
            elif True:
                pass

        def set_level(self, new_level):
            self._level = new_level
            return self.level_correct()
        default_name = locals().get('name') or getattr(_base_Game_Enemy, 'name', None)

        def name(self):
            if not _ruby_truthy(g.game_system.rgsslab033().name_flag()):
                return self.default_name()
            enemy_name = self._original_name
            enemy_name += self.letter() if _ruby_truthy(self._plural) else RubyString('')
            if _ruby_truthy(g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::HIDE_NOTE}\\\\]'] != None):
                return enemy_name
            if not _ruby_truthy(g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::INVISIBLE_NOTE}\\\\]'] != None):
                enemy_name += self.RGSSLAB_033.NAME_STRING + str(self._level)
                return enemy_name
            flag = False
            if _ruby_truthy(g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::VISIBLE_SW_NOTE}([0-9]+)\\\\]'] != None):
                value = g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::VISIBLE_SW_NOTE}([0-9]+)\\\\]']
                if _ruby_truthy(int(value.scan('[0-9]')[0]) >= 10000):
                    if _ruby_truthy(g.rgsslab[RubyString('スイッチ拡張')]):
                        if _ruby_truthy(g.game_switches_ex[int(value.scan('[0-9]')[0]) - 10000]):
                            flag = True
                if _ruby_truthy(int(value.scan('[0-9]')[0]) < 10000):
                    if _ruby_truthy(g.game_switches[int(value.scan('[0-9]')[0])]):
                        flag = True
            if _ruby_truthy(g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::VISIBLE_TURN_NOTE}([0-9]+)\\\\]'] != None):
                value = g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::VISIBLE_TURN_NOTE}([0-9]+)\\\\]']
                if _ruby_truthy(g.game_troop.turn_count() >= int(value.scan('[0-9]')[0])):
                    flag = True
            if _ruby_truthy(g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::VISIBLE_STATE_NOTE}([0-9]+)\\\\]'] != None):
                value = g.data_enemies[self._enemy_id].note()['\\\\[#{RGSSLAB_033::VISIBLE_STATE_NOTE}([0-9]+)\\\\]']
                if _ruby_truthy(self.state_is(int(value.scan('[0-9]')[0]))):
                    flag = True
            enemy_name += self.RGSSLAB_033.NAME_STRING + (str(self._level) if _ruby_truthy(flag) else self.RGSSLAB_033.INVISIBLE_STRING)
            return enemy_name
    Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
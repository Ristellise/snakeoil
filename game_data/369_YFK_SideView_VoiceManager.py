# Transpiled by SnakeOil
_base_SVM = globals().get('SVM', RubyObject)

class SVM(_base_SVM):
    VC_VOL = 100
    VC_PIT = 100
    ON_VOICE_ACTOR = Array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ON_VOICE_ENEMY = Array([4, 5, 6, 7, 11, 12, 13, 14, 15, 16, 17, 18, 19, 25, 26, 27, 28, 31, 37, 38, 42, 43, 44])
    LOCATION_DIR = RubyString('Audio/Voice/')
    LOCATION_DIR_VOICE = Array([RubyString('actor0'), RubyString('enemy0')])
    MLT_AT_SKILL_ID = Array([])
    AT_VC_ON_SKILL_ID = Array([])
    ON_COMMAND_VC = True
    COM_WORD = RubyString('turn')
    AT_WORD = RubyString('attack')
    CT_WORD = RubyString('counter')
    SK_WORD = RubyString('skill')
    SSK_WORD = RubyString('spsk')
    DESIGN_ID = Array([0, 26, 27])
    IT_WORD = RubyString('item')
    GD_WORD = RubyString('guard')
    DMG_WORD = RubyString('damage')
    DYG_WORD = RubyString('dying')
    DED_WORD = RubyString('dead')
    REC_WORD = RubyString('recovery')
    MIS_WORD = RubyString('miss')
    EVA_WORD = RubyString('eva')
    CRI_WORD = RubyString('critical')
    ST_WORD = RubyString('in_battle')
    ED_WORD = RubyString('end_battle')
    ESS_WORD = RubyString('escape_sus')
    FAI_WORD = RubyString('escape_fai')
    CUT_WORD = RubyString('cut')
    CUT_WORD2 = RubyString('Cut')

    @_classmethod
    def last_index(self):
        return self._last_index

    @_classmethod
    def ok_voice_is(self, ok):
        if _ruby_truthy('expression'):
            g.game_system.ok_voice = ok

    @_classmethod
    def subject_start_end(self, judge):
        size = len(g.game_party.battle_members())
        self._states = Array([])
        for i in range(0, size):
            _aset(self._states, i, Array([]))
        self._states_enemy = Array([])
        for i in range(0, len(g.game_troop.members())):
            _aset(self._states_enemy, i, Array([]))
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if judge == 0:
            self._last_index = 0

            def _block_1617():
                index = rand(size)
                if not _ruby_truthy(g.game_party.battle_members()[index].dead_is()):
                    self._subject = g.game_party.battle_members()[index]
                    self._last_id = self._subject.id()
                    raise BreakFromBlock()
            loop(_block_1617)
            self.start_voice()
        elif judge == 1:
            self._subject = g.game_party.battle_members()[self._last_index]
            if _ruby_truthy(g.game_troop.all_dead_is()):
                self.end_voice()
        self._subject = None

    @_classmethod
    def escape(self, judge):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        size = len(g.game_party.battle_members())

        def _block_1618():
            index = rand(size)
            if not _ruby_truthy(g.game_party.battle_members()[index].dead_is()):
                self._subject = g.game_party.battle_members()[index]
                raise BreakFromBlock()
        loop(_block_1618)
        if judge == 0:
            self.ess_voice()
        elif judge == 1:
            self.esf_voice()
        self._subject = None

    @_classmethod
    def start_voice(self):
        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{self._subject.id()}/')
        if not _ruby_truthy(self.ON_VOICE_ACTOR.include_is(self._subject.id())):
            return
        if not _ruby_truthy(self.voice_directory_is(pass_)):
            return
        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
        voice = Array([])

        def _block_1619(i):
            data = voice_ary[i]
            if _ruby_truthy(data['#{ST_WORD}']):
                return voice.push(data)
        _RGSS.each(range(0, len(voice_ary)), _block_1619)
        if _ruby_truthy(voice.empty_is()):
            return
        pass_ += voice[rand(len(voice))]
        if not _ruby_truthy(self.voice_file_is(pass_)):
            return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def end_voice(self):
        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{self._last_id}/')
        if not _ruby_truthy(self.ON_VOICE_ACTOR.include_is(self._last_id)):
            return
        if not _ruby_truthy(self.voice_directory_is(pass_)):
            return
        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
        voice = Array([])

        def _block_1620(i):
            data = voice_ary[i]
            if _ruby_truthy(data['#{ED_WORD}']):
                return voice.push(data)
        _RGSS.each(range(0, len(voice_ary)), _block_1620)
        if _ruby_truthy(voice.empty_is()):
            return
        pass_ += voice[rand(len(voice))]
        if not _ruby_truthy(self.voice_file_is(pass_)):
            return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def ess_voice(self):
        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{self._subject.id()}/')
        if not _ruby_truthy(self.ON_VOICE_ACTOR.include_is(self._subject.id())):
            return
        if not _ruby_truthy(self.voice_directory_is(pass_)):
            return
        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
        voice = Array([])

        def _block_1621(i):
            data = voice_ary[i]
            if _ruby_truthy(data['#{ESS_WORD}']):
                return voice.push(data)
        _RGSS.each(range(0, len(voice_ary)), _block_1621)
        if _ruby_truthy(voice.empty_is()):
            return
        pass_ += voice[rand(len(voice))]
        if not _ruby_truthy(self.voice_file_is(pass_)):
            return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def esf_voice(self):
        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{self._subject.id()}/')
        if not _ruby_truthy(self.ON_VOICE_ACTOR.include_is(self._subject.id())):
            return
        if not _ruby_truthy(self.voice_directory_is(pass_)):
            return
        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
        voice = Array([])

        def _block_1622(i):
            data = voice_ary[i]
            if _ruby_truthy(data['#{FAI_WORD}']):
                return voice.push(data)
        _RGSS.each(range(0, len(voice_ary)), _block_1622)
        if _ruby_truthy(voice.empty_is()):
            return
        pass_ += voice[rand(len(voice))]
        if not _ruby_truthy(self.voice_file_is(pass_)):
            return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def cut_voice(self, subject):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if _ruby_truthy(isinstance(subject, Game_Actor)):
            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{subject.id()}/')
        else:
            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{subject.id()}/')
        if not _ruby_truthy(self.voice_directory_is(pass_)):
            return
        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
        voice = Array([])

        def _block_1623(i):
            data = voice_ary[i]
            if _ruby_truthy(data['#{CUT_WORD}']):
                return voice.push(data)
        _RGSS.each(range(0, len(voice_ary)), _block_1623)
        if _ruby_truthy(voice.empty_is()):
            return
        pass_ += voice[rand(len(voice))]
        if not _ruby_truthy(self.voice_file_is(pass_)):
            return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def subject_trun(self):
        if not _ruby_truthy(self.ON_COMMAND_VC):
            return
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{BattleManager.actor().id()}/')
        if not _ruby_truthy(self.voice_directory_is(pass_)):
            return
        self._last_id = BattleManager.actor().id()
        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
        voice = Array([])

        def _block_1624(i):
            data = voice_ary[i]
            if _ruby_truthy(data['#{COM_WORD}']):
                return voice.push(data)
        _RGSS.each(range(0, len(voice_ary)), _block_1624)
        if _ruby_truthy(voice.empty_is()):
            return
        pass_ += voice[rand(len(voice))]
        if not _ruby_truthy(self.voice_file_is(pass_)):
            return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def attack(self, battler, targets):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if _ruby_truthy(battler.current_action() is None):
            return
        item = battler.current_action().item()
        if _ruby_truthy(item is None):
            return
        if _ruby_truthy(((not self.MLT_AT_SKILL_ID.include_is(item.id()) and isinstance(item, RPG.Skill)) and item.repeats() == 1) and (not self.AT_VC_ON_SKILL_ID.include_is(item.id()))):
            if not _ruby_truthy(battler.current_action().attack_is()):
                return
        if _ruby_truthy(isinstance(item, RPG.Item)):
            return
        if _ruby_truthy(isinstance(battler, Game_Actor)):
            self._last_index = battler.index()
            self._last_id = battler.id()
            if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(battler.id())):
                for target in targets:
                    if _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and (not target.result().critical())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1625(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{AT_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1625)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    elif _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and target.result().critical()):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1626(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{CRI_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1626)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    elif _ruby_truthy(target.result().evaded() or target.result().missed()):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1627(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{MIS_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1627)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    elif True:
                        pass
        elif _ruby_truthy(self.ON_VOICE_ENEMY.include_is(battler.id())):
            for target in targets:
                if _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and (not target.result().critical())):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1628(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{AT_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1628)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and target.result().critical()):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1629(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{CRI_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1629)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif _ruby_truthy(target.result().evaded() or target.result().missed()):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1630(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{MIS_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1630)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif True:
                    pass

    @_classmethod
    def counter(self, battler, targets, on_counter=None):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if _ruby_truthy(isinstance(battler, Game_Actor)):
            self._last_index = battler.index()
            if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(battler.id())):
                self._last_id = battler.id()
                for target in Array([targets]):
                    if _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and (not target.result().critical())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1631(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{CT_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1631)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    elif _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and target.result().critical()):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1632(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{CRI_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1632)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    elif _ruby_truthy(target.result().evaded() or target.result().missed()):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1633(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{MIS_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1633)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    elif True:
                        pass
        elif _ruby_truthy(self.ON_VOICE_ENEMY.include_is(battler.id())):
            for target in Array([targets]):
                if _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and (not target.result().critical())):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1634(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{CT_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1634)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif _ruby_truthy(((target.result().hp_damage() > 0 or target.result().mp_damage() > 0) or target.result().tp_damage() > 0) and target.result().critical()):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1635(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{CRI_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1635)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif _ruby_truthy(target.result().evaded() or target.result().missed()):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1636(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{MIS_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1636)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif True:
                    pass

    @_classmethod
    def skill(self, battler):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if _ruby_truthy(battler.current_action() is None):
            return
        if _ruby_truthy(battler.current_action().attack_is()):
            return
        item = battler.current_action().item()
        if not _ruby_truthy(isinstance(item, RPG.Skill)):
            return
        if _ruby_truthy(battler.guard_skill_id() == item.id()):
            if _ruby_truthy(isinstance(battler, Game_Actor)):
                self._last_index = battler.index()
                self._last_id = battler.id()
                if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(battler.id())):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1637(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{GD_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1637)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
            elif _ruby_truthy(self.ON_VOICE_ENEMY.include_is(battler.id())):
                pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                if not _ruby_truthy(self.voice_directory_is(pass_)):
                    return
                voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                voice = Array([])

                def _block_1638(i):
                    data = voice_ary[i]
                    if _ruby_truthy(data['#{GD_WORD}']):
                        return voice.push(data)
                _RGSS.each(range(0, len(voice_ary)), _block_1638)
                if _ruby_truthy(voice.empty_is()):
                    return
                pass_ += voice[rand(len(voice))]
                if not _ruby_truthy(self.voice_file_is(pass_)):
                    return
                Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
            return
        if _ruby_truthy(self.DESIGN_ID.include_is(item.id())):
            if _ruby_truthy(isinstance(battler, Game_Actor)):
                self._last_index = battler.index()
                self._last_id = battler.id()
                if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(battler.id())):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1639(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data.match('#{SSK_WORD + item.id.to_s}')):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1639)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                return
            else:
                if _ruby_truthy(self.ON_VOICE_ENEMY.include_is(battler.id())):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1640(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data.match('#{SSK_WORD + item.id.to_s}')):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1640)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                return
        if _ruby_truthy(item.damage().recover_is()):
            return
        if _ruby_truthy(item.damage().none_is()):
            return
        if _ruby_truthy(isinstance(battler, Game_Actor)):
            if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(battler.id())):
                self._last_index = battler.index()
                self._last_id = battler.id()
                pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                if not _ruby_truthy(self.voice_directory_is(pass_)):
                    return
                voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                voice = Array([])

                def _block_1641(i):
                    data = voice_ary[i]
                    if _ruby_truthy(data['#{SK_WORD}']):
                        return voice.push(data)
                _RGSS.each(range(0, len(voice_ary)), _block_1641)
                if _ruby_truthy(voice.empty_is()):
                    return
                pass_ += voice[rand(len(voice))]
                if not _ruby_truthy(self.voice_file_is(pass_)):
                    return
                return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
        elif _ruby_truthy(self.ON_VOICE_ENEMY.include_is(battler.id())):
            self._last_index = battler.index()
            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{battler.id()}/')
            if not _ruby_truthy(self.voice_directory_is(pass_)):
                return
            voice_ary = Dir.entries(RubyString(f'./{pass_}'))
            voice = Array([])

            def _block_1642(i):
                data = voice_ary[i]
                if _ruby_truthy(data['#{SK_WORD}']):
                    return voice.push(data)
            _RGSS.each(range(0, len(voice_ary)), _block_1642)
            if _ruby_truthy(voice.empty_is()):
                return
            pass_ += voice[rand(len(voice))]
            if not _ruby_truthy(self.voice_file_is(pass_)):
                return
            return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def item(self, battler):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if _ruby_truthy(battler.current_action().attack_is()):
            return
        item = battler.current_action().item()
        if not _ruby_truthy(isinstance(item, RPG.Item)):
            return
        if _ruby_truthy(isinstance(battler, Game_Actor)):
            self._last_index = battler.index()
            self._last_id = battler.id()
            if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(battler.id())):
                pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{battler.id()}/')
                if not _ruby_truthy(self.voice_directory_is(pass_)):
                    return
                voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                voice = Array([])

                def _block_1643(i):
                    data = voice_ary[i]
                    if _ruby_truthy(data['#{IT_WORD}']):
                        return voice.push(data)
                _RGSS.each(range(0, len(voice_ary)), _block_1643)
                if _ruby_truthy(voice.empty_is()):
                    return
                pass_ += voice[rand(len(voice))]
                if not _ruby_truthy(self.voice_file_is(pass_)):
                    return
        return Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)

    @_classmethod
    def damage(self, targets, battler, on_counter):
        if _ruby_truthy('expression'):
            if not _ruby_truthy(g.game_system.ok_voice()):
                return
        if _ruby_truthy(on_counter):
            for target in targets:
                if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                    pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                    if not _ruby_truthy(self.voice_directory_is(pass_)):
                        return
                    voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                    voice = Array([])

                    def _block_1644(i):
                        data = voice_ary[i]
                        if _ruby_truthy(data['#{EVA_WORD}']):
                            return voice.push(data)
                    _RGSS.each(range(0, len(voice_ary)), _block_1644)
                    if _ruby_truthy(voice.empty_is()):
                        return
                    pass_ += voice[rand(len(voice))]
                    if not _ruby_truthy(self.voice_file_is(pass_)):
                        return
                    Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                _aset(self._states, target.index(), target.result().added_states().dup())
            return
        for target in targets:
            if _ruby_truthy(isinstance(target, Game_Actor)):
                if _ruby_truthy(target.id() == battler.id() and isinstance(battler, Game_Actor)):
                    return
                if _ruby_truthy(target.result().hp_damage() < 0 and target.id() != battler.id()):
                    if _ruby_truthy(isinstance(target, Game_Actor)):
                        if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                            if not _ruby_truthy(self.voice_directory_is(pass_)):
                                return
                            voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                            voice = Array([])

                            def _block_1645(i):
                                data = voice_ary[i]
                                if _ruby_truthy(data['#{REC_WORD}']):
                                    return voice.push(data)
                            _RGSS.each(range(0, len(voice_ary)), _block_1645)
                            if _ruby_truthy(voice.empty_is()):
                                return
                            pass_ += voice[rand(len(voice))]
                            if not _ruby_truthy(self.voice_file_is(pass_)):
                                return
                            Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                            return
                if _ruby_truthy(not battler.current_action() is None):
                    item = battler.current_action().item()
                if _ruby_truthy(isinstance(item, RPG.Item)):
                    if _ruby_truthy(item.for_dead_friend_is()):
                        if _ruby_truthy(isinstance(target, Game_Actor)):
                            if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                                pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                                if not _ruby_truthy(self.voice_directory_is(pass_)):
                                    return
                                voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                                voice = Array([])

                                def _block_1646(i):
                                    data = voice_ary[i]
                                    if _ruby_truthy(data['#{REC_WORD}']):
                                        return voice.push(data)
                                _RGSS.each(range(0, len(voice_ary)), _block_1646)
                                if _ruby_truthy(voice.empty_is()):
                                    return
                                pass_ += voice[rand(len(voice))]
                                if not _ruby_truthy(self.voice_file_is(pass_)):
                                    return
                                Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                                return
                if _ruby_truthy(target.dead_is()):
                    if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1647(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{DED_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1647)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    return
                if _ruby_truthy(target.dying_is() and target.result().hp_damage() > 0):
                    if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1648(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{DYG_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1648)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    _aset(self._states, target.index(), target.result().added_states().dup())
                elif _ruby_truthy(target.result().hp_damage() > 0 or (self._states[target.index()] != target.result().added_states() and (not isinstance(battler, Game_Actor)))):
                    if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1649(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{DMG_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1649)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    _aset(self._states, target.index(), target.result().added_states().dup())
                elif _ruby_truthy(((((target.result().evaded() or battler.result().missed()) or target.result().missed()) or target.result().hp_damage() == 0) or target.result().mp_damage() == 0) or target.result().tp_damage() == 0):
                    if _ruby_truthy(isinstance(target, Game_Actor)):
                        if _ruby_truthy(isinstance(battler, Game_Actor)):
                            return
                        if _ruby_truthy(self.ON_VOICE_ACTOR.include_is(target.id())):
                            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[0] + RubyString(f'{target.id()}/')
                            if not _ruby_truthy(self.voice_directory_is(pass_)):
                                return
                            voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                            voice = Array([])

                            def _block_1650(i):
                                data = voice_ary[i]
                                if _ruby_truthy(data['#{EVA_WORD}']):
                                    return voice.push(data)
                            _RGSS.each(range(0, len(voice_ary)), _block_1650)
                            if _ruby_truthy(voice.empty_is()):
                                return
                            pass_ += voice[rand(len(voice))]
                            if not _ruby_truthy(self.voice_file_is(pass_)):
                                return
                            Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                        _aset(self._states, target.index(), target.result().added_states().dup())
                elif True:
                    pass
            else:
                if _ruby_truthy(target.id() == battler.id() and isinstance(battler, Game_Enemy)):
                    return
                if _ruby_truthy(target.dead_is()):
                    if _ruby_truthy(self.ON_VOICE_ENEMY.include_is(target.id())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{target.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1651(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{DED_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1651)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    return
                if _ruby_truthy(target.dying_is()):
                    if _ruby_truthy(self.ON_VOICE_ENEMY.include_is(target.id())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{target.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1652(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{DYG_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1652)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    _aset(self._states_enemy, target.index(), target.result().added_states().dup())
                elif _ruby_truthy(target.result().hp_damage() > 0 or (self._states[target.index()] != target.result().added_states() and (not isinstance(battler, Game_Enemy)))):
                    if _ruby_truthy(self.ON_VOICE_ENEMY.include_is(target.id())):
                        pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{target.id()}/')
                        if not _ruby_truthy(self.voice_directory_is(pass_)):
                            return
                        voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                        voice = Array([])

                        def _block_1653(i):
                            data = voice_ary[i]
                            if _ruby_truthy(data['#{DMG_WORD}']):
                                return voice.push(data)
                        _RGSS.each(range(0, len(voice_ary)), _block_1653)
                        if _ruby_truthy(voice.empty_is()):
                            return
                        pass_ += voice[rand(len(voice))]
                        if not _ruby_truthy(self.voice_file_is(pass_)):
                            return
                        Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                    _aset(self._states_enemy, target.index(), target.result().added_states().dup())
                elif _ruby_truthy(target.result().hp_damage() < 0 and target.id() != battler.id()):
                    if _ruby_truthy(isinstance(target, Game_Enemy)):
                        if _ruby_truthy(self.ON_VOICE_ENEMY.include_is(target.id())):
                            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{target.id()}/')
                            if not _ruby_truthy(self.voice_directory_is(pass_)):
                                return
                            voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                            voice = Array([])

                            def _block_1654(i):
                                data = voice_ary[i]
                                if _ruby_truthy(data['#{REC_WORD}']):
                                    return voice.push(data)
                            _RGSS.each(range(0, len(voice_ary)), _block_1654)
                            if _ruby_truthy(voice.empty_is()):
                                return
                            pass_ += voice[rand(len(voice))]
                            if not _ruby_truthy(self.voice_file_is(pass_)):
                                return
                            Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                elif _ruby_truthy(((((target.result().evaded() or battler.result().missed()) or target.result().missed()) or target.result().hp_damage() == 0) or target.result().mp_damage() == 0) or target.result().tp_damage() == 0):
                    if _ruby_truthy(isinstance(target, Game_Enemy)):
                        if _ruby_truthy(isinstance(battler, Game_Enemy)):
                            return
                        if _ruby_truthy(self.ON_VOICE_ENEMY.include_is(target.id())):
                            pass_ = self.LOCATION_DIR + self.LOCATION_DIR_VOICE[1] + RubyString(f'{target.id()}/')
                            if not _ruby_truthy(self.voice_directory_is(pass_)):
                                return
                            voice_ary = Dir.entries(RubyString(f'./{pass_}'))
                            voice = Array([])

                            def _block_1655(i):
                                data = voice_ary[i]
                                if _ruby_truthy(data['#{EVA_WORD}']):
                                    return voice.push(data)
                            _RGSS.each(range(0, len(voice_ary)), _block_1655)
                            if _ruby_truthy(voice.empty_is()):
                                return
                            pass_ += voice[rand(len(voice))]
                            if not _ruby_truthy(self.voice_file_is(pass_)):
                                return
                            Audio.se_play(pass_, self.VC_VOL, self.VC_PIT)
                        _aset(self._states_enemy, target.index(), target.result().added_states().dup())
                elif True:
                    pass

    @_classmethod
    def voice_directory_is(self, pass_):
        if not _ruby_truthy(FileTest.directory_is(pass_)):
            if _ruby_truthy(g.TEST):
                print(RubyString('[error not found dir] The directory could not be found. I interrupted the speech processing.'))
                return
        return FileTest.directory_is(pass_)

    @_classmethod
    def voice_file_is(self, pass_):
        if not _ruby_truthy(FileTest.exist_is(pass_)):
            if _ruby_truthy(g.TEST):
                print(RubyString('[error not found file] There is no data. I can not proceed.'))
                return
        return FileTest.exist_is(pass_)
SVM = _reopen_class(SVM, _base_SVM)
_base_SideView = globals().get('SideView', RubyObject)

class SideView(_base_SideView):

    def sound(self):
        pitch = self._action_data[2]
        vol = self._action_data[3]
        name = self._action_data[4]
        if self._action_data[1] == RubyString('se'):
            if _ruby_truthy(name['#{SVM::CUT_WORD2}']):
                return SVM.cut_voice(self._battler)
            else:
                return Audio.se_play(RubyString('Audio/SE/') + name, vol, pitch)
        elif self._action_data[1] == RubyString('bgm'):
            if _ruby_truthy(self._action_data[4] == RubyString('')):
                name = RPG.BGM.last().name()
            return Audio.bgm_play(RubyString('Audio/BGM/') + name, vol, pitch)
        elif self._action_data[1] == RubyString('bgs'):
            if _ruby_truthy(self._action_data[4] == RubyString('')):
                name = RPG.BGS.last().name()
            return Audio.bgs_play(RubyString('Audio/BGS/') + name, vol, pitch)
SideView = _reopen_class(SideView, _base_SideView)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def process_escape(self):
        g.game_message.add(sprintf(Vocab.EscapeStart, g.game_party.name()))
        success = True if _ruby_truthy(self._preemptive) else rand < self._escape_ratio
        Sound.play_escape()
        if _ruby_truthy(success):
            SVM.escape(0)
            self.process_abort()
            for member in g.game_party.members():
                if _ruby_truthy(member.movable_is()):
                    member.sv().start_action(member.sv().escape())
        else:
            SVM.escape(1)
            self._escape_ratio += 0.1
            g.game_message.add(RubyString('\\.') + Vocab.EscapeFailure)
            g.game_party.clear_actions()
            for member in g.game_party.members():
                if _ruby_truthy(member.movable_is()):
                    member.sv().start_action(member.sv().escape_ng())
        self.wait_for_message()
        return success
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def dying_is(self):
        return self.hp() < self.mhp() / 4
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def terminate(self):
        super().terminate()
        self.dispose_spriteset()
        self._info_viewport.dispose()
        RPG.ME.stop()
        return Audio.se_stop()

    def battle_start(self):
        SVM.subject_start_end(0)
        BattleManager.battle_start()
        self.process_event()
        return self.start_party_command_selection()

    def process_action_end(self):
        SVM.subject_start_end(1)
        self._subject.on_action_end()
        self.refresh_status()
        self._log_window.display_auto_affected_status(self._subject)
        self._log_window.wait_and_clear()
        self._log_window.display_current_state(self._subject)
        self._log_window.wait_and_clear()
        return BattleManager.judge_win_loss()
    svm_battle_n03 = locals().get('turn_start_scene_battle_n03') or getattr(_base_Scene_Battle, 'turn_start_scene_battle_n03', None)

    def turn_start_scene_battle_n03(self):
        return self.svm_battle_n03()
    svm_end_scene_battle_n03 = locals().get('turn_end_scene_battle_n03') or getattr(_base_Scene_Battle, 'turn_end_scene_battle_n03', None)

    def turn_end_scene_battle_n03(self):
        self.svm_end_scene_battle_n03()
        self._counter = None
        self._on_skill = None
        self._repeats = None

    def invoke_item(self, target, item):
        if _ruby_truthy(rand < target.item_cnt(self._subject, item)):
            self._counter = True
            self.invoke_counter_attack(target, item)
        elif _ruby_truthy(rand < target.item_mrf(self._subject, item)):
            self.invoke_magic_reflection(target, item)
        else:
            self.apply_item_effects(self.apply_substitute(target, item), item)
        self._subject.last_target_index = target.index()
    svm_use_item = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        SVM.skill(self._subject)
        SVM.item(self._subject)
        return self.svm_use_item()

    def set_counter_attack(self):
        pre_subject = self._subject
        self._counter2 = True
        for attacker in self._counter_attacker:
            self._subject = attacker
            item = g.data_skills[attacker.sv().counter_skill_id()]
            self.play_sideview(Array([pre_subject]), item)
            SVM.counter(self._subject, pre_subject)
        for attacker in self._counter_attacker:
            attacker.sv().counter_id = 0
        self._subject = pre_subject
        self._counter_attacker = None
        self._counter = None
        self._counter2 = None

    def set_reflection(self, item):
        self._log_window.back_to(1)
        self._counter2 = True
        for data in self._reflection_data:
            self._subject.sv().damage_action(self._subject, item)
            N03.set_damage_anime_data(Array([self._subject]), self._subject, data)
            self.apply_item_effects(self._subject, item)
            self._spriteset.set_damage_pop(self._subject)
        self.set_camera_wait(N03.get_anime_time(self._reflection_data[0][0]))
        self._reflection_data = None
        self._counter = None
        self._counter2 = None
    svm_damage = locals().get('set_damage') or getattr(_base_Scene_Battle, 'set_damage', None)

    def set_damage(self, item):
        self.svm_damage(item)
        SVM.attack(self._subject, self._targets)
        if _ruby_truthy(self._counter2):
            return
        if _ruby_truthy(self._on_skill):
            self._repeats -= 1
            if _ruby_truthy(self._repeats != 0):
                SVM.skill(self._subject)
        for target in self._targets:
            SVM.damage(Array([target]), self._subject, self._counter)
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
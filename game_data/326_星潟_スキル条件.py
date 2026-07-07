# Transpiled by SnakeOil
_base_IS_USABLE = globals().get('IS_USABLE', RubyObject)

class IS_USABLE(_base_IS_USABLE):
    WORD_BASE = RubyString('使用条件')
    WORD_ACTOR = RubyString('アクター用')
    WORD_ENEMY = RubyString('エネミー用')
    WORD_F_ALL = RubyString('*味全*')
    WORD_O_ALL = RubyString('*敵全*')
    WORD_A_ALL = RubyString('*敵味全*')
    WORD_ACTOR_A = RubyString('A')
    WORD_PARTY_P = RubyString('P')
    WORD_ENEMY_E = RubyString('E')
    WORD_TROOP_T = RubyString('T')
    WORD_A = RubyString('超過')
    WORD_B = RubyString('以上')
    WORD_C = RubyString('未満')
    WORD_D = RubyString('以下')
    WORD_E = RubyString('同値')
    WORD_F = RubyString('以外')
    WORD_G = RubyString('ON')
    WORD_H = RubyString('OFF')
    WORD_I = RubyString('前提')
    WORD_J = RubyString('禁止')
    WORD_K = RubyString('数値')
    WORD_L = RubyString('割合')
    WORD_M = RubyString('OK')
    WORD_N = RubyString('NG')
    WORD1 = RubyString('HP')
    WORD2 = RubyString('MP')
    WORD3 = RubyString('TP')
    WORD4 = RubyString('MHP')
    WORD5 = RubyString('MMP')
    WORD6 = RubyString('ATK')
    WORD7 = RubyString('DEF')
    WORD8 = RubyString('MAT')
    WORD9 = RubyString('MDF')
    WORD10 = RubyString('AGI')
    WORD11 = RubyString('LUK')
    WORD12 = RubyString('HIT')
    WORD13 = RubyString('EVA')
    WORD14 = RubyString('CRI')
    WORD15 = RubyString('CEV')
    WORD16 = RubyString('MEV')
    WORD17 = RubyString('MRF')
    WORD18 = RubyString('CNT')
    WORD19 = RubyString('HRG')
    WORD20 = RubyString('MRG')
    WORD21 = RubyString('TRG')
    WORD22 = RubyString('TGR')
    WORD23 = RubyString('GRD')
    WORD24 = RubyString('REC')
    WORD25 = RubyString('PHA')
    WORD26 = RubyString('MCR')
    WORD27 = RubyString('TCR')
    WORD28 = RubyString('PDR')
    WORD29 = RubyString('MDR')
    WORD30 = RubyString('FDR')
    WORD31 = RubyString('EXR')
    WORD32 = RubyString('ELP')
    WORD33 = RubyString('DBP')
    WORD34 = RubyString('STP')
    WORD35 = RubyString('STT')
    WORD36 = RubyString('SWT')
    WORD37 = RubyString('VAR')
    WORD38 = RubyString('OPS')
    WORD39 = RubyString('FRS')
    WORD40 = RubyString('OPA')
    WORD41 = RubyString('FRA')
    WORD42 = RubyString('OPD')
    WORD43 = RubyString('FRD')
    WORD44 = RubyString('OPM')
    WORD45 = RubyString('FRM')
    WORD46 = RubyString('ONM')
    WORD47 = RubyString('FNM')
    WORD48 = RubyString('OHA')
    WORD49 = RubyString('FHA')
    WORD50 = RubyString('OMA')
    WORD51 = RubyString('FMA')
    WORD52 = RubyString('OTA')
    WORD53 = RubyString('FTA')
    WORD54 = RubyString('OHT')
    WORD55 = RubyString('FHT')
    WORD56 = RubyString('OMT')
    WORD57 = RubyString('FMT')
    WORD58 = RubyString('OTT')
    WORD59 = RubyString('FTT')
    WORD60 = RubyString('API')
    WORD61 = RubyString('SCR')
IS_USABLE = _reopen_class(IS_USABLE, _base_IS_USABLE)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    usable_item_conditions_met_ex1_is = locals().get('usable_item_conditions_met_is') or getattr(_base_Game_BattlerBase, 'usable_item_conditions_met_is', None)

    def usable_item_conditions_met_is(self, item):
        return self.usable_item_conditions_met_ex1_is(item) and self.usable_item_conditions_met_ex2_is(item)

    def usable_item_conditions_met_ex2_is(self, item):
        base_data = item.use_condition_array()
        if _ruby_truthy(base_data.empty_is()):
            return True

        def _block_1543(use_condition):
            data_type = 0
            if use_condition['condition_target'] == 0:
                condition_target = Array([])
                if _ruby_truthy(not use_condition['array_a'].empty_is()):

                    def _block_1544(i):
                        return condition_target.push(g.game_actors[int(i)])
                    _RGSS.each(use_condition['array_a'], _block_1544)
                elif _ruby_truthy(not use_condition['array_p'].empty_is()):

                    def _block_1545(i):
                        if not _ruby_truthy(g.game_party.members()[int(i) - 1]):
                            return False
                        return condition_target.push(g.game_party.members()[int(i) - 1])
                    _RGSS.each(use_condition['array_p'], _block_1545)
                elif _ruby_truthy(not use_condition['array_e'].empty_is()):

                    def _block_1546(i):
                        tm = g.game_troop.members().select()
                        if not _ruby_truthy(tm.empty_is()):
                            condition_target = condition_target + tm
                    _RGSS.each(use_condition['array_e'], _block_1546)
                elif _ruby_truthy(not use_condition['array_t'].empty_is()):

                    def _block_1547(i):
                        if not _ruby_truthy(g.game_troop.members()[int(i) - 1]):
                            return False
                        return condition_target.push(g.game_troop.members()[int(i) - 1])
                    _RGSS.each(use_condition['array_t'], _block_1547)
                else:
                    condition_target.push(self)
            elif use_condition['condition_target'] == 1:
                condition_target = self.friends_unit().members()
            elif use_condition['condition_target'] == 2:
                condition_target = self.opponents_unit().members()
            elif use_condition['condition_target'] == 3:
                condition_target = self.friends_unit().members() + self.opponents_unit().members()
            if _ruby_truthy(condition_target.empty_is()):
                return False

            def _block_1548(character):
                if not _ruby_truthy(character):
                    raise NextFromBlock()
                if use_condition['user_type'] == 1:
                    if _ruby_truthy(not character.actor_is()):
                        raise NextFromBlock()
                elif use_condition['user_type'] == 2:
                    if _ruby_truthy(character.actor_is()):
                        raise NextFromBlock()
                array = use_condition['array']
                if array[0] == IS_USABLE.WORD1:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = character.hp()
                    elif array[1] == IS_USABLE.WORD_L:
                        data = character.hp_rate() * 100
                elif array[0] == IS_USABLE.WORD2:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = character.mp()
                    elif array[1] == IS_USABLE.WORD_L:
                        data = character.mp_rate() * 100
                elif array[0] == IS_USABLE.WORD3:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = character.tp()
                    elif array[1] == IS_USABLE.WORD_L:
                        data = character.tp_rate() * 100
                elif array[0] == IS_USABLE.WORD4:
                    data = character.param(0)
                elif array[0] == IS_USABLE.WORD5:
                    data = character.param(1)
                elif array[0] == IS_USABLE.WORD6:
                    data = character.param(2)
                elif array[0] == IS_USABLE.WORD7:
                    data = character.param(3)
                elif array[0] == IS_USABLE.WORD8:
                    data = character.param(4)
                elif array[0] == IS_USABLE.WORD9:
                    data = character.param(5)
                elif array[0] == IS_USABLE.WORD10:
                    data = character.param(6)
                elif array[0] == IS_USABLE.WORD11:
                    data = character.param(7)
                elif array[0] == IS_USABLE.WORD12:
                    data = character.xparam(0) * 100
                elif array[0] == IS_USABLE.WORD13:
                    data = character.xparam(1) * 100
                elif array[0] == IS_USABLE.WORD14:
                    data = character.xparam(2) * 100
                elif array[0] == IS_USABLE.WORD15:
                    data = character.xparam(3) * 100
                elif array[0] == IS_USABLE.WORD16:
                    data = character.xparam(4) * 100
                elif array[0] == IS_USABLE.WORD17:
                    data = character.xparam(5) * 100
                elif array[0] == IS_USABLE.WORD18:
                    data = character.xparam(6) * 100
                elif array[0] == IS_USABLE.WORD19:
                    data = character.xparam(7) * 100
                elif array[0] == IS_USABLE.WORD20:
                    data = character.xparam(8) * 100
                elif array[0] == IS_USABLE.WORD21:
                    data = character.xparam(9) * 100
                elif array[0] == IS_USABLE.WORD22:
                    data = character.sparam(0) * 100
                elif array[0] == IS_USABLE.WORD23:
                    data = character.sparam(1) * 100
                elif array[0] == IS_USABLE.WORD24:
                    data = character.sparam(2) * 100
                elif array[0] == IS_USABLE.WORD25:
                    data = character.sparam(3) * 100
                elif array[0] == IS_USABLE.WORD26:
                    data = character.sparam(4) * 100
                elif array[0] == IS_USABLE.WORD27:
                    data = character.sparam(5) * 100
                elif array[0] == IS_USABLE.WORD28:
                    data = character.sparam(6) * 100
                elif array[0] == IS_USABLE.WORD29:
                    data = character.sparam(7) * 100
                elif array[0] == IS_USABLE.WORD30:
                    data = character.sparam(8) * 100
                elif array[0] == IS_USABLE.WORD31:
                    data = character.sparam(9) * 100
                elif array[0] == IS_USABLE.WORD32:
                    data_type = 1
                    data = character.element_rate(int(array[1])) * 100
                elif array[0] == IS_USABLE.WORD33:
                    data_type = 1
                    data = character.debuff_rate(int(array[1])) * 100
                elif array[0] == IS_USABLE.WORD34:
                    data_type = 1
                    data = character.state_rate(int(array[1])) * 100
                elif array[0] == IS_USABLE.WORD35:
                    data_type = 2
                elif array[0] == IS_USABLE.WORD36:
                    data_type = 3
                elif array[0] == IS_USABLE.WORD37:
                    data_type = 1
                    data = g.game_variables[int(array[1])]
                elif array[0] == IS_USABLE.WORD38:
                    data_type = 1
                    data = self.opponents_unit().members_state_check(int(array[1]))
                elif array[0] == IS_USABLE.WORD39:
                    data_type = 1
                    data = self.friends_unit().members_state_check(int(array[1]))
                elif array[0] == IS_USABLE.WORD40:
                    data = len(self.opponents_unit().alive_members())
                elif array[0] == IS_USABLE.WORD41:
                    data = len(self.friends_unit().alive_members())
                elif array[0] == IS_USABLE.WORD42:
                    data = len(self.opponents_unit().dead_members())
                elif array[0] == IS_USABLE.WORD43:
                    data = len(self.friends_unit().dead_members())
                elif array[0] == IS_USABLE.WORD44:
                    data = len(self.opponents_unit().movable_members_ex())
                elif array[0] == IS_USABLE.WORD45:
                    data = len(self.friends_unit().movable_members_ex())
                elif array[0] == IS_USABLE.WORD46:
                    data = len(self.opponents_unit().not_movable_members_ex())
                elif array[0] == IS_USABLE.WORD47:
                    data = len(self.friends_unit().not_movable_members_ex())
                elif array[0] == IS_USABLE.WORD48:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = self.opponents_unit().hp(0)
                    elif array[1] == IS_USABLE.WORD_L:
                        data = self.opponents_unit().hp(1)
                elif array[0] == IS_USABLE.WORD49:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = self.friends_unit().hp(0)
                    elif array[1] == IS_USABLE.WORD_L:
                        data = self.friends_unit().hp(1)
                elif array[0] == IS_USABLE.WORD50:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = self.opponents_unit().mp(0)
                    elif array[1] == IS_USABLE.WORD_L:
                        data = self.opponents_unit().mp(1)
                elif array[0] == IS_USABLE.WORD51:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = self.friends_unit().mp(0)
                    elif array[1] == IS_USABLE.WORD_L:
                        data = self.friends_unit().mp(1)
                elif array[0] == IS_USABLE.WORD52:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = self.opponents_unit().tp(0)
                    elif array[1] == IS_USABLE.WORD_L:
                        data = self.opponents_unit().tp(1)
                elif array[0] == IS_USABLE.WORD53:
                    data_type = 1
                    if array[1] == IS_USABLE.WORD_K:
                        data = self.friends_unit().tp(0)
                    elif array[1] == IS_USABLE.WORD_L:
                        data = self.friends_unit().tp(1)
                elif array[0] == IS_USABLE.WORD54:
                    data = self.opponents_unit().hptotal()
                elif array[0] == IS_USABLE.WORD55:
                    data = self.friends_unit().hptotal()
                elif array[0] == IS_USABLE.WORD56:
                    data = self.opponents_unit().mptotal()
                elif array[0] == IS_USABLE.WORD57:
                    data = self.friends_unit().mptotal()
                elif array[0] == IS_USABLE.WORD58:
                    data = self.opponents_unit().tptotal()
                elif array[0] == IS_USABLE.WORD59:
                    data = self.friends_unit().tptotal()
                elif array[0] == IS_USABLE.WORD60:
                    data_type = 4
                elif array[0] == IS_USABLE.WORD61:
                    data_type = 5
                if data_type == 0:
                    data = int(data)
                    if array[2] == IS_USABLE.WORD_A:
                        if _ruby_truthy(data <= int(array[1])):
                            return False
                    elif array[2] == IS_USABLE.WORD_B:
                        if _ruby_truthy(data < int(array[1])):
                            return False
                    elif array[2] == IS_USABLE.WORD_C:
                        if _ruby_truthy(data >= int(array[1])):
                            return False
                    elif array[2] == IS_USABLE.WORD_D:
                        if _ruby_truthy(data > int(array[1])):
                            return False
                    elif array[2] == IS_USABLE.WORD_E:
                        if _ruby_truthy(data != int(array[1])):
                            return False
                    elif array[2] == IS_USABLE.WORD_F:
                        if _ruby_truthy(data == int(array[1])):
                            return False
                elif data_type == 1:
                    data = int(data)
                    if array[3] == IS_USABLE.WORD_A:
                        if _ruby_truthy(data <= int(array[2])):
                            return False
                    elif array[3] == IS_USABLE.WORD_B:
                        if _ruby_truthy(data < int(array[2])):
                            return False
                    elif array[3] == IS_USABLE.WORD_C:
                        if _ruby_truthy(data >= int(array[2])):
                            return False
                    elif array[3] == IS_USABLE.WORD_D:
                        if _ruby_truthy(data > int(array[2])):
                            return False
                    elif array[3] == IS_USABLE.WORD_E:
                        if _ruby_truthy(data != int(array[2])):
                            return False
                    elif array[3] == IS_USABLE.WORD_F:
                        if _ruby_truthy(data == int(array[2])):
                            return False
                elif data_type == 2:
                    data = int(array[1])
                    if array[2] == IS_USABLE.WORD_I:
                        if not _ruby_truthy(character.state_is(data)):
                            return False
                    elif array[2] == IS_USABLE.WORD_J:
                        if _ruby_truthy(character.state_is(data)):
                            return False
                elif data_type == 3:
                    data = g.game_switches[int(array[1])]
                    if array[2] == IS_USABLE.WORD_G:
                        if not _ruby_truthy(data):
                            return False
                    elif array[2] == IS_USABLE.WORD_H:
                        if _ruby_truthy(data):
                            return False
                elif data_type == 4:
                    if _ruby_truthy(character.actor_is()):
                        if array[1] == IS_USABLE.WORD_I:
                            if not _ruby_truthy(g.game_party.all_members().include_is(character)):
                                return False
                            if array[2] == IS_USABLE.WORD_I:
                                if not _ruby_truthy(g.game_party.members().include_is(character)):
                                    return False
                            elif array[2] == IS_USABLE.WORD_J:
                                if _ruby_truthy(g.game_party.members().include_is(character)):
                                    return False
                        elif array[1] == IS_USABLE.WORD_J:
                            if _ruby_truthy(g.game_party.all_members().include_is(character)):
                                return False
                    elif array[1] == IS_USABLE.WORD_I:
                        if not _ruby_truthy(g.game_troop.members().include_is(character)):
                            return False
                        if array[2] == IS_USABLE.WORD_I:
                            if not _ruby_truthy(character.hidden_is()):
                                return False
                        elif array[2] == IS_USABLE.WORD_J:
                            if _ruby_truthy(character.hidden_is()):
                                return False
                    elif array[1] == IS_USABLE.WORD_J:
                        if _ruby_truthy(g.game_troop.members().include_is(character)):
                            return False
                elif data_type == 5:
                    try:
                        a = character
                        if not _ruby_truthy(self.eval(array[2])):
                            return False
                    except Exception:
                        if array[1] == IS_USABLE.WORD_M:
                            raise NextFromBlock()
                        elif array[1] == IS_USABLE.WORD_N:
                            return False
            return _RGSS.each(condition_target, _block_1548)
        return _RGSS.each(base_data, _block_1543)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Unit = globals().get('Game_Unit', RubyObject)

class Game_Unit(_base_Game_Unit):

    def unhidden_members(self):

        def _block_1549(member):
            return member.hidden_is() == False
        return self.members().select(_block_1549)

    def movable_members_ex(self):

        def _block_1550(member):
            return member.movable_is()
        return self.unhidden_members().select(_block_1550)

    def not_movable_members_ex(self):

        def _block_1551(member):
            return member.movable_is() == False
        return self.unhidden_members().select(_block_1551)

    def members_state_check(self, state_id):
        data = 0

        def _block_1552(i):
            if _ruby_truthy(i.state_is(state_id)):
                data += 1
        _RGSS.each(self.members(), _block_1552)
        return data

    def hp(self, type):
        if _ruby_truthy(len(self.members()) == 0):
            return 0
        if _ruby_truthy(type == 0):
            return self.members().inject(0) / len(self.members())
        elif _ruby_truthy(type == 1):
            return self.members().inject(0) / len(self.members())
        elif True:
            pass

    def mp(self, type):
        if _ruby_truthy(len(self.members()) == 0):
            return 0
        if _ruby_truthy(type == 0):
            return self.members().inject(0) / len(self.members())
        elif _ruby_truthy(type == 1):
            return self.members().inject(0) / len(self.members())
        elif True:
            pass

    def tp(self, type):
        if _ruby_truthy(len(self.members()) == 0):
            return 0
        if _ruby_truthy(type == 0):
            return self.members().inject(0) / len(self.members())
        elif _ruby_truthy(type == 1):
            return self.members().inject(0) / len(self.members())
        elif True:
            pass

    def hptotal(self):
        if _ruby_truthy(len(self.members()) == 0):
            return 0

        def _block_1553(r, member):
            r += member.hp()
        return self.members().inject(0, _block_1553)

    def mptotal(self):
        if _ruby_truthy(len(self.members()) == 0):
            return 0

        def _block_1554(r, member):
            r += member.mp()
        return self.members().inject(0, _block_1554)

    def tptotal(self):
        if _ruby_truthy(len(self.members()) == 0):
            return 0

        def _block_1555(r, member):
            r += member.tp()
        return self.members().inject(0, _block_1555)
Game_Unit = _reopen_class(Game_Unit, _base_Game_Unit)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def use_condition_array(self):
        if _ruby_truthy(self._use_condition_array != None):
            return self._use_condition_array
        self._use_condition_array = Array([])

        def _block_1556(line):
            array = line.scan('<#{IS_USABLE::WORD_BASE}[：:](\\\\S+)>').flatten()
            array = array[0].split('\\\\s*,\\\\s*') if _ruby_truthy(array != None and (not array.empty_is())) else Array([])
            if _ruby_truthy(len(array) < 3 or len(array) > 4):
                raise NextFromBlock()
            if _ruby_truthy(line.include_is(IS_USABLE.WORD_ACTOR)):
                user_type = 1
            elif _ruby_truthy(line.include_is(IS_USABLE.WORD_ENEMY)):
                user_type = 2
            else:
                user_type = 0
            if _ruby_truthy(line.include_is(IS_USABLE.WORD_F_ALL)):
                condition_target = 1
            elif _ruby_truthy(line.include_is(IS_USABLE.WORD_O_ALL)):
                condition_target = 2
            elif _ruby_truthy(line.include_is(IS_USABLE.WORD_A_ALL)):
                condition_target = 3
            else:
                condition_target = 0
                array_a = line.scan('~#{IS_USABLE::WORD_ACTOR_A}[：:](\\\\S+)~').flatten()
                if _ruby_truthy(array_a != None and (not array_a.empty_is())):
                    array_a = array_a[0].split('\\\\s*,\\\\s*')
                array_p = line.scan('~#{IS_USABLE::WORD_PARTY_P}[：:](\\\\S+)~').flatten()
                if _ruby_truthy(array_p != None and (not array_p.empty_is())):
                    array_p = array_p[0].split('\\\\s*,\\\\s*')
                array_e = line.scan('~#{IS_USABLE::WORD_ENEMY_E}[：:](\\\\S+)~').flatten()
                if _ruby_truthy(array_e != None and (not array_e.empty_is())):
                    array_e = array_e[0].split('\\\\s*,\\\\s*')
                array_t = line.scan('~#{IS_USABLE::WORD_TROOP_T}[：:](\\\\S+)~').flatten()
                if _ruby_truthy(array_t != None and (not array_t.empty_is())):
                    array_t = array_t[0].split('\\\\s*,\\\\s*')
            hash = Hash({'array': array, 'user_type': user_type, 'condition_target': condition_target})
            _aset(hash, 'array_a', array_a if _ruby_truthy(array_a != None) else Array([]))
            _aset(hash, 'array_p', array_p if _ruby_truthy(array_p != None) else Array([]))
            _aset(hash, 'array_e', array_e if _ruby_truthy(array_e != None) else Array([]))
            _aset(hash, 'array_t', array_t if _ruby_truthy(array_t != None) else Array([]))
            return self._use_condition_array.push(hash)
        self.note().each_line(_block_1556)
        return self._use_condition_array
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
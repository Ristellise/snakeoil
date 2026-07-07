# Transpiled by SnakeOil
_base_ENEMY_IC = globals().get('ENEMY_IC', RubyObject)

class ENEMY_IC(_base_ENEMY_IC):
    WORD1 = RubyString('アイテムスティール')
    WORD2 = RubyString('アイテムスティール')
    WORD3 = RubyString('アイテム変化')
    WORD4 = RubyString('アイテム変化')
    FMT_1 = RubyString('%sから盗めなかった！')
    FMT_2 = RubyString('%sは盗めるような物を持っていない！')
    FMT_3 = RubyString('%sから%sを盗んだ！')
    FMT_4 = RubyString('%sの変化に失敗した！')
    FMT_5 = RubyString('%sは変化させる事が出来ない！')
    FMT_6 = RubyString('%sを%sに変化させた！')
    ICHDN = True
    STSE1 = True
    STSE2 = Array([RubyString('Coin'), 60, 100])
    ICSE1 = True
    ICSE2 = Array([RubyString('Saint9'), 60, 100])
ENEMY_IC = _reopen_class(ENEMY_IC, _base_ENEMY_IC)
_base_RPG__Enemy = globals().get('RPG__Enemy', RPG__BaseItem)

class RPG__Enemy(_base_RPG__Enemy):

    def item_steal_list(self):
        if _ruby_truthy(self._item_steal_list != None):
            return self._item_steal_list
        self._item_steal_list = Array([])

        def _block_1578(l):
            data = l.scan('<#{ENEMY_IC::WORD1}[:：](\\\\S+),(\\\\S+),(\\\\S+)>').flatten()
            if _ruby_truthy(((data != None and len(data) == 3) and data[1] != RubyString('0')) and data[2] != RubyString('0')):
                return self._item_steal_list.push(Array([int(data[0]), int(data[1]), int(data[2])]))
        self.note().each_line(_block_1578)
        return self._item_steal_list

    def item_change_list(self):
        if _ruby_truthy(self._item_change_list != None):
            return self._item_change_list
        self._item_change_list = Array([])

        def _block_1579(l):
            data = l.scan('<#{ENEMY_IC::WORD3}[:：](\\\\S+),(\\\\S+),(\\\\S+)>').flatten()
            if _ruby_truthy(((data != None and len(data) == 3) and data[1] != RubyString('0')) and data[2] != RubyString('0')):
                return self._item_change_list.push(Array([int(data[0]), int(data[1]), int(data[2])]))
        self.note().each_line(_block_1579)
        return self._item_change_list
RPG__Enemy = _reopen_class(RPG__Enemy, _base_RPG__Enemy)
_register_scoped(['RPG', 'Enemy'], RPG__Enemy)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def enemy_issp(self):
        if _ruby_truthy(self._enemy_issp != None):
            return self._enemy_issp
        data = self.note().scan('<#{ENEMY_IC::WORD2}[:：](\\\\S+)>').flatten()
        self._enemy_issp = data[0] if _ruby_truthy(data != None and (not data.empty_is())) else RubyString('0')
        return self._enemy_issp

    def item_steal_eval(self, a, b, v):
        return _rescue(lambda: Array([Kernel.eval(self.enemy_issp()), 0]).max(), 0)

    def enemy_icsp(self):
        if _ruby_truthy(self._enemy_icsp != None):
            return self._enemy_icsp
        data = self.note().scan('<#{ENEMY_IC::WORD4}[:：](\\\\S+)>').flatten()
        self._enemy_icsp = data[0] if _ruby_truthy(data != None and (not data.empty_is())) else RubyString('0')
        return self._enemy_icsp

    def item_change_eval(self, a, b, v):
        return _rescue(lambda: Array([Kernel.eval(self.enemy_icsp()), 0]).max(), 0)
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('enemy_steal_item')
    attr_accessor('enemy_change_item')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    attr_accessor('item_steal_successed')
    attr_accessor('item_change_successed')
    clear_status_effects_enemy_ic = locals().get('clear_status_effects') or getattr(_base_Game_ActionResult, 'clear_status_effects', None)

    def clear_status_effects(self):
        self.clear_status_effects_enemy_ic()
        self._item_steal_successed = -1
        self._item_change_successed = -1
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def item_steal_list(self):
        pass

    def item_change_list(self):
        pass
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):
    attr_accessor('stealed')

    def item_steal_list(self):
        self._stealed != None
        return self.enemy().item_steal_list()

    def item_change_list(self):
        return self.enemy().item_change_list()
    transform_enemy_ic_is = locals().get('transform') or getattr(_base_Game_Enemy, 'transform', None)

    def transform(self, enemy_id):
        self.transform_enemy_ic_is(enemy_id)
        self._stealed = None
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_test_enemy_ic_is = locals().get('item_test') or getattr(_base_Game_Battler, 'item_test', None)

    def item_test(self, user, item):
        (item.enemy_issp() != RubyString('0') or item.enemy_icsp() != RubyString('0')) and (not self.dead_is())
        return self.item_test_enemy_ic_is(user, item)
    item_apply_enemy_ic = locals().get('item_apply') or getattr(_base_Game_Battler, 'item_apply', None)

    def item_apply(self, user, item):
        self.item_apply_enemy_ic(user, item)
        if _ruby_truthy(not self._result.hit_is()):
            return
        if _ruby_truthy(item.enemy_issp() != RubyString('0')):
            self.enemy_item_steal_execute(user, item)
        if _ruby_truthy(item.enemy_icsp() != RubyString('0')):
            return self.enemy_item_change_execute(user, item)

    def enemy_item_steal_execute(self, user, item):
        self._result.success = True
        rate_data = item.item_steal_eval(user, self, g.game_variables)
        if _ruby_truthy(self.item_steal_list().empty_is()):
            return 1
        if _ruby_truthy(rand(100) >= rate_data):
            return 0
        self._result.item_steal_successed = 2
        data = None
        item_rate = 0

        def _block_1580(is_data):
            item_rate += is_data[2]
        _RGSS.each(self.item_steal_list(), _block_1580)
        item_rate = rand(item_rate)

        def _block_1581(is_data):
            item_rate -= is_data[2]
            if _ruby_truthy(item_rate < 0):
                data = is_data
                raise BreakFromBlock()
        _RGSS.each(self.item_steal_list(), _block_1581)
        _aset(g.game_variables, 223, data[0])
        _aset(g.game_variables, 224, data[1])
        if data[0] == 0:
            item = g.data_items[data[1]]
        elif data[0] == 1:
            item = g.data_weapons[data[1]]
        elif data[0] == 2:
            item = g.data_armors[data[1]]
        elif data[0] == 3:
            item = str(data[1])
        g.game_temp.enemy_steal_item = item
        isinstance(item, String)
        g.game_party.gain_gold(int(item))
        g.game_party.gain_item(item, 1)
        self.stealed = True

    def enemy_item_change_execute(self, user, item):
        self._result.success = True
        rate_data = item.item_change_eval(user, self, g.game_variables)
        if _ruby_truthy(self.item_change_list().empty_is()):
            return 1
        if _ruby_truthy(rand(100) >= rate_data):
            return 0
        self._result.item_change_successed = 2
        data = None
        item_rate = 0

        def _block_1582(ic_data):
            item_rate += ic_data[2]
        _RGSS.each(self.item_change_list(), _block_1582)
        item_rate = rand(item_rate)

        def _block_1583(ic_data):
            item_rate -= ic_data[2]
            if _ruby_truthy(item_rate < 0):
                data = ic_data
                raise BreakFromBlock()
        _RGSS.each(self.item_change_list(), _block_1583)
        _aset(g.game_variables, 223, data[0])
        _aset(g.game_variables, 224, data[1])
        if data[0] == 0:
            item = g.data_items[data[1]]
        elif data[0] == 1:
            item = g.data_weapons[data[1]]
        elif data[0] == 2:
            item = g.data_armors[data[1]]
        elif data[0] == 3:
            item = str(data[1])
        g.game_temp.enemy_change_item = item
        isinstance(item, String)
        g.game_party.gain_gold(int(item))
        g.game_party.gain_item(item, 1)
        self._hp = 0
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):
    display_affected_status_item_steal_change = locals().get('display_affected_status') or getattr(_base_Window_BattleLog, 'display_affected_status', None)

    def display_affected_status(self, target, item):
        if _ruby_truthy(target.result().item_steal_successed() >= 0):
            if _ruby_truthy(self.line_number() < self.max_line_number()):
                self.add_text(RubyString(''))
            self.display_item_steal(target)
            if _ruby_truthy(self.last_text().empty_is()):
                self.back_one()
        if _ruby_truthy(target.result().item_change_successed() >= 0):
            if _ruby_truthy(self.line_number() < self.max_line_number()):
                self.add_text(RubyString(''))
            self.display_item_change(target)
            if _ruby_truthy(self.last_text().empty_is()):
                self.back_one()
        return self.display_affected_status_item_steal_change(target, item)

    def display_item_steal(self, target):
        _aset(g.game_variables, 225, 0)
        if target.result().item_steal_successed() == 0:
            fmt = ENEMY_IC.FMT_1
            self.replace_text(sprintf(fmt, target.name()))
            _aset(g.game_variables, 225, 5)
        elif target.result().item_steal_successed() == 1:
            fmt = ENEMY_IC.FMT_2
            self.replace_text(sprintf(fmt, target.name()))
            _aset(g.game_variables, 225, 3)
        elif target.result().item_steal_successed() == 2:
            if _ruby_truthy(ENEMY_IC.STSE1):
                RPG.SE(ENEMY_IC.STSE2[0], ENEMY_IC.STSE2[1], ENEMY_IC.STSE2[2]).play()
            fmt = ENEMY_IC.FMT_3
            self.replace_text(sprintf(fmt, target.name(), g.game_temp.enemy_steal_item() + Vocab.currency_unit() if _ruby_truthy(isinstance(g.game_temp.enemy_steal_item(), String)) else g.game_temp.enemy_steal_item().name()))
            _aset(g.game_variables, 225, 1)
            g.game_temp.enemy_steal_item = None
        return self.wait()

    def display_item_change(self, target):
        if target.result().item_change_successed() == 0:
            fmt = ENEMY_IC.FMT_4
            self.replace_text(sprintf(fmt, target.name()))
            _aset(g.game_variables, 225, 5)
        elif target.result().item_change_successed() == 1:
            fmt = ENEMY_IC.FMT_5
            self.replace_text(sprintf(fmt, target.name()))
            _aset(g.game_variables, 225, 4)
        elif target.result().item_change_successed() == 2:
            if _ruby_truthy(ENEMY_IC.ICSE1):
                RPG.SE(ENEMY_IC.ICSE2[0], ENEMY_IC.ICSE2[1], ENEMY_IC.ICSE2[2]).play()
            fmt = ENEMY_IC.FMT_6
            self.replace_text(sprintf(fmt, target.name(), g.game_temp.enemy_change_item() + Vocab.currency_unit() if _ruby_truthy(isinstance(g.game_temp.enemy_change_item(), String)) else g.game_temp.enemy_change_item().name()))
            _aset(g.game_variables, 225, 2)
            g.game_temp.enemy_change_item = None
            if _ruby_truthy(ENEMY_IC.ICHDN):
                target.hide()
        return self.wait()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
# Transpiled by SnakeOil
_base_RENNE = globals().get('RENNE', RubyObject)

class RENNE(_base_RENNE):
    _base_Analyze = globals().get('Analyze', RubyObject)

    class Analyze(_base_Analyze):
        N_DIS = True
        D_ST = Array([1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 13, 51])
        D_EL = Hash({})
        _aset(D_EL, 1, 116)
        _aset(D_EL, 2, 117)
        _aset(D_EL, 3, 189)
        _aset(D_EL, 4, 188)
        _aset(D_EL, 5, 187)
        _aset(D_EL, 6, 190)
        _aset(D_EL, 7, 186)
        _aset(D_EL, 8, 191)
        _aset(D_EL, 9, 184)
        _aset(D_EL, 10, 185)
        Sym = Array(['hp', 'mp', 'tp', 'state', 'st_re', 'el_re', 'el_we'])
        G_RAM = True
        BOT = 'A'
        UNK = RubyString('？')
        S_HP = RubyString('HP')
        S_MP = RubyString('MP')
        S_TP = RubyString('TP')
        S_ST = RubyString('State')
        S_STR = RubyString('- Resist State -')
        S_ELR = RubyString('- Resist Element -')
        S_ELW = RubyString('- Weak Element -')
        S_MEMO = RubyString('Memo')
        MES_S = RubyString('%sを解析した！')
        MES_F = RubyString('%sの解析に失敗した！')
        MES_O = RubyString('%sは既に解析されている！')
        Analyze = RubyString('<アナライズ>')
        Ana_OP = '<アナライズOP>'
        Ana_OP_End = '<\\\\/アナライズOP>'
        Ana_OP_Reg1 = 'HIDE,(\\\\w+)'
        Ana_OP_Reg2 = 'LATER,(\\\\w+),(\\\\d+)'
        Analyze_Memo = '<アナライズメモ:(.*?)>'
        W_Size = len(Sym) + len(Sym & Array(['st_re', 'el_re', 'el_we']))
    Analyze = _reopen_class(Analyze, _base_Analyze)
RENNE = _reopen_class(RENNE, _base_RENNE)
if _ruby_truthy(g.renne_rgss3 is None):
    g.renne_rgss3 = Hash({})
_aset(g.renne_rgss3, 'ememy_analyze', True)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def analyze_is(self):
        if _ruby_truthy(self._analyze is None):
            self._analyze = self.note().include_is(RENNE.Analyze.Analyze)
        return self._analyze
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_RPG__Enemy = globals().get('RPG__Enemy', RPG__BaseItem)

class RPG__Enemy(_base_RPG__Enemy):

    def analyze_data(self):
        if _ruby_truthy(self._analyze_data is None):
            self._analyze_data = Hash({})
            _aset(self._analyze_data, 'hide', Hash({}))
            _aset(self._analyze_data, 'later', Hash({}))
            _aset(self._analyze_data, 'memo', RubyString(''))
            key = False

            def _block_1399(line):
                if line == RENNE.Analyze.Ana_OP:
                    key = True
                elif line == RENNE.Analyze.Ana_OP_End:
                    key = False
                elif line == RENNE.Analyze.Ana_OP_Reg1:
                    if _ruby_truthy(key):
                        return _aset(self._analyze_data['hide'], g.group_1.downcase().to_sym(), True)
                elif line == RENNE.Analyze.Ana_OP_Reg2:
                    if _ruby_truthy(key):
                        return _aset(self._analyze_data['later'], g.group_1.downcase().to_sym(), int(g.group_2))
            self.note().each_line(_block_1399)
            if _ruby_truthy(RE_MATCH(self.note(), RENNE.Analyze.Analyze_Memo)):
                _aset(self._analyze_data, 'memo', g.group_1.sub('[\\\\r\\\\n]+', RubyString('')))
        return self._analyze_data
RPG__Enemy = _reopen_class(RPG__Enemy, _base_RPG__Enemy)
_register_scoped(['RPG', 'Enemy'], RPG__Enemy)
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):
    attr_reader('analyze_flag')
    attr_accessor('analyze_data')
    analyze_skill_initialize = locals().get('__init__') or getattr(_base_Game_Enemy, '__init__', None)

    def __init__(self, index, enemy_id):
        self.analyze_skill_initialize(index, enemy_id)
        self.make_analyze_data()

    def make_analyze_data(self):
        self._analyze_data = self.enemy().analyze_data().dup()

    def set_analyze_flag(self, b):
        if _ruby_truthy(b and (not self._analyze_flag)):
            self._analyze_data = self.enemy().analyze_data().dup()
        self._analyze_flag = b
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
_base_Window_Analyze_Data = globals().get('Window_Analyze_Data', Window_Base)

class Window_Analyze_Data(_base_Window_Analyze_Data):
    include(lambda: RENNE.Analyze)
    attr('enemy')

    def __init__(self, enemy):
        h = (self.W_Size + 2) * 24
        y = Array([(Graphics.height() - h) / 2, 8]).min()
        super().__init__(8, y, 264, h)
        self.hide()
        self._enemy = enemy
        self._gc = Array([self.hp_gauge_color1(), self.mp_gauge_color1(), self.tp_gauge_color1(), self.hp_gauge_color2(), self.mp_gauge_color2(), self.tp_gauge_color2()])

    def refresh(self):
        self.contents().clear()
        if _ruby_truthy(not self.enemy()):
            return
        self.enemy().analyze_flag()
        self.analyze_update()
        self.set_no_analyze_data()
        return self.draw_data()

    def reset(self, enemy):
        self._enemy = enemy
        return self.refresh()

    def analyze_update(self):
        if _ruby_truthy(self._enemy.analyze_data()['no_analyze']):
            self._enemy.make_analyze_data()

        def _block_1400(k, v):
            if not _ruby_truthy(self._enemy.analyze_data()['hide'][k]):
                raise NextFromBlock()
            return _aset(self._enemy.analyze_data()['hide'], k, self._enemy.hp() >= v)
        return _RGSS.each(self._enemy.analyze_data()['later'], _block_1400)

    def set_no_analyze_data(self):
        self._enemy.analyze_data = Hash({})
        _aset(self._enemy.analyze_data(), 'hide', Hash({}))
        _aset(self._enemy.analyze_data(), 'later', Hash({}))
        _aset(self._enemy.analyze_data(), 'no_analyze', True)

        def _block_1401(i):
            return _aset(self._enemy.analyze_data()['hide'], i, True)
        return _RGSS.each(self.Sym + Array(['mhp', 'mmp', 'mtp']), _block_1401)

    def draw_data(self):
        self.change_color(self.normal_color())
        self.draw_text(0, 0, self.contents().width(), 24, self.enemy().name(), 1)
        self.change_color(self.system_color())
        index = 1

        def _block_1402(sym):
            y = index * 24
            if sym == 'hp':
                self.draw_gauge_text(self.enemy(), 0, y)
                index += 1
            elif sym == 'mp':
                self.draw_gauge_text(self.enemy(), 1, y)
                index += 1
            elif sym == 'tp':
                self.draw_gauge_text(self.enemy(), 2, y)
                index += 1
            elif sym == 'state':
                self.draw_state(y)
                index += 1
            elif sym == 'memo':
                self.draw_memo(y)
                index += 1
            elif sym == 'st_re':
                self.draw_resist_state(y)
                index += 2
            elif sym == 'el_re':
                self.draw_resist_element(y)
                index += 2
            elif sym == 'el_we':
                self.draw_weak_element(y)
                index += 2
            return self.change_color(self.system_color())
        return _RGSS.each(self.Sym, _block_1402)

    def draw_hmt(self, x, y, width, now, max, color1, color2, sym_arr):
        self.change_color(color1)
        xr = x + width
        if _ruby_truthy(self._enemy.analyze_data()['hide'][sym_arr[0]]):
            now = self.UNK
        self.draw_text(xr - 132, y, 62, 24, now, 2)
        if _ruby_truthy(self._enemy.analyze_data()['hide'][sym_arr[1]]):
            max = self.UNK
        else:
            self.change_color(color2)
        self.draw_text(xr - 72, y, 12, 24, RubyString('/'), 2)
        return self.draw_text(xr - 62, y, 62, 24, max, 2)

    def draw_gauge_text(self, enemy, type, y, width=134):
        x = 44 + 40
        data = self.enemy_data(type)
        arr = data[0]
        self.draw_text(0, y, 44, 24, arr[1])
        self.draw_gauge(x, y, width, arr[0], self._gc[type], self._gc[type + 3])
        self.change_color(self.system_color())
        return self.draw_hmt(x, y, width, arr[2], arr[3], self.hp_color(enemy), self.normal_color(), data[1])

    def enemy_data(self, type):
        if type == 0:
            a = Array([Array([self.enemy().hp_rate(), self.S_HP, self.enemy().hp(), self.enemy().mhp()]), Array(['hp', 'mhp'])])
        elif type == 1:
            a = Array([Array([self.enemy().mp_rate(), self.S_MP, self.enemy().mp(), self.enemy().mmp()]), Array(['mp', 'mmp'])])
        elif type == 2:
            a = Array([Array([self.enemy().tp_rate(), self.S_TP, int(self.enemy().tp()), self.enemy().max_tp()]), Array(['tp', 'mtp'])])

        def _block_1403(i):
            if not _ruby_truthy(self._enemy.analyze_data()['hide'][i]):
                raise NextFromBlock()
            if _ruby_truthy(self.G_RAM):
                _aset(a[0], 0, 1.0)
            raise BreakFromBlock()
        _RGSS.each(a[1], _block_1403)
        return a

    def unk_text(self, sym, y, x=0):
        self.change_color(self.normal_color())
        return self.draw_text(x, y, self.contents().width() - x, 24, self.UNK, 1)

    def draw_system_text(self, text, y, a=1):
        self.change_color(self.system_color())
        return self.draw_text(0, y, self.contents().width(), 24, text, a)

    def draw_state(self, y):
        self.draw_system_text(self.S_ST, y, 0)
        s = self.contents().text_size(self.S_ST).width()
        if _ruby_truthy(self._enemy.analyze_data()['hide']['state']):
            return self.unk_text('states', y, s)
        arr = self.enemy().states().select()
        arr = arr.collect()
        arr.delete(0)
        arr = (arr + self.enemy().buff_icons())[0, 6]
        cx = (self.contents().width() - len(arr) * 24) / 2

        def _block_1404(n, i):
            return self.draw_icon(n, cx + 24 * i, y)
        return arr.each_with_index(_block_1404)

    def draw_resist_state(self, y):
        self.draw_system_text(self.S_STR, y)
        y += 24
        if _ruby_truthy(self._enemy.analyze_data()['hide']['st_re']):
            return self.unk_text('st_re', y)
        eff = self.D_ST.select()
        arr = (eff + (self.enemy().state_resist_set() & self.D_ST)).uniq().sort()
        arr = arr.map().map()
        arr.delete(0)
        cx = (self.contents().width() - len(arr) * 24) / 2

        def _block_1405(n, i):
            return self.draw_icon(n, cx + 24 * i, y)
        return arr.each_with_index(_block_1405)

    def draw_resist_element(self, y):
        self.draw_system_text(self.S_ELR, y)
        y += 24
        if _ruby_truthy(self._enemy.analyze_data()['hide']['el_re']):
            return self.unk_text('el_re', y)
        arr = Array([])

        def _block_1406(i):
            if _ruby_truthy(self.enemy().element_rate(i) < 1.0):
                return arr << i
        _RGSS.each(self.D_EL.keys(), _block_1406)
        arr = arr.map()
        arr.delete(0)
        cx = (self.contents().width() - len(arr) * 24) / 2

        def _block_1407(n, i):
            return self.draw_icon(n, cx + 24 * i, y)
        return arr.each_with_index(_block_1407)

    def draw_weak_element(self, y):
        self.draw_system_text(self.S_ELW, y)
        y += 24
        if _ruby_truthy(self._enemy.analyze_data()['hide']['el_we']):
            return self.unk_text('el_we', y)
        arr = Array([])

        def _block_1408(i):
            if _ruby_truthy(self.enemy().element_rate(i) > 1.0):
                return arr << i
        _RGSS.each(self.D_EL.keys(), _block_1408)
        arr = arr.map()
        arr.delete(0)
        cx = (self.contents().width() - len(arr) * 24) / 2

        def _block_1409(n, i):
            return self.draw_icon(n, cx + 24 * i, y)
        return arr.each_with_index(_block_1409)

    def draw_memo(self, y):
        self.draw_system_text(self.S_MEMO, y, 0)
        s = self.contents().text_size(self.S_MEMO).width()
        if _ruby_truthy(self._enemy.analyze_data()['hide']['memo']):
            return self.unk_text('memo', y, s)
        self.change_color(self.normal_color())
        text = self._enemy.analyze_data()['memo']
        return self.draw_text(s + 4, y, self.contents().width() - (s + 4), 24, text, 1)
Window_Analyze_Data = _reopen_class(Window_Analyze_Data, _base_Window_Analyze_Data)
_base_Window_BattleEnemy = globals().get('Window_BattleEnemy', Window_Selectable)

class Window_BattleEnemy(_base_Window_BattleEnemy):
    cls__ins_meth = _instance_methods(_base_Window_BattleEnemy, False)
    attr('ana_window')
    analyze_initialize = locals().get('__init__') or getattr(_base_Window_BattleEnemy, '__init__', None)

    def __init__(self, info_viewport):
        self._ana_window = Window_Analyze_Data(None)
        self.analyze_initialize(info_viewport)
        self._ana_window.reset(self.enemy())
        if _ruby_truthy(g.renne_rgss3['xp_style_battle_c']):
            self.hide()

    def ana_window_refresh(self):
        if _ruby_truthy(not self.active()):
            return
        if _ruby_truthy(self._last_index == self.index()):
            return
        self._ana_window.refresh()
        self._last_index = self.index()
    if _ruby_truthy(cls__ins_meth.include_is('dispose')):
        analyze_dispose = locals().get('dispose') or getattr(_base_Window_BattleEnemy, 'dispose', None)

        def dispose(self):
            self.analyze_dispose()
            return self._ana_window.dispose()
    else:

        def dispose(self):
            super().dispose()
            return self._ana_window.dispose()
    if _ruby_truthy(cls__ins_meth.include_is('update')):
        analyze_update = locals().get('update') or getattr(_base_Window_BattleEnemy, 'update', None)

        def update(self):
            self.analyze_update()
            self.ana_window_refresh()
            if _ruby_truthy(self._ana_window):
                self._ana_window.update()
            if _ruby_truthy(self.visible() and (not self.enemy() == self._ana_window.enemy())):
                self._ana_window.reset(self.enemy())
                if not _ruby_truthy(RENNE.Analyze.N_DIS):
                    self._ana_window.visible = False
            if _ruby_truthy(self.active()):
                if _ruby_truthy((Input.trigger_is('L') or Input.trigger_is('R')) or Input.trigger_is('A')):
                    RENNE.Analyze.N_DIS
                    Sound.play_cursor()
                    self._ana_window.visible ^= True
                    return Sound.play_buzzer()
    else:

        def update(self):
            super().update()
            self.ana_window_refresh()
            if _ruby_truthy(self._ana_window):
                self._ana_window.update()
            if _ruby_truthy(self.visible() and (not self.enemy() == self._ana_window.enemy())):
                self._ana_window.reset(self.enemy())
                if not _ruby_truthy(RENNE.Analyze.N_DIS):
                    self._ana_window.visible = False
            if _ruby_truthy(self.active()):
                if _ruby_truthy((Input.trigger_is('L') or Input.trigger_is('R')) or Input.trigger_is('A')):
                    RENNE.Analyze.N_DIS
                    Sound.play_cursor()
                    self._ana_window.visible ^= True
                    return Sound.play_buzzer()
    if _ruby_truthy(cls__ins_meth.include_is('visible=')):
        analyze_visible_set = locals().get('set_visible') or getattr(_base_Window_BattleEnemy, 'set_visible', None)

        def set_visible(self, v):
            l = self.visible()
            self.analyze_visible_set(v)
            if _ruby_truthy((not l and v) and self.enemy().analyze_flag()):
                self._ana_window.refresh()
            if _ruby_truthy(l and (not v)):
                return self._ana_window.hide()
    else:

        def set_visible(self, v):
            l = self.visible()
            super().set_visible(v)
            if _ruby_truthy((not l and v) and self.enemy().analyze_flag()):
                self._ana_window.refresh()
            if _ruby_truthy(l and (not v)):
                return self._ana_window.hide()
Window_BattleEnemy = _reopen_class(Window_BattleEnemy, _base_Window_BattleEnemy)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):
    analyze_display_failure = locals().get('display_failure') or getattr(_base_Window_BattleLog, 'display_failure', None)

    def display_failure(self, target, item):
        if _ruby_truthy(item.analyze_is()):
            return self.display_analyze_results(target, item)
        else:
            return self.analyze_display_failure(target, item)

    def display_analyze_results(self, target, item):
        if _ruby_truthy(item.analyze_is()):
            last_line_number = self.line_number()
            self.display_analyze(target, item)
            self.display_analyze_failure(target, item)
            if _ruby_truthy(self.line_number() > last_line_number):
                return self.wait()

    def display_analyze(self, target, item):
        if _ruby_truthy(target.result().hit_is()):
            flag = False
            if _ruby_truthy(target.actor_is()):
                self.add_text(sprintf(RENNE.Analyze.MES_F, target.name()))
            elif _ruby_truthy(target.analyze_flag()):
                self.add_text(sprintf(RENNE.Analyze.MES_O, target.name()))
            else:
                target.analyze_flag = True
                self.add_text(sprintf(RENNE.Analyze.MES_S, target.name()))
                flag = True
            self.wait()
            if _ruby_truthy(flag):
                return self.force_display_analyze(target)

    def display_analyze_failure(self, target, item):
        if _ruby_truthy(not target.result().hit_is()):
            self.add_text(sprintf(RENNE.Analyze.MES_F, target.name()))
            return self.wait()

    def force_display_analyze(self, enemy):
        Sound.play_ok()
        sw = SceneManager.scene().instance_variable_get('@enemy_window').ana_window()
        sw.reset(enemy)
        sw.show().z = self.z() + 1
        while not _ruby_truthy(Input.trigger_is('C') or Input.trigger_is('B')):
            sw.update()
            SceneManager.scene().update_basic()
        Sound.play_cursor()
        return sw.hide()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
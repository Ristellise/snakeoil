# Transpiled by SnakeOil
_base_KMS_DistributeParameter = globals().get('KMS_DistributeParameter', RubyObject)

class KMS_DistributeParameter(_base_KMS_DistributeParameter):
    GAIN_PARAMETER = Array([Hash({'key': 'health', 'name': RubyString('Stamina'), 'limit': 100, 'cost': Array([1, 2]), 'mhp': Array([20, 20]), 'def': Array([1, 1])}), Hash({'key': 'magic', 'name': RubyString('Attentiveness'), 'limit': 100, 'cost': Array([1, 2]), 'mmp': Array([5, 5]), 'mat': Array([1, 1])}), Hash({'key': 'pow', 'name': RubyString('Rush'), 'limit': 100, 'cost': Array([1, 2]), 'atk': Array([1, 1]), 'agi': Array([1, 1])}), Hash({'key': 'dex', 'name': RubyString('Smartness'), 'limit': 100, 'cost': Array([1, 2]), 'agi': Array([2, 2])}), Hash({'key': 'luk', 'name': RubyString('Inspiration'), 'limit': 100, 'cost': Array([1, 2]), 'mdf': Array([1, 1]), 'luk': Array([1, 1])}), Hash({'key': 'hit', 'name': RubyString('Hit'), 'limit': 100, 'cost': Array([1, 2]), 'hit': Array([0.02]), 'eva': Array([0.01])}), Hash({'key': 'eva', 'name': RubyString('Evasion'), 'limit': 100, 'cost': Array([1, 2]), 'agi': Array([1, 1]), 'eva': Array([0.02])}), Hash({'key': 'crt', 'name': RubyString('Critical'), 'limit': 100, 'cost': Array([1, 2]), 'atk': Array([1, 1]), 'cri': Array([0.02])}), Hash({'key': 'chant', 'name': RubyString('Chant'), 'limit': 100, 'cost': Array([1, 2]), 'skill_speed': Array([1]), 'mat': Array([1, 1])}), Hash({'key': 'item', 'name': RubyString('Memory+'), 'limit': 100, 'cost': Array([1, 2]), 'item_speed': Array([1]), 'hit': Array([0.01]), 'luk': Array([1, 1])}), Hash({'key': 'tgr', 'name': RubyString('Flamboyance'), 'limit': 100, 'cost': Array([1, 2]), 'tgr': Array([0.1]), 'def': Array([1, 1]), 'mdf': Array([1, 1])})])
    PERSONAL_GAIN_PARAMETER = Array([])
    _aset(PERSONAL_GAIN_PARAMETER, 1, Array([]))
    CLASS_GAIN_PARAMETER = Array([])
    VOCAB_RP = RubyString('ＲＰ')
    VOCAB_RP_A = RubyString('Ｒ')
    MAXRP_EXP = RubyString('(level ** 0.25 + 2.0) * level')
    VOCAB_PARAM = Hash({'hit': RubyString('Accuracy'), 'eva': RubyString('Evasion'), 'cri': RubyString('Critical'), 'skill_speed': RubyString('Chant'), 'item_speed': RubyString('Remembering'), 'tgr': RubyString('Flamboyance')})
    HIDE_MAX_COUNT_INFINITE = False
    GAUGE_START_COLOR = 28
    GAUGE_END_COLOR = 29
    ENABLE_GENERIC_GAUGE = True
    GAUGE_IMAGE = RubyString('GaugeDist')
    GAUGE_OFFSET = Array([-23, -2])
    GAUGE_LENGTH = -4
    GAUGE_SLOPE = 30
    CONFIRM_COMMANDS = Array([RubyString('\u3000OK'), RubyString('\u3000Cancel'), RubyString('\u3000Back')])
    CONFIRM_COMMAND_HELP = Array([RubyString('能力の振り分けを確定します'), RubyString('振り分けを中止します'), RubyString('メニュー画面に戻ります')])
    CONFIRM_WIDTH = 112
    USE_MENU_DISTRIBUTE_PARAMETER_COMMAND = True
    VOCAB_MENU_DISTRIBUTE_PARAMETER = RubyString('Reinforce')
    ENABLE_REVERSE_DISTRIBUTE = True
KMS_DistributeParameter = _reopen_class(KMS_DistributeParameter, _base_KMS_DistributeParameter)
if _ruby_truthy(g.kms_imported == None):
    g.kms_imported = Hash({})
_aset(g.kms_imported, RubyString('DistributeParameter'), True)
_base_KMS_DistributeParameter = globals().get('KMS_DistributeParameter', RubyObject)

class KMS_DistributeParameter(_base_KMS_DistributeParameter):
    PARAMS = Array(['mhp', 'mmp', 'atk', 'def', 'mat', 'mdf', 'agi', 'luk', 'hit', 'eva', 'cri', 'skill_speed', 'item_speed', 'tgr'])
    PARAMS |= Array(['hit', 'eva', 'cri', 'cev', 'mev', 'mrf', 'cnt', 'hrg', 'mrg', 'trg'])
    PARAMS |= Array(['tgr', 'grd', 'rec', 'pha', 'mcr', 'tcr', 'pdr', 'mdr', 'fdr', 'exr'])
    GainInfo = Struct('key', 'name', 'limit', 'cost', 'cost_rev', 'params')
    ParamInfo = Struct('value', 'value_rev')
    DistInfo = Struct('count', 'hp', 'mp')

    @_classmethod
    def create_gain_param_structs(self, target):
        result = Array([])

        def _block_1519(v):
            info = self.GainInfo()
            info.key = v['key']
            info.name = v['name']
            info.limit = v['limit']
            info.cost = v['cost'][0]
            info.cost_rev = 0 if _ruby_truthy(v['cost'][1] == None) else v['cost'][1]
            info.params = Hash({})

            def _block_1520(param):
                if not _ruby_truthy(v.has_key_is(param)):
                    raise NextFromBlock()
                pinfo = self.ParamInfo()
                pinfo.value = v[param][0]
                pinfo.value_rev = 0 if _ruby_truthy(v[param][1] == None) else v[param][1]
                return _aset(info.params(), param, pinfo)
            _RGSS.each(self.PARAMS, _block_1520)
            return result << info
        _RGSS.each(target, _block_1519)
        return result

    @_classmethod
    def create_gain_param_structs_for_personal(self, target):
        result = Array([])

        def _block_1521(list):
            if _ruby_truthy(list == None):
                raise NextFromBlock()
            return result << self.create_gain_param_structs(list)
        _RGSS.each(target, _block_1521)
        return result

    @_classmethod
    def merge(self, list1, list2):
        result = list1.clone()

        def _block_1522(info2):
            overwrite = False

            def _block_1523(info1, i):
                if _ruby_truthy(info1.key() == info2.key()):
                    _aset(result, i, info2)
                    overwrite = True
                    raise BreakFromBlock()
            list1.each_with_index(_block_1523)
            if not _ruby_truthy(overwrite):
                return result << info2
        _RGSS.each(list2, _block_1522)
        return result
    GAIN_PARAMS = create_gain_param_structs(_base_KMS_DistributeParameter.GAIN_PARAMETER)
    PERSONAL_GAIN_PARAMS = create_gain_param_structs_for_personal(_base_KMS_DistributeParameter.PERSONAL_GAIN_PARAMETER)
    CLASS_GAIN_PARAMS = create_gain_param_structs_for_personal(_base_KMS_DistributeParameter.CLASS_GAIN_PARAMETER)
KMS_DistributeParameter = _reopen_class(KMS_DistributeParameter, _base_KMS_DistributeParameter)
_base_Vocab = globals().get('Vocab', RubyObject)

class Vocab(_base_Vocab):

    @_classmethod
    def hit(self):
        return KMS_DistributeParameter.VOCAB_PARAM['hit']

    @_classmethod
    def eva(self):
        return KMS_DistributeParameter.VOCAB_PARAM['eva']

    @_classmethod
    def cri(self):
        return KMS_DistributeParameter.VOCAB_PARAM['cri']

    @_classmethod
    def skill_speed(self):
        return KMS_DistributeParameter.VOCAB_PARAM['skill_speed']

    @_classmethod
    def item_speed(self):
        return KMS_DistributeParameter.VOCAB_PARAM['item_speed']

    @_classmethod
    def tgr(self):
        return KMS_DistributeParameter.VOCAB_PARAM['tgr']

    @_classmethod
    def rp(self):
        return KMS_DistributeParameter.VOCAB_RP

    @_classmethod
    def rp_a(self):
        return KMS_DistributeParameter.VOCAB_RP_A

    @_classmethod
    def distribute_parameter(self):
        return KMS_DistributeParameter.VOCAB_MENU_DISTRIBUTE_PARAMETER
Vocab = _reopen_class(Vocab, _base_Vocab)
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):
    module_function
    _base_DataManager = globals().get('DataManager', object)

    class DataManager(_base_DataManager):
        if not _ruby_truthy(hasattr(_base_DataManager, 'extract_save_contents_KMS_DistributeParameter')):
            extract_save_contents_KMS_DistributeParameter = locals().get('extract_save_contents') or getattr(_base_DataManager, 'extract_save_contents', None)
    DataManager = _reopen_class(DataManager, _base_DataManager)

    def extract_save_contents(self, contents):
        self.extract_save_contents_KMS_DistributeParameter(contents)
        KMS_Commands.check_distribution_values()
        return Graphics.frame_reset()
DataManager = _reopen_class(DataManager, _base_DataManager)
_base_KMS_Commands = globals().get('KMS_Commands', RubyObject)

class KMS_Commands(_base_KMS_Commands):
    module_function

    def check_distribution_values(self):

        def _block_1524(i):
            actor = g.game_actors[i]
            actor.check_distribution_values()
            return actor.restore_distribution_values()
        return _RGSS.each(range(1, len(g.data_actors)), _block_1524)

    def gain_rp(self, actor_id, value):
        actor = g.game_actors[actor_id]
        if _ruby_truthy(actor == None):
            return
        return actor.gain_rp(value)

    def distribute_param_actor(self, actor_id, key, num=1):
        actor = g.game_actors[actor_id]
        if _ruby_truthy(actor == None):
            return
        reverse = False
        if _ruby_truthy(num < 0):
            reverse = True
            num = abs(num)

        def _block_1525(i):
            return actor.rp_growth_effect(key, reverse)
        return _RGSS.times(num, _block_1525)

    def reset_distributed_count(self, actor_id):
        actor = g.game_actors[actor_id]
        if _ruby_truthy(actor == None):
            return
        actor.clear_distribution_values()
        return actor.restore_distribution_values()

    def call_distribute_parameter(self, actor_index=0):
        if _ruby_truthy(g.game_party.in_battle()):
            return
        g.game_temp.call_distribute_parameter = True
        g.game_party.menu_actor = g.game_party.members()[actor_index]
KMS_Commands = _reopen_class(KMS_Commands, _base_KMS_Commands)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    include(lambda: KMS_Commands)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('call_distribute_parameter')
    attr_accessor('menu_actor_index')
    initialize_KMS_DistributeParameter = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.initialize_KMS_DistributeParameter()
        self._call_distribute_parameter = False
        self._menu_actor_index = 0
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    clear_param_plus_KMS_DistributeParameter = locals().get('clear_param_plus') or getattr(_base_Game_BattlerBase, 'clear_param_plus', None)

    def clear_param_plus(self):
        self.clear_param_plus_KMS_DistributeParameter()
        self.clear_distribution_values()
        return self.calc_distribution_values()

    def clear_distribution_values(self):
        self._distributed_count = Hash({})

        def _block_1526(param):
            return _aset(self._distributed_count, param, 0)
        return _RGSS.each(KMS_DistributeParameter.PARAMS, _block_1526)

    def check_distribution_values(self):
        last_distributed_count = self._distributed_count
        self.clear_distribution_values()
        if _ruby_truthy(last_distributed_count != None):
            self._distributed_count = last_distributed_count

    def calc_distribution_values(self):
        pass

    def distributed_param(self, param):
        return 0

    def distribution_info(self):
        info = KMS_DistributeParameter.DistInfo()
        info.count = self._distributed_count.clone()
        info.hp = self.hp()
        info.mp = self.mp()
        return info

    def set_distribution_info(self, info):
        if not _ruby_truthy(isinstance(info, KMS_DistributeParameter.DistInfo)):
            return
        self._distributed_count = info.count()
        self.calc_distribution_values()
        self.hp = info.hp()
        self.mp = info.mp()
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    speed_KMS_DistributeParameter = locals().get('speed') or getattr(_base_Game_Action, 'speed', None)

    def speed(self):
        speed = self.speed_KMS_DistributeParameter()
        if _ruby_truthy(self.attack_is()):
            return speed
        if _ruby_truthy(isinstance(self.item(), RPG.Skill) and self.item().speed() < 0):
            n = Array([self.subject().distributed_param('skill_speed'), abs(self.item().speed())]).min()
            speed += n
        elif _ruby_truthy(isinstance(self.item(), RPG.Item) and self.item().speed() < 0):
            n = Array([self.subject().distributed_param('item_speed'), abs(self.item().speed())]).min()
            speed += n
        elif True:
            pass
        return speed
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    cls___distribute_gain_params = Hash({})
    initialize_KMS_DistributeParameter = locals().get('__init__') or getattr(_base_Game_Actor, '__init__', None)

    def __init__(self, actor_id):
        self._actor_id = actor_id
        self._class_id = self.actor().class_id()
        self.initialize_KMS_DistributeParameter(actor_id)

    def gain_parameter_list(self):
        key = RubyString(f'{self._actor_id}_{self._class_id}')
        if not _ruby_truthy(self.cls___distribute_gain_params.has_key_is(key)):
            result = KMS_DistributeParameter.GAIN_PARAMS
            list = KMS_DistributeParameter.PERSONAL_GAIN_PARAMS[self._actor_id]
            if _ruby_truthy(list != None):
                result = KMS_DistributeParameter.merge(result, list)
            list = KMS_DistributeParameter.CLASS_GAIN_PARAMS[self._class_id]
            if _ruby_truthy(list != None):
                result = KMS_DistributeParameter.merge(result, list)
            _aset(self.cls___distribute_gain_params, key, result)
        return self.cls___distribute_gain_params[key]

    def gain_parameter(self, key):
        return self.gain_parameter_list().find()

    def calc_distribution_values(self):
        self._rp_cost = 0
        self._distributed_param = Hash({})

        def _block_1527(param):
            return _aset(self._distributed_param, param, 0)
        _RGSS.each(KMS_DistributeParameter.PARAMS, _block_1527)

        def _block_1528(gain):
            if _ruby_truthy(gain == None):
                raise NextFromBlock()
            cost = 0

            def _block_1529(i):
                cost += Integer(gain.cost() + gain.cost_rev() * i)

                def _block_1530(param, v):
                    self._distributed_param[param] += v.value() + v.value_rev() * i
                return _RGSS.each(gain.params(), _block_1530)
            _RGSS.times(self.distributed_count(gain.key()), _block_1529)
            self._rp_cost += Array([cost, 0]).max()
        _RGSS.each(self.gain_parameter_list(), _block_1528)

        def _block_1531(param):
            return _aset(self._distributed_param, param, self._distributed_param[param])
        return _RGSS.each(KMS_DistributeParameter.PARAMS, _block_1531)

    def restore_distribution_values(self):
        self.calc_distribution_values()
        self.hp = self.hp()
        self.mp = self.mp()

    def distributed_param(self, param):
        if _ruby_truthy(self._distributed_param == None):
            return 0
        if _ruby_truthy(self._distributed_param[param] == None):
            return 0
        return self._distributed_param[param]
    PARAM_SYMBOL = Array(['mhp', 'mmp', 'atk', 'def', 'mat', 'mdf', 'agi', 'luk'])
    XPARAM_SYMBOL = Array(['hit', 'eva', 'cri', 'cev', 'mev', 'mrf', 'cnt', 'hrg', 'mrg', 'trg'])
    SPARAM_SYMBOL = Array(['tgr', 'grd', 'rec', 'pha', 'mcr', 'tcr', 'pdr', 'mdr', 'fdr', 'exr'])
    param_base_KMS_DistributeParameter = locals().get('param_base') or getattr(_base_Game_Actor, 'param_base', None)

    def param_base(self, param_id):
        n = self.param_base_KMS_DistributeParameter(param_id)
        if _ruby_truthy(self.PARAM_SYMBOL[param_id] != None):
            n += self.distributed_param(self.PARAM_SYMBOL[param_id])
        return Integer(n)
    hit_KMS_DistributeParameter = locals().get('hit') or getattr(_base_Game_Actor, 'hit', None)

    def hit(self):
        n = self.hit_KMS_DistributeParameter() + self.distributed_param('hit')
        return n
    eva_KMS_DistributeParameter = locals().get('eva') or getattr(_base_Game_Actor, 'eva', None)

    def eva(self):
        n = self.eva_KMS_DistributeParameter() + self.distributed_param('eva')
        return n
    cri_KMS_DistributeParameter = locals().get('cri') or getattr(_base_Game_Actor, 'cri', None)

    def cri(self):
        n = self.cri_KMS_DistributeParameter() + self.distributed_param('cri')
        return n
    tgr_KMS_DistributeParameter = locals().get('tgr') or getattr(_base_Game_Actor, 'tgr', None)

    def tgr(self):
        n = self.tgr_KMS_DistributeParameter() + self.distributed_param('tgr')
        return n

    def mrp(self):
        n = Integer(self.eval(KMS_DistributeParameter.MAXRP_EXP))
        return Array([n + self.mrp_plus(), 0]).max()

    def mrp_plus(self):
        if _ruby_truthy(self._mrp_plus == None):
            self._mrp_plus = 0
        return self._mrp_plus

    def rp(self):
        return Array([self.mrp() - self._rp_cost, 0]).max()

    def distributed_count(self, param):
        if _ruby_truthy(self._distributed_count == None):
            self.clear_distribution_values()
        if _ruby_truthy(self._distributed_count[param] == None):
            _aset(self._distributed_count, param, 0)
        return self._distributed_count[param]

    def gain_rp(self, value):
        self._mrp_plus = self.mrp_plus() + value

    def gain_distributed_count(self, param, value=1):
        n = self.distributed_count(param)
        if _ruby_truthy(isinstance(n, Integer)):
            self._distributed_count[param] += value

    def rp_growth_effect(self, param, reverse=False):
        gain = self.gain_parameter(param)
        if _ruby_truthy(gain == None):
            return
        if _ruby_truthy(reverse):
            if _ruby_truthy(self.distributed_count(param) == 0):
                return
        elif not _ruby_truthy(self.can_distribute_is(param)):
            return
        self.gain_distributed_count(param, -1 if _ruby_truthy(reverse) else 1)
        return self.restore_distribution_values()

    def can_distribute_is(self, param):
        gain = self.gain_parameter(param)
        if _ruby_truthy(gain == None):
            return False
        if _ruby_truthy(self.rp() < self.distribute_cost(param)):
            return False
        if _ruby_truthy(gain.limit() > 0):
            if _ruby_truthy(gain.limit() <= self.distributed_count(param)):
                return False
        return True

    def distribute_cost(self, param):
        gain = self.gain_parameter(param)
        if _ruby_truthy(gain == None):
            return 0
        n = gain.cost()
        count = self.distributed_count(param)
        if _ruby_truthy(gain.limit() > 0):
            count = Array([count, gain.limit() - 1]).min()
        n += gain.cost_rev() * count
        return Array([Integer(n), 0]).max()

    def distribute_gain(self, param, amt=1):
        gain = self.gain_parameter(param)
        if _ruby_truthy(gain == None):
            return 0
        result = Hash({})

        def _block_1532(par):
            return _aset(result, par, self.distributed_param(par))
        _RGSS.each(KMS_DistributeParameter.PARAMS, _block_1532)
        if _ruby_truthy(amt > 0):
            if _ruby_truthy(gain.limit() > 0 and gain.limit() == self.distributed_count(param)):
                return result
        elif _ruby_truthy(self.distributed_count(param) + amt < 0):
            return result
        last_hp = self.hp()
        last_mp = self.mp()
        last_count = self.distributed_count(param)
        self.rp_growth_effect(param)

        def _block_1533(par):
            if _ruby_truthy(gain.params().include_is(par)):
                return _aset(result, par, self.distributed_param(par))
        _RGSS.each(KMS_DistributeParameter.PARAMS, _block_1533)
        if _ruby_truthy(last_count < self.distributed_count(param)):
            self.rp_growth_effect(param, True)
        self.hp = last_hp
        self.mp = last_mp
        return result
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):

    def rp_color(self, actor):
        return self.knockout_color() if _ruby_truthy(actor.rp() == 0) else self.normal_color()

    def distribute_gauge_color1(self):
        color = KMS_DistributeParameter.GAUGE_START_COLOR
        return self.text_color(color) if _ruby_truthy(isinstance(color, Integer)) else color

    def distribute_gauge_color2(self):
        color = KMS_DistributeParameter.GAUGE_END_COLOR
        return self.text_color(color) if _ruby_truthy(isinstance(color, Integer)) else color

    def draw_actor_rp(self, actor, x, y, width=124):
        self.change_color(self.system_color())
        self.draw_text(x, y, 30, self.line_height(), Vocab.rp_a())
        self.draw_current_and_max_values(x, y, width, actor.rp(), actor.mrp(), self.rp_color(actor), self.normal_color())
        return self.change_color(self.normal_color())

    def draw_actor_distribute_gauge(self, actor, param, x, y, width=124):
        gain = actor.gain_parameter(param)
        if _ruby_truthy(gain == None or gain.limit() <= 0):
            return
        rate = actor.distributed_count(param) * 1.0 / gain.limit()
        if _ruby_truthy(g.kms_imported[RubyString('GenericGauge')] and KMS_DistributeParameter.ENABLE_GENERIC_GAUGE):
            return self.draw_generic_gauge(KMS_DistributeParameter.GAUGE_IMAGE, x, y, width, rate, KMS_DistributeParameter.GAUGE_OFFSET, KMS_DistributeParameter.GAUGE_LENGTH, KMS_DistributeParameter.GAUGE_SLOPE)
        else:
            gc1 = self.distribute_gauge_color1()
            gc2 = self.distribute_gauge_color2()
            return self.draw_gauge(x, y, width, rate, gc1, gc2)
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_DistributeParameterActor = globals().get('Window_DistributeParameterActor', Window_Base)

class Window_DistributeParameterActor(_base_Window_DistributeParameterActor):
    attr_accessor('actor')

    def __init__(self, x, y, actor):
        super().__init__(x, y, Graphics.width(), self.line_height() + 32)
        self._actor = actor
        self.refresh()

    def refresh(self):
        self.contents().clear()
        self.draw_actor_name(self._actor, 4, 0)
        self.draw_actor_level(self._actor, 140, 0)
        return self.draw_actor_rp(self._actor, 240, 0)
Window_DistributeParameterActor = _reopen_class(Window_DistributeParameterActor, _base_Window_DistributeParameterActor)
_base_Window_DistributeParameterList = globals().get('Window_DistributeParameterList', Window_Selectable)

class Window_DistributeParameterList(_base_Window_DistributeParameterList):
    attr_accessor('actor')

    def __init__(self, actor):
        off_h = self.line_height() + 32
        super().__init__(0, off_h, 286, Graphics.height() - off_h)
        self._actor = actor
        self.refresh()
        self.index = 0

    def parameter_key(self):
        return self._data[self.index()]

    def item_max(self):
        return 0 if _ruby_truthy(self._data == None) else len(self._data)

    def page_row_max(self):
        return super().page_row_max() - 1

    def item_rect(self, index):
        rect = super().item_rect(index)
        rect.y += self.line_height()
        return rect

    def cursor_pagedown(self):
        if _ruby_truthy(Input.repeat_is(Input.R)):
            return
        return super().cursor_pagedown()

    def cursor_pageup(self):
        if _ruby_truthy(Input.repeat_is(Input.L)):
            return
        return super().cursor_pageup()

    def refresh(self):
        self._gain_list = self._actor.gain_parameter_list()
        self._data = Array([])

        def _block_1534(gain):
            return self._data << gain.key()
        _RGSS.each(self._gain_list, _block_1534)
        self._item_max = len(self._data) + 1
        self.create_contents()
        self._item_max -= 1
        self.draw_caption()

        def _block_1535(i):
            return self.draw_item(i, self._actor.can_distribute_is(self._data[i]))
        return _RGSS.times(self._item_max, _block_1535)

    def draw_caption(self):
        self.change_color(self.system_color())
        self.draw_text(4, 0, 96, self.line_height(), RubyString('パラメータ'))
        self.draw_text(120, 0, 40, self.line_height(), Vocab.rp(), 2)
        self.draw_text(170, 0, 80, self.line_height(), RubyString('回数'), 2)
        return self.change_color(self.normal_color())

    def draw_item(self, index, enabled=True):
        rect = self.item_rect(index)
        self.contents().clear_rect(rect)
        item = self._data[index]
        if _ruby_truthy(item != None):
            return self.draw_parameter(rect.x(), rect.y(), self._data[index], enabled)

    def draw_parameter(self, x, y, param, enabled):
        gain = self._gain_list.find()
        if _ruby_truthy(gain == None):
            return
        self.change_color(self.normal_color())
        self.contents().font().color().alpha = 255 if _ruby_truthy(enabled) else 128
        self.draw_text(x + 4, y, 96, self.line_height(), gain.name())
        value = self._actor.distribute_cost(param)
        self.draw_text(x + 120, y, 40, self.line_height(), value, 2)
        if _ruby_truthy(gain.limit() > 0):
            value = sprintf(RubyString('%3d/%3d'), self._actor.distributed_count(param), gain.limit())
        else:
            value = sprintf(RubyString('%3d%s'), self._actor.distributed_count(param), RubyString('') if _ruby_truthy(KMS_DistributeParameter.HIDE_MAX_COUNT_INFINITE) else RubyString('/---'))
        self.draw_actor_distribute_gauge(self._actor, param, x + 170, y, 80)
        self.draw_text(x + 170, y, 80, self.line_height(), value, 2)
        return self.change_color(self.normal_color())

    def process_handling(self):
        super().process_handling()
        if _ruby_truthy(self.handle_is('increase') and Input.repeat_is('C') or Input.repeat_is('RIGHT')):
            self.call_handler('increase')
        if _ruby_truthy(self.handle_is('decrease') and Input.repeat_is('A') or Input.repeat_is('LEFT')):
            self.call_handler('decrease')
        if _ruby_truthy(self.handle_is('up') and Input.repeat_is('UP')):
            self.call_handler('up')
        if _ruby_truthy(self.handle_is('down') and Input.repeat_is('DOWN')):
            return self.call_handler('down')
Window_DistributeParameterList = _reopen_class(Window_DistributeParameterList, _base_Window_DistributeParameterList)
_base_Window_DistributeParameterStatus = globals().get('Window_DistributeParameterStatus', Window_Base)

class Window_DistributeParameterStatus(_base_Window_DistributeParameterStatus):
    attr_accessor('actor')

    def __init__(self, actor):
        dx = 286
        off_h = self.line_height() + 32
        super().__init__(dx, off_h, Graphics.width() - dx, Graphics.height() - off_h)
        self._actor = actor
        self.refresh(actor.gain_parameter_list()[0].key())

    def refresh(self, param=None):
        self._distribute_gain = None
        if _ruby_truthy(param != None):
            self._distribute_gain = self._actor.distribute_gain(param)
        self.contents().clear()
        dy = 0

        def _block_1536(param):
            self.draw_parameter(0, dy, param)
            dy += self.line_height()
        return _RGSS.each(KMS_DistributeParameter.PARAMS, _block_1536)

    def draw_parameter(self, x, y, type):
        is_float = False
        if type == 'mhp':
            name = Vocab.hp()
            value = self._actor.mhp()
        elif type == 'mmp':
            name = Vocab.mp()
            value = self._actor.mmp()
        elif type == 'atk':
            name = Vocab.param(2)
            value = self._actor.atk()
        elif type == 'def':
            name = Vocab.param(3)
            value = self._actor.def_()
        elif type == 'mat':
            name = Vocab.param(4)
            value = self._actor.mat()
        elif type == 'mdf':
            name = Vocab.param(5)
            value = self._actor.mdf()
        elif type == 'agi':
            name = Vocab.param(6)
            value = self._actor.agi()
        elif type == 'luk':
            name = Vocab.param(7)
            value = self._actor.luk()
        elif type == 'hit':
            name = Vocab.hit()
            value = self._actor.hit()
            is_float = True
        elif type == 'eva':
            name = Vocab.eva()
            value = self._actor.eva()
            is_float = True
        elif type == 'cri':
            name = Vocab.cri()
            value = self._actor.cri()
            is_float = True
        elif type == 'skill_speed':
            name = Vocab.skill_speed()
            value = self._actor.distributed_param(type)
        elif type == 'item_speed':
            name = Vocab.item_speed()
            value = self._actor.distributed_param(type)
        elif type == 'tgr':
            name = Vocab.tgr()
            value = self._actor.tgr()
            is_float = True
        else:
            return
        self.change_color(self.system_color())
        self.draw_text(x + 4, y, 96, self.line_height(), name)
        self.change_color(self.normal_color())
        self.draw_text(x + 106, y, 48, self.line_height(), self.convert_value(value, is_float), 2)
        if _ruby_truthy(self._distribute_gain == None):
            return
        self.draw_text(x + 154, y, 16, self.line_height(), RubyString('→'), 1)
        curr = self._actor.distributed_param(type)
        gain = self._distribute_gain[type]
        self.change_color(self.text_color(3) if _ruby_truthy(gain > curr) else self.text_color(2) if _ruby_truthy(gain < curr) else self.normal_color())
        new_value = value + (gain - curr)
        self.draw_text(x + 174, y, 48, self.line_height(), self.convert_value(new_value, is_float), 2)
        return self.change_color(self.normal_color())

    def convert_value(self, value, is_float):
        if _ruby_truthy(is_float):
            return sprintf(RubyString('%.2f'), value)
        else:
            return str(int(value))
Window_DistributeParameterStatus = _reopen_class(Window_DistributeParameterStatus, _base_Window_DistributeParameterStatus)
_base_Window_DistributeParameterConfirm = globals().get('Window_DistributeParameterConfirm', Window_Command)

class Window_DistributeParameterConfirm(_base_Window_DistributeParameterConfirm):

    def window_width(self):
        return KMS_DistributeParameter.CONFIRM_WIDTH

    def make_command_list(self):
        super().make_command_list()
        self.add_command(KMS_DistributeParameter.CONFIRM_COMMANDS[0], 'decide')
        self.add_command(KMS_DistributeParameter.CONFIRM_COMMANDS[1], 'stop')
        return self.add_command(KMS_DistributeParameter.CONFIRM_COMMANDS[2], 'cancel')

    def update_help(self):
        text = KMS_DistributeParameter.CONFIRM_COMMAND_HELP[self.index()] if _ruby_truthy(self.index() >= 0) else None
        return self._help_window.set_text(text)
Window_DistributeParameterConfirm = _reopen_class(Window_DistributeParameterConfirm, _base_Window_DistributeParameterConfirm)
_base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Map(_base_Scene_Map):
    update_scene_KMS_DistributeParameter = locals().get('update_scene') or getattr(_base_Scene_Map, 'update_scene', None)

    def update_scene(self):
        self.update_scene_KMS_DistributeParameter()
        if not _ruby_truthy(self.scene_changing_is()):
            return self.update_call_distribute_parameter()

    def update_call_distribute_parameter(self):
        if _ruby_truthy(g.game_temp.call_distribute_parameter() and (not g.game_player.moving_is())):
            g.game_temp.call_distribute_parameter = False
            return self.call_distribute_parameter()

    def call_distribute_parameter(self):
        return SceneManager.call(Scene_DistributeParameter)
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Scene_Menu = globals().get('Scene_Menu', Scene_MenuBase)

class Scene_Menu(_base_Scene_Menu):
    create_command_window_KMS_DistributeParameter = locals().get('create_command_window') or getattr(_base_Scene_Menu, 'create_command_window', None)

    def create_command_window(self):
        self.create_command_window_KMS_DistributeParameter()
        return self._command_window.set_handler('distribute_parameter', self.method('command_personal'))

    def command_distribute_parameter(self):
        return SceneManager.call(Scene_DistributeParameter)
    on_personal_ok_KMS_DistributeParameter = locals().get('on_personal_ok') or getattr(_base_Scene_Menu, 'on_personal_ok', None)

    def on_personal_ok(self):
        self.on_personal_ok_KMS_DistributeParameter()
        if _ruby_truthy(self._command_window.current_symbol() == 'distribute_parameter'):
            return self.command_distribute_parameter()
Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)
_base_Scene_DistributeParameter = globals().get('Scene_DistributeParameter', Scene_MenuBase)

class Scene_DistributeParameter(_base_Scene_DistributeParameter):

    def start(self):
        super().start()
        self._prev_actor = self._actor
        self._prev_info = self._actor.distribution_info()
        self.create_help_window()
        self.create_actor_window()
        self.create_parameter_window()
        self.create_status_window()
        return self.create_confirm_window()

    def create_actor_window(self):
        self._actor_window = Window_DistributeParameterActor(0, 0, self._actor)
        self._actor_window.viewport = self._viewport

    def create_parameter_window(self):
        self._parameter_window = Window_DistributeParameterList(self._actor)
        self._parameter_window.viewport = self._viewport
        self._parameter_window.activate()
        self._parameter_window.set_handler('up', self.method('on_parameter_ok'))
        self._parameter_window.set_handler('cancel', self.method('on_parameter_cancel'))
        self._parameter_window.set_handler('increase', self.method('on_parameter_increase'))
        self._parameter_window.set_handler('decrease', self.method('on_parameter_decrease'))
        self._parameter_window.set_handler('down', self.method('update_status'))
        self._parameter_window.set_handler('up', self.method('update_status'))
        self._parameter_window.set_handler('pagedown', self.method('next_actor'))
        return self._parameter_window.set_handler('pageup', self.method('prev_actor'))

    def create_status_window(self):
        self._status_window = Window_DistributeParameterStatus(self._actor)
        self._status_window.viewport = self._viewport
        self._help_window.z = self._status_window.z() + 100
        self._help_window.openness = 0

    def create_confirm_window(self):
        self._confirm_window = Window_DistributeParameterConfirm(0, 0)
        self._confirm_window.x = (Graphics.width() - self._confirm_window.width()) / 2
        self._confirm_window.y = (Graphics.height() - self._confirm_window.height()) / 2
        self._confirm_window.z = self._help_window.z()
        self._confirm_window.viewport = self._viewport
        self._confirm_window.help_window = self._help_window
        self._confirm_window.openness = 0
        self._confirm_window.deactivate()
        self._confirm_window.set_handler('decide', self.method('on_confirm_decide'))
        self._confirm_window.set_handler('stop', self.method('on_confirm_stop'))
        return self._confirm_window.set_handler('cancel', self.method('on_confirm_cancel'))

    def refresh_window(self):
        self._actor_window.refresh()
        self._parameter_window.refresh()
        self._status_window.refresh(self._parameter_window.parameter_key())
        return Graphics.frame_reset()

    def on_parameter_ok(self):
        return self.command_confirm()

    def on_parameter_cancel(self):
        return self.command_confirm()

    def on_parameter_increase(self):
        param = self._parameter_window.parameter_key()
        if not _ruby_truthy(self._actor.can_distribute_is(param)):
            Sound.play_buzzer()
            return
        Sound.play_cursor()
        self._actor.rp_growth_effect(param)
        return self.refresh_window()

    def on_parameter_decrease(self):
        param = self._parameter_window.parameter_key()
        if not _ruby_truthy(self.reversible_is(param)):
            Sound.play_buzzer()
            return
        Sound.play_cursor()
        self._actor.rp_growth_effect(param, True)
        return self.refresh_window()

    def update_status(self):
        return self._status_window.refresh(self._parameter_window.parameter_key())

    def reversible_is(self, param):
        if _ruby_truthy(self._actor.distributed_count(param) == 0):
            return False
        if _ruby_truthy(KMS_DistributeParameter.ENABLE_REVERSE_DISTRIBUTE):
            return True
        base = self._prev_info.count()[param]
        return base < self._actor.distributed_count(param)

    def command_parameter(self):
        self._confirm_window.deactivate()
        self._confirm_window.close()
        self._help_window.close()
        return self._parameter_window.activate()

    def command_confirm(self):
        self._status_window.refresh()
        self._confirm_window.index = 0
        self._confirm_window.activate()
        self._confirm_window.open()
        self._help_window.open()
        return self._parameter_window.deactivate()

    def on_confirm_decide(self):
        return self.return_scene()

    def on_confirm_stop(self):
        self._actor.set_distribution_info(self._prev_info)
        return self.return_scene()

    def on_confirm_cancel(self):
        return self.command_parameter()

    def on_actor_change(self):
        self._prev_actor.set_distribution_info(self._prev_info)
        self._prev_info = self._actor.distribution_info()
        self._prev_actor = self._actor
        self._actor_window.actor = self._actor
        self._parameter_window.actor = self._actor
        self._status_window.actor = self._actor
        self._parameter_window.activate()
        return self.refresh_window()
Scene_DistributeParameter = _reopen_class(Scene_DistributeParameter, _base_Scene_DistributeParameter)
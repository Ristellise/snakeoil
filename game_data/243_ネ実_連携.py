# Transpiled by SnakeOil
_base_Iyarasii_Renkei = globals().get('Iyarasii_Renkei', RubyObject)

class Iyarasii_Renkei(_base_Iyarasii_Renkei):
    RENKEI_ANIME = Hash({RubyString('喜'): 630, RubyString('悲'): 631, RubyString('怒'): 632, RubyString('楽'): 633, RubyString('興'): 634, RubyString('不'): 635, RubyString('愛'): 636, RubyString('憎'): 637, RubyString('至福'): 638, RubyString('復讐'): 639, RubyString('愛欲'): 640, RubyString('恐怖'): 641, RubyString('極楽'): 642, RubyString('地獄'): 643, RubyString('全能'): 644})
    RENKEI_ELEMENT_ID = Hash({RubyString('喜'): Array([3]), RubyString('悲'): Array([4]), RubyString('怒'): Array([5]), RubyString('楽'): Array([6]), RubyString('興'): Array([7]), RubyString('不'): Array([8]), RubyString('愛'): Array([9]), RubyString('憎'): Array([10]), RubyString('至福'): Array([3, 6]), RubyString('復讐'): Array([4, 5]), RubyString('愛欲'): Array([7, 9]), RubyString('恐怖'): Array([8, 10]), RubyString('極楽'): Array([11]), RubyString('地獄'): Array([12]), RubyString('全能'): Array([13])})
    RENKEI_ELEMENT = Hash({Array([RubyString('興'), RubyString('喜')]): RubyString('喜'), Array([RubyString('楽'), RubyString('喜')]): RubyString('喜'), Array([RubyString('愛'), RubyString('喜')]): RubyString('喜'), Array([RubyString('怒'), RubyString('悲')]): RubyString('悲'), Array([RubyString('不'), RubyString('悲')]): RubyString('悲'), Array([RubyString('憎'), RubyString('悲')]): RubyString('悲'), Array([RubyString('悲'), RubyString('怒')]): RubyString('怒'), Array([RubyString('憎'), RubyString('怒')]): RubyString('怒'), Array([RubyString('興'), RubyString('怒')]): RubyString('怒'), Array([RubyString('興'), RubyString('楽')]): RubyString('楽'), Array([RubyString('愛'), RubyString('楽')]): RubyString('楽'), Array([RubyString('不'), RubyString('楽')]): RubyString('楽'), Array([RubyString('怒'), RubyString('興')]): RubyString('興'), Array([RubyString('愛'), RubyString('興')]): RubyString('興'), Array([RubyString('喜'), RubyString('興')]): RubyString('興'), Array([RubyString('喜'), RubyString('不')]): RubyString('不'), Array([RubyString('楽'), RubyString('不')]): RubyString('不'), Array([RubyString('悲'), RubyString('不')]): RubyString('不'), Array([RubyString('興'), RubyString('愛')]): RubyString('愛'), Array([RubyString('怒'), RubyString('愛')]): RubyString('愛'), Array([RubyString('不'), RubyString('愛')]): RubyString('愛'), Array([RubyString('怒'), RubyString('憎')]): RubyString('憎'), Array([RubyString('不'), RubyString('憎')]): RubyString('憎'), Array([RubyString('楽'), RubyString('憎')]): RubyString('憎'), Array([RubyString('喜'), RubyString('楽')]): RubyString('至福'), Array([RubyString('喜'), RubyString('愛')]): RubyString('至福'), Array([RubyString('楽'), RubyString('興')]): RubyString('至福'), Array([RubyString('楽'), RubyString('愛')]): RubyString('至福'), Array([RubyString('悲'), RubyString('愛')]): RubyString('復讐'), Array([RubyString('悲'), RubyString('憎')]): RubyString('復讐'), Array([RubyString('怒'), RubyString('不')]): RubyString('復讐'), Array([RubyString('怒'), RubyString('楽')]): RubyString('復讐'), Array([RubyString('興'), RubyString('不')]): RubyString('愛欲'), Array([RubyString('興'), RubyString('悲')]): RubyString('愛欲'), Array([RubyString('愛'), RubyString('悲')]): RubyString('愛欲'), Array([RubyString('愛'), RubyString('憎')]): RubyString('愛欲'), Array([RubyString('不'), RubyString('喜')]): RubyString('恐怖'), Array([RubyString('不'), RubyString('興')]): RubyString('恐怖'), Array([RubyString('憎'), RubyString('喜')]): RubyString('恐怖'), Array([RubyString('憎'), RubyString('不')]): RubyString('恐怖'), Array([RubyString('至福'), RubyString('愛欲')]): RubyString('極楽'), Array([RubyString('愛欲'), RubyString('至福')]): RubyString('極楽'), Array([RubyString('復讐'), RubyString('恐怖')]): RubyString('地獄'), Array([RubyString('恐怖'), RubyString('復讐')]): RubyString('地獄'), Array([RubyString('極楽'), RubyString('地獄')]): RubyString('全能'), Array([RubyString('地獄'), RubyString('極楽')]): RubyString('全能')})
    RENKEI_RATIO = Hash({RubyString('喜'): 150, RubyString('悲'): 150, RubyString('怒'): 150, RubyString('楽'): 150, RubyString('興'): 150, RubyString('不'): 150, RubyString('愛'): 150, RubyString('憎'): 150, RubyString('至福'): 200, RubyString('復讐'): 200, RubyString('愛欲'): 200, RubyString('恐怖'): 200, RubyString('極楽'): 300, RubyString('地獄'): 300, RubyString('全能'): 500})
    MB_RATIO = 100
    MB_STATE_RATE = 50
Iyarasii_Renkei = _reopen_class(Iyarasii_Renkei, _base_Iyarasii_Renkei)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    attr_accessor('renk')
    attr_accessor('mb_flg')
    renkei_initialize = locals().get('__init__') or getattr(_base_Game_BattlerBase, '__init__', None)

    def __init__(self):
        self.renkei_initialize()
        self._renk = Array([])
        self._mb_flg = None
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def renkei_bonus(self):
        RE_MATCH('<連携ボーナス\\\\s*(\\\\d+)>', self.note())
        return int(g.group_1)

    def mb_bonus(self):
        RE_MATCH('<MBボーナス\\\\s*(\\\\d+)>', self.note())
        return int(g.group_1)
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RubyObject)

class RPG__UsableItem(_base_RPG__UsableItem):

    def renkei_elements(self):
        RE_MATCH('<連携属性\\\\s*(\\\\S+)>', self.note())
        return str(g.group_1)

    def mb_ok(self):
        return RE_MATCH('<MB可>', self.note())
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def renkei_bonus(self):

        def _block_1301(r, i):
            return r + i.renkei_bonus()
        return self.feature_objects().inject(0.0, _block_1301)

    def mb_bonus(self):

        def _block_1302(r, i):
            return r + i.mb_bonus()
        return self.feature_objects().inject(0.0, _block_1302)

    def renkei_damage_ratio(self, user):
        return (Iyarasii_Renkei.RENKEI_RATIO[self.renk()[0]] + user.renkei_bonus()) * 0.01

    def mb_damage_ratio(self, user):
        return (Iyarasii_Renkei.MB_RATIO + user.mb_bonus()) * 0.01 + 1

    def clear_renk(self):
        self.renk = Array([1])
        self.mb_flg = None
    renkei_die = locals().get('die') or getattr(_base_Game_Battler, 'die', None)

    def die(self):
        self.renkei_die()
        return self.clear_renk()
    renkei_on_battle_start = locals().get('on_battle_start') or getattr(_base_Game_Battler, 'on_battle_start', None)

    def on_battle_start(self):
        self.renkei_on_battle_start()
        return self.clear_renk()
    mb_luk_effect_rate = locals().get('luk_effect_rate') or getattr(_base_Game_Battler, 'luk_effect_rate', None)

    def luk_effect_rate(self, user):
        Array([1.0 + Iyarasii_Renkei.MB_STATE_RATE * 0.01 + (user.luk() - self.luk()) * 0.001, 0.0]).max()
        return self.mb_luk_effect_rate(user)
    renkei_item_user_effect = locals().get('item_user_effect') or getattr(_base_Game_Battler, 'item_user_effect', None)

    def item_user_effect(self, user, item):
        self.renkei_item_user_effect(user, item)
        return self.execute_renkei_elements(item)
    renkei_item_element_rate = locals().get('item_element_rate') or getattr(_base_Game_Battler, 'item_element_rate', None)

    def item_element_rate(self, user, item):
        if _ruby_truthy(g.renkei_flg):
            renkei_atk_elements = Iyarasii_Renkei.RENKEI_ELEMENT_ID[self.renk()[0]]
            renkei_atk_elements.empty_is()
            return self.elements_max_rate(renkei_atk_elements)
        else:
            return self.renkei_item_element_rate(user, item)
    renkei_make_damage_value = locals().get('make_damage_value') or getattr(_base_Game_Battler, 'make_damage_value', None)

    def make_damage_value(self, user, item):
        g.mb_go = None
        if _ruby_truthy(self.mb_flg() and item.mb_ok()):
            mb_atk_elements = Iyarasii_Renkei.RENKEI_ELEMENT_ID[self.renk()[0]]
            if _ruby_truthy(mb_atk_elements.include_is(item.damage().element_id())):
                g.mb_go = True
                default_mb_formula = item.damage().formula()
                item.damage().formula = RubyString('(') + item.damage().formula() + RubyString(') * ') + str(self.mb_damage_ratio(user))
        self.renkei_make_damage_value(user, item)
        if _ruby_truthy(g.mb_go == True):
            item.damage().formula = default_mb_formula

    def execute_renkei_elements(self, item):
        g.renkei_flg = None
        prev_renk = self.renk()
        next_renk = None
        now_renk = item.renkei_elements()
        now_renk.include_is(RubyString(','))
        new_renk = now_renk.split(RubyString(','))
        new_renk = Array([now_renk])
        if _ruby_truthy(not prev_renk.empty_is() and (not new_renk[0].empty_is())):

            def _block_1303(pr_element):

                def _block_1304(ne_element):
                    next_renk = Iyarasii_Renkei.RENKEI_ELEMENT[Array([pr_element, ne_element])]
                    if _ruby_truthy(next_renk != None):
                        self.renk = Array([next_renk])
                        g.renkei_flg = 1
                        raise BreakFromBlock()
                    else:
                        self.renk = new_renk
                _RGSS.each(new_renk, _block_1304)
                if _ruby_truthy(next_renk != None):
                    raise BreakFromBlock()
            return _RGSS.each(prev_renk, _block_1303)
        elif _ruby_truthy(not new_renk[0].empty_is()):
            self.renk = new_renk
            self.mb_flg = None
        elif True:
            pass

    def renkei_item_apply(self, user, item):
        self._result.clear_hit_flags()
        self._result.used = self.item_test(user, item)
        default_damage_formula = item.damage().formula()
        item.damage().formula = RubyString('(') + item.damage().formula() + RubyString(') * ') + str(self.renkei_damage_ratio(user))
        self.make_damage_value(user, item)
        self.execute_damage(user)
        self.renkei_item_user_effect(user, item)
        item.damage().formula = default_damage_formula
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    renkei_apply_item_effects = locals().get('apply_item_effects') or getattr(_base_Scene_Battle, 'apply_item_effects', None)

    def apply_item_effects(self, target, item):
        g.renkei_flg = None
        self.renkei_apply_item_effects(target, item)
        if _ruby_truthy(g.renkei_flg and target.alive_is()):
            g.renkei_flg = 2
            target.mb_flg = True
            renkei_animation_id = Iyarasii_Renkei.RENKEI_ANIME[target.renk()[0]]
            self._log_window.display_renkei(target)
            target.renkei_item_apply(self._subject, item)
            self.show_renkei_animation(target, renkei_animation_id)
            self._log_window.display_action_results(target, item)
            self._log_window.back_one()
            g.renkei_flg = None

    def show_renkei_animation(self, target, animation_id, mirror=False):
        if _ruby_truthy(animation_id != None):
            animation = g.data_animations[animation_id]
        if _ruby_truthy(animation):
            target.animation_id = animation_id
            target.animation_mirror = mirror
            self._log_window.wait()
            return self.wait_for_animation()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):
    mb_display_damage = locals().get('display_damage') or getattr(_base_Window_BattleLog, 'display_damage', None)

    def display_damage(self, target, item):
        if _ruby_truthy(g.mb_go == True):
            self.display_magic_burst(target)
        return self.mb_display_damage(target, item)

    def display_magic_burst(self, target):
        self.add_text(RubyString('→マジックバースト！'))
        self.wait()
        target.mb_flg = None
        g.mb_go = None

    def display_renkei(self, target):
        fmt = RubyString('技連携・%s→')
        return self.add_text(sprintf(fmt, target.renk()[0]))
    renkei_display_added_states = locals().get('display_added_states') or getattr(_base_Window_BattleLog, 'display_added_states', None)

    def display_added_states(self, target):
        if _ruby_truthy(g.renkei_flg == 2):
            if _ruby_truthy(target.death_state_is()):
                state_msg = g.data_states[1].message1() if _ruby_truthy(target.actor_is()) else g.data_states[1].message2()
                target.perform_collapse_effect()
                self.replace_text(target.name() + state_msg)
                self.wait()
                return self.wait_for_effect()
        else:
            return self.renkei_display_added_states(target)
    rekei_display_removed_states = locals().get('display_removed_states') or getattr(_base_Window_BattleLog, 'display_removed_states', None)

    def display_removed_states(self, target):
        if not _ruby_truthy(g.renkei_flg == 2):
            return self.rekei_display_removed_states(target)
    renkei_display_critical = locals().get('display_critical') or getattr(_base_Window_BattleLog, 'display_critical', None)

    def display_critical(self, target, item):
        if not _ruby_truthy(g.renkei_flg == 2):
            return self.renkei_display_critical(target, item)
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
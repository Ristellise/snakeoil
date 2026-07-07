# Transpiled by SnakeOil
_base_Game_Enemy = globals().get('Game_Enemy', Game_Battler)

class Game_Enemy(_base_Game_Enemy):
    attr_reader('index')
    attr_reader('enemy_id')
    attr_reader('original_name')
    attr_accessor('letter')
    attr_accessor('plural')
    attr_accessor('screen_x')
    attr_accessor('screen_y')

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
        self._hp = self.mhp()
        self._mp = self.mmp()

    def enemy_is(self):
        return True

    def friends_unit(self):
        pass

    def opponents_unit(self):
        pass

    def enemy(self):
        return g.data_enemies[self._enemy_id]

    def feature_objects(self):
        return super().feature_objects() + Array([self.enemy()])

    def name(self):
        return self._original_name + (self.letter() if _ruby_truthy(self._plural) else RubyString(''))

    def param_base(self, param_id):
        return self.enemy().params()[param_id]

    def exp(self):
        return self.enemy().exp()

    def gold(self):
        return self.enemy().gold()

    def make_drop_items(self):

        def _block_901(r, di):
            if _ruby_truthy(di.kind() > 0 and rand * di.denominator() < self.drop_item_rate()):
                return r.push(self.item_object(di.kind(), di.data_id()))
            else:
                return r
        return self.enemy().drop_items().inject(Array([]), _block_901)

    def drop_item_rate(self):
        return g.game_party.drop_item_double_is()

    def item_object(self, kind, data_id):
        if _ruby_truthy(kind == 1):
            return g.data_items[data_id]
        if _ruby_truthy(kind == 2):
            return g.data_weapons[data_id]
        if _ruby_truthy(kind == 3):
            return g.data_armors[data_id]
        return None

    def use_sprite_is(self):
        return True

    def screen_z(self):
        return 100

    def perform_damage_effect(self):
        self._sprite_effect_type = 'blink'
        return Sound.play_enemy_damage()

    def perform_collapse_effect(self):
        if self.collapse_type() == 0:
            self._sprite_effect_type = 'collapse'
            return Sound.play_enemy_collapse()
        elif self.collapse_type() == 1:
            self._sprite_effect_type = 'boss_collapse'
            return Sound.play_boss_collapse1()
        elif self.collapse_type() == 2:
            self._sprite_effect_type = 'instant_collapse'

    def transform(self, enemy_id):
        self._enemy_id = enemy_id
        if _ruby_truthy(self.enemy().name() != self._original_name):
            self._original_name = self.enemy().name()
            self._letter = RubyString('')
            self._plural = False
        self._battler_name = self.enemy().battler_name()
        self._battler_hue = self.enemy().battler_hue()
        self.refresh()
        if not _ruby_truthy(self._actions.empty_is()):
            return self.make_actions()

    def conditions_met_is(self, action):
        method_table = Hash({1: 'conditions_met_turns?', 2: 'conditions_met_hp?', 3: 'conditions_met_mp?', 4: 'conditions_met_state?', 5: 'conditions_met_party_level?', 6: 'conditions_met_switch?'})
        method_name = method_table[action.condition_type()]
        if _ruby_truthy(method_name):
            return self.send(method_name, action.condition_param1(), action.condition_param2())

    def conditions_met_turns_is(self, param1, param2):
        n = g.game_troop.turn_count()
        if _ruby_truthy(param2 == 0):
            return n == param1
        else:
            return (n > 0 and n >= param1) and n % param2 == param1 % param2

    def conditions_met_hp_is(self, param1, param2):
        return self.hp_rate() >= param1 and self.hp_rate() <= param2

    def conditions_met_mp_is(self, param1, param2):
        return self.mp_rate() >= param1 and self.mp_rate() <= param2

    def conditions_met_state_is(self, param1, param2):
        return self.state_is(param1)

    def conditions_met_party_level_is(self, param1, param2):
        return g.game_party.highest_level() >= param1

    def conditions_met_switch_is(self, param1, param2):
        return g.game_variables[226] == param1

    def action_valid_is(self, action):
        return self.conditions_met_is(action) and self.usable_is(g.data_skills[action.skill_id()])

    def select_enemy_action(self, action_list, rating_zero):
        sum = action_list.inject(0)
        if _ruby_truthy(sum <= 0):
            return None
        value = rand(sum)

        def _block_902(action):
            if _ruby_truthy(value < action.rating() - rating_zero):
                return action
            value -= action.rating() - rating_zero
        return _RGSS.each(action_list, _block_902)

    def make_actions(self):
        super().make_actions()
        if _ruby_truthy(self._actions.empty_is()):
            return
        action_list = self.enemy().actions().select()
        if _ruby_truthy(action_list.empty_is()):
            return
        rating_max = action_list.collect().max()
        rating_zero = rating_max - 3

        def _block_903(a):
            return a.rating() <= rating_zero
        action_list.reject_bang(_block_903)

        def _block_904(action):
            return action.set_enemy_action(self.select_enemy_action(action_list, rating_zero))
        return _RGSS.each(self._actions, _block_904)
Game_Enemy = _reopen_class(Game_Enemy, _base_Game_Enemy)
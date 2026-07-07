# Transpiled by SnakeOil
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    attr_reader('subject')
    attr_reader('forcing')
    attr_reader('item')
    attr_accessor('target_index')
    attr_reader('value')

    def __init__(self, subject, forcing=False):
        self._subject = subject
        self._forcing = forcing
        self.clear()

    def clear(self):
        self._item = Game_BaseItem()
        self._target_index = -1
        self._value = 0

    def friends_unit(self):
        return self.subject().friends_unit()

    def opponents_unit(self):
        return self.subject().opponents_unit()

    def set_enemy_action(self, action):
        if _ruby_truthy(action):
            return self.set_skill(action.skill_id())
        else:
            return self.clear()

    def set_attack(self):
        self.set_skill(self.subject().attack_skill_id())
        return self

    def set_guard(self):
        self.set_skill(self.subject().guard_skill_id())
        return self

    def set_skill(self, skill_id):
        self._item.object = g.data_skills[skill_id]
        return self

    def set_item(self, item_id):
        self._item.object = g.data_items[item_id]
        return self

    def item(self):
        return self._item.object()

    def attack_is(self):
        return self.item() == g.data_skills[self.subject().attack_skill_id()]

    def decide_random_target(self):
        if _ruby_truthy(self.item().for_dead_friend_is()):
            target = self.friends_unit().random_dead_target()
        elif _ruby_truthy(self.item().for_friend_is()):
            target = self.friends_unit().random_target()
        else:
            target = self.opponents_unit().random_target()
        if _ruby_truthy(target):
            self._target_index = target.index()
        else:
            return self.clear()

    def set_confusion(self):
        return self.set_attack()

    def prepare(self):
        if _ruby_truthy(self.subject().confusion_is() and (not self.forcing())):
            return self.set_confusion()

    def valid_is(self):
        return self.forcing() and self.item() or self.subject().usable_is(self.item())

    def speed(self):
        speed = self.subject().agi() + rand(5 + self.subject().agi() / 4)
        if _ruby_truthy(self.item()):
            speed += self.item().speed()
        if _ruby_truthy(self.attack_is()):
            speed += self.subject().atk_speed()
        return speed

    def make_targets(self):
        if _ruby_truthy(not self.forcing() and self.subject().confusion_is()):
            return self.confusion_target()
        elif _ruby_truthy(self.item().for_opponent_is()):
            return self.targets_for_opponents()
        elif _ruby_truthy(self.item().for_friend_is()):
            return self.targets_for_friends()

    def confusion_target(self):
        if self.subject().confusion_level() == 1:
            return self.opponents_unit().random_target()
        elif self.subject().confusion_level() == 2:
            if _ruby_truthy(rand(2) == 0):
                return self.opponents_unit().random_target()
            else:
                return self.friends_unit().random_target()
        else:
            return self.friends_unit().random_target()

    def targets_for_opponents(self):
        if _ruby_truthy(self.item().for_random_is()):

            def _block_849():
                return self.opponents_unit().random_target()
            return Array(self.item().number_of_targets(), _block_849)
        elif _ruby_truthy(self.item().for_one_is()):
            num = 1 + (int(self.subject().atk_times_add()) if _ruby_truthy(self.attack_is()) else 0)
            if _ruby_truthy(self._target_index < 0):
                return Array([self.opponents_unit().random_target()]) * num
            else:
                return Array([self.opponents_unit().smooth_target(self._target_index)]) * num
        else:
            return self.opponents_unit().alive_members()

    def targets_for_friends(self):
        if _ruby_truthy(self.item().for_user_is()):
            return self.subject()
        elif _ruby_truthy(self.item().for_dead_friend_is()):
            if _ruby_truthy(self.item().for_one_is()):
                return self.friends_unit().smooth_dead_target(self._target_index)
            else:
                return self.friends_unit().dead_members()
        elif _ruby_truthy(self.item().for_friend_is()):
            if _ruby_truthy(self.item().for_one_is()):
                return self.friends_unit().smooth_target(self._target_index)
            else:
                return self.friends_unit().alive_members()
        elif True:
            pass

    def evaluate(self):
        self._value = 0
        if _ruby_truthy(self.valid_is()):
            self.evaluate_item()
        if _ruby_truthy(self._value > 0):
            self._value += rand
        if _ruby_truthy(self._value < 0):
            self._value = 0
        return self

    def evaluate_item(self):

        def _block_850(target):
            value = self.evaluate_item_with_target(target)
            if _ruby_truthy(self.item().for_all_is()):
                self._value += value
            elif _ruby_truthy(value > self._value):
                self._value = value
                self._target_index = target.index()
            elif True:
                pass
        return _RGSS.each(self.item_target_candidates(), _block_850)

    def item_target_candidates(self):
        if _ruby_truthy(self.item().for_opponent_is()):
            return self.opponents_unit().alive_members()
        elif _ruby_truthy(self.item().for_user_is()):
            return self.subject()
        elif _ruby_truthy(self.item().for_dead_friend_is()):
            return self.friends_unit().dead_members()
        else:
            return self.friends_unit().alive_members()

    def evaluate_item_with_target(self, target):
        target.result().clear()
        target.make_damage_value(self.subject(), self.item())
        if _ruby_truthy(self.item().for_opponent_is()):
            return float(target.result().hp_damage()) / Array([target.hp(), 1]).max()
        else:
            recovery = Array([-target.result().hp_damage(), target.mhp() / 1.5 - target.hp()]).min()
            return float(recovery) / target.mhp()
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
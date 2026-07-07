# Transpiled by SnakeOil
_base_Scene_Battle = globals().get('Scene_Battle', RubyObject)

class Scene_Battle(_base_Scene_Battle):

    def invoke_item(self, target, item):
        if _ruby_truthy(rand < target.item_cnt(self._subject, item)):
            self.invoke_counter_attack(target, item)
        elif _ruby_truthy(rand < target.item_mrf(self._subject, item)):
            self.invoke_magic_reflection(target, item)
        else:
            self.apply_item_effects(self.apply_substitute(target, item), item)
            self.add_substitute_counter(target, item)
        self._subject.last_target_index = target.index()

    def add_substitute_counter(self, target, item):
        if _ruby_truthy(self.check_substitute(target, item)):
            substitute = target.friends_unit().substitute_battler()
            if _ruby_truthy(substitute and target != substitute):
                if _ruby_truthy(rand < substitute.item_cnt(self._subject, item)):
                    return self.invoke_counter_attack(substitute, item)
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
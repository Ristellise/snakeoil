# Transpiled by SnakeOil
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    attr_accessor('used')
    attr_accessor('missed')
    attr_accessor('evaded')
    attr_accessor('critical')
    attr_accessor('success')
    attr_accessor('hp_damage')
    attr_accessor('mp_damage')
    attr_accessor('tp_damage')
    attr_accessor('hp_drain')
    attr_accessor('mp_drain')
    attr_accessor('added_states')
    attr_accessor('removed_states')
    attr_accessor('added_buffs')
    attr_accessor('added_debuffs')
    attr_accessor('removed_buffs')

    def __init__(self, battler):
        self._battler = battler
        self.clear()

    def clear(self):
        self.clear_hit_flags()
        self.clear_damage_values()
        return self.clear_status_effects()

    def clear_hit_flags(self):
        self._used = False
        self._missed = False
        self._evaded = False
        self._critical = False
        self._success = False

    def clear_damage_values(self):
        self._hp_damage = 0
        self._mp_damage = 0
        self._tp_damage = 0
        self._hp_drain = 0
        self._mp_drain = 0

    def make_damage(self, value, item):
        if _ruby_truthy(value == 0):
            self._critical = False
        if _ruby_truthy(item.damage().to_hp_is()):
            self._hp_damage = value
        if _ruby_truthy(item.damage().to_mp_is()):
            self._mp_damage = value
        self._mp_damage = Array([self._battler.mp(), self._mp_damage]).min()
        if _ruby_truthy(item.damage().drain_is()):
            self._hp_drain = self._hp_damage
        if _ruby_truthy(item.damage().drain_is()):
            self._mp_drain = self._mp_damage
        self._hp_drain = Array([self._battler.hp(), self._hp_drain]).min()
        if _ruby_truthy(item.damage().to_hp_is() or self._mp_damage != 0):
            self._success = True

    def clear_status_effects(self):
        self._added_states = Array([])
        self._removed_states = Array([])
        self._added_buffs = Array([])
        self._added_debuffs = Array([])
        self._removed_buffs = Array([])

    def added_state_objects(self):

        def _block_851(id):
            return g.data_states[id]
        return self._added_states.collect(_block_851)

    def removed_state_objects(self):

        def _block_852(id):
            return g.data_states[id]
        return self._removed_states.collect(_block_852)

    def status_affected_is(self):
        return (((self._added_states.empty_is() and self._removed_states.empty_is()) and self._added_buffs.empty_is()) and self._added_debuffs.empty_is()) and self._removed_buffs.empty_is()

    def hit_is(self):
        return (self._used and (not self._missed)) and (not self._evaded)

    def hp_damage_text(self):
        if _ruby_truthy(self._hp_drain > 0):
            fmt = Vocab.ActorDrain if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyDrain
            return sprintf(fmt, self._battler.name(), Vocab.hp(), self._hp_drain)
        elif _ruby_truthy(self._hp_damage > 0):
            fmt = Vocab.ActorDamage if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyDamage
            return sprintf(fmt, self._battler.name(), self._hp_damage)
        elif _ruby_truthy(self._hp_damage < 0):
            fmt = Vocab.ActorRecovery if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyRecovery
            return sprintf(fmt, self._battler.name(), Vocab.hp(), -self.hp_damage())
        else:
            fmt = Vocab.ActorNoDamage if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyNoDamage
            return sprintf(fmt, self._battler.name())

    def mp_damage_text(self):
        if _ruby_truthy(self._mp_drain > 0):
            fmt = Vocab.ActorDrain if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyDrain
            return sprintf(fmt, self._battler.name(), Vocab.mp(), self._mp_drain)
        elif _ruby_truthy(self._mp_damage > 0):
            fmt = Vocab.ActorLoss if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyLoss
            return sprintf(fmt, self._battler.name(), Vocab.mp(), self._mp_damage)
        elif _ruby_truthy(self._mp_damage < 0):
            fmt = Vocab.ActorRecovery if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyRecovery
            return sprintf(fmt, self._battler.name(), Vocab.mp(), -self._mp_damage)

    def tp_damage_text(self):
        if _ruby_truthy(self._tp_damage > 0):
            fmt = Vocab.ActorLoss if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyLoss
            return sprintf(fmt, self._battler.name(), Vocab.tp(), self._tp_damage)
        elif _ruby_truthy(self._tp_damage < 0):
            fmt = Vocab.ActorGain if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyGain
            return sprintf(fmt, self._battler.name(), Vocab.tp(), -self._tp_damage)
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
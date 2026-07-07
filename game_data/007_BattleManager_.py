# Transpiled by SnakeOil
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def setup(self, troop_id, can_escape=True, can_lose=False):
        self.init_members()
        g.game_troop.setup(troop_id)
        self._can_escape = can_escape
        self._can_lose = can_lose
        return self.make_escape_ratio()

    @_classmethod
    def init_members(self):
        self._phase = 'init'
        self._can_escape = False
        self._can_lose = False
        self._event_proc = None
        self._preemptive = False
        self._surprise = False
        self._actor_index = -1
        self._action_forced = None
        self._map_bgm = None
        self._map_bgs = None
        self._action_battlers = Array([])

    @_classmethod
    def on_encounter(self):
        self._preemptive = rand < self.rate_preemptive()
        self._surprise = rand < self.rate_surprise() and (not self._preemptive)

    @_classmethod
    def rate_preemptive(self):
        return g.game_party.rate_preemptive(g.game_troop.agi())

    @_classmethod
    def rate_surprise(self):
        return g.game_party.rate_surprise(g.game_troop.agi())

    @_classmethod
    def save_bgm_and_bgs(self):
        self._map_bgm = RPG.BGM.last()
        self._map_bgs = RPG.BGS.last()

    @_classmethod
    def play_battle_bgm(self):
        g.game_system.battle_bgm().play()
        return RPG.BGS.stop()

    @_classmethod
    def play_battle_end_me(self):
        return g.game_system.battle_end_me().play()

    @_classmethod
    def replay_bgm_and_bgs(self):
        if not _ruby_truthy(g.BTEST):
            self._map_bgm.replay()
        if not _ruby_truthy(g.BTEST):
            return self._map_bgs.replay()

    @_classmethod
    def make_escape_ratio(self):
        self._escape_ratio = 1.5 - 1.0 * g.game_troop.agi() / g.game_party.agi()

    @_classmethod
    def in_turn_is(self):
        return self._phase == 'turn'

    @_classmethod
    def turn_end_is(self):
        return self._phase == 'turn_end'

    @_classmethod
    def aborting_is(self):
        return self._phase == 'aborting'

    @_classmethod
    def can_escape_is(self):
        return self._can_escape

    @_classmethod
    def actor(self):
        self._actor_index >= 0
        return g.game_party.members()[self._actor_index]

    @_classmethod
    def clear_actor(self):
        self._actor_index = -1

    @_classmethod
    def next_command(self):
        while not _ruby_truthy(self.actor().inputable_is()):
            if _ruby_truthy(not self.actor() or not self.actor().next_command()):
                self._actor_index += 1
                if _ruby_truthy(self._actor_index >= len(g.game_party.members())):
                    return False
        return True

    @_classmethod
    def prior_command(self):
        while not _ruby_truthy(self.actor().inputable_is()):
            if _ruby_truthy(not self.actor() or not self.actor().prior_command()):
                self._actor_index -= 1
                if _ruby_truthy(self._actor_index < 0):
                    return False
        return True

    @_classmethod
    def set_event_proc(self, proc):
        self._event_proc = proc

    @_classmethod
    def set_method_wait_for_message(self, method):
        self._method_wait_for_message = method

    @_classmethod
    def wait_for_message(self):
        if _ruby_truthy(self._method_wait_for_message):
            return self._method_wait_for_message.call()

    @_classmethod
    def battle_start(self):
        g.game_system.battle_count += 1
        g.game_party.on_battle_start()
        g.game_troop.on_battle_start()

        def _block_838(name):
            pass
        _RGSS.each(g.game_troop.enemy_names(), _block_838)
        if _ruby_truthy(self._preemptive):
            pass
        elif _ruby_truthy(self._surprise):
            pass
        elif True:
            pass

    @_classmethod
    def abort(self):
        self._phase = 'aborting'

    @_classmethod
    def judge_win_loss(self):
        if _ruby_truthy(self._phase):
            if _ruby_truthy(g.game_party.members().empty_is()):
                return self.process_abort()
            if _ruby_truthy(g.game_party.all_dead_is()):
                return self.process_defeat()
            if _ruby_truthy(g.game_troop.all_dead_is()):
                return self.process_victory()
            if _ruby_truthy(self.aborting_is()):
                return self.process_abort()
        return False

    @_classmethod
    def process_victory(self):
        self.play_battle_end_me()
        self.replay_bgm_and_bgs()
        g.game_message.add(sprintf(Vocab.Victory, g.game_party.name()))
        self.display_exp()
        self.gain_gold()
        self.gain_drop_items()
        self.gain_exp()
        SceneManager.return_()
        self.battle_end(0)
        return True

    @_classmethod
    def process_escape(self):
        g.game_message.add(sprintf(Vocab.EscapeStart, g.game_party.name()))
        success = True if _ruby_truthy(self._preemptive) else rand < self._escape_ratio
        Sound.play_escape()
        if _ruby_truthy(success):
            self.process_abort()
        else:
            self._escape_ratio += 0.1
            g.game_message.add(RubyString('\\.') + Vocab.EscapeFailure)
            g.game_party.clear_actions()
        self.wait_for_message()
        return success

    @_classmethod
    def process_abort(self):
        self.replay_bgm_and_bgs()
        SceneManager.return_()
        self.battle_end(1)
        return True

    @_classmethod
    def process_defeat(self):
        g.game_message.add(sprintf(Vocab.Defeat, g.game_party.name()))
        self.wait_for_message()
        if _ruby_truthy(self._can_lose):
            self.revive_battle_members()
            self.replay_bgm_and_bgs()
            SceneManager.return_()
        else:
            SceneManager.goto(Scene_Gameover)
        self.battle_end(2)
        return True

    @_classmethod
    def revive_battle_members(self):

        def _block_839(actor):
            if _ruby_truthy(actor.dead_is()):
                actor.hp = 1
        return _RGSS.each(g.game_party.battle_members(), _block_839)

    @_classmethod
    def battle_end(self, result):
        self._phase = None
        if _ruby_truthy(self._event_proc):
            self._event_proc.call(result)
        g.game_party.on_battle_end()
        g.game_troop.on_battle_end()
        if _ruby_truthy(g.BTEST):
            return SceneManager.exit()

    @_classmethod
    def input_start(self):
        if _ruby_truthy(self._phase != 'input'):
            self._phase = 'input'
            g.game_party.make_actions()
            g.game_troop.make_actions()
            self.clear_actor()
        return not self._surprise and g.game_party.inputable_is()

    @_classmethod
    def turn_start(self):
        self._phase = 'turn'
        self.clear_actor()
        g.game_troop.increase_turn()
        return self.make_action_orders()

    @_classmethod
    def turn_end(self):
        self._phase = 'turn_end'
        self._preemptive = False
        self._surprise = False

    @_classmethod
    def display_exp(self):
        if _ruby_truthy(g.game_troop.exp_total() > 0):
            text = sprintf(Vocab.ObtainExp, g.game_troop.exp_total())
            return g.game_message.add(RubyString('\\.') + text)

    @_classmethod
    def gain_gold(self):
        if _ruby_truthy(g.game_troop.gold_total() > 0):
            text = sprintf(Vocab.ObtainGold, g.game_troop.gold_total())
            g.game_message.add(RubyString('\\.') + text)
            g.game_party.gain_gold(g.game_troop.gold_total())
        return self.wait_for_message()

    @_classmethod
    def gain_drop_items(self):

        def _block_840(item):
            g.game_party.gain_item(item, 1)
            return g.game_message.add(sprintf(Vocab.ObtainItem, item.name()))
        _RGSS.each(g.game_troop.make_drop_items(), _block_840)
        return self.wait_for_message()

    @_classmethod
    def gain_exp(self):

        def _block_841(actor):
            return actor.gain_exp(g.game_troop.exp_total())
        _RGSS.each(g.game_party.all_members(), _block_841)
        return self.wait_for_message()

    @_classmethod
    def make_action_orders(self):
        self._action_battlers = Array([])
        if not _ruby_truthy(self._surprise):
            self._action_battlers += g.game_party.members()
        if not _ruby_truthy(self._preemptive):
            self._action_battlers += g.game_troop.members()

        def _block_842(battler):
            return battler.make_speed()
        _RGSS.each(self._action_battlers, _block_842)

        def _block_843(a, b):
            return b.speed() - a.speed()
        return self._action_battlers.sort_bang(_block_843)

    @_classmethod
    def force_action(self, battler):
        self._action_forced = battler
        return self._action_battlers.delete(battler)

    @_classmethod
    def action_forced_is(self):
        return self._action_forced != None

    @_classmethod
    def action_forced_battler(self):
        return self._action_forced

    @_classmethod
    def clear_action_force(self):
        self._action_forced = None

    @_classmethod
    def next_subject(self):

        def _block_844():
            battler = self._action_battlers.shift()
            if not _ruby_truthy(battler):
                return None
            if not _ruby_truthy(battler.index() and battler.alive_is()):
                raise NextFromBlock()
            return battler
        return loop(_block_844)
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
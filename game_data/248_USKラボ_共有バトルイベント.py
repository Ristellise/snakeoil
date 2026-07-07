# Transpiled by SnakeOil
_base_Game_Troop = globals().get('Game_Troop', Game_Unit)

class Game_Troop(_base_Game_Troop):
    CommonBattleEventId = 1
    usk_cbe_setup = locals().get('setup') or getattr(_base_Game_Troop, 'setup', None)

    def setup(self, troop_id):
        self.usk_cbe_setup(troop_id)
        self.troop().pages |= g.data_troops[self.CommonBattleEventId].pages()

    def setup_battle_end_event(self):

        def _block_1308(page):
            if not _ruby_truthy(page.condition().battle_ending() and (not self._event_flags[page])):
                raise NextFromBlock()
            self._interpreter.setup(page.list())
            _aset(self._event_flags, page, True)
            return
        return _RGSS.each(self.troop().pages(), _block_1308)
Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):
    usk_cbe_judge_win_loss = locals().get('judge_win_loss') or getattr(_base_BattleManager, 'judge_win_loss', None)

    @_classmethod
    def judge_win_loss(self):
        if _ruby_truthy(self._phase and SceneManager.scene_is_is(Scene_Battle)):
            if _ruby_truthy(((g.game_party.members().empty_is() or g.game_party.all_dead_is()) or g.game_troop.all_dead_is()) or self.aborting_is()):
                SceneManager.scene().process_end_event()
        return self.usk_cbe_judge_win_loss()
    usk_cbe_process_escape = locals().get('process_escape') or getattr(_base_BattleManager, 'process_escape', None)

    @_classmethod
    def process_escape(self):
        scene = SceneManager.scene()
        ret = self.usk_cbe_process_escape()
        self._phase = 'escape'
        scene.process_end_event()
        return ret

    @_classmethod
    def escape_is(self):
        return self._phase == 'escape'
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def victory_is(self):
        return g.game_troop.all_dead_is()

    def abort_is(self):
        return g.game_party.members().empty_is() or BattleManager.aborting_is()

    def defeat_is(self):
        return g.game_party.all_dead_is()

    def escape_is(self):
        return BattleManager.escape_is()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def process_end_event(self):
        g.game_troop.setup_battle_end_event()
        while _ruby_truthy(g.game_troop.interpreter().running_is()):
            g.game_troop.interpreter().update()
            self.wait_for_message()
            self.update_for_wait()
            if not _ruby_truthy(g.game_troop.interpreter().running_is()):
                g.game_troop.setup_battle_end_event()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_RPG__Troop__Page__Condition = globals().get('RPG__Troop__Page__Condition', RubyObject)

class RPG__Troop__Page__Condition(_base_RPG__Troop__Page__Condition):

    def battle_ending(self):
        try:
            self._battle_ending = self._battle_ending or not ((((self.turn_ending() or self.turn_valid()) or self.enemy_valid()) or self.actor_valid()) or self.switch_valid())
        except Exception:
            self._battle_ending = not ((((self.turn_ending() or self.turn_valid()) or self.enemy_valid()) or self.actor_valid()) or self.switch_valid())
RPG__Troop__Page__Condition = _reopen_class(RPG__Troop__Page__Condition, _base_RPG__Troop__Page__Condition)
_register_scoped(['RPG', 'Troop', 'Page', 'Condition'], RPG__Troop__Page__Condition)
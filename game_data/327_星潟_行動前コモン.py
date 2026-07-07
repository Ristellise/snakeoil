# Transpiled by SnakeOil
_base_B_A_COMMON = globals().get('B_A_COMMON', RubyObject)

class B_A_COMMON(_base_B_A_COMMON):
    WORD = RubyString('行動開始前コモン')
B_A_COMMON = _reopen_class(B_A_COMMON, _base_B_A_COMMON)
_base_Game_Troop = globals().get('Game_Troop', Game_Unit)

class Game_Troop(_base_Game_Troop):

    def setup_b_a_common_event(self, common_event_id):
        return self._interpreter.setup(g.data_common_events[common_event_id].list())
Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    use_item_b_a_common = locals().get('use_item') or getattr(_base_Scene_Battle, 'use_item', None)

    def use_item(self):
        array = self._subject.current_action().item().b_a_common_events()
        if not _ruby_truthy(array.empty_is()):

            def _block_1557(i):
                g.game_troop.setup_b_a_common_event(i)
                return self.process_event()
            _RGSS.each(array, _block_1557)
        return self.use_item_b_a_common()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def b_a_common_events(self):
        if _ruby_truthy(self._b_a_common_events != None):
            return self._b_a_common_events
        self._b_a_common_events = Array([])
        memo = self.note().scan('<#{B_A_COMMON::WORD}[：:](\\\\S+)>').flatten()
        if _ruby_truthy(memo != None and (not memo.empty_is())):
            data = memo[0].split('\\\\s*,\\\\s*')

            def _block_1558(i):
                return self._b_a_common_events.push(int(i))
            _RGSS.each(data, _block_1558)
        return self._b_a_common_events
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
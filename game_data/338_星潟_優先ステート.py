# Transpiled by SnakeOil
_base_IS_PRS = globals().get('IS_PRS', RubyObject)

class IS_PRS(_base_IS_PRS):
    WORD = RubyString('優先対象ステート')
IS_PRS = _reopen_class(IS_PRS, _base_IS_PRS)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    targets_for_opponents_target_state = locals().get('targets_for_opponents') or getattr(_base_Game_Action, 'targets_for_opponents', None)

    def targets_for_opponents(self):
        data = self.priority_state_target(self.opponents_unit())
        if _ruby_truthy(not data.empty_is()):
            return data
        return self.targets_for_opponents_target_state()
    targets_for_friends_target_state = locals().get('targets_for_friends') or getattr(_base_Game_Action, 'targets_for_friends', None)

    def targets_for_friends(self):
        data = self.priority_state_target(self.friends_unit())
        if _ruby_truthy(not data.empty_is()):
            return data
        return self.targets_for_friends_target_state()

    def priority_state_target(self, unit_data):
        if _ruby_truthy((not self._subject.actor_is() and self.item().for_one_is()) and (not self.item().priority_state_data().empty_is())):
            ps_data = self.item().priority_state_data()
            ps_member = Array([])

            def _block_1575(e):
                flag = False

                def _block_1576(s):
                    if _ruby_truthy(e.state_is(s)):
                        flag = True
                        raise BreakFromBlock()
                _RGSS.each(ps_data, _block_1576)
                if _ruby_truthy(flag):
                    return ps_member.push(e)
            _RGSS.each(unit_data.members(), _block_1575)
            if _ruby_truthy(not ps_member.empty_is()):
                num = 1 + (int(self.subject().atk_times_add()) if _ruby_truthy(self.attack_is()) else 0)
                t_character = ps_member[rand(len(ps_member))]
                return Array([t_character]) * num
        return Array([])
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def priority_state_data(self):
        if _ruby_truthy(self._is_prs != None):
            return self._is_prs
        self._is_prs = Array([])
        memo = self.note().scan('<#{IS_PRS::WORD}[：:](\\\\S+)>').flatten()
        if _ruby_truthy(memo != None and (not memo.empty_is())):
            data = str(memo[0])
            data = data.split('\\\\s*,\\\\s*')

            def _block_1577(i):
                return self._is_prs.push(int(i))
            _RGSS.each(data, _block_1577)
        return self._is_prs
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
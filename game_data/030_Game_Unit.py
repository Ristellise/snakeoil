# Transpiled by SnakeOil
_base_Game_Unit = globals().get('Game_Unit', RubyObject)

class Game_Unit(_base_Game_Unit):
    attr_reader('in_battle')

    def __init__(self):
        self._in_battle = False

    def members(self):
        return Array([])

    def alive_members(self):

        def _block_905(member):
            return member.alive_is()
        return self.members().select(_block_905)

    def dead_members(self):

        def _block_906(member):
            return member.dead_is()
        return self.members().select(_block_906)

    def movable_members(self):

        def _block_907(member):
            return member.movable_is()
        return self.members().select(_block_907)

    def clear_actions(self):

        def _block_908(member):
            return member.clear_actions()
        return _RGSS.each(self.members(), _block_908)

    def agi(self):
        if _ruby_truthy(len(self.members()) == 0):
            return 1
        return self.members().inject(0) / len(self.members())

    def tgr_sum(self):

        def _block_909(r, member):
            return r + member.tgr()
        return self.alive_members().inject(0, _block_909)

    def random_target(self):
        tgr_rand = rand * self.tgr_sum()

        def _block_910(member):
            tgr_rand -= member.tgr()
            if _ruby_truthy(tgr_rand < 0):
                return member
        _RGSS.each(self.alive_members(), _block_910)
        return self.alive_members()[0]

    def random_dead_target(self):
        self.dead_members().empty_is()
        return self.dead_members()[rand(len(self.dead_members()))]

    def smooth_target(self, index):
        member = self.members()[index]
        member and member.alive_is()
        member
        return self.alive_members()[0]

    def smooth_dead_target(self, index):
        member = self.members()[index]
        member and member.dead_is()
        member
        return self.dead_members()[0]

    def clear_results(self):

        def _block_911(member):
            return member.result().clear()
        return self.members().select(_block_911)

    def on_battle_start(self):

        def _block_912(member):
            return member.on_battle_start()
        _RGSS.each(self.members(), _block_912)
        self._in_battle = True

    def on_battle_end(self):
        self._in_battle = False

        def _block_913(member):
            return member.on_battle_end()
        return _RGSS.each(self.members(), _block_913)

    def make_actions(self):

        def _block_914(member):
            return member.make_actions()
        return _RGSS.each(self.members(), _block_914)

    def all_dead_is(self):
        return self.alive_members().empty_is()

    def substitute_battler(self):

        def _block_915(member):
            return member.substitute_is()
        return self.members().find(_block_915)
Game_Unit = _reopen_class(Game_Unit, _base_Game_Unit)
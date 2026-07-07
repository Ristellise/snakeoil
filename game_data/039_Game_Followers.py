# Transpiled by SnakeOil
_base_Game_Followers = globals().get('Game_Followers', RubyObject)

class Game_Followers(_base_Game_Followers):
    attr_accessor('visible')

    def __init__(self, leader):
        self._visible = g.data_system.opt_followers()
        self._gathering = False
        self._data = Array([])
        self._data.push(Game_Follower(1, leader))

        def _block_959(index):
            return self._data.push(Game_Follower(index, self._data[-1]))
        _RGSS.each(range(2, g.game_party.max_battle_members()), _block_959)

    def __getitem__(self, index):
        return self._data[index]

    def each(self, _yield_block=None):
        if _ruby_truthy(_yield_block is not None):

            def _block_960(follower):
                return _yield_block(follower)
            return _RGSS.each(self._data, _block_960)

    def reverse_each(self, _yield_block=None):
        if _ruby_truthy(_yield_block is not None):

            def _block_961(follower):
                return _yield_block(follower)
            return _RGSS.each(self._data.reverse(), _block_961)

    def refresh(self):

        def _block_962(follower):
            return follower.refresh()
        return self.each(_block_962)

    def update(self):
        if _ruby_truthy(self.gathering_is()):
            if not _ruby_truthy(self.moving_is() or self.moving_is()):
                self.move()
            if _ruby_truthy(self.gather_is()):
                self._gathering = False

        def _block_963(follower):
            return follower.update()
        return self.each(_block_963)

    def move(self):

        def _block_964(follower):
            return follower.chase_preceding_character()
        return self.reverse_each(_block_964)

    def synchronize(self, x, y, d):

        def _block_965(follower):
            follower.moveto(x, y)
            return follower.set_direction(d)
        return self.each(_block_965)

    def gather(self):
        self._gathering = True

    def gathering_is(self):
        return self._gathering

    def visible_folloers(self):

        def _block_966(follower):
            return follower.visible_is()
        return self._data.select(_block_966)

    def moving_is(self):

        def _block_967(follower):
            return follower.moving_is()
        return self.visible_folloers().any_is(_block_967)

    def gather_is(self):

        def _block_968(follower):
            return follower.gather_is()
        return self.visible_folloers().all_is(_block_968)

    def collide_is(self, x, y):

        def _block_969(follower):
            return follower.pos_is(x, y)
        return self.visible_folloers().any_is(_block_969)
Game_Followers = _reopen_class(Game_Followers, _base_Game_Followers)
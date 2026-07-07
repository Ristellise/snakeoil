# Transpiled by SnakeOil
_base_Game_Troop = globals().get('Game_Troop', Game_Unit)

class Game_Troop(_base_Game_Troop):
    LETTER_TABLE_HALF = Array([RubyString(' A'), RubyString(' B'), RubyString(' C'), RubyString(' D'), RubyString(' E'), RubyString(' F'), RubyString(' G'), RubyString(' H'), RubyString(' I'), RubyString(' J'), RubyString(' K'), RubyString(' L'), RubyString(' M'), RubyString(' N'), RubyString(' O'), RubyString(' P'), RubyString(' Q'), RubyString(' R'), RubyString(' S'), RubyString(' T'), RubyString(' U'), RubyString(' V'), RubyString(' W'), RubyString(' X'), RubyString(' Y'), RubyString(' Z')])
    LETTER_TABLE_FULL = Array([RubyString('Ａ'), RubyString('Ｂ'), RubyString('Ｃ'), RubyString('Ｄ'), RubyString('Ｅ'), RubyString('Ｆ'), RubyString('Ｇ'), RubyString('Ｈ'), RubyString('Ｉ'), RubyString('Ｊ'), RubyString('Ｋ'), RubyString('Ｌ'), RubyString('Ｍ'), RubyString('Ｎ'), RubyString('Ｏ'), RubyString('Ｐ'), RubyString('Ｑ'), RubyString('Ｒ'), RubyString('Ｓ'), RubyString('Ｔ'), RubyString('Ｕ'), RubyString('Ｖ'), RubyString('Ｗ'), RubyString('Ｘ'), RubyString('Ｙ'), RubyString('Ｚ')])
    attr_reader('screen')
    attr_reader('interpreter')
    attr_reader('event_flags')
    attr_reader('turn_count')
    attr_reader('name_counts')

    def __init__(self):
        super().__init__()
        self._screen = Game_Screen()
        self._interpreter = Game_Interpreter()
        self._event_flags = Hash({})
        self.clear()

    def members(self):
        return self._enemies

    def clear(self):
        self._screen.clear()
        self._interpreter.clear()
        self._event_flags.clear()
        self._enemies = Array([])
        self._turn_count = 0
        self._names_count = Hash({})

    def troop(self):
        return g.data_troops[self._troop_id]

    def setup(self, troop_id):
        self.clear()
        self._troop_id = troop_id
        self._enemies = Array([])

        def _block_930(member):
            if not _ruby_truthy(g.data_enemies[member.enemy_id()]):
                raise NextFromBlock()
            enemy = Game_Enemy(len(self._enemies), member.enemy_id())
            if _ruby_truthy(member.hidden()):
                enemy.hide()
            enemy.screen_x = member.x()
            enemy.screen_y = member.y()
            return self._enemies.push(enemy)
        _RGSS.each(self.troop().members(), _block_930)
        self.init_screen_tone()
        return self.make_unique_names()

    def init_screen_tone(self):
        if _ruby_truthy(g.game_map):
            return self._screen.start_tone_change(g.game_map.screen().tone(), 0)

    def make_unique_names(self):

        def _block_931(enemy):
            if not _ruby_truthy(enemy.alive_is()):
                raise NextFromBlock()
            if not _ruby_truthy(enemy.letter().empty_is()):
                raise NextFromBlock()
            n = self._names_count[enemy.original_name()] or 0
            enemy.letter = self.letter_table()[n % len(self.letter_table())]
            return _aset(self._names_count, enemy.original_name(), n + 1)
        _RGSS.each(self.members(), _block_931)

        def _block_932(enemy):
            n = self._names_count[enemy.original_name()] or 0
            if _ruby_truthy(n >= 2):
                enemy.plural = True
        return _RGSS.each(self.members(), _block_932)

    def letter_table(self):
        g.game_system.japanese_is()
        self.LETTER_TABLE_FULL
        return self.LETTER_TABLE_HALF

    def update(self):
        return self._screen.update()

    def enemy_names(self):
        names = Array([])

        def _block_933(enemy):
            if not _ruby_truthy(enemy.alive_is()):
                raise NextFromBlock()
            if _ruby_truthy(names.include_is(enemy.original_name())):
                raise NextFromBlock()
            return names.push(enemy.original_name())
        _RGSS.each(self.members(), _block_933)
        return names

    def conditions_met_is(self, page):
        c = page.condition()
        if _ruby_truthy((((not c.turn_ending() and (not c.turn_valid())) and (not c.enemy_valid())) and (not c.actor_valid())) and (not c.switch_valid())):
            return False
        if _ruby_truthy(self._event_flags[page]):
            return False
        if _ruby_truthy(c.turn_ending()):
            if not _ruby_truthy(BattleManager.turn_end_is()):
                return False
        if _ruby_truthy(c.turn_valid()):
            n = self._turn_count
            a = c.turn_a()
            b = c.turn_b()
            if _ruby_truthy(b == 0 and n != a):
                return False
            if _ruby_truthy(b > 0 and ((n < 1 or n < a) or n % b != a % b)):
                return False
        if _ruby_truthy(c.enemy_valid()):
            enemy = g.game_troop.members()[c.enemy_index()]
            if _ruby_truthy(enemy == None):
                return False
            if _ruby_truthy(enemy.hp_rate() * 100 > c.enemy_hp()):
                return False
        if _ruby_truthy(c.actor_valid()):
            actor = g.game_actors[c.actor_id()]
            if _ruby_truthy(actor == None):
                return False
            if _ruby_truthy(actor.hp_rate() * 100 > c.actor_hp()):
                return False
        if _ruby_truthy(c.switch_valid()):
            if _ruby_truthy(not g.game_switches[c.switch_id()]):
                return False
        return True

    def setup_battle_event(self):
        if _ruby_truthy(self._interpreter.running_is()):
            return
        if _ruby_truthy(self._interpreter.setup_reserved_common_event()):
            return

        def _block_934(page):
            if not _ruby_truthy(self.conditions_met_is(page)):
                raise NextFromBlock()
            self._interpreter.setup(page.list())
            if _ruby_truthy(page.span() <= 1):
                _aset(self._event_flags, page, True)
            return
        return _RGSS.each(self.troop().pages(), _block_934)

    def increase_turn(self):

        def _block_935(page):
            if _ruby_truthy(page.span() == 1):
                return _aset(self._event_flags, page, False)
        _RGSS.each(self.troop().pages(), _block_935)
        self._turn_count += 1

    def exp_total(self):

        def _block_936(r, enemy):
            r += enemy.exp()
        return self.dead_members().inject(0, _block_936)

    def gold_total(self):
        return self.dead_members().inject(0) * self.gold_rate()

    def gold_rate(self):
        return g.game_party.gold_double_is()

    def make_drop_items(self):

        def _block_937(r, enemy):
            r += enemy.make_drop_items()
        return self.dead_members().inject(Array([]), _block_937)
Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
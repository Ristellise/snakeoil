# Transpiled by SnakeOil
_base_PRESERVE_CONDITION = globals().get('PRESERVE_CONDITION', RubyObject)

class PRESERVE_CONDITION(_base_PRESERVE_CONDITION):
    ACTOR_NAME_EMPTY = False
PRESERVE_CONDITION = _reopen_class(PRESERVE_CONDITION, _base_PRESERVE_CONDITION)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def party_preserve_gold(self):
        return g.game_party.party_preserve_gold()

    def party_preserve_actors(self):
        return g.game_party.party_preserve_actors()

    def party_preserve_item(self):
        return g.game_party.party_preserve_item()

    def party_preserve_weapon(self):
        return g.game_party.party_preserve_weapon()

    def party_preserve_armor(self):
        return g.game_party.party_preserve_armor()

    def actor_preserve(self, actor_id):
        return g.game_actors[actor_id].actor_preserve()

    def party_preserve_all_item(self):
        self.party_preserve_item()
        self.party_preserve_weapon()
        return self.party_preserve_armor()

    def all_actor_preserve(self):

        def _block_1571(actor):
            if not _ruby_truthy(actor):
                raise NextFromBlock()
            return g.game_actors[actor.id()].actor_preserve()
        return _RGSS.each(g.data_actors, _block_1571)

    def party_reverse_gold(self):
        return g.game_party.party_reverse_gold()

    def party_reverse_actors(self):
        return g.game_party.party_reverse_actors()

    def party_reverse_item(self):
        return g.game_party.party_reverse_item()

    def party_reverse_weapon(self):
        return g.game_party.party_reverse_weapon()

    def party_reverse_armor(self):
        return g.game_party.party_reverse_armor()

    def actor_reverse(self, actor_id):
        return g.game_actors[actor_id].actor_reverse()

    def party_reverse_all_item(self):
        self.party_reverse_item()
        self.party_reverse_weapon()
        return self.party_reverse_armor()

    def all_actor_reverse(self):

        def _block_1572(actor):
            if not _ruby_truthy(actor):
                raise NextFromBlock()
            return g.game_actors[actor.id()].actor_reverse()
        return _RGSS.each(g.data_actors, _block_1572)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):

    def party_preserve_gold(self):
        return self.party_preserve_gold_data(self._gold)

    def party_preserve_actors(self):
        return self.party_preserve_actors_data(self._actors)

    def party_preserve_item(self):
        return self.party_preserve_item_data(self._items)

    def party_preserve_weapon(self):
        return self.party_preserve_weapon_data(self._weapons)

    def party_preserve_armor(self):
        return self.party_preserve_armor_data(self._armors)

    def party_reverse_gold(self):
        self._gold = self.party_preserve_gold_data()

    def party_reverse_actors(self):
        self._actors = self.party_preserve_actors_data().clone()

    def party_reverse_item(self):
        self._items = self.party_preserve_item_data().clone()

    def party_reverse_weapon(self):
        self._weapons = self.party_preserve_weapon_data().clone()

    def party_reverse_armor(self):
        self._armors = self.party_preserve_armor_data().clone()

    def party_preserve_gold_data(self, data=None):
        if _ruby_truthy(self._party_preserve_gold_data == None):
            self._party_preserve_gold_data = 0
        if _ruby_truthy(data != None):
            self._party_preserve_gold_data = data
        return self._party_preserve_gold_data

    def party_preserve_actors_data(self, data=None):
        if _ruby_truthy(self._party_preserve_actors_data == None):
            self._party_preserve_actors_data = Array([])
        if _ruby_truthy(data != None):
            self._party_preserve_actors_data = data.clone()
        return self._party_preserve_actors_data

    def party_preserve_item_data(self, data=None):
        if _ruby_truthy(self._party_preserve_item_data == None):
            self._party_preserve_item_data = Hash({})
        if _ruby_truthy(data != None):
            self._party_preserve_item_data = data.clone()
        return self._party_preserve_item_data

    def party_preserve_weapon_data(self, data=None):
        if _ruby_truthy(self._party_preserve_weapon_data == None):
            self._party_preserve_weapon_data = Hash({})
        if _ruby_truthy(data != None):
            self._party_preserve_weapon_data = data.clone()
        return self._party_preserve_weapon_data

    def party_preserve_armor_data(self, data=None):
        if _ruby_truthy(self._party_preserve_armor_data == None):
            self._party_preserve_armor_data = Hash({})
        if _ruby_truthy(data != None):
            self._party_preserve_armor_data = data.clone()
        return self._party_preserve_armor_data
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Game_Actor = globals().get('Game_Actor', RubyObject)

class Game_Actor(_base_Game_Actor):

    def actor_preserve(self):
        if _ruby_truthy(not PRESERVE_CONDITION.ACTOR_NAME_EMPTY and g.data_actors[self.id()].name().empty_is()):
            return
        self._actor_preserve_data = Hash({'exp': Hash({}), 'param_plus': Array([0]) * 8, 'skills': Array([]), 'equips': Array([])})
        _aset(self._actor_preserve_data, 'exp', self._exp.clone())
        _aset(self._actor_preserve_data, 'param_plus', self._param_plus.clone())
        _aset(self._actor_preserve_data, 'skills', self._skills.clone())

        def _block_1573(i):
            return self._actor_preserve_data['equips'].push(i.clone())
        return _RGSS.each(self._equips, _block_1573)

    def actor_reverse(self):
        if _ruby_truthy(self._actor_preserve_data == None):
            return
        self._exp = self._actor_preserve_data['exp'].clone()
        self._param_plus = self._actor_preserve_data['param_plus'].clone()
        self._skills = self._actor_preserve_data['skills'].clone()

        def _block_1574(i):
            return _aset(self._equips, i, self._actor_preserve_data['equips'][i].clone())
        self._equips.each_index(_block_1574)
        return self.change_exp(self.exp(), False)
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
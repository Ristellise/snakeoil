# Transpiled by SnakeOil
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):
    ABILITY_ENCOUNTER_HALF = 0
    ABILITY_ENCOUNTER_NONE = 1
    ABILITY_CANCEL_SURPRISE = 2
    ABILITY_RAISE_PREEMPTIVE = 3
    ABILITY_GOLD_DOUBLE = 4
    ABILITY_DROP_ITEM_DOUBLE = 5
    attr_reader('gold')
    attr_reader('steps')
    attr_reader('last_item')

    def __init__(self):
        super().__init__()
        self._gold = 0
        self._steps = 0
        self._last_item = Game_BaseItem()
        self._menu_actor_id = 0
        self._target_actor_id = 0
        self._actors = Array([])
        self.init_all_items()

    def init_all_items(self):
        self._items = Hash({})
        self._weapons = Hash({})
        self._armors = Hash({})

    def exists(self):
        return self._actors.empty_is()

    def members(self):
        self.in_battle()
        self.battle_members()
        return self.all_members()

    def all_members(self):

        def _block_916(id):
            return g.game_actors[id]
        return self._actors.collect(_block_916)

    def battle_members(self):

        def _block_917(actor):
            return actor.exist_is()
        return self.all_members()[0, self.max_battle_members()].select(_block_917)

    def max_battle_members(self):
        return 4

    def leader(self):
        return self.battle_members()[0]

    def items(self):

        def _block_918(id):
            return g.data_items[id]
        return self._items.keys().sort().collect(_block_918)

    def weapons(self):

        def _block_919(id):
            return g.data_weapons[id]
        return self._weapons.keys().sort().collect(_block_919)

    def armors(self):

        def _block_920(id):
            return g.data_armors[id]
        return self._armors.keys().sort().collect(_block_920)

    def equip_items(self):
        return self.weapons() + self.armors()

    def all_items(self):
        return self.items() + self.equip_items()

    def item_container(self, item_class):
        if _ruby_truthy(item_class == RPG.Item):
            return self._items
        if _ruby_truthy(item_class == RPG.Weapon):
            return self._weapons
        if _ruby_truthy(item_class == RPG.Armor):
            return self._armors
        return None

    def setup_starting_members(self):
        self._actors = g.data_system.party_members().clone()

    def name(self):
        if _ruby_truthy(len(self.battle_members()) == 0):
            return RubyString('')
        if _ruby_truthy(len(self.battle_members()) == 1):
            return self.leader().name()
        return sprintf(Vocab.PartyName, self.leader().name())

    def setup_battle_test(self):
        self.setup_battle_test_members()
        return self.setup_battle_test_items()

    def setup_battle_test_members(self):

        def _block_921(battler):
            actor = g.game_actors[battler.actor_id()]
            actor.change_level(battler.level(), False)
            actor.init_equips(battler.equips())
            actor.recover_all()
            return self.add_actor(actor.id())
        return _RGSS.each(g.data_system.test_battlers(), _block_921)

    def setup_battle_test_items(self):

        def _block_922(item):
            if _ruby_truthy(item and (not item.name().empty_is())):
                return self.gain_item(item, self.max_item_number(item))
        return _RGSS.each(g.data_items, _block_922)

    def highest_level(self):
        lv = self.members().collect().max()

    def add_actor(self, actor_id):
        if not _ruby_truthy(self._actors.include_is(actor_id)):
            self._actors.push(actor_id)
        g.game_player.refresh()
        g.game_map.need_refresh = True

    def remove_actor(self, actor_id):
        self._actors.delete(actor_id)
        g.game_player.refresh()
        g.game_map.need_refresh = True

    def gain_gold(self, amount):
        self._gold = Array([Array([self._gold + amount, 0]).max(), self.max_gold()]).min()

    def lose_gold(self, amount):
        return self.gain_gold(-amount)

    def max_gold(self):
        return 99999999

    def increase_steps(self):
        self._steps += 1

    def item_number(self, item):
        container = self.item_container(item.class_())
        container
        return container[item.id()] or 0

    def max_item_number(self, item):
        return 99

    def item_max_is(self, item):
        return self.item_number(item) >= self.max_item_number(item)

    def has_item_is(self, item, include_equip=False):
        if _ruby_truthy(self.item_number(item) > 0):
            return True
        return self.members_equip_include_is(item) if _ruby_truthy(include_equip) else False

    def members_equip_include_is(self, item):

        def _block_923(actor):
            return actor.equips().include_is(item)
        return self.members().any_is(_block_923)

    def gain_item(self, item, amount, include_equip=False):
        container = self.item_container(item.class_())
        if not _ruby_truthy(container):
            return
        last_number = self.item_number(item)
        new_number = last_number + amount
        _aset(container, item.id(), Array([Array([new_number, 0]).max(), self.max_item_number(item)]).min())
        if _ruby_truthy(container[item.id()] == 0):
            container.delete(item.id())
        if _ruby_truthy(include_equip and new_number < 0):
            self.discard_members_equip(item, -new_number)
        g.game_map.need_refresh = True

    def discard_members_equip(self, item, amount):
        n = amount

        def _block_924(actor):
            while _ruby_truthy(n > 0 and actor.equips().include_is(item)):
                actor.discard_equip(item)
                n -= 1
        return _RGSS.each(self.members(), _block_924)

    def lose_item(self, item, amount, include_equip=False):
        return self.gain_item(item, -amount, include_equip)

    def consume_item(self, item):
        if _ruby_truthy(isinstance(item, RPG.Item) and item.consumable()):
            return self.lose_item(item, 1)

    def usable_is(self, item):

        def _block_925(actor):
            return actor.usable_is(item)
        return self.members().any_is(_block_925)

    def inputable_is(self):

        def _block_926(actor):
            return actor.inputable_is()
        return self.members().any_is(_block_926)

    def all_dead_is(self):
        return super().all_dead_is() and (g.game_party.in_battle() or len(self.members()) > 0)

    def on_player_walk(self):

        def _block_927(actor):
            return actor.on_player_walk()
        return _RGSS.each(self.members(), _block_927)

    def menu_actor(self):
        return g.game_actors[self._menu_actor_id] or self.members()[0]

    def set_menu_actor(self, actor):
        self._menu_actor_id = actor.id()

    def menu_actor_next(self):
        index = self.members().index(self.menu_actor()) or -1
        index = (index + 1) % len(self.members())
        self.menu_actor = self.members()[index]

    def menu_actor_prev(self):
        index = self.members().index(self.menu_actor()) or 1
        index = (index + len(self.members()) - 1) % len(self.members())
        self.menu_actor = self.members()[index]

    def target_actor(self):
        return g.game_actors[self._target_actor_id] or self.members()[0]

    def set_target_actor(self, actor):
        self._target_actor_id = actor.id()

    def swap_order(self, index1, index2):
        self._actors[index1], self._actors[index2] = (self._actors[index2], self._actors[index1])
        return g.game_player.refresh()

    def characters_for_savefile(self):

        def _block_928(actor):
            actor.character_name()
            return actor.character_index()
        return self.battle_members().collect(_block_928)

    def party_ability(self, ability_id):

        def _block_929(actor):
            return actor.party_ability(ability_id)
        return self.battle_members().any_is(_block_929)

    def encounter_half_is(self):
        return self.party_ability(self.ABILITY_ENCOUNTER_HALF)

    def encounter_none_is(self):
        return self.party_ability(self.ABILITY_ENCOUNTER_NONE)

    def cancel_surprise_is(self):
        return self.party_ability(self.ABILITY_CANCEL_SURPRISE)

    def raise_preemptive_is(self):
        return self.party_ability(self.ABILITY_RAISE_PREEMPTIVE)

    def gold_double_is(self):
        return self.party_ability(self.ABILITY_GOLD_DOUBLE)

    def drop_item_double_is(self):
        return self.party_ability(self.ABILITY_DROP_ITEM_DOUBLE)

    def rate_preemptive(self, troop_agi):
        return (0.05 if _ruby_truthy(self.agi() >= troop_agi) else 0.03) * (4 if _ruby_truthy(self.raise_preemptive_is()) else 1)

    def rate_surprise(self, troop_agi):
        self.cancel_surprise_is()
        return self.agi() >= troop_agi
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
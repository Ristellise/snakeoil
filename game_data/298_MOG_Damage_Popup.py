# Transpiled by SnakeOil
_base_MOG_DAMAGEPOPUP = globals().get('MOG_DAMAGEPOPUP', RubyObject)

class MOG_DAMAGEPOPUP(_base_MOG_DAMAGEPOPUP):
    DAMAGE_POPUP_MAP = False
    ITEM_POPUP_MAP = False
    EXP_GOLD_POPUP_BATTLE = False
    EXP_GOLD_POPUP_MAP = False
    LEVEL_POPUP_BATTLE = False
    LEVEL_POPUP_MAP = False
    STATES_POPUP_BATTLE = True
    STATES_POPUP_MAP = False
    FONT_SIZE = 28
    FONT_BOLD = False
    FONT_ITALIC = False
    FONT_COLOR = Color(255, 255, 255)
    FONT_COLOR_ITEM = Color(255, 255, 255)
    FONT_COLOR_STATUS_PLUS = Color(155, 155, 255)
    FONT_COLOR_STATUS_MINUS = Color(255, 150, 150)
    DAMAGE_Z = 301
MOG_DAMAGEPOPUP = _reopen_class(MOG_DAMAGEPOPUP, _base_MOG_DAMAGEPOPUP)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_damage_popup', True)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('damage_popup_map')
    mog_damage_popup_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._damage_popup_map = MOG_DAMAGEPOPUP.DAMAGE_POPUP_MAP
        self.mog_damage_popup_initialize()

    def damage_popup_clear(self):
        return _rescue(lambda: _RGSS.each(g.game_party.character_members()), None)
        return _rescue(lambda: _RGSS.each(g.game_map.events().values()), None)
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

class Game_CharacterBase(_base_Game_CharacterBase):
    attr_accessor('damage', 'battler', 'skip_dmg_popup')
    mog_damage_popup_init_public_members = locals().get('init_public_members') or getattr(_base_Game_CharacterBase, 'init_public_members', None)

    def init_public_members(self):
        self._damage = Array([])
        self._skip_dmg_popup = False
        return self.mog_damage_popup_init_public_members()

    def damage_popup(self, value, type=RubyString('String')):
        return self._damage.push(Array([value, type]))
Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
_base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Map(_base_Scene_Map):
    mog_damage_popup_start = locals().get('start') or getattr(_base_Scene_Map, 'start', None)

    def start(self):
        g.game_system.damage_popup_clear()
        return self.mog_damage_popup_start()
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)
_base_Game_Player = globals().get('Game_Player', Game_Character)

class Game_Player(_base_Game_Player):

    def battler(self):
        return self.actor()
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Follower = globals().get('Game_Follower', Game_Character)

class Game_Follower(_base_Game_Follower):

    def battler(self):
        return self.actor()
Game_Follower = _reopen_class(Game_Follower, _base_Game_Follower)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    mog_damage_popup_change_hp = locals().get('change_hp') or getattr(_base_Game_BattlerBase, 'change_hp', None)

    def change_hp(self, value, enable_death):
        self.mog_damage_popup_change_hp(value, enable_death)
        return self.damage().push(Array([-value, RubyString('Hp')]))
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    include(lambda: MOG_DAMAGEPOPUP)
    attr_accessor('damage', 'skip_dmg_popup')
    mog_damage_sprite_initialize = locals().get('__init__') or getattr(_base_Game_Battler, '__init__', None)

    def __init__(self):
        self._damage = Array([])
        self._skip_dmg_popup = False
        self.mog_damage_sprite_initialize()
    mog_damage_pop_item_apply = locals().get('item_apply') or getattr(_base_Game_Battler, 'item_apply', None)

    def item_apply(self, user, item):
        self.mog_damage_pop_item_apply(user, item)
        if _ruby_truthy(self.hp() > 0):
            if _ruby_truthy(self._result.missed()):
                return self.damage().push(Array([RubyString('Missed'), RubyString('Missed')]))
            elif _ruby_truthy(self._result.evaded()):
                return self.damage().push(Array([RubyString('Evaded'), RubyString('Evaded')]))
            elif True:
                pass
    mog_damage_pop_regenerate_hp = locals().get('regenerate_hp') or getattr(_base_Game_Battler, 'regenerate_hp', None)

    def regenerate_hp(self):
        self.mog_damage_pop_regenerate_hp()
        if _ruby_truthy(self._result.hp_damage() < 0):
            self.damage().push(Array([RubyString('Regenerate'), RubyString('')]))
        if _ruby_truthy(self._result.hp_damage() != 0):
            return self.damage().push(Array([self._result.hp_damage(), RubyString('HP')]))
    mog_damage_pop_regenerate_mp = locals().get('regenerate_mp') or getattr(_base_Game_Battler, 'regenerate_mp', None)

    def regenerate_mp(self):
        self.mog_damage_pop_regenerate_mp()
        if _ruby_truthy(self._result.mp_damage() != 0):
            return self.damage().push(Array([self._result.mp_damage(), RubyString('MP')]))
    mog_damage_pop_regenerate_tp = locals().get('regenerate_tp') or getattr(_base_Game_Battler, 'regenerate_tp', None)

    def regenerate_tp(self):
        self.mog_damage_pop_regenerate_tp()
        tp_damage = 100 * self.trg()
        if _ruby_truthy(tp_damage != 0):
            return self.damage().push(Array([tp_damage, RubyString('TP')]))
    mog_damage_pop_add_new_state = locals().get('add_new_state') or getattr(_base_Game_Battler, 'add_new_state', None)

    def add_new_state(self, state_id):
        self.mog_damage_pop_add_new_state(state_id)
        return self.execute_popup_add_new_state(state_id)

    def execute_popup_add_new_state(self, state_id):
        st = g.data_states[state_id]
        if _ruby_truthy(self.hp() > 0):
            if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle) and (not self.STATES_POPUP_BATTLE) or (SceneManager.scene_is_is(Scene_Map) and (not self.STATES_POPUP_MAP))):
                return self.damage().push(Array([str(st.name()), RubyString('States Plus'), False, st.icon_index()]))
    mog_damage_pop_remove_state = locals().get('remove_state') or getattr(_base_Game_Battler, 'remove_state', None)

    def remove_state(self, state_id):
        self.execute_popup_remove_state(state_id)
        return self.mog_damage_pop_remove_state(state_id)

    def execute_popup_remove_state(self, state_id):
        if _ruby_truthy(self.state_is(state_id) and self.hp() > 0):
            st = g.data_states[state_id]
            if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle) and (not self.STATES_POPUP_BATTLE) or (SceneManager.scene_is_is(Scene_Map) and (not self.STATES_POPUP_MAP))):
                if not _ruby_truthy(BattleManager.escape_is()):
                    return self.damage().push(Array([str(st.name()), RubyString('States Minus'), False, st.icon_index()]))
    mog_damage_pop_execute_damage = locals().get('execute_damage') or getattr(_base_Game_Battler, 'execute_damage', None)

    def execute_damage(self, user):
        self.mog_damage_pop_execute_damage(user)
        if _ruby_truthy(self._result.hp_drain() != 0):
            user.damage().push(Array([-self._result.hp_drain(), RubyString('HP'), self._result.critical()]))
        if _ruby_truthy(self._result.mp_drain() != 0):
            return user.damage().push(Array([-self._result.mp_drain(), RubyString('MP'), self._result.critical()]))
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_BattleManager = globals().get('BattleManager', RubyObject)

class BattleManager(_base_BattleManager):

    @_classmethod
    def escape_is(self):
        return self._phase == None
BattleManager = _reopen_class(BattleManager, _base_BattleManager)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('dmg_battle_mode')
    mog_damage_popup_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._dmg_battle_mode = False
        self.mog_damage_popup_initialize()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_damage_popup_start = locals().get('start') or getattr(_base_Scene_Battle, 'start', None)

    def start(self):
        g.game_temp.dmg_battle_mode = True
        return self.mog_damage_popup_start()
    mog_damage_popup_terminate = locals().get('terminate') or getattr(_base_Scene_Battle, 'terminate', None)

    def terminate(self):
        self.mog_damage_popup_terminate()
        g.game_temp.dmg_battle_mode = False
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    mog_damage_pop_hp_damage_text = locals().get('hp_damage_text') or getattr(_base_Game_ActionResult, 'hp_damage_text', None)

    def hp_damage_text(self):
        if _ruby_truthy(self._hp_drain > 0):
            self._battler.damage().push(Array([self._hp_drain, RubyString('HP'), self._critical]))
        else:
            self._battler.damage().push(Array([self._hp_damage, RubyString('HP'), self._critical]))
        return self.mog_damage_pop_hp_damage_text()
    mog_damage_pop_mp_damage_text = locals().get('mp_damage_text') or getattr(_base_Game_ActionResult, 'mp_damage_text', None)

    def mp_damage_text(self):
        if _ruby_truthy(self._mp_drain > 0):
            self._battler.damage().push(Array([self._mp_drain, RubyString('MP'), self._critical]))
        elif _ruby_truthy(self._mp_damage != 0):
            self._battler.damage().push(Array([self._mp_damage, RubyString('MP'), self._critical]))
        elif True:
            pass
        return self.mog_damage_pop_mp_damage_text()
    mog_damage_pop_tp_damage_text = locals().get('tp_damage_text') or getattr(_base_Game_ActionResult, 'tp_damage_text', None)

    def tp_damage_text(self):
        if _ruby_truthy(self._tp_damage != 0):
            self._battler.damage().push(Array([self._tp_damage, RubyString('TP'), self._critical]))
        return self.mog_damage_pop_tp_damage_text()
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
_base_Game_Party = globals().get('Game_Party', Game_Unit)

class Game_Party(_base_Game_Party):

    def character_members(self):
        char_m = Array([])
        char_m.push(g.game_player)

        def _block_1442(f):
            return char_m.push(f)
        _RGSS.each(g.game_player.followers(), _block_1442)
        return char_m
    mog_damage_popup_gain_gold = locals().get('gain_gold') or getattr(_base_Game_Party, 'gain_gold', None)

    def gain_gold(self, amount):
        self.mog_damage_popup_gain_gold(amount)
        if _ruby_truthy(self.can_damage_popup_gold_is()):
            return g.game_party.members()[0].damage().push(Array([amount, RubyString('Gold')]))

    def can_damage_popup_gold_is(self):
        if _ruby_truthy(not SceneManager.scene_is_is(Scene_Map)):
            return False
        if _ruby_truthy(g.game_temp.dmg_battle_mode()):
            return False
        if _ruby_truthy(not MOG_DAMAGEPOPUP.EXP_GOLD_POPUP_MAP):
            return False
        if _ruby_truthy(not g.game_system.damage_popup_map()):
            return False
        if _ruby_truthy(not g.game_party.members()[0]):
            return False
        return True
    mog_damage_popup_gain_item = locals().get('gain_item') or getattr(_base_Game_Party, 'gain_item', None)

    def gain_item(self, item, amount, include_equip=False):
        self.mog_damage_popup_gain_item(item, amount, include_equip)
        if _ruby_truthy(self.can_damage_popup_item_is(item)):
            return self.execute_item_popup(item)

    def can_damage_popup_item_is(self, item):
        if _ruby_truthy(item == None):
            return False
        if _ruby_truthy(not MOG_DAMAGEPOPUP.ITEM_POPUP_MAP):
            return False
        if _ruby_truthy(not g.game_system.damage_popup_map()):
            return False
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return False
        if _ruby_truthy(not g.game_party.members()[0]):
            return False
        if _ruby_truthy(g.game_temp.dmg_battle_mode()):
            return False
        return True

    def execute_item_popup(self, item):
        if _ruby_truthy(isinstance(item, RPG.Item)):
            it = g.data_items[item.id()]
        if _ruby_truthy(isinstance(item, RPG.Weapon)):
            it = g.data_weapons[item.id()]
        if _ruby_truthy(isinstance(item, RPG.Armor)):
            it = g.data_armors[item.id()]
        return g.game_party.members()[0].damage().push(Array([str(it.name()), RubyString('Item'), False, it.icon_index()]))
Game_Party = _reopen_class(Game_Party, _base_Game_Party)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def damage_popup_map(self, value):
        g.game_system.damage_popup_map = value

    def damage_popup(self, target_id, value, type=RubyString('')):
        if _ruby_truthy(not g.game_system.damage_popup_map()):
            return
        target = _rescue(lambda: self.set_target_dmg(target_id), None)
        if _ruby_truthy(target):
            return target.damage().push(Array([value, type]))

    def set_target_dmg(self, target):
        if _ruby_truthy(target == 0):
            return g.game_player.battler()
        if _ruby_truthy(target < 0):
            return g.game_player.followers().battler()[abs(self.target_id() + 1)]

        def _block_1443(event):
            if _ruby_truthy(event.id() == self.target_id() and event.battler()):
                return event.battler()
            if _ruby_truthy(event.id() == self.target_id()):
                return event
        return _RGSS.each(g.game_map.events().values(), _block_1443)
    mog_damage_popup_command_312 = locals().get('command_312') or getattr(_base_Game_Interpreter, 'command_312', None)

    def command_312(self):
        value = self.operate_value(self._params[2], self._params[3], self._params[4])

        def _block_1444(actor):
            return actor.damage().push(Array([-value, RubyString('MP')]))
        self.iterate_actor_var(self._params[0], self._params[1], _block_1444)
        return self.mog_damage_popup_command_312()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):
    include(lambda: MOG_DAMAGEPOPUP)
    mog_damage_pop_level_up = locals().get('level_up') or getattr(_base_Game_Actor, 'level_up', None)

    def level_up(self):
        self.mog_damage_pop_level_up()
        return self.execute_level_popup()

    def execute_level_popup(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle) and self.LEVEL_POPUP_BATTLE or (SceneManager.scene_is_is(Scene_Map) and self.LEVEL_POPUP_MAP)):
            if not _ruby_truthy(self._skip_dmg_popup):
                self._damage.push(Array([RubyString('Level UP'), RubyString('Level_UP')]))
            self._skip_dmg_popup = True
    mog_damage_popup_change_exp = locals().get('change_exp') or getattr(_base_Game_Actor, 'change_exp', None)

    def change_exp(self, exp, show):
        n_exp = self.exp()
        self.mog_damage_popup_change_exp(exp, show)
        c_exp = n_exp - self.exp()
        if _ruby_truthy(self.can_popup_exp_is(exp)):
            return self._damage.push(Array([abs(c_exp), RubyString('Exp')]))

    def can_popup_exp_is(self, exp):
        if _ruby_truthy(not self.EXP_GOLD_POPUP_MAP):
            return False
        if _ruby_truthy(exp <= 0):
            return False
        if _ruby_truthy(self.skip_dmg_popup()):
            return False
        if _ruby_truthy(self.max_level_is()):
            return False
        return True
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    mog_damage_popup_invoke_counter_attack = locals().get('invoke_counter_attack') or getattr(_base_Scene_Battle, 'invoke_counter_attack', None)

    def invoke_counter_attack(self, target, item):
        self.mog_damage_popup_invoke_counter_attack(target, item)
        return target.damage().push(Array([RubyString('Counter'), RubyString('Counter')]))
    mog_damage_popup_invoke_magic_reflection = locals().get('invoke_magic_reflection') or getattr(_base_Scene_Battle, 'invoke_magic_reflection', None)

    def invoke_magic_reflection(self, target, item):
        self.mog_damage_popup_invoke_magic_reflection(target, item)
        return target.damage().push(Array([RubyString('Reflection'), RubyString('Reflection')]))
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def damage(self, filename):
        return self.load_bitmap(RubyString('Graphics/Damage/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('pre_cache_damage')
    mog_damage_pop_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self.mog_damage_pop_initialize()
        self.pre_cache_damage_temp()

    def pre_cache_damage_temp(self):
        if _ruby_truthy(self._pre_cache_damage != None):
            return
        self._pre_cache_damage = Array([])
        self._pre_cache_damage.push(Cache.damage(RubyString('HP_Number')))
        self._pre_cache_damage.push(Cache.damage(RubyString('MP')))
        self._pre_cache_damage.push(Cache.damage(RubyString('TP')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Missed')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Evaded')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Critical')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Exp')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Gold')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Level UP')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Counter')))
        self._pre_cache_damage.push(Cache.damage(RubyString('Reflection')))
        self._pre_cache_damage.push(Cache.damage(RubyString('MP_Number')))
        self._pre_cache_damage.push(Cache.damage(RubyString('TP_Number')))
        self._pre_cache_damage.push(Cache.damage(RubyString('EG_Number')))
        return self._pre_cache_damage.push(Cache.system(RubyString('Iconset')))
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):
    mog_damage_popup_sprite_initialize = locals().get('__init__') or getattr(_base_Sprite_Base, '__init__', None)

    def __init__(self, viewport=None):
        self.mog_damage_popup_sprite_initialize(viewport)
        self.damage_popup_setup()

    def damage_popup_setup(self):
        g.game_temp.pre_cache_damage_temp()
        self._damage_sprites = Array([])
        return g.game_system.damage_popup_clear()
    mog_damage_popup_sprite_dispose = locals().get('dispose') or getattr(_base_Sprite_Base, 'dispose', None)

    def dispose(self):
        self.mog_damage_popup_sprite_dispose()
        return self.dispose_damage_sprites()

    def dispose_damage_sprites(self):
        if _ruby_truthy(self._damage_sprites == None):
            return

        def _block_1445(sprite):
            return sprite.dispose_damage()
        return _RGSS.each(self._damage_sprites, _block_1445)
    mog_damage_popup_sprite_update = locals().get('update') or getattr(_base_Sprite_Base, 'update', None)

    def update(self):
        self.mog_damage_popup_sprite_update()
        return self.update_damage_popup()

    def update_damage_popup(self):
        if _ruby_truthy(self._damage_sprites == None):
            return
        if _ruby_truthy(self.can_create_damage_is()):
            self.create_damage_sprite()
        if _ruby_truthy(not self._damage_sprites.empty_is()):
            return self.update_damage_sprite()

    def can_create_damage_is(self):
        if _ruby_truthy(self._battler):
            if _ruby_truthy(self._battler.damage() == None):
                return False
            if _ruby_truthy(self._battler.damage().empty_is()):
                return False
        elif _ruby_truthy(self._character):
            if _ruby_truthy(not g.game_system.damage_popup_map()):
                return False
            if _ruby_truthy(self._character.battler()):
                if _ruby_truthy(self._character.battler().damage() == None):
                    return False
                if _ruby_truthy(self._character.battler().damage().empty_is()):
                    return False
            else:
                if _ruby_truthy(self._character.damage() == None):
                    return False
                if _ruby_truthy(self._character.damage().empty_is()):
                    return False
        elif True:
            pass
        if _ruby_truthy(self._battler == None and self._character == None):
            return False
        return True

    def create_damage_sprite(self):
        target = self._battler if _ruby_truthy(self._battler) else self._character
        sx = target.screen_x() if _ruby_truthy(target.screen_x() != None) else self.x()
        sy = target.screen_y() if _ruby_truthy(target.screen_y() != None) else self.y()
        if _ruby_truthy(self._damage_sprites == None):
            self._damage_sprites = Array([])
        if _ruby_truthy(self._character and self._character.battler()):
            target = self._character.battler()

        def _block_1446(i, index):
            return self._damage_sprites.push(Damage_Sprite(None, sx, sy, i, index))
        target.damage().each_with_index(_block_1446)
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):

            def _block_1447(i, index):
                return i.set_duration(index)
            self._damage_sprites.each_with_index(_block_1447)
        target.damage().clear()
        target.skip_dmg_popup = False

    def update_damage_sprite(self):
        clear = True
        for sprite in self._damage_sprites:
            sprite.update_damage()
            if _ruby_truthy(sprite.duration() <= 0):
                sprite.dispose_damage()
            if _ruby_truthy(sprite.duration() > 0):
                clear = False
        if _ruby_truthy(clear):
            return self._damage_sprites.clear()
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)
_base_Damage_Sprite = globals().get('Damage_Sprite', globals().get('Sprite', _RGSS.Sprite))

class Damage_Sprite(_base_Damage_Sprite):
    include(lambda: MOG_DAMAGEPOPUP)
    attr_accessor('duration')

    def __init__(self, viewport, x, y, value, index=None):
        super().__init__(viewport)
        self.dispose_damage()
        self.setup_base(value, x, y, index)
        self.create_sprites()

    def setup_base(self, value, x, y, index):
        self._animation_type = 0
        self._image = g.game_temp.pre_cache_damage()
        self.z = index + self.DAMAGE_Z
        self._cw = self._image[0].width() / 10
        self._ch = self._image[0].height() / 2
        self._cw2 = 0
        self._x = x
        self._y = y
        self._value = value[0]
        self._type = value[1]
        self._ch2 = 0
        self._critical = True if _ruby_truthy(value[2] and int(self._value) >= 0) else False
        self.opacity = 0
        self._state_index = value[3]
        self._oxy = Array([0, 0, 0, 0])
        self._org_xy = Array([0, 0])
        self._spxy = Array([0, 0])
        self._duration = 0 if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)) else 82
        self.visible = False
        return self.set_initial_position(index, None)

    def set_duration(self, index, pre_index=None):
        if _ruby_truthy(self._duration != 0):
            return
        if _ruby_truthy(self._animation_type == 0):
            self._duration = 82 + 2 * index

    def set_initial_position(self, index, old_duration):
        if _ruby_truthy(self._animation_type == 0):
            self._x = self._x + (-5 + rand(10))
            self._y = self._y + (-10 + rand(10))
            self._org_xy = Array([self._x, self._y])
        elif _ruby_truthy(self._animation_type == 1):
            self._x = self._x + (-5 + rand(10))
            self._y = self._y + (-10 + rand(10))
            self._org_xy = Array([self._x, self._y])
            self.zoom_x = 2.0
        elif True:
            pass
        self.zoom_y = self.zoom_x()

    def dispose_damage(self):
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
            self.bitmap = None
        if _ruby_truthy(self._sup_sprite):
            self._sup_sprite.bitmap().dispose()
            self._sup_sprite.dispose()
        self._duration = -1

    def create_sprites(self):
        if _ruby_truthy(isinstance(self._value, Numeric)):
            self.create_number()
        elif _ruby_truthy(Array([RubyString('Missed'), RubyString('Evaded'), RubyString('Level UP'), RubyString('Counter'), RubyString('Reflection')]).include_is(str(self._value))):
            self.create_miss()
        else:
            self.create_string()
        return self.set_damage_position()

    def set_damage_position(self):
        if _ruby_truthy(self.bitmap() == None):
            return
        self.ox = (self.bitmap().width() - self._cw2) / 2
        self.oy = self.bitmap().height() / 2
        self.x = self._x
        self.y = self._y
        self.set_animation_type()
        if _ruby_truthy(self._sup_sprite):
            self._sup_sprite.ox = self.bitmap().width() / 2
            self._sup_sprite.oy = self.bitmap().height() / 2
            return self.update_sup_position()

    def set_animation_type(self):
        s = rand(2)
        s2 = (rand(10) * 0.1).round(2)
        return _aset(self._oxy, 2, s2 if _ruby_truthy(s == 1) else -s2)

    def update_sup_position(self):
        self._sup_sprite.x = self.x() if _ruby_truthy(self._critical) else self.x() - self._cw
        self._sup_sprite.y = self.y() - self._ch2 if _ruby_truthy(self._critical) else self.y()
        self._sup_sprite.opacity = self.opacity()
        self._sup_sprite.angle = self.angle()
        self._sup_sprite.zoom_x = self.zoom_x()
        self._sup_sprite.zoom_y = self.zoom_y()
        self._sup_sprite.z = self.z()
        self._sup_sprite.viewport = self.viewport()
        self._sup_sprite.visible = self.visible()

    def create_number(self):
        if self._type == RubyString('MP'):
            number_image = self._image[11]
            h = 0 if _ruby_truthy(self._value >= 0) else self._ch
            self.create_sup_sprite()
        elif self._type == RubyString('TP'):
            number_image = self._image[12]
            h = 0 if _ruby_truthy(self._value >= 0) else self._ch
            self.create_sup_sprite()
        elif self._type == RubyString('Exp'):
            number_image = self._image[13]
            h = 0
            self.create_sup_sprite()
        elif self._type == RubyString('Gold'):
            number_image = self._image[13]
            h = self._ch
            self.create_sup_sprite()
        else:
            number_image = self._image[0]
            h = 0 if _ruby_truthy(self._value >= 0) else self._ch
        number_value = str(abs(self._value).truncate()).split('')
        self.bitmap = Bitmap(self._cw * len(number_value), self._ch)
        for r in range(0, len(number_value)):
            number_value_abs = int(number_value[r])
            src_rect = Rect(self._cw * number_value_abs, h, self._cw, self._ch)
            self.bitmap().blt(self._cw * r, 0, number_image, src_rect)
        if _ruby_truthy(self._critical):
            return self.create_sup_sprite()

    def create_sup_sprite(self):
        if _ruby_truthy(self._sup_sprite != None):
            return
        self._sup_sprite = Sprite()
        self._sup_sprite.visible = False
        fy = 0
        sp = Array([0, 0])
        if _ruby_truthy(self._type == RubyString('MP')):
            self._sup_sprite.bitmap = self._image[1].dup()
        elif _ruby_truthy(self._type == RubyString('TP')):
            self._sup_sprite.bitmap = self._image[2].dup()
        elif _ruby_truthy(self._critical):
            self._sup_sprite.bitmap = self._image[5].dup()
            self._cw2 = 0
            self._ch2 = self._sup_sprite.bitmap().height()
            return
        elif _ruby_truthy(self._type == RubyString('Exp')):
            self._sup_sprite.bitmap = self._image[6].dup()
            fy = self._ch
            _aset(sp, 1, 1.0)
        elif _ruby_truthy(self._type == RubyString('Gold')):
            self._sup_sprite.bitmap = self._image[7].dup()
            fy = self._ch * 2
            _aset(sp, 1, 0.5)
        elif True:
            pass
        if _ruby_truthy(not isinstance(SceneManager, Scene_Battle)):
            fy = 0
        self._y += fy
        self._org_xy[1] += fy
        self._cw2 = self._sup_sprite.bitmap().width() + self._cw / 2
        self._spxy = Array([sp[0], sp[1]])

    def create_miss(self):
        if _ruby_truthy(self._value == RubyString('Missed')):
            self.bitmap = self._image[3].dup()
        if _ruby_truthy(self._value == RubyString('Evaded')):
            self.bitmap = self._image[4].dup()
        if _ruby_truthy(self._value == RubyString('Level UP')):
            self.bitmap = self._image[8].dup()
        if _ruby_truthy(self._value == RubyString('Counter')):
            self.bitmap = self._image[9].dup()
        if _ruby_truthy(self._value == RubyString('Reflection')):
            self.bitmap = self._image[10].dup()

    def create_string(self):
        string_size = str(self._value).split('')
        fsize = self.FONT_SIZE if _ruby_truthy(self.FONT_SIZE > 10) else 10
        self._stg_size = (1 + len(string_size)) * (fsize / 2 - 2) if _ruby_truthy(len(string_size) > 0) else 32
        self.bitmap = Bitmap(self._stg_size, 32)
        self.bitmap().font().color = self.FONT_COLOR
        self.bitmap().font().size = fsize
        self.bitmap().font().bold = self.FONT_BOLD
        self.bitmap().font().italic = self.FONT_ITALIC
        if _ruby_truthy(self._type == RubyString('Item')):
            self.bitmap().font().color = self.FONT_COLOR_ITEM
        elif _ruby_truthy(self._type == RubyString('States Plus')):
            self.bitmap().font().color = self.FONT_COLOR_STATUS_PLUS
        elif _ruby_truthy(self._type == RubyString('States Minus')):
            self.bitmap().font().color = self.FONT_COLOR_STATUS_MINUS
        elif True:
            pass
        self.bitmap().draw_text(0, 0, self.bitmap().width(), self.bitmap().height(), str(self._value), 0)
        if _ruby_truthy(self._state_index != None):
            return self.draw_states()

    def draw_states(self):
        self._sup_sprite = Sprite()
        self._sup_sprite.bitmap = Bitmap(24, 24)
        rect = Rect(self._state_index % 16 * 24, self._state_index / 16 * 24, 24, 24)
        if _ruby_truthy(self._image[14] == None or self._image[14].disposed_is()):
            _aset(self._image, 14, Cache.system(RubyString('Iconset')))
        self._sup_sprite.bitmap().blt(0, 0, self._image[14].dup(), rect)
        if not _ruby_truthy(not isinstance(SceneManager, Scene_Battle)):
            self._org_xy[1] += self._ch + 5
            self._y += self._ch + 5
        self._cw2 = self._sup_sprite.bitmap().width() + self._cw / 2
        self._sup_sprite.visible = False

    def update_damage(self):
        if _ruby_truthy(self.bitmap() == None or self.bitmap().disposed_is()):
            return
        self._duration -= 1
        self.visible = False if _ruby_truthy(self._duration > 80) else True
        if _ruby_truthy(not self.visible()):
            return
        self.update_animation()
        self.update_sprite_position()
        if _ruby_truthy(self._sup_sprite):
            self.update_sup_position()
        if _ruby_truthy(self._duration <= 0):
            return self.dispose_damage()

    def update_sprite_position(self):
        self.x = self._org_xy[0] + self._oxy[0]
        self.y = self._org_xy[1] + self._oxy[1]
        self.zoom_y = self.zoom_x()

    def update_animation(self):
        if self._duration in range(55, 80 + 1):
            self._oxy[1] -= 4 + self._spxy[1]
            self.opacity += 30
        elif self._duration in range(35, 54 + 1):
            self._oxy[1] += 4.5 + self._spxy[1]
        self._oxy[0] += self._oxy[2]
        if _ruby_truthy(self._oxy[0] < 0):
            self._oxy[0]
        if _ruby_truthy(self._duration < 40):
            self.opacity -= 20
Damage_Sprite = _reopen_class(Damage_Sprite, _base_Damage_Sprite)
_base_Sprite_Battler = globals().get('Sprite_Battler', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Battler(_base_Sprite_Battler):
    mog_damage_pop_update_collapse = locals().get('update_collapse') or getattr(_base_Sprite_Battler, 'update_collapse', None)

    def update_collapse(self):
        self.mog_damage_pop_update_collapse()
        return self.execute_exp_pop()
    mog_damage_pop_update_instant_collapse = locals().get('update_instant_collapse') or getattr(_base_Sprite_Battler, 'update_instant_collapse', None)

    def update_instant_collapse(self):
        self.mog_damage_pop_update_instant_collapse()
        return self.execute_exp_pop()
    mog_damage_pop_update_boss_collapse = locals().get('update_boss_collapse') or getattr(_base_Sprite_Battler, 'update_boss_collapse', None)

    def update_boss_collapse(self):
        self.mog_damage_pop_update_boss_collapse()
        return self.execute_exp_pop()

    def execute_exp_pop(self):
        if _ruby_truthy(not MOG_DAMAGEPOPUP.EXP_GOLD_POPUP_BATTLE or self._dam_exp != None):
            return
        if _ruby_truthy(self._battler == None or isinstance(self._battler, Game_Actor)):
            return
        self._dam_exp = True
        if _ruby_truthy(g.imported['mog_active_bonus_gauge'] != None):
            real_exp = self._battler.exp() * 2 if _ruby_truthy(g.game_troop.bonus_exp_is()) else self._battler.exp()
            real_gold = self._battler.gold() * 2 if _ruby_truthy(g.game_troop.bonus_gold_is()) else self._battler.gold()
        else:
            real_exp = self._battler.exp()
            real_gold = self._battler.gold()
        if _ruby_truthy(self._battler.exp() > 0):
            self._battler.damage().push(Array([real_exp, RubyString('Exp')]))
        if _ruby_truthy(self._battler.gold() > 0):
            return self._battler.damage().push(Array([real_gold, RubyString('Gold')]))
Sprite_Battler = _reopen_class(Sprite_Battler, _base_Sprite_Battler)
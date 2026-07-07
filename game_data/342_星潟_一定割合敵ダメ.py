# Transpiled by SnakeOil
_base_PAINBOND = globals().get('PAINBOND', RubyObject)

class PAINBOND(_base_PAINBOND):
    WORD1 = RubyString('HPDB')
    WORD2 = RubyString('MPDB')
    WORD3 = RubyString('HPDBR')
    WORD4 = RubyString('MPDBR')
    WORD5 = RubyString('ダメージ共有無効')
    WORD6 = RubyString('ダメージ共有無効特徴')
    SELF_FLAG = False
PAINBOND = _reopen_class(PAINBOND, _base_PAINBOND)
_base_Vocab = globals().get('Vocab', RubyObject)

class Vocab(_base_Vocab):
    ActorHPB = RubyString('呪いにより%sは %s のダメージを受けた！')
    EnemyHPB = RubyString('呪いにより%sは %s のダメージを受けた！')
    ActorMPB = RubyString('呪いにより%sの%sが %s 減った！')
    EnemyMPB = RubyString('呪いにより%sの%sが %s 減った！')
Vocab = _reopen_class(Vocab, _base_Vocab)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('pbd_user')
    attr_accessor('pbd_target')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_ActionResult = globals().get('Game_ActionResult', RubyObject)

class Game_ActionResult(_base_Game_ActionResult):
    attr_reader('hpb_star')
    attr_reader('mpb_star')
    clear_damage_values_painbond = locals().get('clear_damage_values') or getattr(_base_Game_ActionResult, 'clear_damage_values', None)

    def clear_damage_values(self):
        self.clear_damage_values_painbond()
        self._hpb_star = 0
        self._mpb_star = 0
    make_damage_painbond = locals().get('make_damage') or getattr(_base_Game_ActionResult, 'make_damage', None)

    def make_damage(self, value, item):
        self.make_damage_painbond(value, item)
        if _ruby_truthy(not self._success):
            return
        self.make_pb_hpdamage(self._hp_damage)
        self.make_pb_mpdamage(self._mp_damage)
        self._hpb_star = int(self._hpb_star)
        self._mpb_star = int(self._mpb_star)

    def make_pb_hpdamage(self, damage):
        if not _ruby_truthy(damage > 0):
            return
        self._hpb_star += damage * self._battler.hpb_star() / 100
        self._mpb_star += damage * self._battler.hpbr_star() / 100

    def make_pb_mpdamage(self, damage):
        if not _ruby_truthy(damage > 0):
            return
        self._mpb_star += damage * self._battler.mpb_star() / 100
        self._hpb_star += damage * self._battler.mpbr_star() / 100

    def hpb_text(self, damage):
        fmt = Vocab.ActorHPB if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyHPB
        return sprintf(fmt, self._battler.name(), damage)

    def mpb_text(self, damage):
        fmt = Vocab.ActorMPB if _ruby_truthy(self._battler.actor_is()) else Vocab.EnemyMPB
        return sprintf(fmt, self._battler.name(), Vocab.mp(), damage)
Game_ActionResult = _reopen_class(Game_ActionResult, _base_Game_ActionResult)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def painbond_break(self, item):
        if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return 0
        a = self
        b = g.game_temp.pbd_target()
        number = self.eval(item.i_painbond_break())

        def _block_1586(object):
            number += self.eval(object.f_painbond_break())
        _RGSS.each(self.feature_objects(), _block_1586)
        return number

    def hpb_star(self):
        if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return 0
        a = self
        b = g.game_temp.pbd_user()
        if _ruby_truthy(a == b and (not PAINBOND.SELF_FLAG)):
            return 0
        number = 0

        def _block_1587(object):
            if _ruby_truthy(self.eval(object.hpb_star()[1]) > rand(100)):
                number += self.eval(object.hpb_star()[0])
        _RGSS.each(self.feature_objects(), _block_1587)
        return number

    def mpb_star(self):
        if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return 0
        a = self
        b = g.game_temp.pbd_user()
        if _ruby_truthy(a == b and (not PAINBOND.SELF_FLAG)):
            return 0
        number = 0

        def _block_1588(object):
            if _ruby_truthy(self.eval(object.mpb_star()[1]) > rand(100)):
                number += self.eval(object.mpb_star()[0])
        _RGSS.each(self.feature_objects(), _block_1588)
        return number

    def hpbr_star(self):
        if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return 0
        a = self
        b = g.game_temp.pbd_user()
        if _ruby_truthy(a == b and (not PAINBOND.SELF_FLAG)):
            return 0
        number = 0

        def _block_1589(object):
            if _ruby_truthy(self.eval(object.hpbr_star()[1]) > rand(100)):
                number += self.eval(object.hpbr_star()[0])
        _RGSS.each(self.feature_objects(), _block_1589)
        return number

    def mpbr_star(self):
        if not _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return 0
        a = self
        b = g.game_temp.pbd_user()
        if _ruby_truthy(a == b and (not PAINBOND.SELF_FLAG)):
            return 0
        number = 0

        def _block_1590(object):
            if _ruby_truthy(self.eval(object.mpbr_star()[1]) > rand(100)):
                number += self.eval(object.mpbr_star()[0])
        _RGSS.each(self.feature_objects(), _block_1590)
        return number
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    apply_item_effects_painbond = locals().get('apply_item_effects') or getattr(_base_Scene_Battle, 'apply_item_effects', None)

    def apply_item_effects(self, target, item):
        g.game_temp.pbd_user = self._subject
        g.game_temp.pbd_target = target
        a = self._subject
        b = target
        self.apply_item_effects_painbond(target, item)
        self.refresh_status()
        if _ruby_truthy(not self._subject or self._subject.painbond_break(item) > rand(100)):
            g.game_temp.pbd_user = None
            g.game_temp.pbd_target = None
            return
        if _ruby_truthy(target.result().hpb_star() > 0 and self._subject.hp() > 0):
            self._subject.hp -= target.result().hpb_star()
            self.refresh_status()
            self._log_window.display_hpb(self._subject, item, target.result().hpb_star())
            if _ruby_truthy(self._subject.dead_is()):
                self._log_window.display_added_states(self._subject)
        if _ruby_truthy(target.result().mpb_star() > 0 and self._subject.mp() > 0):
            self._subject.mp -= target.result().mpb_star()
            self.refresh_status()
            self._log_window.display_mpb(self._subject, item, target.result().mpb_star())
        g.game_temp.pbd_user = None
        g.game_temp.pbd_target = None
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):

    def display_hpb(self, target, item, hpb_star):
        target.perform_damage_effect()
        self.add_text(target.result().hpb_text(hpb_star))
        return self.wait()

    def display_mpb(self, target, item, mpb_star):
        self.add_text(target.result().mpb_text(mpb_star))
        return self.wait()
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def hpb_star(self):
        if _ruby_truthy(self._hpb_star != None):
            return self._hpb_star
        memo = self.note().scan('<#{PAINBOND::WORD1}[：:](\\\\S+),(\\\\S+)>').flatten()
        self._hpb_star = memo if _ruby_truthy(memo != None and (not memo.empty_is())) else Array([RubyString('0'), RubyString('0')])
        return self._hpb_star

    def mpb_star(self):
        if _ruby_truthy(self._mpb_star != None):
            return self._mpb_star
        memo = self.note().scan('<#{PAINBOND::WORD2}[：:](\\\\S+),(\\\\S+)>').flatten()
        self._mpb_star = memo if _ruby_truthy(memo != None and (not memo.empty_is())) else Array([RubyString('0'), RubyString('0')])
        return self._mpb_star

    def hpbr_star(self):
        if _ruby_truthy(self._hpbr_star != None):
            return self._hpbr_star
        memo = self.note().scan('<#{PAINBOND::WORD3}[：:](\\\\S+),(\\\\S+)>').flatten()
        self._hpbr_star = memo if _ruby_truthy(memo != None and (not memo.empty_is())) else Array([RubyString('0'), RubyString('0')])
        return self._hpbr_star

    def mpbr_star(self):
        if _ruby_truthy(self._mpbr_star != None):
            return self._mpbr_star
        memo = self.note().scan('<#{PAINBOND::WORD4}[：:](\\\\S+),(\\\\S+)>').flatten()
        self._mpbr_star = memo if _ruby_truthy(memo != None and (not memo.empty_is())) else Array([RubyString('0'), RubyString('0')])
        return self._mpbr_star

    def f_painbond_break(self):
        if _ruby_truthy(self._f_painbond_break != None):
            return self._f_painbond_break
        memo = self.note().scan('<#{PAINBOND::WORD6}[：:](\\\\S+)>').flatten()
        self._f_painbond_break = memo[0] if _ruby_truthy(memo != None and (not memo.empty_is())) else RubyString('0')
        return self._f_painbond_break
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RPG__BaseItem)

class RPG__UsableItem(_base_RPG__UsableItem):

    def i_painbond_break(self):
        if _ruby_truthy(self._i_painbond_break != None):
            return self._i_painbond_break
        memo = self.note().scan('<#{PAINBOND::WORD5}[：:](\\\\S+)>').flatten()
        self._i_painbond_break = memo[0] if _ruby_truthy(memo != None and (not memo.empty_is())) else RubyString('0')
        return self._i_painbond_break
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
# Transpiled by SnakeOil
_base_Vocab = globals().get('Vocab', RubyObject)

class Vocab(_base_Vocab):
    ShopBuy = RubyString('Buy')
    ShopSell = RubyString('Sell')
    ShopCancel = RubyString('Cansel')
    Possession = RubyString('Possession')
    ExpTotal = RubyString('ExpTotal')
    ExpNext = RubyString('Next %s')
    SaveMessage = RubyString('Select save files')
    LoadMessage = RubyString('File loading')
    File = RubyString('Files')
    PartyName = RubyString('%s and...')
    Emerge = RubyString('%s ×\u30001')
    Preemptive = RubyString('Preemptive Attack')
    Surprise = RubyString('Caught off guard ')
    EscapeStart = RubyString('%s escaped.')
    EscapeFailure = RubyString('Escaping went wrong.')
    Victory = RubyString('You Win.')
    Defeat = RubyString('You lost.')
    ObtainExp = RubyString('EXP + %s  ')
    ObtainGold = RubyString('Chips + %s')
    ObtainItem = RubyString('GetItem > %s × 1')
    LevelUp = RubyString('%sは%s %s に上がった！')
    ObtainSkill = RubyString('%sを覚えた！')
    UseItem = RubyString('%sは%sを使った！')
    CriticalToEnemy = RubyString('会心の一撃！！')
    CriticalToActor = RubyString('痛恨の一撃！！')
    ActorDamage = RubyString('%sは %s のダメージを受けた！')
    ActorRecovery = RubyString('%sの%sが %s 回復した！')
    ActorGain = RubyString('%sの%sが %s 増えた！')
    ActorLoss = RubyString('%sの%sが %s 減った！')
    ActorDrain = RubyString('%sは%sを %s 奪われた！')
    ActorNoDamage = RubyString('%sはダメージを受けていない！')
    ActorNoHit = RubyString('ミス！\u3000%sはダメージを受けていない！')
    EnemyDamage = RubyString('%sに %s のダメージを与えた！')
    EnemyRecovery = RubyString('%sの%sが %s 回復した！')
    EnemyGain = RubyString('%sの%sが %s 増えた！')
    EnemyLoss = RubyString('%sの%sが %s 減った！')
    EnemyDrain = RubyString('%sの%sを %s 奪った！')
    EnemyNoDamage = RubyString('%sにダメージを与えられない！')
    EnemyNoHit = RubyString('ミス！\u3000%sにダメージを与えられない！')
    Evasion = RubyString('%sは攻撃をかわした！')
    MagicEvasion = RubyString('%sは魔法を打ち消した！')
    MagicReflection = RubyString('%sは魔法を跳ね返した！')
    CounterAttack = RubyString('%sの反撃！')
    Substitute = RubyString('%sが%sをかばった！')
    BuffAdd = RubyString('%sの%sが上がった！')
    DebuffAdd = RubyString('%sの%sが下がった！')
    BuffRemove = RubyString('%sの%sが元に戻った！')
    ActionFailure = RubyString('%sには効かなかった！')
    PlayerPosError = RubyString('プレイヤーの初期位置が設定されていません。')
    EventOverflow = RubyString('コモンイベントの呼び出しが上限を超えました。')

    @_classmethod
    def basic(self, basic_id):
        return g.data_system.terms().basic()[basic_id]

    @_classmethod
    def param(self, param_id):
        return g.data_system.terms().params()[param_id]

    @_classmethod
    def etype(self, etype_id):
        return g.data_system.terms().etypes()[etype_id]

    @_classmethod
    def command(self, command_id):
        return g.data_system.terms().commands()[command_id]

    @_classmethod
    def currency_unit(self):
        return g.data_system.currency_unit()

    @_classmethod
    def level(self):
        return self.basic(0)

    @_classmethod
    def level_a(self):
        return self.basic(1)

    @_classmethod
    def hp(self):
        return self.basic(2)

    @_classmethod
    def hp_a(self):
        return self.basic(3)

    @_classmethod
    def mp(self):
        return self.basic(4)

    @_classmethod
    def mp_a(self):
        return self.basic(5)

    @_classmethod
    def tp(self):
        return self.basic(6)

    @_classmethod
    def tp_a(self):
        return self.basic(7)

    @_classmethod
    def fight(self):
        return self.command(0)

    @_classmethod
    def escape(self):
        return self.command(1)

    @_classmethod
    def attack(self):
        return self.command(2)

    @_classmethod
    def guard(self):
        return self.command(3)

    @_classmethod
    def item(self):
        return self.command(4)

    @_classmethod
    def skill(self):
        return self.command(5)

    @_classmethod
    def equip(self):
        return self.command(6)

    @_classmethod
    def status(self):
        return self.command(7)

    @_classmethod
    def formation(self):
        return self.command(8)

    @_classmethod
    def save(self):
        return self.command(9)

    @_classmethod
    def game_end(self):
        return self.command(10)

    @_classmethod
    def weapon(self):
        return self.command(12)

    @_classmethod
    def armor(self):
        return self.command(13)

    @_classmethod
    def key_item(self):
        return self.command(14)

    @_classmethod
    def equip2(self):
        return self.command(15)

    @_classmethod
    def optimize(self):
        return self.command(16)

    @_classmethod
    def clear(self):
        return self.command(17)

    @_classmethod
    def new_game(self):
        return self.command(18)

    @_classmethod
    def continue_(self):
        return self.command(19)

    @_classmethod
    def shutdown(self):
        return self.command(20)

    @_classmethod
    def to_title(self):
        return self.command(21)

    @_classmethod
    def cancel(self):
        return self.command(22)
Vocab = _reopen_class(Vocab, _base_Vocab)
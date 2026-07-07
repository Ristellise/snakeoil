#==============================================================================
# ■ オススメ風ステート(分身)スクリプト＠ネ実ツクールスレ
#------------------------------------------------------------------------------
# 　 VX ACEにオススメ風の分身ステートを設定できます。
#------------------------------------------------------------------------------
#  ■ 使い方
# 　 データベースで分身ステートの設定を以下のように作成します。
# 　  ①名前に“分身”が含まれるステートを作成します。
#       例）空蝉の術:弐（分身）、心眼(分身)等
# 　  ②メモに幻影枚数を入力します。
#       例）<幻影枚数 4>
#     ③メモに発動確率を入力します。数値は回避する確率(%)です。
#       例）<発動確率 100>
#------------------------------------------------------------------------------
#  ■ 仕様
# 　 ・命中判定、回避判定の後に幻影での回避判定を行います。
# 　 ・範囲物理攻撃は、全ての幻影を消費します。
#      その際、幻影での回避は発動確率に依存します。
# 　 ・範囲魔法攻撃は幻影で回避できず、全ての幻影を消費します。
# 　 ・必中攻撃は幻影を貫通します。(幻影は消費されません)
# 　 ・最も表示優先度の高い分身ステートの効果のみが反映されます。
#------------------------------------------------------------------------------
#  ■ 応用篇
#   ◆ダメージ計算式に幻影の枚数を反映させる。
#     ・計算式で“x.gp”と記述すると、現在の幻影の枚数を参照します。
#       （x：a=使用者, b=対象者）
#       例）散華のダメージ計算式
#           (a.atk * 4 + a.agi * 2 - b.def * 2) * a.gp
#     ・計算式で“x.gpe”と記述すると、幻影の消費枚数を参照します。
#       （x：a=使用者, b=対象者）
#       例）幻影枚数に応じた範囲攻撃魔法のダメージ減少
#           (150 + a.mat * 2 - b.mdf * 2) * (1 - b.gpe * 0.1)
#   ◆不意打ちで幻影を貫通する。（※非ターゲット時、物理のみ必中）
#     ・不意打ちのステートを作成しメモに下記を記載します。
#       例）<不意打ち>
#==============================================================================

class Game_ActionResult
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_accessor :genei_evaded             # 幻影回避成功フラグ
  attr_accessor :sneaked                  # 不意打ちフラグ
  #--------------------------------------------------------------------------
  # ● 命中系フラグのクリア ※エイリアス
  #--------------------------------------------------------------------------
  alias genei_clear_hit_flags clear_hit_flags
  def clear_hit_flags
    @genei_evaded = false
    @sneaked = false
    genei_clear_hit_flags
  end
  #--------------------------------------------------------------------------
  # ● 最終的に命中したか否かを判定 ※エイリアス
  #--------------------------------------------------------------------------
  alias genei_hit? hit?
  def hit?
    @sneaked || genei_hit? && !@genei_evaded
  end
end

class RPG::BaseItem
  #--------------------------------------------------------------------------
  # ● 不意打ち取得
  #--------------------------------------------------------------------------
  def sneak_attack
    /<不意打ち>/ =~ note
  end
end

class Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_reader   :gp                       # 幻影枚数
  attr_reader   :gpe                      # 消費枚数
  #--------------------------------------------------------------------------
  # ● オブジェクト初期化 ※エイリアス
  #--------------------------------------------------------------------------
  alias genei_initialize initialize
  def initialize
    genei_initialize
    @gp = 0
    @gpe = 0
  end
  #--------------------------------------------------------------------------
  # ● 回避判定（幻影）
  #--------------------------------------------------------------------------
  def genei?
    effect_prob = /<発動確率\s*(\d+)>/ =~ genei_state_note ? $1.to_i : 0
    return true if rand(100) < effect_prob
    return false
  end
  #--------------------------------------------------------------------------
  # ● 幻影枚数取得
  #--------------------------------------------------------------------------
  def genei_maisu?
    /<幻影枚数\s*(\d+)>/ =~ genei_state_note ? $1.to_i : 0
  end
  #--------------------------------------------------------------------------
  # ● 分身のステート メモ を取得
  #--------------------------------------------------------------------------
  def genei_state_note
    states.find {|state| return state.note if state.name.include?("〓")}
  end
  #--------------------------------------------------------------------------
  # ● 分身のステート ID を取得
  #--------------------------------------------------------------------------
  def genei_state_id
    states.find {|state| return state.id if state.name.include?("〓")}
  end
  #--------------------------------------------------------------------------
  # ● 心眼のステート ID を取得
  #--------------------------------------------------------------------------
  def singan_state_id
    states.find {|state| return state.id if state.name.include?("心眼")}
  end
end

class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● ステートの付加 ※エイリアス
  #--------------------------------------------------------------------------
  alias add_genei_state add_state
  def add_state(state_id)
    add_genei_state(state_id)
    @gp = genei_maisu? if state_id == genei_state_id
  end
  #--------------------------------------------------------------------------
  # ● 幻影消費
  #--------------------------------------------------------------------------
  def genei_expend(item)
    if item.for_all? && (item.magical? || (!@result.missed && !@result.evaded))
      @gp = 0
    elsif @result.genei_evaded
      @gp -= 1
      @gpe = 1
    end
      @gp = -1 if genei_state_id == singan_state_id
    states.each {|state| remove_state(genei_state_id)} if @gp <= 0
  end
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの効果適用 ※再定義
  #--------------------------------------------------------------------------
  def item_apply(user, item)
    @result.clear
    @result.used = item_test(user, item)
    @result.missed = (@result.used && rand >= item_hit(user, item))
    @result.evaded = (!@result.missed && rand < item_eva(user, item))
    @result.sneaked = user.sneak_attack? && item.physical? && user != opponents_unit.random_target
    @gpe = @gp
    if state?(genei_state_id) && !item.for_friend? && !item.certain? && !@result.sneaked
      @result.genei_evaded = (!@result.missed && !@result.evaded && !(item.for_all? && item.magical?) && genei?)
      genei_expend(item)
    end
    if @result.hit?
      unless item.damage.none?
        @result.critical = (rand < item_cri(user, item))
        make_damage_value(user, item)
        execute_damage(user)
      end
      item.effects.each {|effect| item_effect_apply(user, item, effect) }
      item_user_effect(user, item)
    end
  end
  #--------------------------------------------------------------------------
  # ● 不意打ち判定
  #--------------------------------------------------------------------------
  def sneak_attack?
    feature_objects.find{|i| i.sneak_attack}
  end
end

class Window_BattleLog < Window_Selectable
  #--------------------------------------------------------------------------
  # ● ダメージの表示 ※再定義
  #--------------------------------------------------------------------------
  def display_damage(target, item)
    if target.result.missed && !target.result.sneaked
      display_miss(target, item)
    elsif target.result.evaded && !target.result.sneaked
      display_evasion(target, item)
    elsif target.result.genei_evaded && !target.result.sneaked
      display_genei_evasion(target)
    else
      display_hp_damage(target, item)
      display_mp_damage(target, item)
      display_tp_damage(target, item)
    end
  end
  #--------------------------------------------------------------------------
  # ● 幻影回避の表示
  #--------------------------------------------------------------------------
  def display_genei_evasion(target)
    if target.gp < 0
      fmt = "%sは、攻撃を見切った。"
      Sound.play_evasion
      add_text(sprintf(fmt, target.name))
      wait
    else
      fmt = "幻影%s体が%sの身代わりとなって攻撃を受けて消えた。"
      Sound.play_evasion
      add_text(sprintf(fmt, target.gpe,target.name))
      wait
    end
  end
end
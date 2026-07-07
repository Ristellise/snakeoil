#==============================================================================
# ■ オススメ風連携スクリプト＠ネ実ツクールスレ
#------------------------------------------------------------------------------
# 　 VX ACEにオススメ風の連携を設定できます。
#------------------------------------------------------------------------------
#  ■ 使い方
# 　 データベースで以下のように設定したスキルを作成します。
# 　  ①スキルのメモに連携属性を入力します。
#       例）<連携属性 光>
#       ※複数の連携属性を入力する場合は“,”で区切ります。
#       例）<連携属性 貫通,切断>
# 　  ②マジックバースト可能なスキルに以下の通り入力します。
#       例）<MB可>
#------------------------------------------------------------------------------
#  ■ 仕様
#    ・連携属性を持つスキルの組合せにより連携を発生させ、
#      対象に追加ダメージを与えます。
#    ・複数回攻撃のスキルを使用した場合、攻撃毎に連携の
#      判定が発生します。
#      ※例えば燕飛の連続回数を2に設定するとスキルを使用
#        しただけで連携が発生します。
#    ・連携による追加ダメージは連携を発生させたスキルの
#      ダメージ計算式と連携ダメージ倍率で算出されます。
#    ・連携属性が複数ある場合は入力したメモの左から順に
#      判定されます。
#    ・連携の順番が合っていれば数ターン後でも繋がります。
#    ・連携発生後に連携属性に応じた魔法を使用することで
#      マジックバーストが発生します。
#    ・マジックバーストは1度の連携で1度しか発生しません。
#------------------------------------------------------------------------------
#  ■ 応用篇
#   ◆弱体魔法(ステート付与魔法)でマジックバースト。
#     （マジックバーストでステート付与率がアップ）
#     ・ダメージを与えない魔法の場合は、スキルの
#       ダメージを「タイプ：MP ダメージ」にすると
#       属性を設定できます。
#------------------------------------------------------------------------------
#  ■ 応用篇弐
#   ◆連携ダメージ、マジックバーストダメージがアップする
#     装備、ステートを作成する。
#     ・装備、ステートのメモに以下のように記入する。
#      例）連携ダメージ倍率が5%アップ
#       <連携ボーナス 5>
#      例）マジックバーストダメージアップ倍率が10%アップ
#       <MBボーナス 10>
#==============================================================================

module Iyarasii_Renkei
  #連携のアニメーションID
  RENKEI_ANIME ={
  #Lv1
  "喜" => 630,#地
  "悲" => 631,#雷
  "怒" => 632,#水
  "楽" => 633,#炎
  "興" => 634,#氷
  "不" => 635,#風
  "愛" => 636,#黒
  "憎" => 637,#神
  #Lv2
  "至福" => 638,#火,神聖
  "復讐" => 639, #雷,風
  "愛欲" => 640,#氷,水
  "恐怖" => 641,#大地,暗黒
  #Lv3
  "極楽" => 642,#炎,雷,風,神聖
  "地獄" => 643,#氷,水,大地,暗黒
  #Lv4
  "全能" => 644#炎,雷,風,神聖,氷,水,大地,暗黒
  }

  #連携ダメージの属性
  RENKEI_ELEMENT_ID ={
  #Lv1
  "喜" => [3],       #大地
  "悲" => [4],       #雷
  "怒" => [5],       #水
  "楽" => [6],       #炎
  "興" => [7],       #氷
  "不" => [8],       #風
  "愛" => [9],      #暗黒
  "憎" => [10],       #神聖
  #Lv2
  "至福" => [3,6],     #火,神聖
  "復讐" => [4,5],     #雷,風
  "愛欲" => [7,9],     #氷,水
  "恐怖" => [8,10],    #大地,暗黒
  #Lv3
  "極楽" => [11],   #炎,雷,風,神聖
  "地獄" => [12],   #氷,水,大地,暗黒
  #Lv4
  "全能" => [13]  #炎,雷,風,神聖

  }

  #連携属性の組合せ
  RENKEI_ELEMENT ={
  #Lv1
  ["興","喜"] => "喜",
  ["楽","喜"] => "喜",
  ["愛","喜"] => "喜",
  ["怒","悲"] => "悲",
  ["不","悲"] => "悲",
  ["憎","悲"] => "悲",
  ["悲","怒"] => "怒",
  ["憎","怒"] => "怒",
  ["興","怒"] => "怒",
  ["興","楽"] => "楽",
  ["愛","楽"] => "楽",
  ["不","楽"] => "楽",
  ["怒","興"] => "興",
  ["愛","興"] => "興",
  ["喜","興"] => "興",
  ["喜","不"] => "不",
  ["楽","不"] => "不",
  ["悲","不"] => "不",
  ["興","愛"] => "愛",
  ["怒","愛"] => "愛",
  ["不","愛"] => "愛",
  ["怒","憎"] => "憎",  
  ["不","憎"] => "憎",
  ["楽","憎"] => "憎",
  #Lv2
  ["喜","楽"] => "至福",
  ["喜","愛"] => "至福",
  ["楽","興"] => "至福",
  ["楽","愛"] => "至福",
  ["悲","愛"] => "復讐",
  ["悲","憎"] => "復讐",
  ["怒","不"] => "復讐",
  ["怒","楽"] => "復讐",
  ["興","不"] => "愛欲",
  ["興","悲"] => "愛欲",
  ["愛","悲"] => "愛欲",
  ["愛","憎"] => "愛欲",
  ["不","喜"] => "恐怖",
  ["不","興"] => "恐怖",
  ["憎","喜"] => "恐怖",
  ["憎","不"] => "恐怖",
  #Lv3
  ["至福","愛欲"] => "極楽",
  ["愛欲","至福"] => "極楽",
  ["復讐","恐怖"] => "地獄",
  ["恐怖","復讐"] => "地獄",
  ["極楽","地獄"] => "全能",
  ["地獄","極楽"] => "全能"
  }

  #連携ダメージ倍率(％)
  RENKEI_RATIO ={
  #Lv1
  "喜" => 150,
  "悲" => 150,
  "怒" => 150,
  "楽" => 150,
  "興" => 150,
  "不" => 150,
  "愛" => 150,
  "憎" => 150,
  #Lv2
  "至福" => 200,
  "復讐" => 200,
  "愛欲" => 200,
  "恐怖" => 200,
  #Lv3
  "極楽" => 300,
  "地獄" => 300,
  #Lv4
  "全能" => 500
  }
  
  #マジックバーストダメージアップ倍率(％)
  MB_RATIO = 100
  
  #マジックバースト時のステート付与率アップ(％)
  MB_STATE_RATE = 50
end

class Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_accessor :renk                      # 被連携属性
  attr_accessor :mb_flg                    # ＭＢフラグ
  #--------------------------------------------------------------------------
  # ● オブジェクト初期化 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_initialize initialize
  def initialize
    renkei_initialize
    @renk = []
    @mb_flg = nil
  end
end

class RPG::BaseItem
  #--------------------------------------------------------------------------
  # ● 連携ボーナス
  #--------------------------------------------------------------------------
  def renkei_bonus
    /<連携ボーナス\s*(\d+)>/ =~ note ? $1.to_i : 0
  end
  #--------------------------------------------------------------------------
  # ● MBボーナス
  #--------------------------------------------------------------------------
  def mb_bonus
    /<MBボーナス\s*(\d+)>/ =~ note ? $1.to_i : 0
  end
end

class RPG::UsableItem
  #--------------------------------------------------------------------------
  # ● メモから連携属性を取得
  #--------------------------------------------------------------------------
  def renkei_elements
    /<連携属性\s*(\S+)>/ =~ note ? $1.to_s : []
  end
  #--------------------------------------------------------------------------
  # ● メモからMB可を取得
  #--------------------------------------------------------------------------
  def mb_ok
    /<MB可>/ =~ note
  end
end

class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 連携ボーナスを取得
  #--------------------------------------------------------------------------
  def renkei_bonus
    feature_objects.inject(0.0){|r,i| r + i.renkei_bonus}
  end
  #--------------------------------------------------------------------------
  # ● MBボーナスを取得
  #--------------------------------------------------------------------------
  def mb_bonus
    feature_objects.inject(0.0){|r,i| r + i.mb_bonus}
  end
  #--------------------------------------------------------------------------
  # ● 連携ダメージ倍率を取得
  #--------------------------------------------------------------------------
  def renkei_damage_ratio(user)
    (Iyarasii_Renkei::RENKEI_RATIO[self.renk[0]] + user.renkei_bonus) * 0.01
  end
  #--------------------------------------------------------------------------
  # ● MBダメージアップ倍率を取得
  #--------------------------------------------------------------------------
  def mb_damage_ratio(user)
    (Iyarasii_Renkei::MB_RATIO + user.mb_bonus) * 0.01 + 1
  end
  #--------------------------------------------------------------------------
  # ● 被連携属性のクリア
  #--------------------------------------------------------------------------
  def clear_renk
    #self.renk = []
    self.renk = [1]
    self.mb_flg = nil
  end
  #--------------------------------------------------------------------------
  # ● 戦闘不能になる ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_die die
  def die
    renkei_die
    clear_renk
  end
  #--------------------------------------------------------------------------
  # ● 戦闘開始処理 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_on_battle_start on_battle_start
  def on_battle_start
    renkei_on_battle_start
    clear_renk
  end
  #--------------------------------------------------------------------------
  # ● 運による有効度変化率の取得 ※エイリアス
  #--------------------------------------------------------------------------
  alias mb_luk_effect_rate luk_effect_rate
  def luk_effect_rate(user)
    $mb_go ? [1.0 + Iyarasii_Renkei::MB_STATE_RATE * 0.01 + (user.luk - luk) * 0.001, 0.0].max : mb_luk_effect_rate(user)
  end
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの使用者側への効果 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_item_user_effect item_user_effect
  def item_user_effect(user, item)
    renkei_item_user_effect(user, item)
    execute_renkei_elements(item)
  end
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの属性修正値を取得 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_item_element_rate item_element_rate
  def item_element_rate(user, item)
    if $renkei_flg
      renkei_atk_elements = Iyarasii_Renkei::RENKEI_ELEMENT_ID[self.renk[0]]
      renkei_atk_elements.empty? ? 1.0 : elements_max_rate(renkei_atk_elements)
    else
      renkei_item_element_rate(user, item)
    end
  end
  #--------------------------------------------------------------------------
  # ● ダメージ計算 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_make_damage_value make_damage_value
  def make_damage_value(user, item)
    $mb_go = nil
    if self.mb_flg && item.mb_ok
      mb_atk_elements = Iyarasii_Renkei::RENKEI_ELEMENT_ID[self.renk[0]]
      if mb_atk_elements.include?(item.damage.element_id)
        $mb_go = true
        default_mb_formula = item.damage.formula
        item.damage.formula = "("+item.damage.formula+") * "+mb_damage_ratio(user).to_s
      end
    end
    renkei_make_damage_value(user, item)
    item.damage.formula = default_mb_formula if $mb_go == true
  end
  #--------------------------------------------------------------------------
  # ● 連携属性の処理
  #--------------------------------------------------------------------------
  def execute_renkei_elements(item)
    $renkei_flg = nil
    prev_renk = self.renk
    next_renk = nil
    now_renk = item.renkei_elements
    now_renk.include?(",") ? new_renk = now_renk.split(",") : new_renk = [now_renk]
    if !prev_renk.empty? && !new_renk[0].empty?
      prev_renk.each do |pr_element|
        new_renk.each do |ne_element|
          next_renk = Iyarasii_Renkei::RENKEI_ELEMENT[[pr_element,ne_element]]
          if next_renk != nil
            self.renk = [next_renk]
            $renkei_flg = 1
            break
          else
            self.renk = new_renk
          end
        end
        if next_renk != nil
          break
        end
      end
    elsif !new_renk[0].empty?
      self.renk = new_renk
      self.mb_flg = nil
    end
  end
  #--------------------------------------------------------------------------
  # ● 連携の効果適用
  #--------------------------------------------------------------------------
  def renkei_item_apply(user, item)
    @result.clear_hit_flags
    @result.used = item_test(user, item)
    default_damage_formula = item.damage.formula
    item.damage.formula = "("+item.damage.formula+") * "+renkei_damage_ratio(user).to_s
    make_damage_value(user, item)
    execute_damage(user)
    renkei_item_user_effect(user, item)
    item.damage.formula = default_damage_formula
    
  end
end

class Scene_Battle < Scene_Base
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの効果を適用 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_apply_item_effects apply_item_effects
  def apply_item_effects(target, item)
    $renkei_flg = nil
    renkei_apply_item_effects(target, item)
    if $renkei_flg && target.alive?
      $renkei_flg = 2
      target.mb_flg = true
      renkei_animation_id = Iyarasii_Renkei::RENKEI_ANIME[target.renk[0]]
      @log_window.display_renkei(target)
      target.renkei_item_apply(@subject, item)
      show_renkei_animation(target, renkei_animation_id)
      @log_window.display_action_results(target, item)
      @log_window.back_one
      $renkei_flg = nil
    end
  end
  #--------------------------------------------------------------------------
  # ● 連携アニメーションの表示
  #--------------------------------------------------------------------------
  def show_renkei_animation(target, animation_id, mirror = false)
    animation = $data_animations[animation_id] if animation_id != nil
    if animation
      target.animation_id = animation_id
      target.animation_mirror = mirror
      @log_window.wait
      wait_for_animation
    end
  end
end

class Window_BattleLog < Window_Selectable
  #--------------------------------------------------------------------------
  # ● ダメージの表示 ※エイリアス
  #--------------------------------------------------------------------------
  alias mb_display_damage display_damage
  def display_damage(target, item)
    display_magic_burst(target) if $mb_go == true
    mb_display_damage(target, item)
  end
  #--------------------------------------------------------------------------
  # ● マジックバーストの表示
  #--------------------------------------------------------------------------
  def display_magic_burst(target)
    add_text("→マジックバースト！")
    wait
    target.mb_flg = nil
    $mb_go = nil
  end
  #--------------------------------------------------------------------------
  # ● 連携ダメージの表示
  #--------------------------------------------------------------------------
  def display_renkei(target)
    fmt = "技連携・%s→"
    add_text(sprintf(fmt, target.renk[0]))
  end
  #--------------------------------------------------------------------------
  # ● ステート付加の表示 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_display_added_states display_added_states
  def display_added_states(target)
    if $renkei_flg == 2
      if target.death_state?
        state_msg = target.actor? ? $data_states[1].message1 : $data_states[1].message2
        target.perform_collapse_effect
        replace_text(target.name + state_msg)
        wait
        wait_for_effect
      end      
    else
      renkei_display_added_states(target)
    end
  end
  #--------------------------------------------------------------------------
  # ● ステート解除の表示 ※エイリアス
  #--------------------------------------------------------------------------
  alias rekei_display_removed_states display_removed_states
  def display_removed_states(target)
    rekei_display_removed_states(target) unless $renkei_flg == 2
  end
  #--------------------------------------------------------------------------
  # ● クリティカルヒットの表示 ※エイリアス
  #--------------------------------------------------------------------------
  alias renkei_display_critical display_critical
  def display_critical(target, item)
    renkei_display_critical(target, item) unless $renkei_flg == 2
  end
end
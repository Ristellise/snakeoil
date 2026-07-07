#==============================================================================
# ■ RGSS3 敵スキル選択挙動改善＆戦闘不能無視回復 Ver1.00 by 星潟
#------------------------------------------------------------------------------
#   プリセットスクリプトにおいて
#   敵から敵へ回復スキル（戦闘不能回復含む）を行う際に
#   必ず最後尾（敵選択ウィンドウの最後）を最優先で選択する挙動を変更し
#   ランダムターゲットによる選択を行います。
#
#   また、戦闘不能状態か否かに関わらず回復を行う
#   アイテムやスキルの作成が可能となります。
#==============================================================================

#Game_Actionを一箇所再定義しております。
#極力、素材挿入場所は▼ 素材の直下にしていただく事をお勧めします。

#アイテム・スキルのメモ欄に
#下で設定する戦闘不能無視設定用ワードを記入する事で
#そのアイテム・スキルは味方の戦闘不能状態を無視して
#回復を行う事が出来ます。

module D_V_HEAL
  
  #アイテム・スキルのメモ欄に記入する戦闘不能無視設定用ワードを設定します。
  
  WORD = "[戦闘不能無視]"
  
end
class Game_Action
  #--------------------------------------------------------------------------
  # ● 味方に対するターゲット
  #--------------------------------------------------------------------------
  def targets_for_friends
    if item.for_user?
      [subject]
    elsif item.for_dead_friend?
      if item.for_one?
        if @target_index < 0
          [friends_unit.random_dead_target]
        else
          [friends_unit.smooth_dead_target(@target_index)]
        end
      else
        friends_unit.dead_members
      end
    elsif item.for_friend?
      if item.note.include?(D_V_HEAL::WORD)
        if item.for_one?
          if @target_index < 0
            [friends_unit.random_target_void_all]
          else
            [friends_unit.smooth_target_void_all(@target_index)]
          end
        else
          friends_unit.exist_members
        end
      else
        if item.for_one?
          if @target_index < 0
            [friends_unit.random_target]
          else
            [friends_unit.smooth_target(@target_index)]
          end
        else
          friends_unit.alive_members
        end
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの使用対象候補を取得
  #--------------------------------------------------------------------------
  alias item_target_candidates_void_all item_target_candidates
  def item_target_candidates
    if item.note.include?(D_V_HEAL::WORD)
      if item.for_opponent?
        opponents_unit.exist_members
      else
        friends_unit.exist_members
      end
    else
      item_target_candidates_void_all
    end
  end
end
class Game_Unit
  #--------------------------------------------------------------------------
  # ● 戦闘不能の対象を含むターゲットのスムーズな決定
  #--------------------------------------------------------------------------
  def smooth_target_void_all(index)
    member = members[index]
  end
  #--------------------------------------------------------------------------
  # ● 戦闘不能の対象を含むターゲットのランダムな決定
  #--------------------------------------------------------------------------
  def random_target_void_all
    exist_members.empty? ? nil : exist_members[rand(exist_members.size)]
  end
  #--------------------------------------------------------------------------
  # ● 存在しているメンバーの配列取得
  #--------------------------------------------------------------------------
  def exist_members
    members.select {|member| member.exist? }
  end
end
class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの適用テスト
  #    使用対象が全快しているときの回復禁止などを判定する。
  #--------------------------------------------------------------------------
  alias item_test_void_all item_test
  def item_test(user, item)
    if item.note.include?(D_V_HEAL::WORD)
      return true if $game_party.in_battle
      return true if item.for_opponent?
      return true if item.damage.recover? && item.damage.to_hp? && hp < mhp
      return true if item.damage.recover? && item.damage.to_mp? && mp < mmp
      return true if item_has_any_valid_effects?(user, item)
      return false
    else
      item_test_void_all(user, item)
    end
  end
end

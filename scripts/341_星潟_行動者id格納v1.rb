#==============================================================================
# ■ RGSS3 行動者・対象者ID変数格納 Ver1.00 by 星潟
#------------------------------------------------------------------------------
# 行動直前に、行動者と対象者のIDを変数に格納します。
# アクターの場合はアクターIDを格納します。（1～？）
# 敵の場合は、敵グループ内のIDを-1で掛けた物を格納します。（0～-7）
# 複数の相手を対象とするスキルの場合、最後の対象が変数に格納されます。
# 変数の格納を、特定のアイテム・スキルでのみ行うようにする設定も可能です。
# 
# 素材導入位置は、素材欄のなるべく下にするようにして下さい。
#==============================================================================
module SELF_AND_TARGET
  
  #全てのアイテム・スキルで変数格納を行うか（true 行う/false 行わない）
  ALL  = true
  
  #ALLがfalseの時、変数格納を行うスキルかどうかを判定する
  #メモ欄に「<変数格納>」と記入した場合、行動者・対象者IDを変数に格納する。（鍵括弧含まず）
  WORD = "<変数格納>"
  
  #使用者のIDを格納する変数を指定します。
  SV   = 227
  
  #対象者のIDを格納する変数を指定します。
  TV   = 228
  
  
end
class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの効果適用
  #--------------------------------------------------------------------------
  alias item_apply_self_and_target item_apply
  def item_apply(user, item)
    if SELF_AND_TARGET::ALL or item.note.include?(SELF_AND_TARGET::WORD)
      if user.actor?
        $game_variables[SELF_AND_TARGET::SV] = user.id
      else
        $game_variables[SELF_AND_TARGET::SV] = user.index * -1
      end
      if self.actor?
        $game_variables[SELF_AND_TARGET::TV] = self.id
      else
        $game_variables[SELF_AND_TARGET::TV] = -self.index
      end
    end
    item_apply_self_and_target(user, item)
    
  
  end
end

#==============================================================================
# ■ オススメ風ステート付加スクリプト＠ネ実ツクールスレ
#------------------------------------------------------------------------------
# 　 VX ACEのステート付加をオススメ風の仕様に変更します。
#==============================================================================
#  ■ 仕様
#    ・戦闘中でも既に同じステートが付加されている場合は、
#      ステートの付加(上書き)に失敗します。
#      ※上書きによる継続ターン数の延長もできません。
#    ・ステートの特徴が同じでもステートIDが異なる場合は、
#      別のステートとして扱います。
#==============================================================================

class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 使用効果［ステート付加］：通常攻撃 ※再定義
  #--------------------------------------------------------------------------
  def item_effect_add_state_attack(user, item, effect)
    user.atk_states.each do |state_id|
      chance = effect.value1
      chance *= state_rate(state_id)
      chance *= user.atk_states_rate(state_id)
      chance *= luk_effect_rate(user)
      if rand < chance && !state?(state_id)
        add_state(state_id)
        @result.success = true
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● 使用効果［ステート付加］：通常 ※再定義
  #--------------------------------------------------------------------------
  def item_effect_add_state_normal(user, item, effect)
    chance = effect.value1
    chance *= state_rate(effect.data_id) if opposite?(user)
    chance *= luk_effect_rate(user)      if opposite?(user)
    if rand < chance && !state?(effect.data_id)
      add_state(effect.data_id)
      @result.success = true
    end
  end
end


#==============================================================================
# ■ Game_Party
#------------------------------------------------------------------------------
#　RGSS3 クラウ　歩数を変数に格納することができます。
#　一歩ごとに変数+1されるので、移動したかの判定などにお使いください。
#==============================================================================

class Game_Party < Game_Unit  

  #--------------------------------------------------------------------------
  # ● 歩数増加
  #--------------------------------------------------------------------------
  def increase_steps
    @steps += 1
    
    #$game_party.members[-1].hp += $game_variables[32] / 10 + 1
    
    #$game_variables[2] +=1 #変数61番に歩数を格納します。
    if $game_switches[30] == true && $game_actors[30].hp > 0 && $game_switches[31] == false
      if $game_actors[30].tp < 100
        if $game_party.encounter_half? || $game_variables[86] > 0#Ｅ倍増変数
          $game_actors[30].tp += rand(10)#エンカウント半減ではなく倍増
          $game_variables[86] -= 1 if $game_variables[86] > 0
        elsif $game_party.encounter_none? || $game_variables[87] > 0#Ｅ無効変数
          $game_actors[30].tp += 0
          $game_variables[87] -= 1 if $game_variables[87] > 0
        else
          $game_actors[30].tp += rand(5)
        end
      else
       $game_switches[31] = true
      end
    end
    
    #p $game_variables[2]   #コンソールに歩数を表示しています。
  end
end


# ゲームに支障が出るので、実際の製作時は無効にしてください


module ATB_TEST
  
  # このスクリプトの機能
  # 
  # エンカウント時、変数1番が
  #  1: 先制
  #  0: 通常
  # -1: 不意打ち
  # 
  # 逃走時、変数2番が
  #  0: 逃走成功
  #  1: 逃走失敗
  # 
  # に固定される
  
  
  # この機能を使うかどうか
  #   true: 有効
  #  false: 無効
  ENCOUNT = false
  
end


if ATB_TEST::ENCOUNT
p "ＡＴＢのテスト機能　「※機能確認用」を使用しています"
p "ゲームに支障が出るので、実際の製作時は設定を false にして無効にしてください"
p "サイドビュー併用の場合は、逃走時に正常な動作をしないので無効にしてください"
puts ""
#==============================================================================
# ■ BattleManager
#==============================================================================
module BattleManager
  #--------------------------------------------------------------------------
  # ● エンカウント時の処理
  #--------------------------------------------------------------------------
  def self.on_encounter
    @preemptive = false
    @surprise = false
    case $game_variables[1]
    when 1
      @preemptive = true
    when -1
      @surprise = true
    end
  end
  #--------------------------------------------------------------------------
  # ● 逃走の処理
  #--------------------------------------------------------------------------
  def self.process_escape
    if ATB.sideview?
      text  = "サイドビューと「※機能確認用」が競合して動作がおかしくなっています"
      text += "\nスクリプトの「※機能確認用」の設定を無効にしてください"
      msgbox text
    end
    $game_message.add(sprintf(Vocab::EscapeStart, $game_party.name))
    success = $game_variables[2] == 0 ? true : false
    Sound.play_escape
    if success
      process_abort
    else
      @escape_ratio += 0.1
      $game_message.add('\.' + Vocab::EscapeFailure)
      $game_party.clear_actions
    end
    wait_for_message
    return success
  end
end
end
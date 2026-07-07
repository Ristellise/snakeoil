
=begin

ATB1.66 最新版チェック

このスクリプトは、ＡＴＢ関連スクリプトの一番下に入れてください。

=end


module ATB
  
  # ゲーム開始時に、各スクリプトが最新版かチェックしてコンソールに表示するか
  # trueなら表示する falseなら表示しない
  NEW_CHECK = true
  
end



module ATB_NEW_CHECK
  
  def self.ver_check_symbol(symbol, version)
    return ($cwinter_script_atb_version[symbol] == version)
  end
  
  def self.ver_check_result_show_true(version, name)
    puts sprintf("最新版です：　%.2f　%s", version, name)
  end
  def self.ver_check_result_show_false(version, name)
    text  = "☆最新版ではありません：　" + name + "\n"
    text += sprintf("　最新verは%.2fです　更新してください", version)
    puts text
    msgbox "ＡＴＢ最新版チェック\n" + text
  end
  def self.ver_check_result_show_error(version, name)
    text  = "★最新版チェックスクリプトが最新版ではありません" + "\n"
    text += sprintf("　最新verは%.2f以上です　更新してください", version)
    puts text
    msgbox "ＡＴＢ最新版チェック\n" + text
  end
  
  def self.ver_check_symbol_show(symbol, version, name)
    if    $cwinter_script_atb_version[symbol] == version
      ver_check_result_show_true(version, name)
    elsif $cwinter_script_atb_version[symbol]  < version
      ver_check_result_show_false(version, name)
    elsif $cwinter_script_atb_version[symbol]  > version
      ver_check_result_show_error($cwinter_script_atb_version[symbol], name)
    end
  end
  
  
  def self.ver_check_start
    p "ＡＴＢ最新版チェックを開始します"
    puts ""
    p "ＡＴＢ本体スクリプト"
    ver_check_atb_default
    puts ""
    p "ＡＴＢ戦闘システム"
    ver_check_atb_xp
    ver_check_atb_sv
    puts ""
  end
  
  def self.ver_check_atb_default
    puts("確認省略： ATB1.61　※ＡＴＢ　メイン設定")
    ver_check_symbol_show(:Scene_Battle,                1.65, "Scene_Battle")
    ver_check_symbol_show(:state_turn_frame,            1.62, "ステート　ターンフレーム")
    ver_check_symbol_show(:Game_Battler1,               1.62, "Game_Battler")
    ver_check_symbol_show(:Game_Battler2_frame_update,  1.60, "Game_Battler フレーム更新")
    ver_check_symbol_show(:Game_Battler3_chant,         1.60, "Game_Battler 詠唱")
    ver_check_symbol_show(:ap_control_state,            1.60, "※ＡＰ増減ステート　設定")
    ver_check_symbol_show(:atb_window_setting,          1.64, "※ＡＴＢ　ウインドウ設定")
    puts("確認省略： ATB1.50　※ゲージ色設定　新")
    puts("確認省略： ver1.05　戦闘コマンドカスタム1.05")
    ver_check_symbol_show(:status_window,               1.64, "ステータスウインドウ")
    ver_check_symbol_show(:enemy_gauge,                 1.61, "敵ＡＰゲージ描画")
  end
  
  def self.ver_check_atb_xp
    if ATB.xp_style?
      puts "・外部スクリプト「XPスタイルバトル」が導入されています"
      if ATB.xp_style_default?
        ver_check_symbol_show(:ATB_XP_DE, 1.60, "ATB_XP_DE デフォルト対応")
      else
        puts "・外部スクリプト「リフォーム　バトルステータス」が導入されています"
        ver_check_symbol_show(:ATB_XP_RE, 1.60, "ATB_XP_RE リフォーム対応")
      end
    end
  end
  
  def self.ver_check_atb_sv
    if ATB.sideview?
      puts "・外部スクリプト「サイドビューAce」が導入されています"
      ver_check_symbol_show(:ATB_SV, 1.61, "ATB SideView対応")
    end
  end
  
  def self.ver_check_atb_ex
    # SVコマンド位置変更
    # 画面上部にスキル名表示
    # バトルボイス
    # 戦闘中パーティ編成
    # ＡＰゲージ表示修正
  end
  
  self.ver_check_start if $TEST and ATB::NEW_CHECK
end
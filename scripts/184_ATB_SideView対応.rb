ATB.ver(:ATB_SV, 1.61)

#==============================================================================
# ■ Spriteset_Battle
#==============================================================================
class Spriteset_Battle
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_accessor :effect_sprites
end
#==============================================================================
# ■ Scene_Battle
#==============================================================================
class Scene_Battle < Scene_Base
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_accessor :spriteset
  #--------------------------------------------------------------------------
  # ○ ウェイト
  #--------------------------------------------------------------------------
  def log_wait(time = @log_window.message_speed)
    return if !N03::BATTLE_LOG
    wait(time)
  end
  #--------------------------------------------------------------------------
  # ○ ウェイトとクリア
  #--------------------------------------------------------------------------
  def log_wait_and_clear(time = @log_window.message_speed)
    return if !N03::BATTLE_LOG
    wait(time)
    @log_window.clear
  end
  #--------------------------------------------------------------------------
  # ○ ウェイトとクリア
  #    サイドビューでは Window_BattleLog の wait_and_clear が再定義されるので
  #    サイドビューに対応しやすいように同じ処理のメソッドを作ってそれを使う
  #--------------------------------------------------------------------------
  def original_log_wait_and_clear(time = @log_window.message_speed)
    return if !N03::BATTLE_LOG
    wait(time * 2) if @log_window.line_number > 0
    @log_window.clear
  end
  #--------------------------------------------------------------------------
  # ● ターン開始
  #--------------------------------------------------------------------------
  def turn_start
    @party_command_window.close
    @actor_command_window.close
    @status_window.unselect
    @subject =  nil
    @chant_battler = BattleManager.input_battler
    if @chant_battler and @chant_battler.current_action and 
       @chant_battler.current_action.item and
       @chant_battler.current_action.item.chant
      
      object = @chant_battler.current_action.item
      @chant_battler.set_chant(object)
      
      abs_wait_short unless @chant_battler.enemy?
      N03.camera(nil, N03::BATTLE_CAMERA["ターン開始後"].dup)
      @chant_battler.sprite_effect_type = :whiten
      display_chant_message(object)
      play_chant_sideview
      N03.camera(nil, N03::BATTLE_CAMERA["ターン開始前"].dup)
      
      @log_window.display_affected_status(@chant_battler, nil)
      log_wait if @chant_battler.result.status_affected?
      chant_display_end_item
      @chant_battler.actions.clear
      
      @chant_battler = nil
      BattleManager.turn_start
      return
    end
    @chant_battler = nil
    BattleManager.turn_start
    N03.camera(nil, N03::BATTLE_CAMERA["ターン開始後"].dup) unless @escaped
  end
  #--------------------------------------------------------------------------
  # ● ターン終了
  #--------------------------------------------------------------------------
  def turn_end
    all_battle_members.each do |battler|
      battler.on_turn_end
      refresh_status
      @log_window.display_auto_affected_status(battler)
      @log_window.wait_and_clear
    end
    BattleManager.turn_end
    process_event
    for member in $game_troop.members + $game_party.members
      N03.set_damage(member, member.sv.result_damage[0],member.sv.result_damage[1])
      member.sv.result_damage = [0,0]
      @spriteset.set_damage_pop(member) if member.result.hp_damage != 0 or member.result.mp_damage != 0
    end
    set_camera_wait(N03::TURN_END_WAIT)
    N03.camera(nil, N03::BATTLE_CAMERA["ターン開始前"].dup)
    @log_window.clear
    start_party_command_selection
  end
  #--------------------------------------------------------------------------
  # ● 詠唱開始サイドビューアクション実行
  #--------------------------------------------------------------------------
  def play_chant_sideview
    targets = [@chant_battler]
    @chant_battler.sv.set_target(targets)
    item = @chant_battler.chant_object
    return if item.chant_action == nil
    @chant_battler.sv.start_action(item.chant_action)
    # 以下の部分は、よく分からないので丸々コピペしてきたものです。
    # 　「Sideview」 3744～3766行目
    # なので、適切でない処理が入っているかもしれません。
    @chant_battler.sv.unshift_action(@subject.sv.flash_action) if @chant_battler.flash_flg
    @chant_battler.sv.active = true
    @chant_battler.sv.command_action = false
    loop do
      update_basic
      data = @chant_battler.sv.play_data
      @targets = N03.s_targets(@chant_battler) if data[0] == "second_targets_set"
      N03.targets_set(@chant_battler)          if data[0] == "targets_set"
      @immortal = N03.immortaling        if data[0] == "no_collapse" && !N03.dead_attack?(@chant_battler, item)
      @immortal = N03.unimmortaling      if data[0] == "collapse"
      next set_move_anime(item)          if @chant_battler.sv.m_a_data != []
      break N03.derived_skill(@subject)  if @chant_battler.sv.derivation_skill_id != 0
      break                              if @chant_battler.sv.action_end or @chant_battler.hidden?
    end
    @immortal = N03.unimmortaling        if @immortal
  end
end
#==============================================================================
# ■ Game_Battler
#==============================================================================
class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● ターン終了処理
  #--------------------------------------------------------------------------
  alias :atb_on_turn_end_game_battler_n03 :on_turn_end
  def on_turn_end
    atb_on_turn_end_game_battler_n03
    @sv.add_state = []
    @sv.result_damage = [@result.hp_damage, @result.mp_damage]
  end
  #--------------------------------------------------------------------------
  # ● 再生結果を表示　サイドビューのポップアップ
  #--------------------------------------------------------------------------
  def display_state_regenerate_sv_pop(hp_change, mp_change, tp_change, mode)
    case mode
    when 0; show_setting = ATB::REGENERATE_SHOW_NORMAL
    when 1; show_setting = ATB::REGENERATE_SHOW_FRAME
    end
    flag = false
    @result.clear_damage_values
    for i in [3, 2, 1]
      case i
      when 1
        if N03::DAMAGE_POP and
           ((hp_change > 0 and show_setting[0]) or (hp_change < 0 and show_setting[1]))
          @result.hp_damage = -hp_change
          SceneManager.scene.spriteset.effect_sprites.set_damage_pop(self)
          flag = true
        end
      when 2
        if N03::DAMAGE_POP and
           ((mp_change > 0 and show_setting[2]) or (mp_change < 0 and show_setting[3]))
          @result.mp_damage = -mp_change
          SceneManager.scene.spriteset.effect_sprites.set_damage_pop(self)
          flag = true
        end
      when 3
        if N03::DAMAGE_POP and
           ((tp_change > 0 and show_setting[4]) or (tp_change < 0 and show_setting[5]))
          @result.tp_damage = -tp_change
          SceneManager.scene.spriteset.effect_sprites.set_damage_pop(self)
          flag = true
        end
      end
      @result.clear_damage_values
    end
    if flag and !N03::BATTLE_LOG
      SceneManager.scene.wait(ATB_SV::REGENERATE_POP_WAIT[mode])
      return true
    end
    return false
  end
end
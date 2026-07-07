#==============================================================================
# ■ SideView_VoiceManager Ver1.02
#------------------------------------------------------------------------------
# 　RPG探検隊のデフォルトサイドビューバトルに
#   アクター側のみボイスを適用します。
#==============================================================================
module SVM
  # ボイスの音量
  VC_VOL = 100
  
  # ボイスのピッチ
  VC_PIT = 100
  
  # 喋らせるアクターの番号
  ON_VOICE_ACTOR = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
  
  # 喋らせるエネミーの番号
  ON_VOICE_ENEMY = [4,5,6,7,11,12,13,14,15,16,17,18,19,25,26,27,28,31,37,38,42,43,44]
    
  # ロケーションディレクトリ / 呼び出すボイスフォルダの場所
  # 規定値：ゲームフォルダ→Audio→Voice(フォルダ)
  LOCATION_DIR = "Audio/Voice/"
  
  # ロケーションボイスディレクトリ / 呼び出すボイスデータのある場所
  # 0の次にデータベース番号が自動生成されます。
  # 特に特別用意したい物がない場合は、このままの規定値をオススメします
  # 規定値：ゲームフォルダ→Audio→Voice→actor0x(フォルダ)
  LOCATION_DIR_VOICE = ["actor0", "enemy0"]
  
  # 多段攻撃時に対応 / 不要なら[]にする
  # 多段攻撃に派生が組み込まれているスキルの番号を入力
  MLT_AT_SKILL_ID = []
  
  # 通常攻撃ボイス適用 / 不要なら[]にする
  # 通常攻撃を適用したいスキルの番号を入力
  AT_VC_ON_SKILL_ID = []
  
  # コマンド入力ボイスを使用 する(true) / しない(false)
  ON_COMMAND_VC = true
  
  # コマンドボイスデータのワード
  COM_WORD = "turn"
  
  # 通常攻撃ボイスデータのワード
  AT_WORD = "attack"
  
  # 反撃ボイスデータのワード
  CT_WORD = "counter"
  
  # スキルボイスデータのワード（汎用スキル）
  SK_WORD = "skill"
  
  # 指定スキルボイスデータのワード
  SSK_WORD = "spsk"
  
  # 指定ボイス読み込みスキル番号
  # SSK_WORDの語尾にスキル番号を書いたファイルをフォルダへ入れて下さい
  # 例：spsk26
  DESIGN_ID = [0, 26, 27]
   
  # アイテムボイスデータのワード
  IT_WORD = "item"
  
  # ガードボイスデータのワード
  GD_WORD = "guard"
  
  # ダメージを受けたボイスデータのワード
  DMG_WORD = "damage"
  
  # 瀕死でダメージを受けた(MAXHP1/4以下)ボイスデータのワード
  DYG_WORD = "dying"
  
  # 戦闘不能ボイスデータのワード
  DED_WORD = "dead"
  
  # 回復を受けたボイスデータのワード
  REC_WORD = "recovery"
  
  # 攻撃にミスしたボイスデータのワード
  MIS_WORD = "miss"
  
  # 攻撃を回避したボイスデータのワード
  EVA_WORD = "eva"
  
  # クリティカルボイスデータのワード
  CRI_WORD = "critical"
  
  # 戦闘開始時ボイスデータのワード
  ST_WORD = "in_battle"
  
  # 戦闘終了時ボイスデータのワード
  ED_WORD = "end_battle"
  
  # 逃走成功時ボイスデータのワード
  ESS_WORD = "escape_sus"
  
  # 逃走失敗時ボイスデータのワード
  FAI_WORD = "escape_fai"
  
  # カットイン時ボイスデータのワード
  CUT_WORD = "cut"
  
  # カットインボイス抽出アクション設定ワード
  # サイドビューアクション設定でこのワードを含むアクション項目を
  # 設定しておくことで上記のカットインボイスを
  # カットイン直後に演出させることなどが可能になります。
  CUT_WORD2 ="Cut"
  #--------------------------------------------------------------------------
  # ● ユーザーカスタムはここまで / 以下実行スクリプト
  #--------------------------------------------------------------------------
  # ● 公開インスタンス
  #--------------------------------------------------------------------------
  def self.last_index
    return @last_index
  end
  #--------------------------------------------------------------------------
  # ● 音声有無
  #--------------------------------------------------------------------------
  def self.ok_voice?(ok)
    if defined?($game_system.ok_voice)
      $game_system.ok_voice = ok
    end
  end
  #--------------------------------------------------------------------------
  # ● 戦闘開始 / 終了再生
  #--------------------------------------------------------------------------
  def self.subject_start_end(judge)
    size = $game_party.battle_members.size
    @states = []
    for i in 0...size
      @states[i] = []
    end
    @states_enemy = []
    for i in 0...$game_troop.members.size
      @states_enemy[i] = []
    end
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    case judge
    when 0 # 戦闘開始
      @last_index = 0
      loop do
        index = rand(size)
        unless $game_party.battle_members[index].dead?
          @subject = $game_party.battle_members[index]
          @last_id = @subject.id
          break
        end
      end
      start_voice
    when 1 # 戦闘終了
      @subject = $game_party.battle_members[@last_index]
      end_voice if $game_troop.all_dead?
    end
    @subject = nil
  end
  #--------------------------------------------------------------------------
  # ● 逃走成功 / 失敗再生
  #--------------------------------------------------------------------------
  def self.escape(judge)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    size = $game_party.battle_members.size
    loop do
      index = rand(size)
      unless $game_party.battle_members[index].dead?
        @subject = $game_party.battle_members[index]
        break
      end
    end
    case judge
    when 0 # 成功
      ess_voice
    when 1 # 失敗
      esf_voice
    end
    @subject = nil
  end
  #--------------------------------------------------------------------------
  # ● 開始音声
  #--------------------------------------------------------------------------
  def self.start_voice
    pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{@subject.id}/"
    return unless ON_VOICE_ACTOR.include?(@subject.id)
    return unless voice_directory?(pass)
    voice_ary = Dir.entries("./#{pass}")
    voice = []
    (0...voice_ary.size).each do |i|
      data = voice_ary[i]
      voice.push(data) if data[/#{ST_WORD}/]
    end
    return if voice.empty?
    pass += voice[rand(voice.size)]
    return unless voice_file?(pass)
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● 終了音声
  #--------------------------------------------------------------------------
  def self.end_voice
    pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{@last_id}/"
    return unless ON_VOICE_ACTOR.include?(@last_id)
    return unless voice_directory?(pass)
    voice_ary = Dir.entries("./#{pass}")
    voice = []
    (0...voice_ary.size).each do |i|
      data = voice_ary[i]
      voice.push(data) if data[/#{ED_WORD}/]
    end
    return if voice.empty?
    pass += voice[rand(voice.size)]
    return unless voice_file?(pass)
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● 逃走成功音声
  #--------------------------------------------------------------------------
  def self.ess_voice
    pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{@subject.id}/"
    return unless ON_VOICE_ACTOR.include?(@subject.id)
    return unless voice_directory?(pass)
    voice_ary = Dir.entries("./#{pass}")
    voice = []
    (0...voice_ary.size).each do |i|
      data = voice_ary[i]
      voice.push(data) if data[/#{ESS_WORD}/]
    end
    return if voice.empty?
    pass += voice[rand(voice.size)]
    return unless voice_file?(pass)
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● 逃走失敗音声
  #--------------------------------------------------------------------------
  def self.esf_voice
    pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{@subject.id}/"
    return unless ON_VOICE_ACTOR.include?(@subject.id)
    return unless voice_directory?(pass)
    voice_ary = Dir.entries("./#{pass}")
    voice = []
    (0...voice_ary.size).each do |i|
      data = voice_ary[i]
      voice.push(data) if data[/#{FAI_WORD}/]
    end
    return if voice.empty?
    pass += voice[rand(voice.size)]
    return unless voice_file?(pass)
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● カットイン音声 / アクター ＆ エネミー
  #--------------------------------------------------------------------------
  def self.cut_voice(subject)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    if subject.is_a?(Game_Actor)
      pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{subject.id}/"
    else
      pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{subject.id}/"
    end
    return unless voice_directory?(pass)
    voice_ary = Dir.entries("./#{pass}")
    voice = []
    (0...voice_ary.size).each do |i|
      data = voice_ary[i]
      voice.push(data) if data[/#{CUT_WORD}/]
    end
    return if voice.empty?
    pass += voice[rand(voice.size)]
    return unless voice_file?(pass)
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● コマンド音声
  #--------------------------------------------------------------------------
  def self.subject_trun
    return unless ON_COMMAND_VC
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{BattleManager.actor.id}/"
    return unless voice_directory?(pass)
    @last_id = BattleManager.actor.id
    voice_ary = Dir.entries("./#{pass}")
    voice = []
    (0...voice_ary.size).each do |i|
      data = voice_ary[i]
      voice.push(data) if data[/#{COM_WORD}/]
    end
    return if voice.empty?
    pass += voice[rand(voice.size)]
    return unless voice_file?(pass)
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● 通常攻撃
  #--------------------------------------------------------------------------
  def self.attack(battler, targets)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    return if battler.current_action.nil?
    item = battler.current_action.item
    return if item.nil?
    if !MLT_AT_SKILL_ID.include?(item.id) && item.is_a?(RPG::Skill) && 
       item.repeats == 1 && !AT_VC_ON_SKILL_ID.include?(item.id)
      return unless battler.current_action.attack?
    end
    return if item.is_a?(RPG::Item)
    if battler.is_a?(Game_Actor)
      @last_index = battler.index
      @last_id = battler.id
      # アクターの場合
      if ON_VOICE_ACTOR.include?(battler.id)
        for target in targets
          if (target.result.hp_damage > 0 ||
              target.result.mp_damage > 0 ||
              target.result.tp_damage > 0) && !target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{AT_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif (target.result.hp_damage > 0 ||
                 target.result.mp_damage > 0 ||
                 target.result.tp_damage > 0) && target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{CRI_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif target.result.evaded || target.result.missed
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{MIS_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
        end
      end
    else
      # エネミーの場合
      if ON_VOICE_ENEMY.include?(battler.id)
        for target in targets
          if (target.result.hp_damage > 0 ||
              target.result.mp_damage > 0 ||
              target.result.tp_damage > 0) && !target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{AT_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif (target.result.hp_damage > 0 ||
                 target.result.mp_damage > 0 ||
                 target.result.tp_damage > 0) && target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{CRI_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif target.result.evaded || target.result.missed
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{MIS_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
        end
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● 反撃
  #--------------------------------------------------------------------------
  def self.counter(battler, targets, on_counter = nil)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    if battler.is_a?(Game_Actor)
      @last_index = battler.index
      # アクターの場合
      if ON_VOICE_ACTOR.include?(battler.id)
        @last_id = battler.id
        for target in [targets]
          if (target.result.hp_damage > 0 ||
              target.result.mp_damage > 0 ||
              target.result.tp_damage > 0) && !target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{CT_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif (target.result.hp_damage > 0 ||
                 target.result.mp_damage > 0 ||
                 target.result.tp_damage > 0) && target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{CRI_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif target.result.evaded || target.result.missed
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{MIS_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
        end
      end
    else
      # エネミーの場合
      if ON_VOICE_ENEMY.include?(battler.id)
        for target in [targets]
          if (target.result.hp_damage > 0 ||
              target.result.mp_damage > 0 ||
              target.result.tp_damage > 0) && !target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{CT_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif (target.result.hp_damage > 0 ||
                 target.result.mp_damage > 0 ||
                 target.result.tp_damage > 0) && target.result.critical
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{CRI_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          elsif target.result.evaded || target.result.missed
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{MIS_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
        end
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● スキル / ガード
  #--------------------------------------------------------------------------
  def self.skill(battler)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    return if battler.current_action.nil?
    return if battler.current_action.attack?
    item = battler.current_action.item
    return unless item.is_a?(RPG::Skill)
    if battler.guard_skill_id == item.id
      if battler.is_a?(Game_Actor)
        @last_index = battler.index
        @last_id = battler.id
        # アクターの場合
        if ON_VOICE_ACTOR.include?(battler.id)
          pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
          return unless voice_directory?(pass)
          voice_ary = Dir.entries("./#{pass}")
          voice = []
          (0...voice_ary.size).each do |i|
            data = voice_ary[i]
            voice.push(data) if data[/#{GD_WORD}/]
          end
          return if voice.empty?
          pass += voice[rand(voice.size)]
          return unless voice_file?(pass)
          Audio.se_play(pass, VC_VOL, VC_PIT)
        end
      else
        # エネミーの場合
        if ON_VOICE_ENEMY.include?(battler.id)
          pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
          return unless voice_directory?(pass)
          voice_ary = Dir.entries("./#{pass}")
          voice = []
          (0...voice_ary.size).each do |i|
            data = voice_ary[i]
            voice.push(data) if data[/#{GD_WORD}/]
          end
          return if voice.empty?
          pass += voice[rand(voice.size)]
          return unless voice_file?(pass)
          Audio.se_play(pass, VC_VOL, VC_PIT)
        end
      end
      return
    end
    # 指定されているスキルが読み込まれた場合
    if DESIGN_ID.include?(item.id)
      if battler.is_a?(Game_Actor)
        @last_index = battler.index
        @last_id = battler.id
        # アクターの場合
        if ON_VOICE_ACTOR.include?(battler.id)
          pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
          return unless voice_directory?(pass)
          voice_ary = Dir.entries("./#{pass}")
          voice = []
          (0...voice_ary.size).each do |i|
            data = voice_ary[i]
            voice.push(data) if data.match(/#{SSK_WORD + item.id.to_s}/)
          end
          return if voice.empty?
          pass += voice[rand(voice.size)]
          return unless voice_file?(pass)
          Audio.se_play(pass, VC_VOL, VC_PIT)
        end
        return
      else
        # エネミーの場合
        if ON_VOICE_ENEMY.include?(battler.id)
          pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
          return unless voice_directory?(pass)
          voice_ary = Dir.entries("./#{pass}")
          voice = []
          (0...voice_ary.size).each do |i|
            data = voice_ary[i]
            voice.push(data) if data.match(/#{SSK_WORD + item.id.to_s}/)
          end
          return if voice.empty?
          pass += voice[rand(voice.size)]
          return unless voice_file?(pass)
          Audio.se_play(pass, VC_VOL, VC_PIT)
        end
        return
      end
    end
    # 回復の場合
    if item.damage.recover?
      return
    end
    return if item.damage.none?
    if battler.is_a?(Game_Actor)
      # アクターの場合
      if ON_VOICE_ACTOR.include?(battler.id)
        @last_index = battler.index
        @last_id = battler.id
        pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
        return unless voice_directory?(pass)
        voice_ary = Dir.entries("./#{pass}")
        voice = []
        (0...voice_ary.size).each do |i|
          data = voice_ary[i]
          voice.push(data) if data[/#{SK_WORD}/]
        end
        return if voice.empty?
        pass += voice[rand(voice.size)]
        return unless voice_file?(pass)
        Audio.se_play(pass, VC_VOL, VC_PIT)
      end
    else
      # エネミーの場合
      if ON_VOICE_ENEMY.include?(battler.id)
        @last_index = battler.index
        pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{battler.id}/"
        return unless voice_directory?(pass)
        voice_ary = Dir.entries("./#{pass}")
        voice = []
        (0...voice_ary.size).each do |i|
          data = voice_ary[i]
          voice.push(data) if data[/#{SK_WORD}/]
        end
        return if voice.empty?
        pass += voice[rand(voice.size)]
        return unless voice_file?(pass)
        Audio.se_play(pass, VC_VOL, VC_PIT)
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● アイテム
  #--------------------------------------------------------------------------
  def self.item(battler)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    return if battler.current_action.attack?
    item = battler.current_action.item
    return unless item.is_a?(RPG::Item)
    if battler.is_a?(Game_Actor)
      @last_index = battler.index
      @last_id = battler.id
      # アクターの場合
      if ON_VOICE_ACTOR.include?(battler.id)
        pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{battler.id}/"
        return unless voice_directory?(pass)
        voice_ary = Dir.entries("./#{pass}")
        voice = []
        (0...voice_ary.size).each do |i|
          data = voice_ary[i]
          voice.push(data) if data[/#{IT_WORD}/]
        end
        return if voice.empty?
        pass += voice[rand(voice.size)]
        return unless voice_file?(pass)
      end
    end
    Audio.se_play(pass, VC_VOL, VC_PIT)
  end
  #--------------------------------------------------------------------------
  # ● ダメージを受ける
  #--------------------------------------------------------------------------
  def self.damage(targets, battler, on_counter)
    if defined?($game_system.ok_voice)
      return unless $game_system.ok_voice
    end
    if on_counter
      for target in targets
        # アクターの場合
        if ON_VOICE_ACTOR.include?(target.id)
          pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
          return unless voice_directory?(pass)
          voice_ary = Dir.entries("./#{pass}")
          voice = []
          (0...voice_ary.size).each do |i|
            data = voice_ary[i]
            voice.push(data) if data[/#{EVA_WORD}/]
          end
          return if voice.empty?
          pass += voice[rand(voice.size)]
          return unless voice_file?(pass)
          Audio.se_play(pass, VC_VOL, VC_PIT)
        end
        @states[target.index] = target.result.added_states.dup
      end
      return 
    end
    for target in targets
      if target.is_a?(Game_Actor)
        return if target.id == battler.id && battler.is_a?(Game_Actor)
        if target.result.hp_damage < 0 && target.id != battler.id
          if target.is_a?(Game_Actor)
            # アクターの場合
            if ON_VOICE_ACTOR.include?(target.id)
              pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
              return unless voice_directory?(pass)
              voice_ary = Dir.entries("./#{pass}")
              voice = []
              (0...voice_ary.size).each do |i|
                data = voice_ary[i]
                voice.push(data) if data[/#{REC_WORD}/]
              end
              return if voice.empty?
              pass += voice[rand(voice.size)]
              return unless voice_file?(pass)
              Audio.se_play(pass, VC_VOL, VC_PIT)
              return
            end
          end
        end
        item = battler.current_action.item if !battler.current_action.nil?
        if item.is_a?(RPG::Item)
          if item.for_dead_friend?
            if target.is_a?(Game_Actor)
              # アクターの場合
              if ON_VOICE_ACTOR.include?(target.id)
                pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
                return unless voice_directory?(pass)
                voice_ary = Dir.entries("./#{pass}")
                voice = []
                (0...voice_ary.size).each do |i|
                  data = voice_ary[i]
                  voice.push(data) if data[/#{REC_WORD}/]
                end
                return if voice.empty?
                pass += voice[rand(voice.size)]
                return unless voice_file?(pass)
                Audio.se_play(pass, VC_VOL, VC_PIT)
                return
              end
            end
          end
        end
        if target.dead?
          # アクターの場合
          if ON_VOICE_ACTOR.include?(target.id)
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{DED_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
          return
        end
        if target.dying? && target.result.hp_damage > 0
          # アクターの場合
          if ON_VOICE_ACTOR.include?(target.id)
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{DYG_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
          @states[target.index] = target.result.added_states.dup
        elsif target.result.hp_damage > 0 || 
             (@states[target.index] != target.result.added_states && !battler.is_a?(Game_Actor))
          # アクターの場合
          if ON_VOICE_ACTOR.include?(target.id)
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{DMG_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
          @states[target.index] = target.result.added_states.dup
        elsif target.result.evaded || battler.result.missed || target.result.missed ||
              target.result.hp_damage == 0 ||
              target.result.mp_damage == 0 ||
              target.result.tp_damage == 0
          if target.is_a?(Game_Actor)
            return if battler.is_a?(Game_Actor)
            # アクターの場合
            if ON_VOICE_ACTOR.include?(target.id)
              pass = LOCATION_DIR + LOCATION_DIR_VOICE[0] + "#{target.id}/"
              return unless voice_directory?(pass)
              voice_ary = Dir.entries("./#{pass}")
              voice = []
              (0...voice_ary.size).each do |i|
                data = voice_ary[i]
                voice.push(data) if data[/#{EVA_WORD}/]
              end
              return if voice.empty?
              pass += voice[rand(voice.size)]
              return unless voice_file?(pass)
              Audio.se_play(pass, VC_VOL, VC_PIT)
            end
            @states[target.index] = target.result.added_states.dup
          end
        end
        
  # エネミーが対象の場合の処理はここから
        
      else
        # エネミーの場合
        return if target.id == battler.id && battler.is_a?(Game_Enemy)
        if target.dead?
          # エネミーの場合
          if ON_VOICE_ENEMY.include?(target.id)
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{target.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{DED_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
          return
        end
        if target.dying?
          # エネミーの場合
          if ON_VOICE_ENEMY.include?(target.id)
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{target.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{DYG_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
          @states_enemy[target.index] = target.result.added_states.dup
        elsif target.result.hp_damage > 0 || 
             (@states[target.index] != target.result.added_states && !battler.is_a?(Game_Enemy))
          # エネミーの場合
          if ON_VOICE_ENEMY.include?(target.id)
            pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{target.id}/"
            return unless voice_directory?(pass)
            voice_ary = Dir.entries("./#{pass}")
            voice = []
            (0...voice_ary.size).each do |i|
              data = voice_ary[i]
              voice.push(data) if data[/#{DMG_WORD}/]
            end
            return if voice.empty?
            pass += voice[rand(voice.size)]
            return unless voice_file?(pass)
            Audio.se_play(pass, VC_VOL, VC_PIT)
          end
          @states_enemy[target.index] = target.result.added_states.dup
        elsif target.result.hp_damage < 0 &&
              target.id != battler.id
          if target.is_a?(Game_Enemy)
            # エネミーの場合
            if ON_VOICE_ENEMY.include?(target.id)
              pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{target.id}/"
              return unless voice_directory?(pass)
              voice_ary = Dir.entries("./#{pass}")
              voice = []
              (0...voice_ary.size).each do |i|
                data = voice_ary[i]
                voice.push(data) if data[/#{REC_WORD}/]
              end
              return if voice.empty?
              pass += voice[rand(voice.size)]
              return unless voice_file?(pass)
              Audio.se_play(pass, VC_VOL, VC_PIT)
            end
          end
        elsif target.result.evaded || battler.result.missed || target.result.missed ||
              target.result.hp_damage == 0 ||
              target.result.mp_damage == 0 ||
              target.result.tp_damage == 0
          if target.is_a?(Game_Enemy)
            return if battler.is_a?(Game_Enemy)
            # エネミーの場合
            if ON_VOICE_ENEMY.include?(target.id)
              pass = LOCATION_DIR + LOCATION_DIR_VOICE[1] + "#{target.id}/"
              return unless voice_directory?(pass)
              voice_ary = Dir.entries("./#{pass}")
              voice = []
              (0...voice_ary.size).each do |i|
                data = voice_ary[i]
                voice.push(data) if data[/#{EVA_WORD}/]
              end
              return if voice.empty?
              pass += voice[rand(voice.size)]
              return unless voice_file?(pass)
              Audio.se_play(pass, VC_VOL, VC_PIT)
            end
            @states_enemy[target.index] = target.result.added_states.dup
          end
        end
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● ボイスディレクトリ判定
  #--------------------------------------------------------------------------
  def self.voice_directory?(pass)
    unless FileTest.directory?(pass)
      if $TEST
        print "[error not found dir]\n The directory could not be found.\n I interrupted the speech processing." 
        return
      end
    end
    FileTest.directory?(pass)
  end
  #--------------------------------------------------------------------------
  # ● ボイスファイル判定
  #--------------------------------------------------------------------------
  def self.voice_file?(pass)
    unless FileTest.exist?(pass)
      if $TEST
        print "[error not found file]\n There is no data.\n I can not proceed."
        return
      end
    end
    FileTest.exist?(pass)
  end
end
#==============================================================================
# ■ Sideview Ver100
#------------------------------------------------------------------------------
# 　サイドビューバトラーを管理するクラスです。
#==============================================================================
class SideView
  #--------------------------------------------------------------------------
  # ● BGM/BGS/SE演奏
  #--------------------------------------------------------------------------
  def sound
    pitch = @action_data[2] 
    vol   = @action_data[3]
    name  = @action_data[4] 
    case @action_data[1]
    when "se"
      if name[/#{SVM::CUT_WORD2}/]
        SVM.cut_voice(@battler)
      else
        Audio.se_play("Audio/SE/" + name, vol, pitch)
      end
    when "bgm"
      # 名前指定のない場合、現在のBGMを変えないように
      name = RPG::BGM.last.name if @action_data[4] == ""
      Audio.bgm_play("Audio/BGM/" + name, vol, pitch)
    when "bgs"
      name = RPG::BGS.last.name if @action_data[4] == ""
      Audio.bgs_play("Audio/BGS/" + name, vol, pitch)
    end
  end
end
#==============================================================================
# ■ BattleManager
#------------------------------------------------------------------------------
# 　戦闘の進行を管理するモジュールです。
#==============================================================================
module BattleManager
  #--------------------------------------------------------------------------
  # ● 逃走の処理 / 再定義
  #--------------------------------------------------------------------------
  def self.process_escape
    $game_message.add(sprintf(Vocab::EscapeStart, $game_party.name))
    success = @preemptive ? true : (rand < @escape_ratio)
    Sound.play_escape
    if success
      SVM.escape(0)
      process_abort
      for member in $game_party.members do member.sv.start_action(member.sv.escape) if member.movable? end
    else
      SVM.escape(1)
      @escape_ratio += 0.1
      $game_message.add('\.' + Vocab::EscapeFailure)
      $game_party.clear_actions
      for member in $game_party.members do member.sv.start_action(member.sv.escape_ng) if member.movable? end
      end
      wait_for_message
    return success
  end
end

#==============================================================================
# ■ Game_BattlerBase
#    バトルキャラ全般に瀕死判定を追加します。
#==============================================================================

class Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 瀕死判定 / 追加定義
  #--------------------------------------------------------------------------
  def dying?
    self.hp < self.mhp / 4
  end
end

#==============================================================================
# ■ Scene_Battle
#------------------------------------------------------------------------------
# 　バトル画面の処理を行うクラスです。
#==============================================================================
class Scene_Battle < Scene_Base
  #--------------------------------------------------------------------------
  # ● 終了処理
  #--------------------------------------------------------------------------
  def terminate
    super
    dispose_spriteset
    @info_viewport.dispose
    RPG::ME.stop
    Audio.se_stop
  end
  #--------------------------------------------------------------------------
  # ● 戦闘開始 / 再定義
  #--------------------------------------------------------------------------
  def battle_start
    SVM.subject_start_end(0)
    BattleManager.battle_start
    process_event
    start_party_command_selection
  end
  #--------------------------------------------------------------------------
  # ● 戦闘行動終了時の処理 / 再定義
  #--------------------------------------------------------------------------
  def process_action_end
    SVM.subject_start_end(1)
    @subject.on_action_end
    refresh_status
    @log_window.display_auto_affected_status(@subject)
    @log_window.wait_and_clear
    @log_window.display_current_state(@subject)
    @log_window.wait_and_clear
    BattleManager.judge_win_loss
  end
  #--------------------------------------------------------------------------
  # ● ターン開始
  #--------------------------------------------------------------------------
  alias :svm_battle_n03 :turn_start_scene_battle_n03
  def turn_start_scene_battle_n03
    svm_battle_n03
  end
  #--------------------------------------------------------------------------
  # ● ターン終了
  #--------------------------------------------------------------------------
  alias :svm_end_scene_battle_n03 :turn_end_scene_battle_n03
  def turn_end_scene_battle_n03
    svm_end_scene_battle_n03
    @counter = nil
    @on_skill = nil
    @repeats = nil
  end
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの発動 / 再定義
  #--------------------------------------------------------------------------
  def invoke_item(target, item)
    if rand < target.item_cnt(@subject, item)
      @counter = true
      invoke_counter_attack(target, item)
    elsif rand < target.item_mrf(@subject, item)
      invoke_magic_reflection(target, item)
    else
      apply_item_effects(apply_substitute(target, item), item)
    end
    @subject.last_target_index = target.index
  end
  #--------------------------------------------------------------------------
  # ● スキル／アイテムの使用 ★再定義
  #--------------------------------------------------------------------------
  alias :svm_use_item :use_item
  def use_item
    SVM.skill(@subject)
    SVM.item(@subject)
    svm_use_item
  end
  #--------------------------------------------------------------------------
  # ● 反撃
  #--------------------------------------------------------------------------
  def set_counter_attack
    pre_subject = @subject
    @counter2 = true
    for attacker in @counter_attacker
      @subject = attacker
      item = $data_skills[attacker.sv.counter_skill_id]
      play_sideview([pre_subject], item)
      SVM.counter(@subject, pre_subject)
    end
    # 同一カウンター者を考慮してカウンターIDの初期化はアクション後に実行
    for attacker in @counter_attacker do attacker.sv.counter_id = 0 end
    @subject = pre_subject
    @counter_attacker = nil
    @counter = nil
    @counter2 = nil
  end
  #--------------------------------------------------------------------------
  # ● 魔法反射
  #--------------------------------------------------------------------------
  def set_reflection(item)
    @log_window.back_to(1)
    @counter2 = true
    for data in @reflection_data
      @subject.sv.damage_action(@subject, item)
      N03.set_damage_anime_data([@subject], @subject, data)
      apply_item_effects(@subject, item)
      @spriteset.set_damage_pop(@subject)
    end
    set_camera_wait(N03.get_anime_time(@reflection_data[0][0]))
    @reflection_data = nil
    @counter = nil
    @counter2 = nil
  end
  #--------------------------------------------------------------------------
  # ● ダメージの実行
  #--------------------------------------------------------------------------
  alias :svm_damage :set_damage
  def set_damage(item)
    svm_damage(item)
    SVM.attack(@subject, @targets)
    return if @counter2
    if @on_skill
      @repeats -= 1
      SVM.skill(@subject) if @repeats != 0
    end
    for target in @targets
      SVM.damage([target], @subject, @counter)
    end
  end
end
#==============================================================================
# ★ RGSS3_村人のつぶやき Ver0.13a
#==============================================================================
=begin

作者：tomoaky
webサイト：ひきも記は閉鎖しました。 (http://hikimoki.sakura.ne.jp/)

キャラクターの頭上にフキダシメッセージを表示します。

イベント名、あるいは実行内容の先頭に注釈コマンドでメッセージを設定します。
  <mrbt 少年>
    メッセージタイプを 少年 に設定します、メッセージタイプは
    自由に編集、追加することができます。
    
  イベントコマンドのスクリプトを使い、手動でメッセージを表示することもできます。
  mrbt(0, "動き理解した？")
    最初の数値でメッセージを表示するイベントを指定してください、
    0 で実行中のイベント、-1 でプレイヤー、1 以上でそのIDのイベントが対象です。
    
メッセージには以下の制御文字が利用できます、内容は文章の表示コマンドと同様です。
  \V[1] / \N[1] / \P / \C[2] / \G
  上記以外に \L で手動での改行が可能です。
  
注意事項
  イベント名と注釈コマンドの両方でメッセージタイプを指定した場合は
  注釈コマンドが優先されます。注釈コマンドでの指定がないイベントページでのみ
  イベント名による指定が有効になります。

動作に必要な画像
  Graphics/System/mrbt_window.png
  
2014.11.18  Ver0.13a
  ・トリガー『並列処理』が機能しなくなる致命的な不具合を修正

2014.11.04  Vew0.12a
  ・イベントのページ切り替えとつぶやき表示が連動しない不具合を修正
  ・別シーンからの復帰時につぶやき表示がおかしくなる不具合を修正

2013.08.27  Ver0.11a
  出現条件を満たしていないイベントがあるとエラー落ちする不具合を修正
  
2013.08.20　Ver0.1a
  公開

=end

#==============================================================================
# ■ 設定項目
#==============================================================================
module TMMRBT
  FONT_SIZE = 16                  # フォントサイズ
  BACK_OPACITY = 192              # つぶやきウィンドウの不透明度
  MESSAGE_DURATION = 240          # つぶやきの表示時間（フレーム）
  
  MIN_INTERVAL = 180              # 次のつぶやきまでの最小間隔（フレーム）
  MAX_INTERVAL = 360              # 次のつぶやきまでの最大間隔（フレーム）
  
  # メッセージタイプの設定
  # メッセージは '' で囲み、カンマで区切って必要な数だけ設定します
  DATABASE = {}
  DATABASE["少年"] = ['\V[1]わーい！', '\V[1]\C[2]動き\C[0]理解した？', '\N[1]さん！\Lこんにちは！']
  DATABASE["盗賊"] = ['げへへへ', 'ひゃっはーー！！']
  DATABASE["学生A"] = ['\V[301]','\V[302]','\V[303]','\V[304]','\V[305]','\V[306]','\V[307]','\V[308]','\V[309]','\V[310]']
  DATABASE["学生B"] = ['\V[311]','\V[312]','\V[313]','\V[314]','\V[315]','\V[316]','\V[317]','\V[318]','\V[319]','\V[320]']
  DATABASE["学生C"] = ['\V[321]','\V[322]','\V[323]','\V[324]','\V[325]','\V[326]','\V[327]','\V[328]','\V[329]','\V[330]']
  DATABASE["学生D"] = ['\V[331]','\V[332]','\V[333]','\V[334]','\V[335]','\V[336]','\V[337]','\V[338]','\V[339]','\V[340]']
  DATABASE["学生E"] = ['\V[341]','\V[342]','\V[343]','\V[344]','\V[345]','\V[346]','\V[347]','\V[348]','\V[349]','\V[350]']
  DATABASE["学生F"] = ['\V[351]','\V[352]','\V[353]','\V[354]','\V[355]','\V[356]','\V[357]','\V[358]','\V[359]','\V[360]']
  DATABASE["学生G"] = ['\V[361]','\V[362]','\V[363]','\V[364]','\V[365]','\V[366]','\V[367]','\V[368]','\V[369]','\V[370]']
  DATABASE["学生H"] = ['\V[371]','\V[372]','\V[373]','\V[374]','\V[375]','\V[376]','\V[377]','\V[378]','\V[379]','\V[380]']
  DATABASE["学生I"] = ['\V[381]','\V[382]','\V[383]','\V[384]','\V[385]','\V[386]','\V[387]','\V[388]','\V[389]','\V[390]']
  DATABASE["学生J"] = ['\V[391]','\V[392]','\V[393]','\V[394]','\V[395]','\V[396]','\V[397]','\V[398]','\V[399]','\V[400]']
  
  DATABASE["先生A"] = ['\V[401]','\V[402]','\V[403]','\V[404]','\V[405]','\V[406]','\V[407]','\V[408]','\V[409]','\V[410]']
  DATABASE["先生B"] = ['\V[411]','\V[412]','\V[413]','\V[414]','\V[415]','\V[416]','\V[417]','\V[418]','\V[419]','\V[420]']
  DATABASE["先生C"] = ['\V[421]','\V[422]','\V[423]','\V[424]','\V[425]','\V[426]','\V[427]','\V[428]','\V[429]','\V[430]']
  DATABASE["先生D"] = ['\V[431]','\V[432]','\V[433]','\V[434]','\V[435]','\V[436]','\V[437]','\V[438]','\V[439]','\V[440]']
  DATABASE["先生E"] = ['\V[441]','\V[442]','\V[443]','\V[444]','\V[445]','\V[446]','\V[447]','\V[448]','\V[449]','\V[450]']
  DATABASE["先生F"] = ['\V[451]','\V[452]','\V[453]','\V[454]','\V[455]','\V[456]','\V[457]','\V[458]','\V[459]','\V[460]']
  
  
  
end


#==============================================================================
# ■ Game_Character
#==============================================================================
class Game_Character
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_accessor :mrbt                     # つぶやきテキスト
end

#==============================================================================
# ■ Game_Event
#==============================================================================
class Game_Event
  #--------------------------------------------------------------------------
  # ● イベントページの設定をクリア
  #--------------------------------------------------------------------------
  alias tmmrbt_game_event_clear_page_settings clear_page_settings
  def clear_page_settings
    tmmrbt_game_event_clear_page_settings
    @mrbt_type = nil
    @mrbt = nil
  end
  #--------------------------------------------------------------------------
  # ● イベントページの設定をセットアップ
  #--------------------------------------------------------------------------
  alias tmmrbt_game_event_setup_page_settings setup_page_settings
  def setup_page_settings
    tmmrbt_game_event_setup_page_settings
    set_next_mrbt_count
    @mrbt_type = /<mrbt\s+(\S+?)>/i =~ @event.name ? $1 : nil
    @mrbt = nil
    if @list
      @list.each do |list|
        if list.code == 108 || list.code == 408
          @mrbt_type = $1 if /<mrbt\s+(\S+?)>/i =~ list.parameters[0]
        else
          break
        end
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● フレーム更新
  #--------------------------------------------------------------------------
  alias tmmrbt_game_event_update update
  def update
    tmmrbt_game_event_update
    update_mrbt
  end
  #--------------------------------------------------------------------------
  # ○ つぶやきの更新
  #--------------------------------------------------------------------------
  def update_mrbt
    if @mrbt_count && @mrbt_count > 0
      @mrbt_count -= 1
      if @mrbt_count == 0
        @mrbt = get_random_mrbt
        set_next_mrbt_count
      end
    end
  end
  #--------------------------------------------------------------------------
  # ○ ランダムつぶやきの内容取得
  #--------------------------------------------------------------------------
  def get_random_mrbt
    return nil unless @mrbt_type && TMMRBT::DATABASE[@mrbt_type]
    TMMRBT::DATABASE[@mrbt_type][rand(TMMRBT::DATABASE[@mrbt_type].size)].clone
  end
  #--------------------------------------------------------------------------
  # ○ ランダムつぶやきの待機時間をセット
  #--------------------------------------------------------------------------
  def set_next_mrbt_count
    n = rand([TMMRBT::MAX_INTERVAL - TMMRBT::MIN_INTERVAL, 1].max)
    @mrbt_count = TMMRBT::MIN_INTERVAL + n
  end
end

#==============================================================================
# ■ Game_Interpreter
#==============================================================================
class Game_Interpreter
  #--------------------------------------------------------------------------
  # ● 指定したIDのイベントにつぶやきを強制
  #--------------------------------------------------------------------------
  def mrbt(id, text)
    event = $game_map.interpreter.get_character(id)
    event.mrbt = text if event
  end
end

#==============================================================================
# ■ Sprite_Character
#==============================================================================
class Sprite_Character
  #--------------------------------------------------------------------------
  # ● オブジェクト初期化
  #     viewport  : ビューポート
  #     character : キャラクター (Game_Character)
  #--------------------------------------------------------------------------
  alias tmmrbt_sprite_character_initialize initialize
  def initialize(viewport, character = nil)
    @bitmap_mrbt = Cache.system("mrbt_window")
    @mrbt_duration = 0
    tmmrbt_sprite_character_initialize(viewport, character)
  end
  #--------------------------------------------------------------------------
  # ● 解放
  #--------------------------------------------------------------------------
  alias tmmrbt_sprite_character_dispose dispose
  def dispose
    dispose_mrbt
    tmmrbt_sprite_character_dispose
  end
  #--------------------------------------------------------------------------
  # ○ フキダシメッセージの解放
  #--------------------------------------------------------------------------
  def dispose_mrbt
    if @mrbt_sprite
      @mrbt_sprite.bitmap.dispose if @mrbt_sprite.bitmap
      @mrbt_sprite.dispose
      @mrbt_sprite = nil
      @mrbt_duration = 0
    end
  end
  #--------------------------------------------------------------------------
  # ● その他の更新
  #--------------------------------------------------------------------------
  alias tmmrbt_sprite_character_update_other update_other
  def update_other
    tmmrbt_sprite_character_update_other
    update_mrbt
  end
  #--------------------------------------------------------------------------
  # ○ フキダシメッセージの更新
  #--------------------------------------------------------------------------
  def update_mrbt
    if @mrbt_duration > 0
      @mrbt_duration -= 1
      if @mrbt_duration == 0
        @character.mrbt = nil
      else
        @mrbt_sprite.x = x
        @mrbt_sprite.y = y - height
        @mrbt_sprite.opacity = @mrbt_duration * 24
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● 新しいエフェクトの設定
  #--------------------------------------------------------------------------
  alias tmmrbt_sprite_character_setup_new_effect setup_new_effect
  def setup_new_effect
    tmmrbt_sprite_character_setup_new_effect
    if @mrbt != @character.mrbt
      @mrbt = @character.mrbt
      start_mrbt(@mrbt)
    end
  end
  #--------------------------------------------------------------------------
  # ○ 文字色取得
  #     n : 文字色番号 (0～31)
  #--------------------------------------------------------------------------
  def text_color(n)
    x = (n % 8) * 8
    y = 32 + (n / 8) * 8
    return @bitmap_mrbt.get_pixel(x, y)
  end
  #--------------------------------------------------------------------------
  # ○ 特殊文字の変換
  #--------------------------------------------------------------------------
  def convert_special_characters(text)
    text.gsub!(/\\/)               { "\e" }
    text.gsub!(/\e\e/)             { "\\" }
    text.gsub!(/\eV\[([0-9]+)\]/i) { $game_variables[$1.to_i] }
    text.gsub!(/\eV\[([0-9]+)\]/i) { $game_variables[$1.to_i] }
    text.gsub!(/\eN\[([0-9]+)\]/i) { actor_name($1.to_i) }
    text.gsub!(/\eP\[(\d+)\]/i)    { party_member_name($1.to_i) }
    text.gsub!(/\eG/i)             { Vocab::currency_unit }
    text.gsub!(/\eL/i)             { "\x00" }
    text.gsub!(/\eC\[([0-9]+)\]/i) { "\x01[#{$1}]" }
    text
  end
  #--------------------------------------------------------------------------
  # ○ アクター n 番の名前を取得
  #--------------------------------------------------------------------------
  def actor_name(n)
    actor = n >= 1 ? $game_actors[n] : nil
    actor ? actor.name : ""
  end
  #--------------------------------------------------------------------------
  # ○ パーティメンバー n 番の名前を取得
  #--------------------------------------------------------------------------
  def party_member_name(n)
    actor = n >= 1 ? $game_party.members[n - 1] : nil
    actor ? actor.name : ""
  end
  #--------------------------------------------------------------------------
  # ○ フキダシメッセージ表示の開始
  #--------------------------------------------------------------------------
  def start_mrbt(text)
    dispose_mrbt
    return unless text
    @mrbt_duration = TMMRBT::MESSAGE_DURATION
    text = convert_special_characters(text.clone)
    pos = {:x => 4, :y => 0, :width => 0, :line_height => TMMRBT::FONT_SIZE + 4}
    bitmap = Bitmap.new(160, 160)
    bitmap.font.size = TMMRBT::FONT_SIZE
    loop do
      c = text.slice!(/./m)         # 次の文字を取得
      case c
      when nil
        break                           # 描画すべき文字がなければ終了
      when "\x00"                       # 改行
        process_new_line(pos)
      when "\x01"                       # \C[n]  (文字色変更)
        text.sub!(/\[([0-9]+)\]/, "")
        bitmap.font.color = text_color($1.to_i)
      else
        bitmap.draw_text(pos[:x], pos[:y], 40, pos[:line_height], c)
        c_width = bitmap.text_size(c).width
        pos[:x] += c_width
        process_new_line(pos) if pos[:x] >= 140   # 右端にきていれば改行
      end
    end
    w = [pos[:x], pos[:width]].max + 4
    h = pos[:y] + (pos[:x] == 4 ? 0 : pos[:line_height])
    create_mrbt_sprite(w, h)            # フキダシウィンドウのスプライトを作成
    @mrbt_sprite.bitmap.blt(0, 0, bitmap, bitmap.rect)
    bitmap.dispose
    update_mrbt
  end
  #--------------------------------------------------------------------------
  # ○ 改行の処理
  #--------------------------------------------------------------------------
  def process_new_line(pos)
    pos[:width] = pos[:x] if pos[:width] < pos[:x]
    pos[:x] = 4
    pos[:y] += pos[:line_height]
  end
  #--------------------------------------------------------------------------
  # ○ フキダシウィンドウのスプライトを作成
  #--------------------------------------------------------------------------
  def create_mrbt_sprite(width, height)
    @mrbt_sprite = ::Sprite.new(nil)
    @mrbt_sprite.z = 10
    @mrbt_sprite.ox = width / 2
    @mrbt_sprite.oy = height + 4
    @mrbt_sprite.bitmap = Bitmap.new(width, height + 8)
    rect = Rect.new(0, 0, 8, 8)
    alpha = TMMRBT::BACK_OPACITY
    @mrbt_sprite.bitmap.blt(0, 0, @bitmap_mrbt, rect, alpha)
    rect.x += 8
    @mrbt_sprite.bitmap.blt(width - 8, 0, @bitmap_mrbt, rect, alpha)
    rect.y += 8
    @mrbt_sprite.bitmap.blt(width - 8, height - 8, @bitmap_mrbt, rect, alpha)
    rect.x -= 8
    @mrbt_sprite.bitmap.blt(0, height - 8, @bitmap_mrbt, rect, alpha)
    rect.set(16, 0, 8, 8)
    @mrbt_sprite.bitmap.blt(@mrbt_sprite.ox - 4, height, @bitmap_mrbt, rect, alpha)
    color = @bitmap_mrbt.get_pixel(8, 8)
    color.alpha = alpha
    @mrbt_sprite.bitmap.fill_rect(8, 0, width - 16, height, color)
    @mrbt_sprite.bitmap.fill_rect(0, 8, 8, height - 16, color)
    @mrbt_sprite.bitmap.fill_rect(width - 8, 8, 8, height - 16, color)
  end
end

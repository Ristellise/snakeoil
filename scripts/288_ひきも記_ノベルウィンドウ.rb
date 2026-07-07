#==============================================================================
# ★ RGSS3_ノベルウィンドウ Ver1.1
#==============================================================================
=begin

作者：tomoaky
webサイト：ひきも記 (http://hikimoki.sakura.ne.jp/)

文章の表示コマンドをウィンドウ全体に描画します。

改ページは基本的に自動的に実行されます。

このスクリプトを導入することで文章の表示コマンドに \F という制御文字が
追加されます。この制御文字を文章の行頭に挿入することで改ページ処理を
手動で実行することができます。


使用するゲームスイッチ（初期設定）
  0011 - 0013

使用するゲーム変数（初期設定）
  0007
  
2012.01.16  Ver1.1
  ・フォント変更機能を追加

2012.01.15  Ver1.0
  公開

=end

#==============================================================================
# □ 設定項目
#==============================================================================
module TMNOVEL
  SW_NOVEL     = 72   # ノベル表示切り替えに利用するゲームスイッチ番号
  SW_FONT_BOLD = 73   # ノベル用フォントの強調フラグとして扱うゲームスイッチ番号
  SW_FONT_ITALIC = 74 # ノベル用フォントの斜体フラグとして扱うゲームスイッチ番号
  
  VN_FONT  = 66        # フォント設定に利用するゲーム変数番号
  
  # 選択肢ウィンドウの表示位置
  # 0 = 通常位置 / 1 = 文章の下
  CHOICE_WINDOW_POS = 1
  
  # ノベルウィンドウで利用するフォント
  # フォント設定用のゲーム変数（初期設定では７番）の値が 0 なら先頭のもの、
  # 1 ならその次……というように利用するフォントをゲーム内で変更できます。
  FONTS = ["VL Gothic", "ＭＳ 明朝"]
end

#==============================================================================
# □ Window_Base
#==============================================================================
class Window_Base
  #--------------------------------------------------------------------------
  # ○ ノベル表示状態かどうか
  #--------------------------------------------------------------------------
  def novel?
    $game_switches[TMNOVEL::SW_NOVEL]
  end
  #--------------------------------------------------------------------------
  # ○ ノベルフォントのセットアップ
  #--------------------------------------------------------------------------
  def setup_novel_font
    if novel?
      index = $game_variables[TMNOVEL::VN_FONT]
      self.contents.font.name = [TMNOVEL::FONTS[index]] + TMNOVEL::FONTS
      self.contents.font.bold = $game_switches[TMNOVEL::SW_FONT_BOLD]
      self.contents.font.italic = $game_switches[TMNOVEL::SW_FONT_ITALIC]
    else
      self.contents.font.name = Font.default_name
      self.contents.font.bold = Font.default_bold
      self.contents.font.italic = Font.default_italic
    end
  end
end

#==============================================================================
# □ Window_Novel
#==============================================================================
class Window_Novel < Window_Base
  #--------------------------------------------------------------------------
  # ● オブジェクト初期化
  #--------------------------------------------------------------------------
  def initialize
    super(0, 0, Graphics.width, Graphics.height)
    self.z = 300
    self.opacity = 0
    self.back_opacity = 0
    hide
    deactivate
  end
  #--------------------------------------------------------------------------
  # ● フレーム更新
  #--------------------------------------------------------------------------
  def update
    super
    self.visible = novel?
  end
end

#==============================================================================
# ■ Window_ChoiceList
#==============================================================================
class Window_ChoiceList
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_reader   :branch                   # 選択結果
  #--------------------------------------------------------------------------
  # ● フォント設定のリセット
  #--------------------------------------------------------------------------
  alias tmnovel_window_choicelist_reset_font_settings reset_font_settings
  def reset_font_settings
    tmnovel_window_choicelist_reset_font_settings
    setup_novel_font if novel?
  end
  #--------------------------------------------------------------------------
  # ● 入力処理の開始
  #--------------------------------------------------------------------------
  alias tmnovel_window_choicelist_start start
  def start
    setup_novel_font
    tmnovel_window_choicelist_start
  end
  #--------------------------------------------------------------------------
  # ● 決定ハンドラの呼び出し
  #--------------------------------------------------------------------------
  alias tmnovel_window_choicelist_call_ok_handler call_ok_handler
  def call_ok_handler
    @branch = index
    tmnovel_window_choicelist_call_ok_handler
  end
  #--------------------------------------------------------------------------
  # ● キャンセルハンドラの呼び出し
  #--------------------------------------------------------------------------
  alias tmnovel_window_choicelist_call_cancel_handler call_cancel_handler
  def call_cancel_handler
    @branch = $game_message.choice_cancel_type - 1
    tmnovel_window_choicelist_call_cancel_handler
  end
end

#==============================================================================
# ■ Window_Message
#==============================================================================
class Window_Message
  #--------------------------------------------------------------------------
  # ● インスタンス変数のクリア
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_clear_instance_variables clear_instance_variables
  def clear_instance_variables
    tmnovel_window_message_clear_instance_variables
    @novel_line_y = 0
  end
  #--------------------------------------------------------------------------
  # ● フレーム更新
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_update update
  def update
    tmnovel_window_message_update
    self.visible = !novel?
  end
  #--------------------------------------------------------------------------
  # ● 全ウィンドウの作成
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_create_all_windows create_all_windows
  def create_all_windows
    tmnovel_window_message_create_all_windows
    @novel_window = Window_Novel.new
  end
  #--------------------------------------------------------------------------
  # ● 全ウィンドウの解放
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_dispose_all_windows dispose_all_windows
  def dispose_all_windows
    tmnovel_window_message_dispose_all_windows
    @novel_window.dispose
  end
  #--------------------------------------------------------------------------
  # ● 全ウィンドウの更新
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_update_all_windows update_all_windows
  def update_all_windows
    tmnovel_window_message_update_all_windows
    @novel_window.update
  end
  #--------------------------------------------------------------------------
  # ● 全テキストの処理
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_process_all_text process_all_text
  def process_all_text
    @novel_window.setup_novel_font if novel?
    tmnovel_window_message_process_all_text
  end
  #--------------------------------------------------------------------------
  # ● 入力処理
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_process_input process_input
  def process_input
    if novel? && !$game_message.choice? && !$game_message.num_input? &&
       !$game_message.item_choice? && @novel_line_y == 0
      return
    end
    tmnovel_window_message_process_input
  end
  #--------------------------------------------------------------------------
  # ● ウィンドウを開き、完全に開くまで待つ
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_open_and_wait open_and_wait
  def open_and_wait
    tmnovel_window_message_open_and_wait unless novel?
  end
  #--------------------------------------------------------------------------
  # ● 通常文字の処理
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_process_normal_character process_normal_character
  def process_normal_character(c, pos)
    if novel?
      pos[:y] = @novel_line_y
      @novel_window.process_normal_character(c, pos)
      wait_for_one_character
    else
      tmnovel_window_message_process_normal_character(c, pos)
    end
  end
  #--------------------------------------------------------------------------
  # ● 改行文字の処理
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_process_new_line process_new_line
  def process_new_line(text, pos)
    if novel?
      @line_show_fast = false
      @novel_line_y += pos[:height]
      @novel_window.process_new_line(text, pos)
      if need_new_page?(text, pos)
        input_pause
        new_page(text, pos)
        @novel_line_y = 0
        @novel_window.contents.clear
      end
    else
      tmnovel_window_message_process_new_line(text, pos)
    end
  end
  #--------------------------------------------------------------------------
  # ● 改ページが必要か判定
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_need_new_page? need_new_page?
  def need_new_page?(text, pos)
    if novel?
      @novel_line_y + pos[:height] > @novel_window.contents.height
    else
      tmnovel_window_message_need_new_page?(text, pos)
    end
  end
  #--------------------------------------------------------------------------
  # ● 制御文字の処理
  #     code : 制御文字の本体部分（「\C[1]」なら「C」）
  #     text : 描画処理中の文字列バッファ（必要なら破壊的に変更）
  #     pos  : 描画位置 {:x, :y, :new_x, :height}
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_process_escape_character process_escape_character
  def process_escape_character(code, text, pos)
    if novel?
      case code.upcase
      when '$'
        @gold_window.open
      when '.'
        wait(15)
      when '|'
        wait(60)
      when '!'
        input_pause
      when '>'
        @line_show_fast = true
      when '<'
        @line_show_fast = false
      when '^'
        @pause_skip = true
      when "F"
        new_page(text, pos)
        @novel_line_y = 0
        @novel_window.contents.clear
      else
        @novel_window.process_escape_character(code, text, pos)
      end
    else
      tmnovel_window_message_process_escape_character(code, text, pos)
    end
  end
  #--------------------------------------------------------------------------
  # ● 選択肢の入力処理
  #--------------------------------------------------------------------------
  alias tmnovel_window_message_input_choice input_choice
  def input_choice
    if novel? && TMNOVEL::CHOICE_WINDOW_POS == 1
      input_pause
      @choice_window.start
      @choice_window.x = 32
      if @novel_line_y + @novel_window.standard_padding + @choice_window.height >
         @novel_window.contents.height
        @novel_line_y = 0
        @novel_window.contents.clear
      end
      @choice_window.y = @novel_line_y + @novel_window.standard_padding
      @choice_window.opacity = 0
      @choice_window.back_opacity = 0
      Fiber.yield while @choice_window.active
      $game_message.choices.size.times do |i|
        rect = @choice_window.contents.rect
        rect.height = @choice_window.line_height
        rect.y = i * rect.height
        @novel_window.contents.blt(32, @choice_window.y + rect.y,
          @choice_window.contents, rect, i == @choice_window.branch ? 255 : 128)
      end
      @novel_line_y += @choice_window.height
    else
      @choice_window.opacity = 255
      @choice_window.back_opacity = 192
      tmnovel_window_message_input_choice
    end
  end
end



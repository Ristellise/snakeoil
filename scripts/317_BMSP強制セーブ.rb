#==============================================================================
# ■ BMSP 強制セーブ[FORCEDSAVE] Ver1.00 2012/01/24
#------------------------------------------------------------------------------
# 　スクリプトにより強制的にセーブします．
#==============================================================================
#------------------------------------------------------------------------------
# ■内容
# スクリプトを実行すると強制的にセーブします．
# セーブしておいて失敗したらロード，のような行為を防止できます．
#
# 位置：特に指定はありません
#
# ■使用方法
# スクリプトに丸ごと貼り付けていただければ使用できます。
#
# マップ上にてイベント実行時に以下のスクリプトコマンドを実行します
#   FS.force_save
# すると，詳細設定に従って以下のような進行で自動的にセーブされます．
# STEP1．SaveTypeがtrue  => 強制セーブウインドウでセーブ
#                  false => STEP2へ
# STEP2．最後にアクセスしたファイルが存在する => そのファイルにセーブ
#                                  存在しない => STEP3へ
# STEP3．AccessNilがtrue  => 強制セーブウインドウでセーブ
#                   false => STEP4へ
# STEP4．空きファイルが存在する => その中で最も小さいインデックスのファイルにセーブ
#                    存在しない => STEP5へ
# STEP5．EmptyNilがtrue => 強制セーブウインドウでセーブ
#                  false => STEP6へ
# STEP6．OverrideIndexがnil => セーブを中断
#                     index => indexのファイルにセーブ
#
# 強制セーブウインドウとは，ESCキーでキャンセルすることのできないセーブ画面です．
# プレイヤーは必ずいづれかのファイルを選んでセーブしなければなりません．
#
# また，FS.force_saveを呼び出すとき強制セーブの結果として整数が返ってきます．
# セーブに成功した場合はセーブしたファイルのインデックスを，
# ファイルのインデックスが範囲外だったりしてセーブに失敗したときは0が返ります．
# これを続きのスクリプトで条件分岐などして利用する場合は
#   変数の操作：代入：スクリプト：FS.force_save
# とすることで結果が変数に代入されます．
# これを利用することで何番のファイルにセーブされた旨や，セーブに失敗したことなど
# プレーヤーにメッセージ表示することもできます．
#
# ■注意
# このスクリプトでは
# 「DataManager」
# のメソッドを改変しています。
# ■情報
# このスクリプトはgentlawkによって作られたものです。
# 利用規約はhttp://blueredzone.comをご覧ください。
#------------------------------------------------------------------------------
module BMSP
  @@includes ||= {}
  @@includes[:ForcedSave] = true
  module ForcedSave
    #▲▽▲▽▲▽▲▽▲▽▲▽▲▽▲▽
    #詳細設定
    # 強制セーブタイプを強制セーブウインドウにするか
    SaveType = false
    # 最後にアクセスしたファイルが存在しないとき強制セーブウインドウを開くか
    # (ニューゲームでの初めての保存)
    AccessNil = false
    # 空きファイルが存在しないとき強制セーブウインドウを開くか
    EmptyNil = false
    # 空きファイルが存在しないときに上書きされるファイルインデックス
    # (nilを指定すると，強制セーブを中断)
    OverrideIndex = 1
    #▲▽▲▽▲▽▲▽▲▽▲▽▲▽▲▽
    @@last_access = nil
    #------------------------------------------------------------------------
    # ● 最終アクセス
    #------------------------------------------------------------------------
    def self.last_access
      @@last_access
    end
    def self.last_access=(index)
      @@last_access = index
    end
    module Interface
      include ForcedSave
      ::FS = self
      #------------------------------------------------------------------------
      # ● 強制セーブ
      #------------------------------------------------------------------------
      def self.force_save(index = nil)
        return 0 if $game_party.in_battle # 戦闘中
        if index # 保存先指定
          return 0 if index <= 0
          return 0 if index > DataManager.savefile_max
          DataManager.save_game(index-1)
          return index
        end
        if SaveType # 強制セーブウインドウ
          SceneManager.call(Scene_ForcedSave)
          Fiber.yield
          return @@last_access + 1
        end
        if @@last_access # アクセスしたファイルがある
          DataManager.save_game(@@last_access)
          return @@last_access + 1
        end
        if AccessNil # 強制セーブウインドウ
          SceneManager.call(Scene_ForcedSave)
          Fiber.yield
          return @@last_access + 1
        end
        if (index = DataManager.empty_file_index) # 空のファイルがある
          DataManager.save_game(index)
          return index + 1
        end
        if EmptyNil # 強制セーブウインドウ
          SceneManager.call(Scene_ForcedSave)
          Fiber.yield
          return @@last_access + 1
        end
        if OverrideIndex # 上書き指定
          index = OverrideIndex
          return 0 if index <= 0
          return 0 if index > DataManager.savefile_max
          DataManager.save_game(index-1)
          return index
        end
        return 0 # 中断
      end
    end
  end
end
#==============================================================================
# ■ Scene_ForcedSave
#==============================================================================
class Scene_ForcedSave < Scene_Save
  #--------------------------------------------------------------------------
  # ● セーブファイル［キャンセル］
  #--------------------------------------------------------------------------
  def on_savefile_cancel
    Sound.play_buzzer
  end
end
#==============================================================================
# ■ DataManager
#==============================================================================
module DataManager
  #--------------------------------------------------------------------------
  # ● モジュール初期化
  #--------------------------------------------------------------------------
  instance_eval{alias bmsp_forcedsave_init init}
  def self.init
    bmsp_forcedsave_init
    BMSP::ForcedSave.last_access = nil
  end
  #--------------------------------------------------------------------------
  # ● セーブファイルの存在判定(index指定)
  #--------------------------------------------------------------------------
  def self.save_file_exist?(index)
    File.exist?(make_filename(index))
  end
  #--------------------------------------------------------------------------
  # ● 空きファイルのインデックス取得
  #--------------------------------------------------------------------------
  def self.empty_file_index
    savefile_max.times do |index|
      return index unless save_file_exist?(index)
    end
    return nil
  end
  #--------------------------------------------------------------------------
  # ● セーブの実行（例外処理なし）
  #--------------------------------------------------------------------------
  instance_eval{alias bmsp_forcedsave_save_game_without_rescue save_game_without_rescue}
  def self.save_game_without_rescue(index)
    bmsp_forcedsave_save_game_without_rescue(index)
    BMSP::ForcedSave.last_access = last_savefile_index
  end
  #--------------------------------------------------------------------------
  # ● ロードの実行（例外処理なし）
  #--------------------------------------------------------------------------
  instance_eval{alias bmsp_forcedsave_load_game_without_rescue load_game_without_rescue}
  def self.load_game_without_rescue(index)
    bmsp_forcedsave_load_game_without_rescue(index)
    BMSP::ForcedSave.last_access = last_savefile_index
  end
end
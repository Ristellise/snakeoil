#==============================================================================
# 
# ■ データベース各種の名前を変数に代入するスクリプト for RGSS3
# 
# 【内容】
# 　 変数nの値のIDの、
# 　 アクター・職業・スキル・アイテム・武器・防具・敵キャラ・ステート
# 　 の名前を変数nに代入できます。
# 　 
# 　 変数に代入した名前は「文章の表示」で制御文字を使う事で表示したり、
# 　「条件分岐」の同値判定で使うことができます。
# 
# 【導入方法】
#    スクリプトエディタの「▼ 素材」セクションと「▼ メイン」セクションの間に
#　  全文をコピー＆ペーストしてください。
#
# 【使用方法】
# 　 イベントコマンド「ラベル」にて、以下の（）で括られた部分の文章を
# 　 書き込んでください。
# 　 
# 　 （アクター名の代入：[n]）：変数nの値のIDのアクター名を変数nに代入します。
# 　 （職業名の代入：[n]）　　：変数nの値のIDの職業名を変数nに代入します。
# 　 （スキル名の代入：[n]）　：変数nの値のIDのスキル名を変数nに代入します。
# 　 （アイテム名の代入：[n]）：変数nの値のIDのアイテム名を変数nに代入します。
# 　 （武器名の代入：[n]）    ：変数nの値のIDの武器名を変数nに代入します。
# 　 （防具名の代入：[n]）    ：変数nの値のIDの防具名を変数nに代入します。
# 　 （敵キャラ名の代入：[n]）：変数nの値のIDの敵キャラ名を変数nに代入します。
# 　 （ステート名の代入：[n]）：変数nの値のIDのステート名を変数nに代入します。
# 
# 　例：職業名の代入：[5] => 変数5番の値のIDの職業名を変数5番に代入します。
#
# 【備考】
#　　変数に名前を代入したままで特定の参照がおこなわれると
#　　エラーが発生する可能性があります。
#　　ですので、変数に名前を代入して使用した後には
#    なるべく名前が入った変数に「変数の操作」で整数を代入してください。
#    また、イベントコマンド「ラベル」にて"変数の操作：整数変換"と書き込むと、
#    名前が代入された全ての変数の値が0に変換されます。
# 
#==============================================================================

class Game_Variables
  #--------------------------------------------------------------------------
  # ● Fixnumクラスへ変換する
  #--------------------------------------------------------------------------
  def convert_fixnum
    for i in 1..5000
      $game_variables[i] = 0 if $game_variables[i].class != Fixnum
    end
  end
end

class Game_Interpreter
  #--------------------------------------------------------------------------
  # ● ラベル
  #--------------------------------------------------------------------------
  alias uma006_command_118 command_118
  def command_118
    if @params[0] =~ /(.*)名の代入：\[(\d+)\]/
      if $2.to_i >= 1 && $2.to_i <= 5000
        return unless $game_variables[$2.to_i].class == Fixnum
        return unless $game_variables[$2.to_i] >= 1
        case $1
        when "アクター"
          name = $data_actors[$game_variables[$2.to_i]]
        when "職業"
          name = $data_classes[$game_variables[$2.to_i]]
        when "スキル"
          name = $data_skills[$game_variables[$2.to_i]]
        when "アイテム"
          name = $data_items[$game_variables[$2.to_i]]
        when "武器"
          name = $data_weapons[$game_variables[$2.to_i]]
        when "防具"
          name = $data_armors[$game_variables[$2.to_i]]
        when "敵キャラ"
          name = $data_enemies[$game_variables[$2.to_i]]
        when "ステート"
          name = $data_states[$game_variables[$2.to_i]]
        end
          $game_variables[$2.to_i] = name.name unless name == nil
      end
    elsif @params[0] =~ /変数の操作：整数変換/
      $game_variables.convert_fixnum
    else
     uma006_command_118
    end
  end
end
#==============================================================================
# ■ RGSS3 エネミー特定ステート優先ターゲット Ver1.00 by 星潟
#------------------------------------------------------------------------------
# エネミーがスキル使用時、特定のステートの対象を優先的に選択するようになります。
# これにより、毒にかかっていない対象にキュアをかけて
# 本当にかけるべき対象にキュアがかからない……といった現象を回避できます。
#------------------------------------------------------------------------------
# 設定方法
# スキルのメモ欄に
#
# <優先対象ステート:2>
#
# ……といった感じに書き込む。
# この場合はステートID2の対象を優先ターゲットとする。
#
# 複数設定する場合は
#
# <優先対象ステート:2,3,4,5>
#
# ……といった感じに、「,」で区切って入力する。
# この場合は、ステートID2、3、4、5の何れかが
# 付与されている対象を優先ターゲットとする。
#==============================================================================
module IS_PRS
  
  WORD = "優先対象ステート"
  
end
class Game_Action
  #--------------------------------------------------------------------------
  # ● 敵に対するターゲット
  #--------------------------------------------------------------------------
  alias targets_for_opponents_target_state targets_for_opponents
  def targets_for_opponents
    #敵グループの中から優先ターゲットの対象を選定
    data = priority_state_target(opponents_unit)
    #選定結果が有効な場合、その結果を返す
    return data if !data.empty?
    #選定結果が無効な場合、通常の処理を実行する
    targets_for_opponents_target_state
  end
  #--------------------------------------------------------------------------
  # ● 味方に対するターゲット
  #--------------------------------------------------------------------------
  alias targets_for_friends_target_state targets_for_friends
  def targets_for_friends
    #味方グループの中から優先ターゲットの対象を選定
    data = priority_state_target(friends_unit)
    #選定結果が有効な場合、その結果を返す
    return data if !data.empty?
    #選定結果が無効な場合、通常の処理を実行する
    targets_for_friends_target_state
  end
  #--------------------------------------------------------------------------
  # ● 特定ステートのキャラクターに対するターゲット
  #--------------------------------------------------------------------------
  def priority_state_target(unit_data)
    #使用者がアクターでなく、なおかつ行動内容が単体対象であり
    #更に、優先対象ステートの設定がされている場合のみ処理を行う
    if !@subject.actor? && item.for_one? && !item.priority_state_data.empty?
      #優先対象ステートデータを取得
      ps_data = item.priority_state_data
      #対象取得用の配列を生成
      ps_member = []
      #対象の選別を行う
      unit_data.members.each do |e|
        #対象フラグを生成
        flag = false
        #全ての優先対象ステートデータで判定
        ps_data.each do |s|
          #該当ステートの場合、フラグをtrueにしてから処理を中断
          if e.state?(s)
            flag = true
            break
          end
        end
        #対象取得用の配列に対象を格納する
        ps_member.push(e) if flag
      end
      #対象取得用の配列が空でない場合は最終選別を実行する
      if !ps_member.empty?
        #通常通りの発動回数を取得する
        num = 1 + (attack? ? subject.atk_times_add.to_i : 0)
        #該当者の中からランダムでターゲットを決定する
        t_character = ps_member[rand(ps_member.size)]
        #該当者を発動回数分、ターゲットとして格納する
        return [t_character] * num
      end
    end
    return []
  end
end
class RPG::UsableItem < RPG::BaseItem
  def priority_state_data
    #既にデータがある場合、そのデータを返す
    return @is_prs if @is_prs != nil
    #優先対象ステートデータの配列を生成
    @is_prs = []
    #メモ欄からキーワードを元にデータを生成
    memo = self.note.scan(/<#{IS_PRS::WORD}[：:](\S+)>/).flatten
    #配列が空でない場合は処理を実行
    if memo != nil and not memo.empty?
      #配列を文字列として取得
      data = memo[0].to_s
      #カンマで区切り、配列を生成
      data = data.split(/\s*,\s*/)
      #配列内の数字を優先対象ステートデータの配列に
      #文字列から数値化して移し替える
      data.each do |i|
        @is_prs.push(i.to_i)
      end
    end
    #優先対象ステートデータの配列を返す
    return @is_prs
  end
end

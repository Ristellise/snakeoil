#==============================================================================
# ■ SideViewバトラー設定 Ver100
#------------------------------------------------------------------------------
# 　アクション設定で作ったアクションをバトラーに貼り付けたり
# 　バトラーに関する設定を行います
#==============================================================================
class SideView
  #--------------------------------------------------------------------------
  # ● バトラーアニメ画像の横・縦セル数 = [ 横, 縦]　アニメさせない場合は[1, 1]
  #--------------------------------------------------------------------------
  def max_pattern
    # バトラーIDで分岐
    case id
    when  1 # 1番のアクター
      return [ 5, 4]
    when -1 # 1番のエネミー(エネミーはIDをマイナスにすることで指定します)
      return [ 1, 1]
    when  -4 # 4番のえねみー
      return [ 5, 4]
    when  -5 # 4番のえねみー
      return [ 5, 4]
    when  -6 # 4番のえねみー
      return [ 5, 4]
    when  -7 # 4番のえねみー
      return [ 5, 4]  
    when  -11 # 4番のえねみー
      return [ 5, 4]
    when  -12 # 4番のえねみー
      return [ 5, 4]    
    when  -14 # 4番のえねみー
      return [ 5, 4]
    when  -15 # 4番のえねみー
      return [ 5, 4]
    when  -16 # 4番のえねみー
      return [ 5, 4]
    when  -17 # 4番のえねみー
      return [ 5, 4]    
    when  -18 # 4番のえねみー
      return [ 5, 4]
    when  -19 # 4番のえねみー
      return [ 5, 4]
    when  -25 # 4番のえねみー
      return [ 5, 4]    
    when  -26 # 4番のえねみー
      return [ 5, 4]   
    when  -27 # 4番のえねみー
      return [ 5, 4]    
    when  -28 # 4番のえねみー
      return [ 5, 4]   
    when  -32 # 4番のえねみー
      return [ 5, 4]    
    when  -33 # 4番のえねみー
      return [ 5, 4] 
    when  -35 # 4番のえねみー
      return [ 5, 4]    
    when  -36 # 4番のえねみー
      return [ 5, 4]
    when  -37 # 4番のえねみー
      return [ 5, 4]    
    when  -38 # 4番のえねみー
      return [ 5, 4] 
    when  -39 # 4番のえねみー
      return [ 5, 4]    
    when  -40 # 4番のえねみー
      return [ 5, 4] 
    when  -41 # 4番のえねみー
      return [ 5, 4] 
      
    when  -42 # 4番のえねみー
      return [ 5, 4]   
    when  -43 # 4番のえねみー
      return [ 5, 4]    
    when  -44 # 4番のえねみー
      return [ 5, 4] 
      
    else # 上のID以外を一括で設定
      return [ 5, 4] if id > 0 # 全アクター(IDがプラス)
      return [ 1, 1] if id < 0 # 全エネミー(IDがマイナス)
    end
    # 以降の設定でID分岐させる場合はこの記述を参考にしてください
  end 
  #--------------------------------------------------------------------------
  # ● 影画像ファイル名  画像はCharactersフォルダに入れてください falseで影なし
  #--------------------------------------------------------------------------
  def shadow
    case id
    when -4
      return "shadow01"
    when -5
      return "shadow01"
    when -6
      return "shadow01"
    when -7
      return "shadow01"
    when -11
      return "shadow01"
    when -12
      return "shadow01"
    when -14
      return "shadow01"
    when -15
      return "shadow01"
    when -16
      return "shadow01"
    when -17
      return "shadow01"
    when -18
      return "shadow01"
    when -19
      return "shadow01"
    when -25
      return "shadow01"
    when -26
      return "shadow01"
    when -27
      return "shadow01"
    when -28
      return "shadow01"
    when -32
      return "shadow01"
    when -33
      return "shadow01"
    when -35
      return "shadow01"
    when -36
      return "shadow01"
    when -37
      return "shadow01"
    when -38
      return "shadow01"
    when -39
      return "shadow01"
    when -40
      return "shadow01"
    when -41
      return "shadow01"
    
    when -42
      return "shadow01"
    when -43
      return "shadow01"
    when -44
      return "shadow01"
      
    
    else
      return "shadow01" if id > 0 # 全アクター
      return "shadow01"      if id < 0 # 全エネミーfalse
    end
  end 
  #--------------------------------------------------------------------------
  # ● バトラー画像反転設定　初期状態でバトラー画像を反転させるならtrue
  #--------------------------------------------------------------------------
  def graphic_mirror_flag
    case id
    when -4
      return false
    when -5
      return false
    when -6
      return false
    when -7
      return false
    when -11
      return false
    when -12
      return false
    when -14
      return false
    when -15
      return false
    when -16
      return false
    when -17
      return false
    when -18
      return false
    when -19
      return false
    when -25
      return false
    when -26
      return false
    when -27
      return false
    when -28
      return false
    when -32
      return false
    when -33
      return false
    when -35
      return false
    when -36
      return false
    when -37
      return false
    when -38
      return false
    when -39
      return false
    when -40
      return false
    when -41
      return false
    
    when -42
      return false
    when -43
      return false
    when -44
      return false
      
    else
      return false if id > 0 # 全アクター
      return true  if id < 0 # 全エネミー
    end
  end 
  #--------------------------------------------------------------------------
  # ● バトラー画像参照先固定　ﾊﾞﾄﾗｰｱﾆﾒ設定のｲﾝﾃﾞｯｸｽ参照を必ず""にするならtrue
  #--------------------------------------------------------------------------
  def graphic_fix
    case id
    when -4
      return false
    when -5
      return false
    when -6
      return false
    when -7
      return false
    when -11
      return false
    when -12
      return false
    when -14
      return false
    when -15
      return false
    when -16
      return false
    when -17
      return false
    when -18
      return false
    when -19
      return false
    when -25
      return false
    when -26
      return false
    when -27
      return false
    when -28
      return false
    when -32
      return false
    when -33
      return false
    when -35
      return false
    when -36
      return false
    when -37
      return false
    when -38
      return false
    when -39
      return false
    when -40
      return false
    when -41
      return false
    
    when -42
      return false
    when -43
      return false
    when -44
      return false
    
    else
      return false if id > 0 # 全アクター
      return true  if id < 0 # 全エネミー
    end
  end 
  #--------------------------------------------------------------------------
  # ● 通常待機
  #-------------------------------------------------------------------------- 
  def normal
    case id
    when -4
      return "通常待機"
    when -5
      return "通常待機"
    when -6
      return "通常待機"
    when -7
      return "通常待機"
    when -11
      return "通常待機"
    when -12
      return "通常待機"
    when -14
      return "通常待機"
    when -15
      return "通常待機"  
    when -16
      return "通常待機"
    when -17
      return "通常待機"   
    when -18
      return "通常待機"
    when -19
      return "通常待機"   
    when -25
      return "通常待機"
    when -26
      return "通常待機"
    when -27
      return "通常待機"
    when -28
      return "通常待機"
    when -32
      return "通常待機"
    when -33
      return "通常待機"
    when -35
      return "通常待機"
    when -36
      return "通常待機"
    when -37
      return "通常待機"
    when -38
      return "通常待機"
    when -39
      return "通常待機"
    when -40
      return "通常待機"
    when -41
      return "通常待機"
    
    when -42
      return "通常待機"
    when -43
      return "通常待機"
    when -44
      return "通常待機"
      
    else
      return "通常待機"   if id > 0 # 全アクター
      return "待機固定WT" if id < 0 # 全エネミー
    end
    # フルアクションではなくアクションだけを貼り付けることもできます
  end
  #--------------------------------------------------------------------------
  # ● ピンチ待機  HPが1/4以下の状態で行う待機アクション
  #-------------------------------------------------------------------------- 
  def pinch
    case id
    when -4
      return "ピンチ待機"
    when -5
      return "ピンチ待機"
    when -6
      return "ピンチ待機"
    when -7
      return "ピンチ待機"
    when -11
      return "ピンチ待機"
    when -12
      return "ピンチ待機"
    when -14
      return "ピンチ待機"
    when -15
      return "ピンチ待機"
    when -16
      return "ピンチ待機"
    when -17
      return "ピンチ待機"
    when -18
      return "ピンチ待機"
    when -19
      return "ピンチ待機"  
    when -25
      return "ピンチ待機"
    when -26
      return "ピンチ待機"
    when -27
      return "ピンチ待機"
    when -28
      return "ピンチ待機"
    when -32
      return "ピンチ待機"
    when -33
      return "ピンチ待機"
    when -35
      return "ピンチ待機"
    when -36
      return "ピンチ待機"
    when -37
      return "ピンチ待機"
    when -38
      return "ピンチ待機"
    when -39
      return "ピンチ待機"
    when -40
      return "ピンチ待機"
    when -41
      return "ピンチ待機"
      
    when -42
      return "ピンチ待機"
    when -43
      return "ピンチ待機"
    when -44
      return "ピンチ待機"
      
    else
      return "ピンチ待機" if id > 0 # 全アクター
    end
  end
  #--------------------------------------------------------------------------
  # ● ステートアクション  複数重なった場合、表示優先度の高いステートが優先されます
  #-------------------------------------------------------------------------- 
  def state(state_id)
    # ステートIDで分岐
    case state_id 
    when 1
      return "戦闘不能"     if id > 0 # 全アクター
      return "敵コラプス"   if id < 0 # 全エネミー
    when 2
      return "毒待機"
    when 6,7
      return "睡眠待機"
    when 3,4,5,8,12,13
      return "汎用状態異常待機"
    when 9
      return "睡眠待機"
    when 10,11,18,19,20
      return "防御待機"
    when 46,49
      return "防御待機"
    when 62
      return "鋼鉄待機"
    end
  end
  #--------------------------------------------------------------------------
  # ● コマンド入力後のアクション
  #-------------------------------------------------------------------------- 
  def command
    # 選択したスキルIDで分岐
    case skill_id 
    when 2
      return "コマンド後防御"
    end
    # 選択したスキルタイプで指定
    case skill_type
    when 1 # 特技
      return "コマンド後特技"
    when 2 # 魔法
      return "コマンド後魔法"
    end
  end
  #--------------------------------------------------------------------------
  # ● 戦闘開始アクション
  #-------------------------------------------------------------------------- 
  def first_action
    return "戦闘開始味方" if id > 0 # 全アクター
    return "待機固定WT"   if id < 0 # 全エネミー
  end
  #--------------------------------------------------------------------------
  # ● 勝利アクション
  #-------------------------------------------------------------------------- 
  def win
    case id
    when  2,7,10 # 2・7・10番のアクター
      return "勝利ポーズバク転"
    else # 上記以外
      return "勝利ポーズ振り"
    end
  end
  #--------------------------------------------------------------------------
  # ● 戦闘退場アクション  パーティの入れ替えが行われた際の退場アクション
  #-------------------------------------------------------------------------- 
  def remove_action
    return "味方退場"
  end
  #--------------------------------------------------------------------------
  # ● 逃走アクション
  #-------------------------------------------------------------------------- 
  def escape
    return "逃走"   if id > 0 # 全アクター
    return "敵逃走" if id < 0 # 全エネミー
  end
  #--------------------------------------------------------------------------
  # ● 逃走失敗アクション
  #-------------------------------------------------------------------------- 
  def escape_ng
    return "逃走失敗"
  end
  #--------------------------------------------------------------------------
  # ● コマンド入力開始動作
  #-------------------------------------------------------------------------- 
  def command_b
    return "コマンド入力"
  end
  #--------------------------------------------------------------------------
  # ● コマンド入力終了動作
  #-------------------------------------------------------------------------- 
  def command_a
    return "コマンド入力終了"
  end
  #--------------------------------------------------------------------------
  # ● 被ダメージアクション　
  #-------------------------------------------------------------------------- 
  def damage(attacker)
    # 受けた攻撃がクリティカルの場合
    if critical? 
      return "被ダメージ大"
    # 回復の場合
    elsif recovery? 
      # アクションを取らせたくない時はreturnのみを記述します
      return
    end
    # 受けたスキルIDで分岐
    case damage_skill_id 
    when 1 # スキル1番の場合
      return "被ダメージ"
    when 136 # 特定のスキルにダメージアクションを取らせたくない時はここでreturnのみを記述します
      return 
    end
    # 受けたアイテムIDで指定(回復の場合は既にアクションが決定されています)
    case damage_item_id 
    when 1 # アイテム1番の場合
      return
    else
      # 上のアイテムID以外
      if damage_item_id != 0
        return
      end  
    end
    # ダメージが0の場合 (強化・弱体化魔法や防御、エネミーの逃走など)
    if damage_zero?
      return
    end 
    # 上の設定に当てはまらない場合
    return "被ダメージ"
  end
  #--------------------------------------------------------------------------
  # ● 回避動作  被ダメージアクションと同じ分岐が可能です
  #-------------------------------------------------------------------------- 
  def evasion(attacker)
    return "盾ガード" if shield? # 盾を装備している場合
    return "回避"
  end
  #--------------------------------------------------------------------------
  # ● 相手の攻撃ミス時の動作  被ダメージアクションと同じ分岐が可能です
  #-------------------------------------------------------------------------- 
  def miss(attacker)
    return "盾ガード" if shield? # 盾を装備している場合
    return "回避"
  end
  #--------------------------------------------------------------------------
  # ● 武器アクション  通常攻撃のアクションを装備武器で指定します
  #                    エネミーは下のエネミー武器設定で持たせることができます
  #-------------------------------------------------------------------------- 
  def weapon_action
    # 武器IDで指定
    case weapon_id
    when 0 # 武器0番の場合(素手)
      return "通常攻撃"
    when 1 # 武器1番の場合
      return "斬り攻撃"
    end
    # 武器タイプで指定
    case weapon_type 
    when 1 # 武器タイプ1番の場合
      return "斬り攻撃"
    when 2 # 複数まとめて指定する場合
      return "斬り攻撃"
    when 3
      return "拳攻撃"
    when 4
      return "突き攻撃"
    when 5
      return "弓攻撃"
    end
  end
  #--------------------------------------------------------------------------
  # ● エネミー右手武器 エネミーにも装備武器をID指定します
  #--------------------------------------------------------------------------
  def enemy_weapon1_id
    case id
    when -1 # 1番のエネミー(エネミーはIDをマイナスにすることで分岐させます)
      return 10 # 武器IDを指定。0番は素手扱いです
    else
      return 0
    end
  end
  #--------------------------------------------------------------------------
  # ● エネミー左手武器 エネミーにも二刀装備武器をID指定します
  #--------------------------------------------------------------------------
  def enemy_weapon2_id
    return 0
  end
  #--------------------------------------------------------------------------
  # ● エネミー盾 エネミーにも盾をID指定します 左手武器より優先されます
  #--------------------------------------------------------------------------
  def enemy_shield_id
    return 0
  end
  #--------------------------------------------------------------------------
  # ● 武器グラフィック指定　
  #--------------------------------------------------------------------------
  # 武器アクションのタイプ設定で [1:独自画像] [2:2003仕様]を選択した際の
  # 参照先の画像をここで指定します
  # return "001-Weapon01" ←対応する武器グラフィックのファイル名を入れてください
  #                         武器グラフィックはCharactersフォルダに入れてください
  # 特定の武器を非表示にしたい場合は空の画像を用意して、それを指定します
  def weapon_graphic(weapon_id, weapon_type)
    # 武器IDで指定
    case weapon_id
    when 1 # 武器1番の画像ファイル名
      return ""
    end
    # 武器タイプで指定
    case weapon_type 
    when 6 # 武器タイプ6番の画像ファイル名
      return "bow01"
    end
  end
  #--------------------------------------------------------------------------
  # ● 盾グラフィック指定　
  #--------------------------------------------------------------------------
  # 武器アクションのタイプ設定で [1:独自画像] [2:2003仕様]を選択し、さらに
  # 武器アクションの逆手設定をtrueにした場合の参照先の盾画像をここで指定します
  # 
  # return "001-Shield01" ←対応する盾グラフィックのファイル名を入れてください
  #                         盾グラフィックはCharactersフォルダに入れてください
  def shield_graphic(weapon_id, shield_type)
    # 防具IDで指定
    case shield_id
    when 41 # 防具41番(バックラー)の画像ファイル名
      return ""
    end
    # 防具タイプで指定
    case shield_type 
    when 5 # 防具タイプ5番(小型盾)の画像ファイル名
      return ""
    end
  end 
  
  #--------------------------------------------------------------------------
  # ● スキルアクション
  #-------------------------------------------------------------------------- 
  def skill_action
    # スキルIDで指定
    case skill_id 
    when 1 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return weapon_action
    when 2 # スキル2番は防御
      return "防御"
    when 5 # スキル3/4/5番は連続攻撃
      return weapon_action
    when 6 # スキル6番はエネミー逃走
      return escape
    when 7 # スキル7番は様子を見る
      return "様子見"
      
      #必殺1
    when 8
      return "不安なカラス" 
    when 9
      return "猛る心" 
    when 10
      return "ムスカリ"  
    when 11
      return "自分の世界"  
    when 12
      return "求愛"    
    when 13
      return "激情のくちづけ"    
    when 14
      return "猫パンチ"    
    when 15 
      return "ほほえみの影"   
    when 16 
      return "乳万力"    
    when 17 
      return "マッドネス" 
      
    when 18 
      return ""    
    when 19 
      return ""   
    when 20 
      return""
    when 21 
      return""  
    when 22 
      return ""   
      
      
      
    when 22 
      return"回復スキル"   
    when 23 
      return"吸収攻撃スキル"
    when 24 
      return"汎用スキル1" 
      
    when 26 
      return"個人回復スキル"#"回復スキル" 
    when 27 
      return"個人回復スキル" 
    when 28 
      return"個人回復スキル"
    when 29 
      return"回復スキル"   
    when 30 
      return"回復スキル" 
    when 31 
      return"個人回復スキル"
    when 32 
      return"個人回復スキル"
    #when 33 
      #return"個人回復スキル"
    #when 34 
    #  return"個人回復スキル"
    when 35
      return "汎用敵全体ステート"  
    when 36
      return "汎用敵全体ステート"    
    when 37
      return "汎用敵全体ステート"    
    when 38
      return "汎用敵全体ステート"    
    when 39 
      return "汎用敵全体ステート"   
    when 40 
      return "汎用敵ステート"    
    when 41
      return "ステートスキル"  
    when 42
      return "ステートスキル"  
    when 43
      return "ステートスキル"  
    when 44
      return "ステートスキル"  
    when 45
      return "汎用敵全体ステート"  
    when 46
      return "汎用敵全体ステート"    
    when 47
      return "汎用敵全体ステート"    
    when 48
      return "汎用敵全体ステート" 
    when 49 
      return"吸収攻撃スキル"
    when 50 
      return"吸収攻撃スキル"
    when 51
      return "吸収攻撃スキル"
    when 52
      return "吸収攻撃スキル"
    when 53
      return "吸収攻撃スキル"  
    when 54
      return "吸収攻撃スキル" 
    when 55
      return "吸収攻撃スキル"
    when 56
      return "吸収攻撃スキル"
    when 57
      return "汎用スキル1"  
    when 58
      return "汎用全体スキル中1"  
    when 59
      return "汎用スキル1"
    when 60
      return "汎用全体スキル中1"
    when 61
      return "汎用スキル1"  
    when 62
      return "汎用全体スキル中1" 
    when 63
      return "汎用スキル1"  
    when 64
      return "汎用全体スキル中1"  
    when 65
      return "汎用スキル1"  
    when 66
      return "汎用全体スキル中1"   
    when 67
      return "汎用スキル1"  
    when 68
      return "汎用全体スキル中1"  
    when 69
      return "吸収攻撃スキル"
    when 70
      return "汎用全体スキル中1"  
    when 71
      return "汎用スキル1"  
    when 72
      return "汎用全体スキル中1"  
    when 73
      return "汎用スキル中1"  
    when 74
      return "汎用全体スキル大1"


      
    when 80
      return weapon_action  
    when 81
      return weapon_action   
    when 82
      return "ステートスキル"  
    when 83
      return "汎用スキル1"  
    when 84
      return "汎用全体スキル1"   
    when 85 
      return"S走りパンチ攻撃"   
    when 86 
      return"自分自身スキル" 
    when 87 
      return"自分自身スキル" 
    when 88 
      return"S弱キック攻撃"   
    when 89
      return "汎用全体スキル2"
    when 90 
      return"自分自身スキル" 
    when 91 
      return"自分自身スキル" 
    when 92 
      return"自分自身スキル" 
    when 93 
      return"ステートスキル"  
    when 94
      return "汎用スキル2"    
    when 95
      return "汎用スキル1"
    when 96 
      return "汎用敵ステート"   
    when 97 
      return"自分自身スキル"  
    when 98 
      return"自分自身スキル"  
    when 99
      return "吸収攻撃スキル"
    when 100
      return "吸収攻撃スキル"
    when 101 
      return"自分自身スキル"  
    when 102 
      return"自分自身スキル"   
    when 103
      return "汎用全体スキル2"  
    when 104
      return "汎用全体スキル4"  
    when 105
      return "汎用スキル1"  
    when 106
      return "汎用スキル1"  
    when 107 
      return"自分自身スキル"   
    when 108
      return "S走りパンチ攻撃"  
    when 109
      return "汎用全体スキル2"  
    when 110 
      return"自分自身スキル"  
    when 111 
      return "汎用敵全体ステート"   
    when 112 
      return"自分自身スキル"   
    when 113
      return "汎用スキル1"  
    when 114
      return "汎用スキル1"  
    when 115 
      return"ステートスキル"  
    when 116 
      return"ステートスキル"   
    when 117
      return "汎用全体スキル1"
    when 118
      return"自分自身スキル"  
    when 119
      return"自分自身スキル"  
    when 120
      return"自分自身スキル"  
    when 121 
      return "汎用敵全体ステート"  
    when 122
      return"個人回復スキル" 
    when 123
      return"個人回復スキル"
    when 124
      return"自分自身スキル"   
    when 125 
      return"ステートスキル"   
    when 126
      return"自分自身スキル" 
    when 127
      return "汎用全体スキル極大1"  
      
    when 128
      return "汎用全体スキル1" 
    when 129
      return "汎用全体スキル1"  
    when 130
      return "汎用全体スキル1"  
    when 131
      return "汎用敵全体ステート"  
    when 132
      return "汎用敵全体ステート"    
    when 133
      return "汎用敵全体ステート"    
    when 134
      return "汎用敵全体ステート"    
    when 135 
      return "汎用敵全体ステート"   
    when 136 
      return "汎用敵全体ステート暗転" 
    when 137 
      return "汎用敵全体ステート"   
    when 138 
      return "汎用敵全体ステート"    
    when 139 
      return "汎用敵ステート"   
    when 140 
      return"S座り弱キック攻撃"
    when 141 
      return"S走りパンチ攻撃"  
    when 142 
      return "汎用敵全体ステート"
      
      
    
    when 150
      return "Aブレイク発動"
    when 151
      return "Aリカバー発動"
    when 153 #属性通常攻撃なので、上の武器アクションを実行します
      return "汎用スキル1" 
    when 154 #属性通常攻撃なので、上の武器アクションを実行します
      return "汎用スキル1"  
    when 155 #属性通常攻撃なので、上の武器アクションを実行します
      return "通常全体攻撃"
    when 156 #属性通常攻撃なので、上の武器アクションを実行します
      return "通常吸収攻撃" 
    when 157 #属性通常攻撃なので、上の武器アクションを実行します
      return weapon_action
    when 158 #属性通常攻撃なので、上の武器アクションを実行します
      return "回復スキル"
    when 159 #属性通常攻撃なので、上の武器アクションを実行します
      return "回復スキル"
      
    when 160 #属性通常攻撃なので、上の武器アクションを実行します
      return "汎用スキル1" 
    when 161#属性通常攻撃なので、上の武器アクションを実行します
      return "汎用スキル1"
    when 162 #属性通常攻撃なので、上の武器アクションを実行します
      return weapon_action
    when 163#属性通常攻撃なので、上の武器アクションを実行します
      return "汎用全体スキル2" 
    when 164 #属性通常攻撃なので、上の武器アクションを実行します
      return "死のスロット"
    when 165#属性通常攻撃なので、上の武器アクションを実行します
      return weapon_action  
    when 166 #属性通常攻撃なので、上の武器アクションを実行します
      return "汎用スキル1" 
    when 167#属性通常攻撃なので、上の武器アクションを実行します
      return "汎用敵ステート"
    when 168#属性通常攻撃なので、上の武器アクションを実行します
      return "汎用スキル1" 
      
    when 171
      return "汎用魔法1"
    when 172
      return "汎用魔法中2"  
    when 173
      return "汎用魔法大4"   
    when 175
      return "汎用全体魔法1" 
    when 176
      return "汎用全体魔法中1"   
    when 177
      return "汎用全体魔法大2"   
    when 179
      return "個人回復スキル" 
    when 180
      return "回復スキル"    
    when 181
      return "ステートスキル"
    when 182
      return "ステートスキル"  
    when 183
      return "ステートスキル"
    when 184
      return "ステートスキル"  
    when 187
      return "汎用敵ステート"
    when 188
      return "汎用敵全体ステート"  
    when 190
      return "汎用全体魔法極大1"     
    when 191
      return "回復スキル"   
    when 192
      return "自分自身スキル"   
    when 193
      return "自分自身スキル"   
      
    when 195
      return "汎用魔法1"  
    when 196
      return "汎用魔法中1" 
    when 197
      return "汎用全体魔法大1" 
    when 199
      return "汎用魔法1"  
    when 200
      return "汎用魔法中1"  
    when 201
      return "汎用敵全体ステート暗転"
    when 203
      return "個人回復スキル" 
    #when 204
    #  return "個人回復スキル"  
    #when 205
    #  return "回復スキル"  
    when 207
      return "ステートスキル"  
    when 208
      return "ステートスキル"  
    when 209
      return "ステートスキル"   
    when 210
      return "ステートスキル"  
    when 212
      return "汎用全体魔法極大1"  
    when 213
      return "回復スキル"  
    when 214
      return "自分自身スキル"   
    when 215
      return "自分自身スキル"  
      
    when 217
      return "汎用魔法1"    
    when 218
      return "汎用魔法中2"
    when 219
      return "汎用魔法大3"  
    when 221
      return "汎用魔法1"    
    when 222
      return "吸収攻撃スキル"
    when 223
      return "ステートスキル"  
    when 225
      return "吸収攻撃スキル"
    when 226
      return "個人回復スキル" 
    when 227
      return "ステートスキル"
    when 228
      return "ステートスキル"  
    when 230
      return "汎用敵ステート"
    when 231
      return "汎用敵全体ステート"  
    when 232
      return "汎用敵ステート"
    when 233
      return "汎用敵全体ステート"  
    when 236
      return "汎用魔法極大1"  
    when 237
      return "回復スキル"  
    when 238
      return "自分自身スキル"   
    when 239
      return "自分自身スキル"   
      
    when 241
      return "汎用魔法3"    
    when 242
      return "汎用魔法中4"
    when 243
      return "汎用魔法大6"  
    when 245
      return "個人回復スキル"
    when 246
      return "個人回復スキル" 
    when 247
      return "回復スキル" 
    when 249
      return "ステートスキル"
    when 250
      return "ステートスキル"  
    when 251
      return "ステートスキル"  
    when 252
      return "ステートスキル"  
    when 254
      return "ステートスキル"
    when 255
      return "ステートスキル"  
    when 257
      return "ステートスキル"  
    when 258
      return "ステートスキル"  
    when 261
      return "汎用魔法極大パラダイス"   
    when 262
      return "回復スキル"  
    when 263
      return "自分自身スキル"   
    when 264
      return "自分自身スキル"   
      
    when 266
      return "汎用魔法1"    
    when 267
      return "汎用魔法中1"
    when 268
      return "汎用全体魔法大1"  
    when 270
      return "汎用全体魔法中1"    
    when 271
      return "汎用全体魔法大1"
    when 272
      return "回復スキル"  
    when 274
      return "ステートスキル"
    when 275
      return "ステートスキル"  
    when 276
      return "ステートスキル"  
    when 277
      return "ステートスキル"    
    when 279
      return "汎用敵ステート"
    when 280
      return "汎用敵全体ステート"  
    when 282
      return "汎用敵ステート"
    when 283
      return "汎用敵全体ステート"   
    when 285
      return "ステートスキル極大"  
    when 286
      return "回復スキル"  
    when 287
      return "自分自身スキル"   
    when 288
      return "自分自身スキル"   
      
    when 290
      return "汎用魔法1"  
    when 291
      return "汎用全体魔法中1"  
    when 292
      return "汎用全体魔法大3"   
    when 294
      return "ステートスキル"
    when 295
      return "ステートスキル"
    when 296
      return "ステートスキル"
    when 298
      return "ステートスキル"
    when 299
      return "吸収攻撃スキル"
    when 300
      return "ステートスキル"  
    when 301
      return "ステートスキル"    
    when 302
      return "ステートスキル"  
    when 303
      return "ステートスキル"
    when 305
      return "汎用敵ステート"
    when 306
      return "汎用敵全体ステート"   
    when 309
      return "汎用全体魔法極大1"  
    when 310
      return "回復スキル"  
    when 311
      return "自分自身スキル"   
    when 312
      return "自分自身スキル"
      
    when 314
      return "汎用魔法1"  
    when 315
      return "汎用魔法中1"  
    when 316
      return "汎用全体魔法大1"   
    when 318
      return "個人回復スキル"
    when 319
      return "個人回復スキル" 
    when 320
      return "回復スキル"   
    when 322
      return "ステートスキル"
    when 323
      return "ステートスキル"  
    when 324
      return "ステートスキル"  
    when 325
      return "ステートスキル"    
    when 326
      return "ステートスキル"  
    when 327
      return "ステートスキル"  
    when 328
      return "ステートスキル"
    when 329
      return "汎用敵全体ステート"  
    when 331
      return "汎用敵ステート"  
    when 332
      return "汎用敵全体ステート"  
    when 335
      return "汎用全体魔法極大1"  
    when 336
      return "回復スキル"  
    when 337
      return "自分自身スキル"   
    when 338
      return "自分自身スキル"  
      
    when 340
      return "汎用魔法1"  
    when 341
      return "汎用魔法中1"  
    when 342
      return "汎用全体魔法大2"   
    when 344
      return "汎用全体魔法1" 
    when 345
      return "汎用全体魔法中1"   
    when 346
      return "汎用全体魔法大1"
    when 348
      return "回復スキル"   
    when 349
      return "回復スキル"   
    when 350
      return "汎用敵ステート"  
    when 351
      return "汎用敵全体ステート"   
    when 352
      return "ステートスキル"  
    when 352
      return "汎用敵ステート"  
    when 353
      return "吸収攻撃スキル"
    when 356
      return "汎用敵ステート"  
    when 357
      return "汎用敵全体ステート"
    when 360
      return "汎用全体魔法極大1"  
    when 361
      return "回復スキル"  
    when 362
      return "自分自身スキル"   
    when 363
      return "自分自身スキル"
      
    when 391,392,393,394,395,396,397,398 # スキル3/4/5番は連続攻撃
      return weapon_action    
      

    when 400 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 401 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "強パンチ攻撃"
    when 402 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "S全体攻撃追撃B"  
    when 403 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 405 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "強パンチ攻撃"
    when 406 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 407 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "強パンチ攻撃"
    when 408 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 410 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 411 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 412 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 414 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 415 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 416 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 418 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 419 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 420 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 422 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 423 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 424 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 426 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 427 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 428 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 430 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 431 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 432 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 434 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 435 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 436 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return"飛びパンチ攻撃"
    when 438 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 439 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りキック攻撃"
    when 440 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃"
    when 442
      return "汎用魔法極大パラダイスB"   
    when 443
      return "汎用魔法極大敵パラダイス"   
    when 444
      return "汎用魔法極大パラダイスB"  
    when 445 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "S全体攻撃追撃A"
    when 446 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "S全体攻撃追撃C"
    
    when 447 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱キック攻撃"
    when 448 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びパンチ攻撃" 
      
    when 450 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 451 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"
    when 453 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 454 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"
    when 456 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 457 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"
    when 459 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 460 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃" 
    when 462 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 463 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"
    when 465 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 466 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃" 
    when 468 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 469 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"
    when 471 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 472 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"
    when 474 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "走りパンチ攻撃"
    when 475 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "飛びキック攻撃"  
    
    when 477 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "翔る足"
    when 478 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "S全体攻撃追撃C"
    
    when 480 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "弱パンチ攻撃"
    when 481 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "S全体攻撃追撃C"
      
    when 489 # 
      return "ついばみ"   
    when 490 # 
      return "はばたく"    
    when 492 # 
      return "うなる拳"   
    when 493 # 
      return "翔る足"   
    when 495 # 
      return "アネモネ"   
    when 496 # 
      return "クレマチス"    
    when 498 # 
      return "みせびらかし"   
    when 499 # 
      return "全開の鼓舞"   
    when 501 # 
      return "貢物"   
    when 502 # 
      return "もうやけくそ"  
    when 504 # 
      return "投げキッス"   
    when 505 # 
      return "骨まで溶かして"    
    when 507 # 
      return "猫キック"   
    when 508 # 
      return "イデアの日"  
    when 510 # 
      return "黒い雨"   
    when 511 # 
      return "立ち上がる影" 
    when 513 # 
      return "ちちびんた"  
    when 514 # 
      return "発射"  
    when 516 # 
      return "ベターハーフ"  
    when 517 # 
      return "エルドラド"
      
    when 530,531,532,533,534,535,536,537 # スキル3/4/5番は連続攻撃
      return weapon_action  
      
      
    when 541,542,543,544,545,546,547,548 # スキル3/4/5番は連続攻撃
      return weapon_action  
      
    when 550,551,552,553,554,555,556,557 # スキル1番は通常攻撃なので、上の武器アクションを実行します
      return "S全体攻撃追撃C"
    
      
    when 572  
      return "汎用スキル極大1"
    when 573  
      return "汎用スキル極大1"
    when 574
      return "不安なカラス" 
    when 575 # 
      return "ついばみ"   
    when 576 # 
      return "はばたく"
    when 577 # 
      return "汎用スキル1" 
    when 579
      return "汎用全体スキル大3"
    when 581 # 
      return "汎用スキル1" 
    when 582
      return "汎用敵全体ステート"   
    when 583
      return "汎用敵ステート"
    when 584
      return "汎用全体魔法1"  
    when 585
      return "飛びパンチ攻撃"  
    when 586
      return "自分自身スキル"    
    when 587
      return "汎用敵全体ステート"  
    when 588
      return "汎用全体魔法大1"
    when 589  
      return "汎用全体魔法極大1"  
    when 590
      return "自分自身スキル" 
    when 591 # 
      return "汎用スキル大1"
    when 592
      return "自分自身スキル"  
      
      
      
    when 601
      return "汎用魔法2"
    when 602
      return "汎用魔法中3"  
    when 603
      return "汎用魔法大5"   
    when 605
      return "汎用全体魔法2" 
    when 606
      return "汎用全体魔法中2"   
    when 607
      return "汎用全体魔法大3"   
    when 609
      return "個人回復スキル" 
    when 610
      return "回復スキル"    
    when 611
      return "ステートスキル"
    when 612
      return "ステートスキル"  
    when 613
      return "ステートスキル"
    when 614
      return "ステートスキル"  
    when 617
      return "汎用敵ステート"
    when 618
      return "汎用敵全体ステート"  
    when 620
      return "汎用全体魔法極大1"     
    when 621
      return "回復スキル"   
    when 622
      return "自分自身スキル"   
    when 623
      return "自分自身スキル"   
      
    when 625
      return "汎用魔法2" 
    when 626
      return "汎用魔法中2"   
    when 627
      return "汎用全体魔法大2" 
    when 629
      return "汎用魔法1"  
    when 630
      return "汎用魔法中1"  
    when 631
      return "汎用敵全体ステート暗転"
    when 633
      return "回復スキル" 
    #when 634
    #  return "回復スキル"  
    #when 635
    #  return "回復スキル"  
    when 637
      return "ステートスキル"  
    when 638
      return "ステートスキル"  
    when 639
      return "ステートスキル"   
    when 640
      return "ステートスキル"  
    when 642
      return "汎用全体魔法極大1"  
    when 643
      return "回復スキル"  
    when 644
      return "自分自身スキル"   
    when 645
      return "自分自身スキル"  
      
    when 647
      return "汎用魔法2"    
    when 648
      return "汎用魔法中3"
    when 649
      return "汎用魔法大4"  
    when 651
      return "汎用魔法2"    
    when 652
      return "吸収攻撃スキル"
    when 653
      return "ステートスキル"  
    when 655
      return "吸収攻撃スキル"
    when 656
      return "個人回復スキル" 
    when 657
      return "ステートスキル"
    when 658
      return "ステートスキル"  
    when 660
      return "汎用敵ステート"
    when 661
      return "汎用敵全体ステート"  
    when 662
      return "汎用敵ステート"
    when 663
      return "汎用敵全体ステート"  
    when 666
      return "汎用魔法極大1"  
    when 667
      return "回復スキル"  
    when 668
      return "自分自身スキル"   
    when 669
      return "自分自身スキル"   
      
    when 671
      return "汎用魔法5"    
    when 672
      return "汎用魔法中6"
    when 673
      return "汎用魔法大8"  
    when 675
      return "個人回復スキル"
    when 676
      return "個人回復スキル" 
    when 677
      return "回復スキル" 
    when 679
      return "ステートスキル"
    when 680
      return "ステートスキル"  
    when 681
      return "ステートスキル"  
    when 682
      return "ステートスキル"  
    when 684
      return "ステートスキル"
    when 685
      return "ステートスキル"  
    when 687
      return "ステートスキル"  
    when 688
      return "ステートスキル"  
    when 691
      return "汎用魔法極大パラダイス"   
    when 692
      return "回復スキル"  
    when 693
      return "自分自身スキル"   
    when 694
      return "自分自身スキル"   
      
    when 696
      return "汎用魔法1"    
    when 697
      return "汎用魔法中1"
    when 698
      return "汎用全体魔法大1"  
    when 700
      return "汎用全体魔法中1"    
    when 701
      return "汎用全体魔法大1"
    when 702
      return "回復スキル"   
    when 704
      return "ステートスキル"
    when 705
      return "ステートスキル"  
    when 706
      return "ステートスキル"  
    when 707
      return "ステートスキル"    
    when 709
      return "汎用敵ステート"
    when 710
      return "汎用敵全体ステート"  
    when 712
      return "汎用敵ステート"
    when 713
      return "汎用敵全体ステート"   
    when 715
      return "ステートスキル極大"  
    when 716
      return "回復スキル"  
    when 717
      return "自分自身スキル"   
    when 718
      return "自分自身スキル"   
      
    when 720
      return "汎用魔法1"  
    when 721
      return "汎用全体魔法中2"  
    when 722
      return "汎用全体魔法大4"   
    when 724
      return "ステートスキル"
    when 725
      return "ステートスキル"
    when 726
      return "ステートスキル"
    when 728
      return "ステートスキル"
    when 729
      return "吸収攻撃スキル"
    when 730
      return "ステートスキル"  
    when 731
      return "ステートスキル"    
    when 732
      return "ステートスキル"  
    when 733
      return "ステートスキル"
    when 735
      return "汎用敵ステート"
    when 736
      return "汎用敵全体ステート"   
    when 739
      return "汎用全体魔法極大1"  
    when 740
      return "回復スキル"  
    when 741
      return "自分自身スキル"   
    when 742
      return "自分自身スキル"
      
    when 744
      return "汎用魔法2"  
    when 745
      return "汎用魔法中2"  
    when 746
      return "汎用全体魔法大2"   
    when 748
      return "個人回復スキル"
    when 749
      return "個人回復スキル" 
    when 750
      return "回復スキル"   
    when 752
      return "ステートスキル"
    when 753
      return "ステートスキル"  
    when 754
      return "ステートスキル"  
    when 755
      return "ステートスキル"    
    when 756
      return "ステートスキル"  
    when 757
      return "ステートスキル"  
    when 758
      return "ステートスキル"
    when 759
      return "汎用敵全体ステート"  
    when 761
      return "汎用敵ステート"  
    when 762
      return "汎用敵全体ステート"  
    when 765
      return "汎用全体魔法極大1"  
    when 766
      return "回復スキル"  
    when 767
      return "自分自身スキル"   
    when 768
      return "自分自身スキル"  
      
    when 770
      return "汎用魔法2"  
    when 771
      return "汎用魔法中2"  
    when 772
      return "汎用全体魔法大2"   
    when 774
      return "汎用全体魔法2" 
    when 775
      return "汎用全体魔法中2"   
    when 776
      return "汎用全体魔法大2"
    when 778
      return "回復スキル"   
    when 779
      return "回復スキル"   
    when 780
      return "汎用敵ステート"  
    when 781
      return "汎用敵全体ステート"   
    when 782
      return "ステートスキル"  
    when 782
      return "汎用敵ステート"  
    when 783
      return "吸収攻撃スキル"
    when 786
      return "汎用敵ステート"  
    when 787
      return "汎用敵全体ステート"
    when 780
      return "汎用全体魔法極大1"  
    when 791
      return "回復スキル"  
    when 792
      return "自分自身スキル"   
    when 793
      return "自分自身スキル"  
      
      
    when 801 
      return"S走りパンチ攻撃"   
    when 802
      return "汎用スキル1"
    when 803 
      return "自分自身スキル"   
    when 804
      return "個人回復スキル" 
    when 805
      return "汎用敵全体ステート"
    when 806
      return "汎用魔法1"
    when 807
      return "汎用全体スキル2"
    when 808
      return "飛びパンチ攻撃"
    when 809
      return "死のスロット" 
    when 810
      return "走りパンチ攻撃"
    when 811
      return "汎用敵全体ステート暗転"
    when 812
      return "汎用全体魔法中1"
    when 813
      return "吸収攻撃スキル"
    when 814
      return "走りキック攻撃"
    when 815
      return "汎用魔法大1"
    when 816
      return "個人回復スキル"
    when 817
      return "自分自身スキル" 
    when 818
      return "汎用敵全体ステート暗転"
    when 819
      return "ステートスキル"
    when 820
      return "自分自身スキル"
    when 821
      return "ステートスキル"
    when 822
      return "汎用全体スキル極大1"
    when 823
      return "汎用全体スキル大1"
    when 824
      return "汎用スキル1"
    when 825
      return "汎用敵ステート"
    when 826
      return "S走りパンチ攻撃"  
    when 827
      return "ステートスキル" 
    when 828
      return "ステートスキル" 
    when 829
      return "自分自身スキル" 
    when 830
      return "汎用全体スキル極大1"  


      
      
      
      
      
    end
    # スキル名で指定(データベースでIDを移動させても大丈夫なのでお勧めです)
    case skill_name 
    when "背景変更サンプル"
      return "背景変更攻撃"
    when "ピクチャ攻撃サンプル"
      return "ピクチャ攻撃"
    end
    # スキルタイプで指定
    case skill_type 
    when 1 # 特技
      return "汎用スキル"
    when 2 # 魔法
      return "汎用魔法"
    end
    # 上記以外
    return "汎用スキル"
  end
  #--------------------------------------------------------------------------
  # ● アイテムアクション
  #-------------------------------------------------------------------------- 
  def item_action
    case item_id # アイテムIDで指定
    when 1 
      return "アイテム使用"
    else
      return "アイテム使用"
    end
  end
  #--------------------------------------------------------------------------
  # ● カウンタースキルID　カウンター時のスキルIDを指定します
  #-------------------------------------------------------------------------- 
  # ※データベースで設定された複数回攻撃は反映されません
  def counter_skill_id
    return 1
  end
  #--------------------------------------------------------------------------
  # ● 魔法反射アニメID　魔法反射時のアニメIDを指定します
  #-------------------------------------------------------------------------- 
  def reflection_anime_id
    return 118
  end
  #--------------------------------------------------------------------------
  # ● 身代わり開始アクション
  #-------------------------------------------------------------------------- 
  def substitute_start_action
    return "身代わり開始"
  end
  #--------------------------------------------------------------------------
  # ● 身代わり終了アクション
  #-------------------------------------------------------------------------- 
  def substitute_end_action
    return "身代わり終了"
  end
  #--------------------------------------------------------------------------
  # ● 身代わりされた側のアクション開始
  #-------------------------------------------------------------------------- 
  def substitute_receiver_start_action
    return "被身代わり開始"
  end
  #--------------------------------------------------------------------------
  # ● 身代わりされた側のアクション終了
  #-------------------------------------------------------------------------- 
  def substitute_receiver_end_action
    return "被身代わり終了"
  end
  #--------------------------------------------------------------------------
  # ● エネミーのレベル  条件分岐などに利用するためのもので、パラメータは反映されません
  #-------------------------------------------------------------------------- 
  def level
    case id
    when -1 # 1番のエネミー
      return 0
    end
    return 0
  end
  
end


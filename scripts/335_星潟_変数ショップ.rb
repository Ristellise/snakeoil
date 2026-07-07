#==============================================================================
# ■ RGSS3 変数ショップ Ver1.00 by 星潟
#------------------------------------------------------------------------------
# 変数の値で購入/売却を行うショップが作成可能になります。
# アイテムの価格設定/売却設定も専用の設定が必要になります。
#------------------------------------------------------------------------------
# ★変数ショップ化
# 
# イベントコマンドのスクリプトで以下のように設定します。
# 
# $game_temp.pointshop = 1
# 
# これで、変数ショップ設定1となり、変数1の値を用いて
# 通常のショップを変数ショップ化します。
#
# このイベントコマンドは、必ずショップのイベントコマンド前に設定して下さい。
# なお、ショップを閉じた後、変数ショップ設定は自動的に消滅します。
#------------------------------------------------------------------------------
# ★アイテムへの設定
# 
# <変数ショップ:1,20,10>
#
# これで、このアイテムは変数ショップの設定が1の場合
# ショップの売物に含まれている場合は、変数1を20消費する事で交換できます。
# また、納品する事で、変数1を10増加させる事が出来ます。
# 
# <変数ショップ:5,200>
#
# これで、このアイテムは変数ショップの設定が5の場合
# ショップの売物に含まれている場合は、変数5を200消費する事で交換できます。
# なお、納品時変数が存在しない為、納品する事は出来ません。
#
# 変数ショップの設定は、1つのアイテムに対し複数設定可能です。
# （ただし、同一アイテムに対し、同一変数ショップ設定の情報を複数行った場合は
#   最後に設定した物が有効になります。）
#==============================================================================
module V_SHOP
  
  #各変数ショップの設定を行います。
  #[1,999,"P","交換する","納品する"]という5つのデータを含む配列で
  #1つの変数ショップの設定となります。
  #最初の「1」は、その変数ショップの変数の値、
  #次の「"P"」は、その変数ショップにおける変数の単位、
  #次の「"交換する"」はショップの「購入する」に該当する文字列、
  #最後の「"納品する"」はショップの「売却する」に該当する文字列です。
  #（「変数の単位」、「購入する」、「売却する」のデータは
  #   文字列の為、必ず""で囲む必要があります）
  #
  #配列内の各データ及び、各配列間のデータは「,」で区切って下さい
  
  C_UNIT = [
  [43,"チケット","交換する","納品する"],
  [2,"SP","受け取る","引き渡す"],
  [3,"点","受け取る","引き渡す"]
  ]
  
  #アイテムに設定する、変数ショップでの買値/売値設定用の
  #キーワードを指定します。
  
  WORD   = "変数ショップ"
  
  #交換必要値が0のアイテムを売買品の一覧から除外するかを設定します。
  #trueで表示 falseで除外
  
  ZERO   = false
  
end
class Game_Temp
  attr_accessor :pointshop
  #--------------------------------------------------------------------------
  # ショップ設定を取得
  #--------------------------------------------------------------------------
  def pcu
    
    #キャッシュ情報が存在する場合はキャッシュ情報を返す。
    
    return @pcu if @pcu != nil
    
    #ハッシュを作成
    
    @pcu = {}
    
    #変数ショップデータの基本キャッシュを生成。
    
    V_SHOP::C_UNIT.each do |array|
      @pcu[array[0].to_s.to_sym] = [array[1],array[2],array[3]]
    end
    
    #キャッシュ情報を返す。
    
    @pcu
  end
end
class Game_Party < Game_Unit
  #--------------------------------------------------------------------------
  # 所持金の増加（減少）
  #--------------------------------------------------------------------------
  alias gain_gold_pointshop gain_gold
  def gain_gold(amount)
    
    #変数ショップが有効な場合は変数の値を増減させる。
    
    if $game_temp.pointshop != nil
      $game_variables[$game_temp.pointshop] = [
      [$game_variables[$game_temp.pointshop] + amount, 0
      ].max, max_gold].min
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      gain_gold_pointshop(amount)
    end
  end
if defined? gold
  #--------------------------------------------------------------------------
  # goldが定義されている場合
  #--------------------------------------------------------------------------
  alias gold_pointshop gold
  def gold
    
    #変数ショップが有効な場合は各変数ショップの設定に従う。
    
    if $game_temp.pointshop != nil
      $game_variables[$game_temp.pointshop]
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      gold_pointshop
    end
  end
else
  #--------------------------------------------------------------------------
  # goldが定義されていない場合
  #--------------------------------------------------------------------------
  def gold
    
    #変数ショップが有効な場合は各変数ショップの設定に従う。
    
    if $game_temp.pointshop != nil
      $game_variables[$game_temp.pointshop]
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      @gold
    end
  end
end
end
class Window_Command < Window_Selectable
  #--------------------------------------------------------------------------
  # もしも変数ショップの値が設定されていない場合は
  # 購入/売却の文字列を専用の物に変更する。
  #--------------------------------------------------------------------------
  alias add_command_pointshop add_command
  def add_command(name, symbol, enabled = true, ext = nil)
    
    #本当の名前を取得。
    
    true_name = name
    
    #変数ショップが有効な場合は、名前によって本当の名前を書き換える。
    
    if $game_temp.pointshop != nil
      case name
      when Vocab::ShopBuy
        true_name = $game_temp.pcu[$game_temp.pointshop.to_s.to_sym][1]
      when Vocab::ShopSell
        true_name = $game_temp.pcu[$game_temp.pointshop.to_s.to_sym][2]
      end
    end
    
    #本当の名前を使用してコマンドを追加。
    
    add_command_pointshop(true_name, symbol, enabled, ext)
  end
end
class Window_ItemList < Window_Selectable
  #--------------------------------------------------------------------------
  # アイテムリストの作成
  #--------------------------------------------------------------------------
  alias make_item_list_pointshop make_item_list
  def make_item_list
    
    #本来の処理を行う。
    
    make_item_list_pointshop
    
    #変数ショップが有効でなおかつ
    #変数交換必要数が0のアイテムを除外する設定の場合は
    #そのアイテムをデータから除外する
    
    return if !$game_temp.pointshop or V_SHOP::ZERO
    return if !SceneManager.scene_is?(Scene_Shop)
    data = []
    @data.each do |item|
      data.push(item) if item.price == 0
    end
    data.each do |item|
      @data.delete(item)
    end
  end
end
class Window_ShopBuy < Window_Selectable
  #--------------------------------------------------------------------------
  # アイテムリストの作成
  #--------------------------------------------------------------------------
  alias make_item_list_pointshop make_item_list
  def make_item_list
    
    #本来の処理を行う。
    
    make_item_list_pointshop
    
    #変数ショップが有効でなおかつ
    #変数交換必要数が0のアイテムを除外する設定の場合は
    #そのアイテムをデータから除外する
    
    return if !$game_temp.pointshop or V_SHOP::ZERO
    data = []
    @data.each do |item|
      data.push(item) if item.price == 0
    end
    data.each do |item|
      @data.delete(item)
      @price.delete(item)
    end
  end
end
class Window_ShopSell < Window_ItemList
  #--------------------------------------------------------------------------
  # アイテムを許可状態で表示するかどうか
  #--------------------------------------------------------------------------
  alias enable_pointshop? enable?
  def enable?(item)
    
    #本来の設定＋変数ショップ依存設定が有効な場合のみ許可する。
    
    enable_pointshop?(item) && p_shop_sellable(item)
    
  end
  #--------------------------------------------------------------------------
  # 変数ショップ依存設定を取得
  #--------------------------------------------------------------------------
  def p_shop_sellable(item)
    
    #変数ショップが有効な場合は納品時変数が0より大きい場合のみ有効。
    
    if $game_temp.pointshop != nil
      item.p_price_sell > 0
    else
      
      #変数ショップが無効な場合は無条件でtrue。
      
      true
    end
  end
end
class Scene_MenuBase
  #--------------------------------------------------------------------------
  # 終了処理
  #--------------------------------------------------------------------------
  alias terminate_pointshop terminate
  def terminate
    
    #通常の処理を行う。
    
    terminate_pointshop
    
    #変数ショップ情報を消去する。
    
    $game_temp.pointshop = nil
  end
end
class Scene_Shop < Scene_MenuBase
  #--------------------------------------------------------------------------
  # 売却額/変数交換値を取得
  #--------------------------------------------------------------------------
  alias selling_price_pointshop selling_price
  def selling_price
    
    #変数ショップが有効な場合は納品時変数を返す。
    
    if $game_temp.pointshop != nil
      @item.p_price_sell
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      selling_price_pointshop
    end
  end
end
class << Vocab
  #--------------------------------------------------------------------------
  # 通過単位/変数単位を取得
  #--------------------------------------------------------------------------
  alias currency_unit_pointshop currency_unit
  def currency_unit
    
    #変数ショップが有効な場合は変数単位を返す。
    
    if $game_temp.pointshop != nil
      $game_temp.pcu[$game_temp.pointshop.to_s.to_sym][0]
    else
      
      #変数ショップが無効な場合はお金の単位を返す。
      
      currency_unit_pointshop
    end
  end
end
class RPG::EquipItem < RPG::BaseItem
  #--------------------------------------------------------------------------
  # priceが定義されている場合
  #--------------------------------------------------------------------------
if defined? price
  alias price_pointshop price
  def price
    
    #変数ショップが有効な場合は変数交換必要数を返す。
    #変数交換必要数が存在しない場合は0を返す。
    
    if $game_temp.pointshop != nil
      symbol_data = $game_temp.pointshop.to_s.to_sym
      self.p_price_data[symbol_data] != nil ? self.p_price_buy[symbol_data] : 0
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      price_pointshop
    end
  end
else
  #--------------------------------------------------------------------------
  # priceが定義されていない場合
  #--------------------------------------------------------------------------
  def price
    
    #変数ショップが有効な場合は変数交換必要数を返す。
    #変数交換必要数が存在しない場合は0を返す。
    
    if $game_temp.pointshop != nil
      self.p_price_buy
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      @price
    end
  end
end
  #--------------------------------------------------------------------------
  # 変数交換必要数を取得
  #--------------------------------------------------------------------------
  def p_price_buy
    
    #シンボルデータを取得。
    
    symbol_data = $game_temp.pointshop.to_s.to_sym
    
    #変数交換必要数が存在する場合はそれを、存在しない場合は0を返す。
    
    p_price[symbol_data] != nil ? p_price[symbol_data][0] : 0
  end
  #--------------------------------------------------------------------------
  # 納品時変数取得数を取得
  #--------------------------------------------------------------------------
  def p_price_sell
    
    #シンボルデータを取得。
    
    symbol_data = $game_temp.pointshop.to_s.to_sym
    
    #納品時変数取得数が存在する場合はそれを、存在しない場合は0を返す。
    
    p_price[symbol_data] != nil ? p_price[symbol_data][1] : 0
  end
  #--------------------------------------------------------------------------
  # 変数ショップで使用する情報を取得
  #--------------------------------------------------------------------------
  def p_price
    
    #キャッシュが存在する場合はキャッシュを返す。
    
    return @p_price if @p_price != nil
    
    #ハッシュを生成。
    
    @p_price = {}
    
    #メモ欄からデータを取得。
    
    self.note.each_line do |l|
      data = l.scan(/<#{V_SHOP::WORD}[：:](\S+)>/).flatten
      if data != nil && !data.empty?
        data = data[0].to_s
        data = data.split(/\s*,\s*/)
        case data.size
        #2の場合は納品時変数取得数を0にする。
        when 2;@p_price[data[0].to_sym] = [data[1].to_i, 0]
        #3の場合は納品時変数取得数を設定された値にする。
        when 3;@p_price[data[0].to_sym] = [data[1].to_i, data[2].to_i]
        end
      end
    end
    return @p_price
  end
end
class RPG::Item < RPG::UsableItem
  #--------------------------------------------------------------------------
  # priceが定義されている場合
  #--------------------------------------------------------------------------
if defined? price
  alias price_pointshop price
  def price
    
    #変数ショップが有効な場合は変数交換必要数を返す。
    #変数交換必要数が存在しない場合は0を返す。
    
    if $game_temp.pointshop != nil
      symbol_data = $game_temp.pointshop.to_s.to_sym
      self.p_price_data[symbol_data] != nil ? self.p_price_buy[symbol_data] : 0
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      price_pointshop
    end
  end
else
  #--------------------------------------------------------------------------
  # priceが定義されていない場合
  #--------------------------------------------------------------------------
  def price
    
    #変数ショップが有効な場合は変数交換必要数を返す。
    #変数交換必要数が存在しない場合は0を返す。
    
    if $game_temp.pointshop != nil
      self.p_price_buy
    else
      
      #変数ショップが無効な場合は通常の処理を行う。
      
      @price
    end
  end
end
  #--------------------------------------------------------------------------
  # 変数交換必要数を取得
  #--------------------------------------------------------------------------
  def p_price_buy
    
    #シンボルデータを取得。
    
    symbol_data = $game_temp.pointshop.to_s.to_sym
    
    #変数交換必要数が存在する場合はそれを、存在しない場合は0を返す。
    
    p_price[symbol_data] != nil ? p_price[symbol_data][0] : 0
  end
  #--------------------------------------------------------------------------
  # 納品時変数取得数を取得
  #--------------------------------------------------------------------------
  def p_price_sell
    
    #シンボルデータを取得。
    
    symbol_data = $game_temp.pointshop.to_s.to_sym
    
    #納品時変数取得数が存在する場合はそれを、存在しない場合は0を返す。
    
    p_price[symbol_data] != nil ? p_price[symbol_data][1] : 0
  end
  #--------------------------------------------------------------------------
  # 変数ショップで使用する情報を取得
  #--------------------------------------------------------------------------
  def p_price
    
    #キャッシュが存在する場合はキャッシュを返す。
    
    return @p_price if @p_price != nil
    
    #ハッシュを生成。
    
    @p_price = {}
    
    #メモ欄からデータを取得。
    
    self.note.each_line do |l|
      data = l.scan(/<#{V_SHOP::WORD}[：:](\S+)>/).flatten
      if data != nil && !data.empty?
        data = data[0].to_s
        data = data.split(/\s*,\s*/)
        case data.size
        #2の場合は納品時変数取得数を0にする。
        when 2;@p_price[data[0].to_sym] = [data[1].to_i, 0]
        #3の場合は納品時変数取得数を設定された値にする。
        when 3;@p_price[data[0].to_sym] = [data[1].to_i, data[2].to_i]
        end
      end
    end
    return @p_price
  end
end

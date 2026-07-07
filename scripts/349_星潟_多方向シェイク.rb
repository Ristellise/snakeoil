#==============================================================================
# ■ RGSS3 多方向シェイク Ver2.01　by 星潟
#------------------------------------------------------------------------------
# 通常の画面のシェイクを任意に多方向シェイクへと変化させます。
# 
# イベントコマンドのスクリプトでshake_type(n)と記入して下さい。
# nを-2とすると規則正しい縦方向シェイクになります。
# nを-1とすると規則正しい多方向シェイクになります。
# nを0とすると横（通常）のシェイクになります。
# nを1とすると不規則な多方向シェイクになります。
# nを2とすると不規則な縦方向シェイクになります。
# nを3とすると不規則な横方向シェイクになります。
#==============================================================================
module SHAKE_Y
  
  #多方向シェイクをマップ画面で有効にするか？（true 有効/false 無効）
  
  MAP    = true
  
  #多方向シェイクを戦闘画面で有効にするか？（true 有効/false 無効）
  #trueの場合、パーティー内キャラクターがダメージを受けた際のシェイクも多方向化されます。
  
  BATTLE = true
  
end
class Game_Screen
  #--------------------------------------------------------------------------
  # シェイク変更用
  #--------------------------------------------------------------------------
  def shake=(v)
    @shake = v
  end
end
class Spriteset_Map
  #--------------------------------------------------------------------------
  # ビューポート更新
  #--------------------------------------------------------------------------
  alias update_viewports_y_shake update_viewports
  def update_viewports
    shake_y if SHAKE_Y::MAP && $game_party.shake_y.abs % 3 != 0
    f = $game_party.shake_y.abs == 2
    if f or ($game_party.shake_y > 0 && rand(3) == 0)
      lx = $game_map.screen.shake
      $game_map.screen.shake = 0
    end
    update_viewports_y_shake
    $game_map.screen.shake = lx if f
  end
  #--------------------------------------------------------------------------
  # 縦方向シェイク
  #--------------------------------------------------------------------------
  def shake_y
    if $game_party.shake_y < 0
      @viewport1.oy = $game_map.screen.shake
    else
      @viewport1.oy = rand(2) > 0 ? - $game_map.screen.shake : $game_map.screen.shake if rand(3) > 0
    end
  end
end
class Spriteset_Battle
  #--------------------------------------------------------------------------
  # ビューポート更新
  #--------------------------------------------------------------------------
  alias update_viewports_y_shake update_viewports
  def update_viewports
    shake_y if SHAKE_Y::BATTLE && $game_party.shake_y.abs % 3 != 0
    f = $game_party.shake_y.abs == 2
    if f or ($game_party.shake_y > 0 && rand(3) == 0)
      lx = $game_troop.screen.shake
      $game_troop.screen.shake = 0
    end
    update_viewports_y_shake
    $game_troop.screen.shake = lx if f
  end
  #--------------------------------------------------------------------------
  # 縦方向シェイク
  #--------------------------------------------------------------------------
  def shake_y
    if $game_party.shake_y < 0
      @viewport1.oy = $game_troop.screen.shake
    else
      @viewport1.oy = rand(2) > 0 ? - $game_troop.screen.shake : $game_troop.screen.shake if rand(3) > 0
    end
  end
end
class Game_Interpreter
  #--------------------------------------------------------------------------
  # シェイクタイプ変更
  #--------------------------------------------------------------------------
  def shake_type(n)
    $game_party.shake_y = n
  end
end
class Game_Party < Game_Unit
  attr_accessor :shake_y
  #--------------------------------------------------------------------------
  # 縦方向シェイクフラグ
  #--------------------------------------------------------------------------
  def shake_y
    @shake_y ||= 0
  end
end
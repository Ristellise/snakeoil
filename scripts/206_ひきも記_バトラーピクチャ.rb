#==============================================================================
# ★ RGSS3_バトラーピクチャ Ver1.01
#==============================================================================
=begin

作者：tomoaky
webサイト：ひきも記 (http://hikimoki.sakura.ne.jp/)

バトラー画像をピクチャとして表示するスクリプトコマンドを追加します。
Graphics/Pictures フォルダにバトラー画像を用意する必要がなくなります。

  show_bp(id, name, x, y, origin, zoom_x, zoom_y, opacity, hue, blend_type)
  イベントコマンド『スクリプト』で実行すると、ピクチャ機能を使って
  指定したバトラー画像を表示することができます。
  例：show_bp(1, "Succubus", 272, 208, 1)
  　　サキュバスの画像を画面中央に１番のピクチャとして表示する
  id          何番のピクチャとして表示するか
  x           表示する座標（横方向）
  y           表示する座標（縦方向）
  origin      原点（0 = 左上 / 1 = 中心 / 2 = 足元）
  zoom_x      拡大率（横方向）、100 で原寸大
  zoom_y      拡大率（縦方向）、100 で原寸大
  opacity     不透明度（0 ～ 255）
  hue         色調（0 ～ 360）
  blend_type  合成方法（0 = 通常 / 1 = 加算 / 2 = 減算）

  origin 以降の引数は省略が可能です。
  
  show_bp の代わりに show_bp_b を使うことで息遣い演出を付加できます。
  show_bp_b では origin の値が無視され、強制的に 2 になります。

2012.04.03  Ver1.01
  ・バトラーピクチャを表示した後、同じ番号で通常のピクチャ表示を
  　実行するとエラー落ちする不具合を修正

2012.01.16  Ver1.0
  公開

=end

#==============================================================================
# ■ Game_Picture
#==============================================================================
class Game_Picture
  #--------------------------------------------------------------------------
  # ● 公開インスタンス変数
  #--------------------------------------------------------------------------
  attr_accessor :battler_hue              # バトラー表示フラグ
  attr_accessor :breath                   # 息遣いフラグ
  #--------------------------------------------------------------------------
  # ● ピクチャの表示
  #--------------------------------------------------------------------------
  alias tmbtlpict_game_picture_show show
  def show(name, origin, x, y, zoom_x, zoom_y, opacity, blend_type)
    tmbtlpict_game_picture_show(name, origin, x, y, zoom_x, zoom_y,
      opacity, blend_type)
    @battler_hue = nil
    @breath = false
  end
end

#==============================================================================
# ■ Game_Interpreter
#==============================================================================
class Game_Interpreter
  #--------------------------------------------------------------------------
  # ○ バトラーピクチャの表示
  #--------------------------------------------------------------------------
  def show_bp(id, name, x, y, origin = 0, zoom_x = 100, zoom_y = 100,
      opacity = 255, hue = 0, blend_type = 0)
    $game_map.screen.pictures[id].show(name, origin, x, y, zoom_x, zoom_y,
      opacity, blend_type)
    $game_map.screen.pictures[id].battler_hue = hue
  end
  #--------------------------------------------------------------------------
  # ○ 息遣い付きバトラーピクチャの表示
  #--------------------------------------------------------------------------
  def show_bp_b(id, name, x, y, origin = 2, zoom_x = 100, zoom_y = 100,
      opacity = 255, hue = 0, blend_type = 0)
    $game_map.screen.pictures[id].show(name, 2, x, y, zoom_x, zoom_y,
      opacity, blend_type)
    $game_map.screen.pictures[id].battler_hue = hue
    $game_map.screen.pictures[id].breath = true
  end
end

#==============================================================================
# ■ Sprite_Picture
#==============================================================================
class Sprite_Picture
  #--------------------------------------------------------------------------
  # ● 転送元ビットマップの更新
  #--------------------------------------------------------------------------
  alias tmbtlpict_sprite_picture_update_bitmap update_bitmap
  def update_bitmap
    if @picture.name.empty?
      self.bitmap = nil
    else
      if @picture.battler_hue
        self.bitmap = Cache.battler(@picture.name, @picture.battler_hue)
      else
        tmbtlpict_sprite_picture_update_bitmap
      end
    end
  end
  #--------------------------------------------------------------------------
  # ● 原点の更新
  #--------------------------------------------------------------------------
  alias tmbtlpict_sprite_picture_update_origin update_origin
  def update_origin
    if @picture.origin == 2
      self.ox = bitmap.width / 2
      self.oy = bitmap.height
    else
      tmbtlpict_sprite_picture_update_origin
    end
  end
  #--------------------------------------------------------------------------
  # ● 拡大率の更新
  #--------------------------------------------------------------------------
  alias tmbtlpict_sprite_picture_update_zoom update_zoom
  def update_zoom
    tmbtlpict_sprite_picture_update_zoom
    if @picture.breath
      unless @zoom_max
        @zoom_max   = rand(30) + 150
        @zoom_count = rand(@zoom_max)
      end
      @zoom_count = 0 if (@zoom_count += 1) == @zoom_max
      f = Math.sin(Math::PI * @zoom_count / (@zoom_max / 2))
      self.zoom_y += f * 0.015 + 0.015
    end
  end
end




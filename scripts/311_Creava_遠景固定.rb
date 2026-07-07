#=========================================================================
 #==============================================================================
 # ■ Spriteset_Map
 #------------------------------------------------------------------------------
 # 　マップ画面のスプライトやタイルマップなどをまとめたクラスです。このクラスは
# Scene_Map クラスの内部で使用されます。
#==============================================================================

class Spriteset_Map
 #--------------------------------------------------------------------------
 # ▽ 遠景の更新
# ※ 再定義しています。
# これ以前に alias とかしてても全て無効になりますので注意。
#--------------------------------------------------------------------------
def update_parallax
 if @parallax_name != $game_map.parallax_name
 @parallax_name = $game_map.parallax_name
 @parallax.bitmap.dispose if @parallax.bitmap
 @parallax.bitmap = Cache.parallax(@parallax_name)
 Graphics.frame_reset
 end
 # 遠景床の固定処理
if /^yuka/ =~ @parallax_name
 @parallax.ox = $game_map.display_x * 32
 @parallax.oy = $game_map.display_y * 32
 # それ以外は通常の処理
else
 @parallax.ox = $game_map.parallax_ox(@parallax.bitmap)
 @parallax.oy = $game_map.parallax_oy(@parallax.bitmap)
 end
 end
 end

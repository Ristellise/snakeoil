
#==============================================================================
 # ■ Sprite_Battler
 #------------------------------------------------------------------------------
 # バトラー表示用のスプライトです。
#==============================================================================
class Sprite_Battler < Sprite_Base
 #--------------------------------------------------------------------------
 # ● オブジェクト初期化
#--------------------------------------------------------------------------
def initialize(viewport, battler = nil)
 initialize_sprite_battler_n03(viewport, battler)
 @real_x = @real_y = 0
 update_bitmap if @battler != nil
 @hidden_enemy_appear_ok = false
 end
 #--------------------------------------------------------------------------
 # ● 新しいエフェクトの設定
#--------------------------------------------------------------------------
def setup_new_effect
 if !@battler_visible && @battler.alive?
 start_effect(:appear)
 @hidden_enemy_appear_ok = true
 end
 if @battler_visible && @battler.sprite_effect_type
 start_effect(@battler.sprite_effect_type)
 @battler.sprite_effect_type = nil
 end
 end
 #--------------------------------------------------------------------------
 # ● 可視状態の初期化 ★再定義
#--------------------------------------------------------------------------
def init_visibility
 @battler_visible = @battler.alive?
 @battler_visible = true if @battler.sv.state(1) != "敵コラプス"
 #~ @battler_visible = false if @battler.hidden?
 @battler_visible = true if @hidden_enemy_appear_ok
 #~ @battler.sv.opacity = 0 unless @battler_visible
 self.opacity = 0 unless @battler_visible
 self.opacity = 255 if @battler_visible
 @battler.sv.weapon_visible = @battler_visible
 end
 end

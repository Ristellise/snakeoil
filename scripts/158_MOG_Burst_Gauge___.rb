#==============================================================================
# +++ MOG - Burst Mode (1.2) +++
#==============================================================================
# By Moghunter 
# https://atelierrgss.wordpress.com/
#==============================================================================
# Adiciona o sistema de Burst Mode. No Burst Mode os personagens ganham algumas
# bonificações e a possibilidade usar as Burst Skills.
#==============================================================================

#==============================================================================
# ------ COMANDOS ÚTEIS ------
#==============================================================================

#==============================================================================
# ● Mudar a Burst Skill do personagem no meio do jogo.
#==============================================================================
#
#  actor_burst_skill_id(ACTOR_ID ,SKILL_ID)
#
#==============================================================================
# ● Aumentar ou diminuir o medidor de Burst antes da batalha.
#==============================================================================
#
#  gain_burst_gauge(value)
#
#==============================================================================
# ● Aumentar ou diminuir o medidor de Burst SKILL antes da batalha.
#==============================================================================
#  
#  gain_burst_skill_gauge(value)
#
#==============================================================================
# ● Ativar ou desativar o Burst Mode.
#==============================================================================
# 
#  enable_burst_mode(true)
#
#==============================================================================
# ● Ativar ou desativar a Burst Skill.
#==============================================================================
# 
#  enable_burst_skill(true)
#
#==============================================================================
# ● Para definir um valor específico da quantidade de Burst Point ganho
#   em uma habilidade específica, use a tag abaixo na caixa de notas.
#==============================================================================
#
#   <Burst Points = X>
#
#
#==============================================================================
# ● Para definir um valor específico da quantidade de Burst Skill ganho.
#==============================================================================
#
#   <Burst Skill Points = X>
#
#==============================================================================

#==============================================================================
# ● Histórico (Version History)
#==============================================================================
# v 1.1 - Melhoria na codificação.
#==============================================================================

$imported = {} if $imported.nil?
$imported[:mog_burst_mode] = true

module MOG_BURST_MODE
  #Ativar o Burst Mode. 
  ENABLE_BURST_MODE = true
  #Ativar a Burst Skill.
  ENABLE_BURST_SKILL = true
  #Zerar o medidor Burst após a batalha.
  RESET_BURST_GAUGE_AFTER_BATTLE = true
  #Zerar o medidor de Burst SKILL após a batalha.
  RESET_BURST_SKILL_AFTER_BATTLE = true  
  # Definição inicial das Burst Skills.
  # É possível mudar a burst skill durante o jogo, usando o código abaixo.
  #
  # actor_burst_skill_id(ACTOR_ID ,SKILL_ID)
  #
  INITIAL_BURST_SKILL = {
  1 => 489,
  2 => 494,
  3 => 499,
  4 => 504,
  5 => 509,
  6 => 514,
  7 => 519,
  8 => 524,
  9 => 529,
  10 => 535
  }
  #Ativar a bonificação de poder de ataque.
  ENABLE_BURST_POWER = true
  #Definição da porcentagem  do poder de ataque.
  BURST_POWER_PERC = 0
  #Ativar a bonificação de poder de defesa.
  ENABLE_BURST_DEFENSE = true
  #Definição da porcentagem  do valor de defesa.
  BURST_DEFENSE_PERC = 0
  #Quantidade de pontos ganhos no medidor de Burst.
  BURST_GAUGE_POINTS = 5
  #Quantidade de pontos ganhos no medidor de Burst SKILL.
  BURST_GAUGE_SKILL_POINTS = 15
  #Diminuir o Burst Points quando o personagem receber dano.
  ENABLE_ACTOR_DAMAGE_POINT = true
  #Ativar o effeito Burst no Background.
  ENABLE_BACKGROUND_EFFECT = false
  #Definição do valor da posição Z dos sprites;
  POSITION_Z = 50 
  #Definição da posição X & Y dos sprites.
  LAYOUT_POSITION = [350,363] 
  METER_POSITION = [3,5]
  NUMBER_POSITION = [181,0]
  EX_LAYOUT_POSITION = [50,13]
  EX_METER_POSITION = [2,5]
  EX_MAX_POSITION = [45,-10]
  #Definição do texto apresentado na Hud.
  BURST_MODE_WORD = "Burst Mode"
  BURST_MODE_WORD_POSITION = [40,-10]
  BURST_SKILL_WORD = "Overdrive"
  BURST_SKILL_WORD_POSITION = [45,-10]
  BURST_FONT_SIZE = 16
  #Velocidade da animação do medidor. 
  METER_ANIMATION_SPEED  = 0.5 
end


#==============================================================================
# ■ Game Actor
#==============================================================================
class Game_Actor < Game_Battler
  
  attr_accessor :burst_skill
 
  #--------------------------------------------------------------------------
  # ● Setup
  #--------------------------------------------------------------------------
  alias mog_burst_skill_setup setup
  def setup(actor_id)
      mog_burst_skill_setup(actor_id)
      @burst_skill = MOG_BURST_MODE::INITIAL_BURST_SKILL[@actor_id]
  end
  
end

#==============================================================================
# ■ Game System
#==============================================================================
class Game_System
  attr_accessor :burstgauge
  attr_accessor :burstgauge_data
  attr_accessor :burst_active
  attr_accessor :burstskill
  attr_accessor :burstskill_data  
  attr_accessor :burstskill_active
  
  #--------------------------------------------------------------------------
  # ● Initialize
  #--------------------------------------------------------------------------
  alias mog_burstgauge_initialize initialize
  def initialize
      @burstgauge = 0
      @burstgauge_data = [false,MOG_BURST_MODE::LAYOUT_POSITION[0],MOG_BURST_MODE::LAYOUT_POSITION[1],false]
      @burst_active = MOG_BURST_MODE::ENABLE_BURST_MODE
      @burstskill = 0
      @burstskill_data = [false,MOG_BURST_MODE::LAYOUT_POSITION[0],MOG_BURST_MODE::LAYOUT_POSITION[1],false,nil]
      @burstskill_active = MOG_BURST_MODE::ENABLE_BURST_SKILL
      mog_burstgauge_initialize
  end

  #--------------------------------------------------------------------------
  # ● Burstgauge
  #--------------------------------------------------------------------------
  def burstgauge
      [[@burstgauge, 0].max, 100].min
  end
  
  #--------------------------------------------------------------------------
  # ● Burstskill
  #--------------------------------------------------------------------------
  def burstskill
      [[@burstskill, 0].max, 100].min
  end  
  
  #--------------------------------------------------------------------------
  # ● Burst Attack
  #--------------------------------------------------------------------------
  def burst_attack?(battler)
      return false if !$game_system.burst_active
      return false if !$game_system.burstskill_active
      return false if !$game_system.burstskill_data[0]
      return false if !$game_system.burstgauge_data[0]
      return false if $game_system.burstskill < 100
      return false if battler.is_a?(Game_Enemy)
      return false if battler.burst_skill == nil
      skill = $data_skills[battler.burst_skill] rescue nil
      return false if !battler.skill_cost_payable?(skill) if skill
      return true
  end

  #--------------------------------------------------------------------------
  # ● Burst Skill
  #--------------------------------------------------------------------------
  def burst_skill?(skill_id)
      MOG_BURST_MODE::INITIAL_BURST_SKILL.each do |skill| 
      return true if skill_id == skill[1] ; end
      return false   
  end
  
end

#==============================================================================
# ■ Game Interpreter
#==============================================================================
class Game_Interpreter
  
  #--------------------------------------------------------------------------
  # ● Enable Burst Mode
  #--------------------------------------------------------------------------
  def enable_burst_mode(value = true)
      $game_system.burst_active = value
  end
  
  #--------------------------------------------------------------------------
  # ● Enable Burst Skill
  #--------------------------------------------------------------------------
  def enable_burst_skill(value = true)
      $game_system.burstskill_active = value
  end
  
  #--------------------------------------------------------------------------
  # ● Gain Burst Skill Gauge
  #--------------------------------------------------------------------------
  def gain_burst_skill_gauge(value)
      return if !$game_system.burst_active
      $game_system.burstskill += value
      $game_system.burstskill_data[0] = true if $game_system.burstskill >= 100
      $game_system.burstskill_data[3] = false
  end
  
  #--------------------------------------------------------------------------
  # ● Gain Burst Gauge
  #--------------------------------------------------------------------------
  def gain_burst_gauge(value)
      return if !$game_system.burst_active
      return if !$game_system.burstskill_active
      $game_system.burstgauge += value
      $game_system.burstgauge_data[0] = true if $game_system.burstgauge >= 100
      $game_system.burstgauge_data[3] = false
  end  
  
  #--------------------------------------------------------------------------
  # ● Actor Burst Skill ID
  #--------------------------------------------------------------------------
  def actor_burst_skill_id(actor_id,skill_id)
      $game_party.members[actor_id].burst_skill = skill_id rescue nil
  end
  
  #--------------------------------------------------------------------------
  # ● Burst Gauge Position
  #--------------------------------------------------------------------------
  def burstgauge_position(x,y)
      $game_system.burstgauge_data[1] = x
      $game_system.burstgauge_data[2] = y
  end
  
end

#==============================================================================
# ■ Battle Manager
#==============================================================================
class << BattleManager
 
  #--------------------------------------------------------------------------
  # ● Process Victory
  #--------------------------------------------------------------------------      
  alias mog_burstgauge_process_victory process_victory
  def process_victory
     $game_temp.battle_end = true
     mog_burstgauge_process_victory
  end
   
  #--------------------------------------------------------------------------
  # ● Process Defeat
  #--------------------------------------------------------------------------      
  alias mog_burstgauge_process_defeat process_defeat
  def process_defeat
      $game_temp.battle_end = true
      mog_burstgauge_process_defeat
  end
  
  #--------------------------------------------------------------------------
  # ● Process Abort
  #--------------------------------------------------------------------------      
  alias mog_burstgauge_process_abort process_abort
  def process_abort
      $game_temp.battle_end = true
      mog_burstgauge_process_abort
  end
  
end

#==============================================================================
# ■ Game Temp
#==============================================================================
class Game_Temp
  
  attr_accessor :battle_end 
  #--------------------------------------------------------------------------
  # ● Initialize
  #--------------------------------------------------------------------------  
  alias mog_burstgauge_initialize initialize
  def initialize
      @battle_end = false
      mog_burstgauge_initialize
  end
  
end

#==============================================================================
# ■ Spriteset Battle
#==============================================================================
class Spriteset_Battle

  #--------------------------------------------------------------------------
  # ● Initialize
  #--------------------------------------------------------------------------
  alias mog_burstgauge_initialize initialize
  def initialize
      mog_burstgauge_initialize
      create_burstgauge
  end

  #--------------------------------------------------------------------------
  # ● Dispose
  #--------------------------------------------------------------------------
  alias mog_burstgauge_dispose dispose
  def dispose
      mog_burstgauge_dispose
      dispose_burstgauge
  end

  #--------------------------------------------------------------------------
  # ● Update
  #--------------------------------------------------------------------------
  alias mog_burstgauge_update update
  def update
      mog_burstgauge_update
      update_burstgauge
  end

  #--------------------------------------------------------------------------
  # ● Create BurstGauge
  #--------------------------------------------------------------------------
  def create_burstgauge
      @burstgauge = Sprite_Burst_Gauge.new
  end

  #--------------------------------------------------------------------------
  # ● Dispose Burst Gauge
  #--------------------------------------------------------------------------
  def dispose_burstgauge
      return if !@burstgauge
      @burstgauge.dispose
  end

  #--------------------------------------------------------------------------
  # ● Update Burst Gauge
  #--------------------------------------------------------------------------
  def update_burstgauge
      return if !@burstgauge
      @burstgauge.update  
  end  

  #--------------------------------------------------------------------------
  # ● Create Battleback2
  #--------------------------------------------------------------------------
  alias mog_burst_mode_create_battleback2 create_battleback2
  def create_battleback2
      mog_burst_mode_create_battleback2
      if MOG_BURST_MODE::ENABLE_BACKGROUND_EFFECT
         @back2_sprite.blend_type = $game_system.burstgauge_data[0] ? 2 : 0
      end
  end
  
  #--------------------------------------------------------------------------
  # ● Update Battleback2
  #--------------------------------------------------------------------------
  alias mog_burst_mode_update_battleback2 update_battleback2
  def update_battleback2
      if MOG_BURST_MODE::ENABLE_BACKGROUND_EFFECT
         @back2_sprite.blend_type = $game_system.burstgauge_data[0] ? 2 : 0
      end   
      mog_burst_mode_update_battleback2
  end  
  
end

#==============================================================================
# ■ Sprite Burst Gauge
#==============================================================================
class Sprite_Burst_Gauge
  include MOG_BURST_MODE
  
  #--------------------------------------------------------------------------
  # ● Initialize
  #--------------------------------------------------------------------------
  def initialize
      clear_burst_parameters(true) ; $game_temp.battle_end = false
      pre_cache ; create_layout ; create_meter ; create_number
      create_layout_ex ; create_meter_ex ; create_max ; create_burst_mode
      update_visible_real
  end

  #--------------------------------------------------------------------------
  # ● Pre Cache
  #--------------------------------------------------------------------------
  def pre_cache
      @ovd_image = []
      @ovd_image.push(Cache.system("Burstgauge_Layout"))
      @ovd_image.push(Cache.system("Burstgauge_Meter"))
      @ovd_image.push(Cache.system("Burstgauge_Number"))
      @ovd_image.push(Cache.system("Burstskill_Layout")) 
  end  
  
  #--------------------------------------------------------------------------
  # ● Create Layout
  #--------------------------------------------------------------------------
  def create_layout
      @layout = Sprite.new ; @layout.bitmap = @ovd_image[0].dup
      @layout.x = $game_system.burstgauge_data[1] 
      @layout.y = $game_system.burstgauge_data[2]
      @layout.z = POSITION_Z ; @layout.opacity = 0
  end
  
  #--------------------------------------------------------------------------
  # ● Create Meter
  #--------------------------------------------------------------------------
  def create_meter
      @meter = Sprite.new
      @meter_cw = @ovd_image[1].width / 3 ; @meter_ch = @ovd_image[1].height / 3
      @meter.bitmap = Bitmap.new(@meter_cw,@meter_ch)
      @meter_f = [0,@meter_cw * 2]
      @meter.x = @layout.x + METER_POSITION[0]
      @meter.y = @layout.y + METER_POSITION[1]
      @meter.z = @layout.z + 1 ; @meter.opacity = 0
  end
  
  #--------------------------------------------------------------------------
  # ● Update Meter
  #--------------------------------------------------------------------------
  def update_meter
      @meter.bitmap.clear
      rw = @meter_cw * $game_system.burstgauge / 100
      rh = !$game_system.burstgauge_data[0] ? 0 : @meter_ch
      mrect = Rect.new(@meter_f[0],rh,rw,@meter_ch)
      @meter.bitmap.blt(0,0,@ovd_image[1],mrect)
      @meter_f[0] += METER_ANIMATION_SPEED
      @meter_f[0] = 0 if @meter_f[0] > @meter_f[1]
  end 
    
  #--------------------------------------------------------------------------
  # ● Create Number
  #--------------------------------------------------------------------------
  def create_number
      @number_value = 0
      @number = Sprite.new
      @number_cw = @ovd_image[2].width / 10 ; @number_ch = @ovd_image[2].height
      @number.bitmap = Bitmap.new(@number_cw * 3,@number_ch)
      @number.x = @layout.x + NUMBER_POSITION[0]
      @number.y = @layout.y + NUMBER_POSITION[1]
      @number.z = @layout.z + 2 ; @number.opacity = 0
      refresh_number
  end  
  
  #--------------------------------------------------------------------------
  # ● Refresh Number
  #--------------------------------------------------------------------------
  def refresh_number
      @number.bitmap.clear
      @number_value = $game_system.burstgauge
      number = @number_value.abs.to_s.split(//)
      @number.x = @layout.x + NUMBER_POSITION[0] - (number.size * (@number_cw / 2))
      for r in 0..number.size - 1
          number_abs = number[r].to_i
          nsrc_rect = Rect.new(@number_cw * number_abs, 0,@number_cw, @number_ch)
          @number.bitmap.blt(@number_cw *  r, 0, @ovd_image[2], nsrc_rect)        
      end      
  end
  
  #--------------------------------------------------------------------------
  # ● Create Layout EX
  #--------------------------------------------------------------------------
  def create_layout_ex
      @layout_ex = Sprite.new ; @layout_ex.bitmap = @ovd_image[3].dup
      @layout_ex.x = $game_system.burstgauge_data[1] + EX_LAYOUT_POSITION[0]
      @layout_ex.y = $game_system.burstgauge_data[2] + EX_LAYOUT_POSITION[1]
      @layout_ex.z = POSITION_Z ; @layout_ex.opacity = 0
  end
    
  #--------------------------------------------------------------------------
  # ● Create Meter EX
  #--------------------------------------------------------------------------
  def create_meter_ex
      @meter_ex = Sprite.new
      @meter_ex.bitmap = Bitmap.new(@meter_cw,@meter_ch)
      @meter_ex_f = [0,@meter_cw * 2]
      @meter_ex.x = @layout_ex.x + EX_METER_POSITION[0]
      @meter_ex.y = @layout_ex.y + EX_METER_POSITION[1]
      @meter_ex.z = @layout_ex.z + 1 ; @meter_ex.opacity = 0
      @meter_bk = 0
  end
  
  #--------------------------------------------------------------------------
  # ● Update Meter EX
  #--------------------------------------------------------------------------
  def update_meter_ex
      @meter_ex.bitmap.clear
      rw = @meter_cw * $game_system.burstskill / 100
      mrect = Rect.new(@meter_ex_f[0],@meter_ch * 2,rw,@meter_ch)
      @meter_ex.bitmap.blt(0,0,@ovd_image[1],mrect)
      @meter_ex_f[0] += METER_ANIMATION_SPEED + 1
      @meter_ex_f[0] = 0 if @meter_ex_f[0] > @meter_ex_f[1]
  end

  #--------------------------------------------------------------------------
  # ● Create Max
  #--------------------------------------------------------------------------
  def create_max
      @max_sprite = Sprite.new
      @max_sprite.x = @layout_ex.x + BURST_SKILL_WORD_POSITION[0]
      @max_sprite.y = @layout_ex.y + BURST_SKILL_WORD_POSITION[1]
      @max_sprite.z = @layout_ex.z + 2 ; @max_sprite.opacity = 0
      @max_sprite.bitmap = Bitmap.new(96,32)
      @max_sprite.bitmap.font.size = BURST_FONT_SIZE
      @max_sprite.bitmap.font.bold = true
      @max_sprite.bitmap.draw_text(0,0,96,32,MOG_BURST_MODE::BURST_SKILL_WORD,1)
  end
  
  #--------------------------------------------------------------------------
  # ● Create Burst Mode
  #--------------------------------------------------------------------------
  def create_burst_mode
      @burst_sprite = Sprite.new
      @burst_sprite.x = @layout.x + BURST_MODE_WORD_POSITION[0]
      @burst_sprite.y = @layout.y + BURST_MODE_WORD_POSITION[1]
      @burst_sprite.z = @layout.z + 2 ; @burst_sprite.opacity = 0
      @burst_sprite.bitmap = Bitmap.new(96,32)
      @burst_sprite.bitmap.font.size = BURST_FONT_SIZE
      @burst_sprite.bitmap.font.bold = true
      @burst_sprite.bitmap.draw_text(0,0,96,32,BURST_MODE_WORD,1)
  end  

  #--------------------------------------------------------------------------
  # ● Dispose
  #--------------------------------------------------------------------------
  def dispose
      @layout.bitmap.dispose    ; @layout.dispose
      @meter.bitmap.dispose     ; @meter.dispose
      @number.bitmap.dispose    ; @number.dispose
      @layout_ex.bitmap.dispose ; @layout_ex.dispose
      @meter_ex.bitmap.dispose  ; @meter_ex.dispose
      @max_sprite.bitmap.dispose ; @max_sprite.dispose
      @burst_sprite.bitmap.dispose ; @burst_sprite.dispose
      clear_burst_parameters
  end
  
  #--------------------------------------------------------------------------
  # ● Clear Burst Parameters
  #--------------------------------------------------------------------------
  def clear_burst_parameters(initial = false)
      if RESET_BURST_GAUGE_AFTER_BATTLE and !initial
         $game_system.burstskill_data[0] = false
         $game_system.burstskill = 0
      end
      $game_system.burstskill_data[3] = false
      $game_system.burstskill_data[4] = nil
      if RESET_BURST_GAUGE_AFTER_BATTLE and !initial
         $game_system.burstgauge = 0
         $game_system.burstgauge_data[0] = false
      end   
      $game_system.burstgauge_data[3] = false      
  end
    
  #--------------------------------------------------------------------------
  # ● Update
  #--------------------------------------------------------------------------
  def update
      update_meter ; refresh_number if @number_value != $game_system.burstgauge
      update_meter_ex ; update_visible
  end 
  
  #--------------------------------------------------------------------------
  # ● Update Visible
  #--------------------------------------------------------------------------
  def update_visible
      if !sprite_visible?
         @layout.opacity -= 5; @meter.opacity -= 5 ; @number.opacity -= 5
         @layout_ex.opacity -= 5 ; @meter_ex.opacity -= 5
         @max_sprite.opacity -= 5 ; @burst_sprite.opacity -= 5
      else
         @layout.opacity += 5; @meter.opacity += 5 ; @number.opacity += 5
         if $game_system.burstgauge_data[0]
            @layout_ex.opacity += 5 ; @meter_ex.opacity += 5
            @burst_sprite.opacity += 5
            @max_sprite.opacity += $game_system.burstskill_data[0] ? 5 : -5
         else    
            @layout_ex.opacity -= 5 ; @meter_ex.opacity -= 5
            @max_sprite.opacity -= 5 ; @burst_sprite.opacity -= 5
         end
      end 
      update_visible_real
  end   
       
  #--------------------------------------------------------------------------
  # ● Update Visible Real
  #--------------------------------------------------------------------------
  def update_visible_real
      @layout.visible = $game_system.burst_active
      @meter.visible = @layout.visible 
      @number.visible = @layout.visible 
      @burst_sprite.visible = @layout.visible 
      @layout_ex.visible = $game_system.burstskill_active
      @meter_ex.visible = @layout_ex.visible 
      @max_sprite.visible = @layout_ex.visible
  end
    
  #--------------------------------------------------------------------------
  # ● Update Visible
  #--------------------------------------------------------------------------
  def sprite_visible?
      return false if $game_temp.battle_end
      return false if $game_message.visible
      return true
  end
  
end

#==============================================================================
# ■ Game_Battler
#==============================================================================
class Game_Battler < Game_BattlerBase
  
  #--------------------------------------------------------------------------
  # ● Execute Damage
  #--------------------------------------------------------------------------      
  alias mog_burstgauge_execute_damage execute_damage
  def execute_damage(user)
      execute_burst_effect(user) if can_execute_burt_effect?
      mog_burstgauge_execute_damage(user)
      execute_burstgauge_points(user) if burstgauge_points?(user)
  end
  
  #--------------------------------------------------------------------------
  # ● Can Execute Burt Effect
  #--------------------------------------------------------------------------      
  def can_execute_burt_effect?
      return false if @result.hp_damage <= 0
      return false if !$game_system.burstgauge_data[0]
      return false if $game_system.burstgauge == 0
      return true
  end
  
  #--------------------------------------------------------------------------
  # ● Burst Gauge Points?
  #--------------------------------------------------------------------------      
  def burstgauge_points?(user)
      return false if !$game_system.burst_active
      return false if $game_troop.all_dead?
      return false if $game_party.all_dead?
      skill_id = user.actions[0].item.id rescue nil
      return false if skill_id and $game_system.burst_skill?(skill_id)
      return true
  end

  #--------------------------------------------------------------------------
  # ● Execute Burst Effect
  #--------------------------------------------------------------------------      
  def execute_burst_effect(user)
      if can_burst_defense_effect?(user) and @result.hp_damage > 1
         dmg2 = @result.hp_damage * MOG_BURST_MODE::BURST_DEFENSE_PERC / 100
         dmg = @result.hp_damage - dmg2 ; dmg = 0 if dmg < 0
         @result.hp_damage = dmg ; @result.hp_damage = 0 if @result.hp_damage < 0 
      end
      if can_burst_power_effect?(user)
         dmg = @result.hp_damage * MOG_BURST_MODE::BURST_POWER_PERC / 100
         @result.hp_damage += dmg
      end
  end
  
  #--------------------------------------------------------------------------
  # ● Can Burst Defense Effect?
  #--------------------------------------------------------------------------            
  def can_burst_defense_effect?(user)
      return false if !MOG_BURST_MODE::ENABLE_BURST_DEFENSE
      return false if self.is_a?(Game_Enemy)
      return false if user.is_a?(Game_Actor)
      return true
  end

  #--------------------------------------------------------------------------
  # ● Can Burst Power Effect?
  #--------------------------------------------------------------------------            
  def can_burst_power_effect?(user)
      return false if !MOG_BURST_MODE::ENABLE_BURST_POWER
      return false if self.is_a?(Game_Actor)
      return false if user.is_a?(Game_Enemy)
      return true
  end    
  
  #--------------------------------------------------------------------------
  # ● Add Burstgauge
  #--------------------------------------------------------------------------        
  def execute_burstgauge_points(user)
      battler_action = user.actions[0].item rescue nil
      return if battler_action == nil
      return if $game_system.burstgauge_data[3]
      pre_burst_value = $game_system.burstgauge
      value = set_burst_points(user,battler_action)
      gain_burst_points(value,user,battler_action)
      $game_system.burstskill_data[0] = $game_system.burstskill >= 100 ? true : false
      if pre_burst_value.between?(1,99) and [0,100].include?($game_system.burstgauge)
         set_burst_max_min
      end
  end
 
  #--------------------------------------------------------------------------
  # ● Set Burst Points
  #--------------------------------------------------------------------------        
  def set_burst_points(user,battler_action)
      if battler_action.note =~ /<Burst Points = (\d+)>/i  
         return $1.to_i
      else
         return 1 + MOG_BURST_MODE::BURST_GAUGE_POINTS + rand(5)
      end  
  end
  
  #--------------------------------------------------------------------------
  # ● Set Skill Points
  #--------------------------------------------------------------------------        
  def set_skill_points(user,battler_action)
      if battler_action.note =~ /<Burst Skill Points = (\d+)>/i  
         return $1.to_i
      else
         return 1 + MOG_BURST_MODE::BURST_GAUGE_SKILL_POINTS + rand(5)
      end  
  end  
  
  #--------------------------------------------------------------------------
  # ● Gain Burst Points
  #--------------------------------------------------------------------------        
  def gain_burst_points(value,user,battler_action)
      if !$game_system.burstgauge_data[0]
         if user.is_a?(Game_Enemy) 
            if self.is_a?(Game_Actor) and MOG_BURST_MODE::ENABLE_ACTOR_DAMAGE_POINT
               $game_system.burstgauge -= value / 2
            end
         else  
            $game_system.burstgauge += value
         end           
      else   
         if user.is_a?(Game_Enemy)
            if self.is_a?(Game_Actor) and MOG_BURST_MODE::ENABLE_ACTOR_DAMAGE_POINT
               $game_system.burstgauge -= value / 2
            end   
         else  
            $game_system.burstgauge -= value
         end
         add_burst_attack(user,battler_action) if user.is_a?(Game_Actor)
       end
       $game_system.burstskill = 0 if $game_system.burstgauge <= 0####
       $game_variables[90] = $game_system.burstskill###
  end
      
  #--------------------------------------------------------------------------
  # ● Set Burst Max Min
  #--------------------------------------------------------------------------        
  def set_burst_max_min
      $game_system.burstgauge_data[3] = true
      $game_system.burstgauge_data[0] = set_burst_Gauge($game_system.burstgauge)
  end
    
  #--------------------------------------------------------------------------
  # ● Add Burst Attack
  #--------------------------------------------------------------------------        
  def add_burst_attack(user,battler_action)
      return if !$game_system.burstskill_active
      return if user.burst_skill == battler_action.id
      value = set_skill_points(user,battler_action)
      value = 1 if value < 1
      ov = $game_system.burstskill ; ov += value
      if $game_system.burstskill.between?(1,99) and (ov <= 0 or ov >= 100)
         $game_temp.refresh_actor_command = true if $imported[:mog_atb_system]
      end
      $game_system.burstskill += value
      $game_system.burstskill = 0 if $game_system.burstgauge <= 0####
      $game_variables[90] = $game_system.burstskill###
  end
  
  #--------------------------------------------------------------------------
  # ● Set Burst Gauge
  #--------------------------------------------------------------------------        
   def set_burst_Gauge(burst_gauge)
       return false if $game_system.burstgauge_data[0] and burst_gauge == 0
       return true if !$game_system.burstgauge_data[0] and burst_gauge == 100
       return false
   end
    
end

#==============================================================================
# ■ Scene Battle
#==============================================================================
class Scene_Battle < Scene_Base
 
 #--------------------------------------------------------------------------
 # ● End Turn
 #--------------------------------------------------------------------------
 alias mog_burst_gauge_use_item use_item
 def use_item
     clear_burst_attack      
     mog_burst_gauge_use_item
     $game_system.burstgauge_data[3] = false
 end
    
 #--------------------------------------------------------------------------
 # ● Clear Burst Attack
 #--------------------------------------------------------------------------
 def clear_burst_attack
      return if @subject == nil
      return if !$game_system.burst_attack?(@subject)
      return if @subject.current_action.item.id != @subject.burst_skill
      $game_system.burstskill_data[0] = false
      $game_system.burstskill_data[3] = false
      $game_system.burstskill_data[4] = nil
      $game_system.burstskill = 0
  end 
 
  #--------------------------------------------------------------------------
  # ● Command Attack
  #--------------------------------------------------------------------------
  alias mog_burstattack_command_attack command_attack
  def command_attack
      return if BattleManager.actor == nil
      if $game_system.burst_attack?(BattleManager.actor) and !$game_system.burstskill_data[3]
         command_burst_skill ; return 
      end      
      mog_burstattack_command_attack
  end 
  
  #--------------------------------------------------------------------------
  # ● Command Burst Skill
  #--------------------------------------------------------------------------
  def command_burst_skill
      skill = $data_skills[BattleManager.actor.burst_skill] 
      BattleManager.actor.input.set_attack
      if [0,2,3,4,5,6,8,10,11].include?(skill.scope) 
      next_command ; @spriteset.cm_force_hide if $imported[:actor_picture_cm]
      BattleManager.command_end if $imported[:mog_atb_system]
      else ; select_enemy_selection ; end      
  end
  
end
=begin
#==============================================================================
# ■ Game Action
#==============================================================================
class Game_Action
  
  #--------------------------------------------------------------------------
  # ● Set Attack
  #--------------------------------------------------------------------------
  alias mog_burst_attack_set_attack set_attack
  def set_attack
    if $game_switches[27] == false###
      if $game_system.burst_attack?(subject) and !$game_system.burstskill_data[3]
         set_burst_skill ; self ; return
      end
      mog_burst_attack_set_attack
    end###
  end
  
  #--------------------------------------------------------------------------
  # ● Set Burst Skill
  #--------------------------------------------------------------------------
  def set_burst_skill
    if $game_switches[27] == false###
      skill_id = subject.burst_skill
      skill_id = subject.attack_skill_id if skill_id == nil
      set_skill(skill_id)
      $game_system.burstskill_data[3] = true
      $game_system.burstskill_data[4] = subject
    end###
  end       
  
end
=end
#==============================================================================
# ■ Game_Battler
#==============================================================================
class << BattleManager
  
  #--------------------------------------------------------------------------
  # ● End Turn
  #--------------------------------------------------------------------------
  alias mog_burstgauge_turn_end turn_end
  def turn_end
      mog_burstgauge_turn_end
      $game_system.burstgauge_data[3] = false
      $game_system.burstskill_data[3] = false 
      $game_system.burstskill_data[4] = nil
  end
    
end

#==============================================================================
# ■ Window Actor Command
#==============================================================================
class Window_ActorCommand < Window_Command
  
  #--------------------------------------------------------------------------
  # ● Attack_Command
  #--------------------------------------------------------------------------
  alias mog_burstgauge_add_attack_command add_attack_command
  def add_attack_command
      if $game_system.burstskill_data[4] == @actor and $game_system.burstskill_data[3]
         $game_system.burstskill_data[3] = false
         $game_system.burstskill_data[4] = nil
      end       
      if $game_system.burst_attack?(@actor) and !$game_system.burstskill_data[3]
         add_command(MOG_BURST_MODE::BURST_SKILL_WORD, :attack, @actor.attack_usable?)
         return
      end
      mog_burstgauge_add_attack_command
  end
 
end
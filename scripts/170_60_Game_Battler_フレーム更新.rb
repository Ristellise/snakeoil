ATB.ver(:Game_Battler2_frame_update, 1.60)

#==============================================================================
# ■ Game_Battler
#==============================================================================
class Game_Battler < Game_BattlerBase
  def frame_update
    ap_update
    state_frame_update
  end
  
  def ap_update
    if self.chanting?
      @chant_count += chant_gain_point * ATB::REFRESH_FRAME
    else
      @ap += ap_gain_point * ATB::REFRESH_FRAME
    end
  end
  
  def ap_gain_point
    result = ATB::FRAME_AP_GAIN + agi
    feature_objects.each {|obj| result += obj.ap_gain_plus_agi}
    result = ATB::GAUGE_GAIN_MIN if result < ATB::GAUGE_GAIN_MIN
    result *= frame_rate
    return result
  end
  def chant_gain_point
    result = ATB::FRAME_AP_GAIN + agi
    feature_objects.each {|obj| result += obj.chant_gain_plus_agi(@chant_type)}
    result = ATB::GAUGE_GAIN_MIN if result < ATB::GAUGE_GAIN_MIN
    result *= frame_rate
    return result
  end
  
  def frame_rate
    result = 1.0
    feature_objects.each {|obj| result *= obj.frame_rate }
    return result
  end
end

class RPG::BaseItem
  def frame_rate
    unless @frame_rate
      @frame_rate = @note =~ /<フレーム速度=(\d+)>/ ? $1.to_i / 100.0 : 1.0
    end
    return @frame_rate
  end
  def ap_gain_plus_agi
    unless @ap_gain_plus_agi
      @ap_gain_plus_agi = @note =~ /<ＡＰ敏捷=(\-*\d+)>/ ? $1.to_i : 0
    end
    return @ap_gain_plus_agi
  end
  def chant_gain_plus_agi(type)
    return 0 unless chant_gain_plus_agi_type.include?(type)
    unless @chant_gain_plus_agi
      @chant_gain_plus_agi = @note =~ /<詠唱敏捷=(\-*\d+)>/ ? $1.to_i : 0
    end
    return @chant_gain_plus_agi
  end
  def chant_gain_plus_agi_type
    unless @chant_gain_plus_agi_type
      @chant_gain_plus_agi_type =
        @note =~ /<詠唱敏捷タイプ=(\[[-\d,]+\])>/i ? eval($1) : []
    end
    return @chant_gain_plus_agi_type
  end
end
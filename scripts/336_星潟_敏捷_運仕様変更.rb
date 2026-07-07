#==============================================================================
# ■ RGSS3 敏捷性・運効果簡易拡張 Ver1.00 by 星潟
#------------------------------------------------------------------------------
# 敏捷性と運に命中率・回避率・会心率・会心回避率・魔法回避率を
# 強化する追加性能を新たに設定します。
# また、運によるステート異常付与成功率設定を変更する機能を持ちます。
#==============================================================================
module AL_ENH
  
  #命中率・回避率・会心率・会心回避率・魔法回避率に対し
  #100分の1単位での影響度の設定を行います。（小数点以下の設定も可能）
  
  #なお、数値の部分をnilにすると、影響しなくなります。
  
  #敏捷性による命中率変動
  
  A_HIT = nil
  
  #敏捷性による回避率変動
  
  A_EVA = 1
  
  #敏捷性による会心率変動
  
  A_CRI = nil
  
  #敏捷性による会心回避率変動
  
  A_CEV = 1
  
  #敏捷性による魔法回避率変動
  
  A_MEV = 1
  
  #運による命中率変動
  
  L_HIT = 1
  
  #運による回避率変動
  
  L_EVA = nil
  
  #運による会心率変動
  
  L_CRI = 1
  
  #運による会心回避率変動
  
  L_CEV = nil
  
  #運による魔法回避率変動
  
  L_MEV = nil
  
  #運のステート付与/耐性への影響
  #0.002の場合、500の差があれば確実に付与できるor無効化可能
  
  AL_ST = 0.01
  
end
class Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 敏捷性・運による追加能力値の取得
  #--------------------------------------------------------------------------
  def al_param(type)
    case type
    when 0
      ald1 = AL_ENH::A_HIT
      ald2 = AL_ENH::L_HIT
    when 1
      ald1 = AL_ENH::A_EVA
      ald2 = AL_ENH::L_EVA
    when 2
      ald1 = AL_ENH::A_CRI
      ald2 = AL_ENH::L_CRI
    when 3
      ald1 = AL_ENH::A_CEV
      ald2 = AL_ENH::L_CEV
    when 4
      ald1 = AL_ENH::A_MEV
      ald2 = AL_ENH::L_MEV
    end
    data1 = nzd(ald1) ? agi * ald1 * 0.0001 : 0
    data2 = nzd(ald2) ? luk * ald2 * 0.0001 : 0
    return data1 + data2
  end
  #--------------------------------------------------------------------------
  # ● データが0かnilの時はfalseを返し、そうでない場合はtrueを返す。
  #--------------------------------------------------------------------------
  def nzd(data)
    return false if data == nil
    return false if data == 0
    return true
  end
  #--------------------------------------------------------------------------
  # ● 変更後の命中率～魔法回避率の取得
  #--------------------------------------------------------------------------
  alias xparam_al_enh xparam
  def xparam(xparam_id)
    data = xparam_al_enh(xparam_id)
    case xparam_id
    when 0
      data += al_param(0)
    when 1
      data += al_param(1)
    when 2
      data += al_param(2)
    when 3
      data += al_param(3)
    when 4
      data += al_param(4)
    end
    return data
  end
end
class Game_Battler < Game_BattlerBase
  #--------------------------------------------------------------------------
  # ● 運による有効度変化率の取得
  #--------------------------------------------------------------------------
  alias luk_effect_rate_al_enh luk_effect_rate
  def luk_effect_rate(user)
    if AL_ENH::AL_ST != nil
      return [1.0 + (user.luk - luk) * AL_ENH::AL_ST, 0.0].max
    else
      return luk_effect_rate_al_enh
    end
  end
end

#==============================================================================
# RGSS3_色調変更の対象外イベント
# 2012/07/15公開
# C Winter (http://ccwinter.blog.fc2.com/)
#==============================================================================

module Character_Tone
  #このIDのスイッチがオンなら、プレイヤーと隊列メンバーを色調変更の対象外にする
  Player = 37
end

#==============================================================================
# ■ Spriteset_Map
#==============================================================================
class Spriteset_Map
  #--------------------------------------------------------------------------
  # ● ビューポートの作成
  #--------------------------------------------------------------------------
  alias :charanter_tone_create_viewports :create_viewports
  def create_viewports
    charanter_tone_create_viewports
    @viewport1_2 = Viewport.new
    @viewport1_2.z = 49
  end
  #--------------------------------------------------------------------------
  # ● キャラクタースプライトの作成
  #--------------------------------------------------------------------------
  def create_characters
    @character_sprites = []
    $game_map.events.values.each do |event|
      viewport = event.event.name =~ /<tone>/ ? @viewport1_2 : @viewport1
      @character_sprites.push(Sprite_Character.new(viewport, event))
    end
    $game_map.vehicles.each do |vehicle|
      @character_sprites.push(Sprite_Character.new(@viewport1, vehicle))
    end
    viewport = $game_switches[Character_Tone::Player] ? @viewport1_2 : @viewport1
    $game_player.followers.reverse_each do |follower|
      @character_sprites.push(Sprite_Character.new(viewport, follower))
    end
    @character_sprites.push(Sprite_Character.new(viewport, $game_player))
    @map_id = $game_map.map_id
  end
  #--------------------------------------------------------------------------
  # ● ビューポートの更新
  #--------------------------------------------------------------------------
  def update_viewports
    @viewport1.tone.set($game_map.screen.tone)
    @viewport1.ox = $game_map.screen.shake
    @viewport2.color.set($game_map.screen.flash_color)
    @viewport3.color.set(0, 0, 0, 255 - $game_map.screen.brightness)
    @viewport1.update
    @viewport2.update
    @viewport3.update
  end
end
#==============================================================================
# ■ Game_Event
#==============================================================================
class Game_Event < Game_Character
  attr_reader :event
end
#==============================================================================
# ■ Game_Interpreter
#==============================================================================
class Game_Interpreter
  def create_spriteset
    return unless SceneManager.scene_is?(Scene_Map)
    SceneManager.scene.dispose_spriteset
    SceneManager.scene.create_spriteset
  end
end

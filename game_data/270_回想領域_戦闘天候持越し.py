# Transpiled by SnakeOil
_base_BattleWeather = globals().get('BattleWeather', RubyObject)

class BattleWeather(_base_BattleWeather):
    BCEMW = True
BattleWeather = _reopen_class(BattleWeather, _base_BattleWeather)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('戦闘内天候持ち越し'), True)
_base_Game_Screen = globals().get('Game_Screen', RubyObject)

class Game_Screen(_base_Game_Screen):
    attr_writer('weather_type')
    attr_writer('weather_power')
Game_Screen = _reopen_class(Game_Screen, _base_Game_Screen)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def command_236(self):
        self.screen().change_weather(self._params[0], self._params[1], self._params[2])
        if _ruby_truthy(self._params[3]):
            return self.wait(self._params[2])
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    include(lambda: BattleWeather)
    battle_weather_initialize = locals().get('__init__') or getattr(_base_Spriteset_Battle, '__init__', None)

    def __init__(self):
        self.battle_weather_initialize()
        self.create_weather()

    def create_weather(self):
        g.game_troop.screen().weather_type = g.game_map.screen().weather_type()
        g.game_troop.screen().weather_power = g.game_map.screen().weather_power()
        self._weather = Spriteset_Weather(self._viewport2)
        self._weather.update()
        return Graphics.update()
    battle_weather_dispose = locals().get('dispose') or getattr(_base_Spriteset_Battle, 'dispose', None)

    def dispose(self):
        if _ruby_truthy(self.BCEMW):
            g.game_map.screen().weather_type = self._weather.type()
            g.game_map.screen().weather_power = self._weather.power()
        self.dispose_weather()
        return self.battle_weather_dispose()

    def dispose_weather(self):
        return self._weather.dispose()
    update_battle_weather = locals().get('update') or getattr(_base_Spriteset_Battle, 'update', None)

    def update(self):
        self.update_battle_weather()
        return self.update_weather()

    def update_weather(self):
        if _ruby_truthy(self._weather):
            self._weather.type = g.game_troop.screen().weather_type()
            self._weather.power = g.game_troop.screen().weather_power()
            return self._weather.update()
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
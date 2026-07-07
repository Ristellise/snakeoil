# Transpiled by SnakeOil
_base_Tabura_not_buy = globals().get('Tabura_not_buy', RubyObject)

class Tabura_not_buy(_base_Tabura_not_buy):
    ZERO_AVAIRABLE = True
Tabura_not_buy = _reopen_class(Tabura_not_buy, _base_Tabura_not_buy)
_base_Window_ShopSell = globals().get('Window_ShopSell', Window_ItemList)

class Window_ShopSell(_base_Window_ShopSell):

    def enable_is(self, item):
        if _ruby_truthy(item == None):
            return
        if _ruby_truthy(RE_MATCH('<売却不可>', item.note())):
            return False
        if _ruby_truthy('expression'):
            pass
        if _ruby_truthy(Tabura_not_buy.ZERO_AVAIRABLE == True):
            return item.price() > 0
        else:
            return True
Window_ShopSell = _reopen_class(Window_ShopSell, _base_Window_ShopSell)
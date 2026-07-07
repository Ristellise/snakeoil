# Transpiled by SnakeOil
_base_CAO = globals().get('CAO', RubyObject)

class CAO(_base_CAO):
    _base_NameInput = globals().get('NameInput', RubyObject)

    class NameInput(_base_NameInput):
        DEFAULT_MODE = 1
        DEFAULT_EMPTY = 0
        COMMANDS = Array([])
        _aset(COMMANDS, 0, Array([RubyString('ひらがな'), 0]))
        _aset(COMMANDS, 1, Array([RubyString('カタカナ'), 1]))
        _aset(COMMANDS, 2, Array([RubyString('Ａ Ｂ Ｃ'), 2]))
        _aset(COMMANDS, 3, Array([RubyString('漢\u3000\u3000字'), 3]))
        _aset(COMMANDS, 4, Array([RubyString(''), None]))
        _aset(COMMANDS, 5, Array([RubyString('元に戻す'), 'default']))
        _aset(COMMANDS, 6, Array([RubyString('おまかせ'), 'random']))
        _aset(COMMANDS, 7, Array([RubyString(''), None]))
        _aset(COMMANDS, 8, Array([RubyString('決\u3000\u3000定'), 'ok']))
        AUTO_SWITCH = True
        AUTO_RETURN = True
        LEFT_MENU = True
        SEPARATE_MENU = False
        SEPARATE_WINDOW = False
        PROCESS_BUTTON = Hash({})
        _aset(PROCESS_BUTTON, 'A', 'jump')
        _aset(PROCESS_BUTTON, 'X', 'back')
        _aset(PROCESS_BUTTON, 'Y', 'default')
        _aset(PROCESS_BUTTON, 'Z', 'random')
        _aset(PROCESS_BUTTON, 'L', None)
        _aset(PROCESS_BUTTON, 'R', None)
        COMMAND_BUTTON_B = 'cancel'
        INPUT_BUTTON_B = 'now'
        USE_HIRAGANA = True
        USE_KATAKANA = True
        USE_ALPHANUMERIC = True
        CHANGE_KANA_COLOR = True
        FILE_FOREGROUND_NAME = None
        FILE_BACKGROUND_NAME = None
        FILE_BACKIMAGE_NAME = None
        VISIBLE_BACKWINDOW = True
        RANDOM_NAME = Hash({})
        _aset(RANDOM_NAME, None, Array([RubyString('')]))
        _aset(RANDOM_NAME, RubyString('苗字'), Array([RubyString('八神'), RubyString('小鳥遊'), RubyString('山田'), RubyString('逢坂'), RubyString('白鳥'), RubyString('西園寺'), RubyString('氷室'), RubyString('柊'), RubyString('勅使河原'), RubyString('御手洗'), RubyString('伊集院'), RubyString('涼宮'), RubyString('上条'), RubyString('北白河'), RubyString('千反田'), RubyString('戦場ヶ原'), RubyString('阿良々木'), RubyString('忍野'), RubyString('源'), RubyString('十六夜'), RubyString('東方'), RubyString('結城'), RubyString('湊本'), RubyString('五十嵐'), RubyString('剣'), RubyString('皆本'), RubyString('初音'), RubyString('刀禰'), RubyString('四月朔日'), RubyString('竜ヶ崎'), RubyString('御坂'), RubyString('龍門渕'), RubyString('我那覇'), RubyString('九十九'), RubyString('綾小路'), RubyString('如月'), RubyString('不知火'), RubyString('土井垣'), RubyString('只野'), RubyString('綾波'), RubyString('火野'), RubyString('道明寺'), RubyString('天王洲'), RubyString('日番谷'), RubyString('夜神'), RubyString('南'), RubyString('江戸川'), RubyString('綾崎'), RubyString('一条'), RubyString('司馬'), RubyString('京極'), RubyString('金木'), RubyString('小野寺'), RubyString('吉田'), RubyString('鳳凰院'), RubyString('野崎'), RubyString('鳴上'), RubyString('草薙'), RubyString('水銀燈'), RubyString('惣流'), RubyString('峰'), RubyString('次元'), RubyString('海堂'), RubyString('花沢'), RubyString('猿飛'), RubyString('山神'), RubyString('新垣'), RubyString('園田'), RubyString('高槻'), RubyString('比企谷'), RubyString('高坂'), RubyString('星空'), RubyString('高町'), RubyString('戸塚'), RubyString('薙切'), RubyString('雪ノ下'), RubyString('篠ノ乃'), RubyString('桜庭'), RubyString('巴'), RubyString('佐倉'), RubyString('鹿目'), RubyString('満艦飾'), RubyString('平沢'), RubyString('小豆'), RubyString('高梨'), RubyString('松前'), RubyString('音無'), RubyString('佐天'), RubyString('八九寺'), RubyString('森島'), RubyString('赤沢'), RubyString('矢澤'), RubyString('東條'), RubyString('木乃本'), RubyString('朝比奈'), RubyString('三千院'), RubyString('高尾'), RubyString('如月'), RubyString('天海'), RubyString('東'), RubyString('犬飼'), RubyString('伏見'), RubyString('火々里'), RubyString('多華宮'), RubyString('倉石'), RubyString('一ノ瀬'), RubyString('栗山'), RubyString('鬼龍院'), RubyString('日向'), RubyString('風林寺'), RubyString('天草'), RubyString('星宮'), RubyString('小湊'), RubyString('雪音'), RubyString('霧切'), RubyString('丹生谷'), RubyString('夜刀神'), RubyString('時崎'), RubyString('土御門'), RubyString('古手川'), RubyString('桐崎'), RubyString('富樫'), RubyString('橘'), RubyString('毘沙門天'), RubyString('壱岐'), RubyString('桂'), RubyString('遠坂'), RubyString('銭形'), RubyString('黒木'), RubyString('美樹'), RubyString('筒隠'), RubyString('歳納'), RubyString('羽瀬川'), RubyString('赤座'), RubyString('湊'), RubyString('桐山'), RubyString('西木野'), RubyString('桜小路'), RubyString('直江'), RubyString('人魚姫'), RubyString('姫小路'), RubyString('葛城'), RubyString('来宮'), RubyString('乃木坂'), RubyString('万里谷'), RubyString('三日月'), RubyString('柏崎'), RubyString('稲葉'), RubyString('紫'), RubyString('兵部'), RubyString('原村'), RubyString('散華'), RubyString('降谷'), RubyString('森'), RubyString('病院坂'), RubyString('伊原'), RubyString('毛利'), RubyString('折木'), RubyString('水無月'), RubyString('一色'), RubyString('琴浦'), RubyString('真鍋'), RubyString('水瀬'), RubyString('桐ヶ谷'), RubyString('織田'), RubyString('牧瀬'), RubyString('小神'), RubyString('漆原'), RubyString('宮永'), RubyString('喜多川'), RubyString('因幡'), RubyString('高宮'), RubyString('野比'), RubyString('尖'), RubyString('碇'), RubyString('葛城'), RubyString('則巻'), RubyString('流川'), RubyString('宝蔵院'), RubyString('緋村'), RubyString('明神'), RubyString('諸星'), RubyString('孫'), RubyString('大空'), RubyString('長門'), RubyString('鶴屋'), RubyString('金玉'), RubyString('月野'), RubyString('空条'), RubyString('花京院'), RubyString('久慈川'), RubyString('西尾'), RubyString('能美'), RubyString('紅'), RubyString('鳳'), RubyString('姫川'), RubyString('柳生'), RubyString('御厨'), RubyString('御子神'), RubyString('七瀬'), RubyString('鷺ノ宮'), RubyString('姫神'), RubyString('双海'), RubyString('東雲'), RubyString('竜宮'), RubyString('田井中'), RubyString('跡部'), RubyString('棗'), RubyString('白鬼院'), RubyString('髏々宮'), RubyString('凸守'), RubyString('由比ヶ浜'), RubyString('絢辻'), RubyString('黒雪姫'), RubyString('衛宮'), RubyString('剛田'), RubyString('白鐘'), RubyString('神代'), RubyString('暁美'), RubyString('池田'), RubyString('秋月'), RubyString('泉'), RubyString('岡崎'), RubyString('星'), RubyString('氷室'), RubyString('天江'), RubyString('二階堂'), RubyString('烏間'), RubyString('桜木'), RubyString('佐伯'), RubyString('吹寄'), RubyString('物部'), RubyString('瀬戸'), RubyString('博麗'), RubyString('霧雨'), RubyString('古明地'), RubyString('寅丸'), RubyString('宇佐美'), RubyString('秋山'), RubyString('西野'), RubyString('坂田'), RubyString('土方'), RubyString('鷺'), RubyString('花村'), RubyString('相良'), RubyString('平賀'), RubyString('伊吹'), RubyString('雨生'), RubyString('琴吹'), RubyString('萩村'), RubyString('渋谷'), RubyString('鶫'), RubyString('加賀'), RubyString('真奥'), RubyString('遊佐'), RubyString('経堂'), RubyString('木下'), RubyString('千斗'), RubyString('藍羽'), RubyString('大宮'), RubyString('百合ヶ咲'), RubyString('宮内'), RubyString('東郷'), RubyString('灰村'), RubyString('初春'), RubyString('双葉'), RubyString('絹旗'), RubyString('剣崎'), RubyString('龍ヶ嬢'), RubyString('棺姫'), RubyString('烏賊娘'), RubyString('纏'), RubyString('新見'), RubyString('黒羽'), RubyString('宮藤'), RubyString('食蜂'), RubyString('近衛'), RubyString('千石'), RubyString('本田'), RubyString('虹野')]))
        _aset(RANDOM_NAME, RubyString('男'), Array([RubyString('当麻'), RubyString('暦'), RubyString('研'), RubyString('宗太'), RubyString('清明'), RubyString('環'), RubyString('翼'), RubyString('一夏'), RubyString('一'), RubyString('綱吉'), RubyString('飛雄馬'), RubyString('誠'), RubyString('望'), RubyString('陽介'), RubyString('シンジ'), RubyString('国光'), RubyString('太郎'), RubyString('仁'), RubyString('悠二'), RubyString('悟空'), RubyString('潔'), RubyString('真琴'), RubyString('翔'), RubyString('乱馬'), RubyString('弥彦'), RubyString('鬼灯'), RubyString('ハヤテ'), RubyString('悠'), RubyString('達也'), RubyString('昴'), RubyString('桂馬'), RubyString('怜'), RubyString('矢三郎'), RubyString('累'), RubyString('楽'), RubyString('蓮'), RubyString('清舟'), RubyString('和人'), RubyString('凶馬'), RubyString('竜児'), RubyString('秀吉'), RubyString('桃太郎'), RubyString('蛍'), RubyString('涼太'), RubyString('琢磨'), RubyString('白哉'), RubyString('僚'), RubyString('新一'), RubyString('清十郎'), RubyString('大介'), RubyString('太公望'), RubyString('鼎'), RubyString('将臣'), RubyString('総悟'), RubyString('周助'), RubyString('ロト'), RubyString('有紗'), RubyString('馨'), RubyString('小太郎'), RubyString('楓'), RubyString('大介'), RubyString('類'), RubyString('春臣'), RubyString('遊星'), RubyString('八幡'), RubyString('彩加'), RubyString('涼'), RubyString('玉藻'), RubyString('進'), RubyString('霞'), RubyString('勇太'), RubyString('真尋'), RubyString('紡'), RubyString('誠士郎'), RubyString('一世'), RubyString('オペラ'), RubyString('暁'), RubyString('秋人'), RubyString('京介'), RubyString('千紘'), RubyString('義久'), RubyString('奉太郎'), RubyString('切嗣'), RubyString('拓磨'), RubyString('ルカ'), RubyString('貞一'), RubyString('春'), RubyString('善吉'), RubyString('恵汰'), RubyString('護堂'), RubyString('龍之介'), RubyString('左之助'), RubyString('日々人'), RubyString('巴衛'), RubyString('出雲'), RubyString('大和'), RubyString('覚'), RubyString('尚隆'), RubyString('渚'), RubyString('元親'), RubyString('蘭丸'), RubyString('半兵衛'), RubyString('殺生丸'), RubyString('聖司'), RubyString('遙'), RubyString('和也'), RubyString('安室'), RubyString('宗次郎'), RubyString('真澄'), RubyString('雲雀'), RubyString('周助'), RubyString('神威')]))
        _aset(RANDOM_NAME, RubyString('女'), Array([RubyString('ナギ'), RubyString('やや'), RubyString('澪'), RubyString('千棘'), RubyString('冬馬'), RubyString('ましろ'), RubyString('蓮華'), RubyString('忍'), RubyString('卯月'), RubyString('咲'), RubyString('ひたぎ'), RubyString('大河'), RubyString('双葉'), RubyString('沙保里'), RubyString('六花'), RubyString('撫子'), RubyString('小鞠'), RubyString('美琴'), RubyString('千早'), RubyString('さくら'), RubyString('真宵'), RubyString('月火'), RubyString('凛'), RubyString('真紅'), RubyString('チノ'), RubyString('幸村'), RubyString('岬'), RubyString('徐倫'), RubyString('まどか'), RubyString('ほむら'), RubyString('うずめ'), RubyString('萃香'), RubyString('可憐'), RubyString('麗華'), RubyString('憂'), RubyString('アスカ'), RubyString('える'), RubyString('霊夢'), RubyString('魔理沙'), RubyString('音夢'), RubyString('有希'), RubyString('世界'), RubyString('乙女'), RubyString('ひなた'), RubyString('そはら'), RubyString('つかさ'), RubyString('かがみ'), RubyString('レナ'), RubyString('灯里'), RubyString('なすの'), RubyString('響'), RubyString('美樹'), RubyString('美羽'), RubyString('ミカサ'), RubyString('ラム'), RubyString('芳佳'), RubyString('燦'), RubyString('桐乃'), RubyString('あやせ'), RubyString('天理'), RubyString('ちひろ'), RubyString('うさぎ'), RubyString('静'), RubyString('明日奈'), RubyString('ネロ'), RubyString('智'), RubyString('美雪'), RubyString('魎呼'), RubyString('みさえ'), RubyString('美柑'), RubyString('夏美'), RubyString('小鳥'), RubyString('なのは'), RubyString('神楽'), RubyString('渚'), RubyString('ユウナ'), RubyString('舞'), RubyString('あなる'), RubyString('めんま'), RubyString('律子'), RubyString('蘭'), RubyString('七々々'), RubyString('るるも'), RubyString('めだか'), RubyString('信長'), RubyString('香蘭'), RubyString('ローラ'), RubyString('歳三'), RubyString('薫'), RubyString('バナナ'), RubyString('卓'), RubyString('ノノ'), RubyString('伊右衛門'), RubyString('三郎'), RubyString('頼朝'), RubyString('卑弥呼'), RubyString('魔女'), RubyString('美由紀'), RubyString('由希子'), RubyString('光成'), RubyString('あきら'), RubyString('家康'), RubyString('大志'), RubyString('竜馬'), RubyString('希典'), RubyString('小町'), RubyString('尊氏'), RubyString('正宗'), RubyString('長船'), RubyString('凜々蝶'), RubyString('早苗'), RubyString('素子'), RubyString('ナミ'), RubyString('冴子'), RubyString('不二子'), RubyString('ルーシー'), RubyString('海未'), RubyString('七海'), RubyString('穂乃果'), RubyString('きらら'), RubyString('エリカ'), RubyString('雪乃'), RubyString('茜'), RubyString('箒'), RubyString('なずな'), RubyString('マミ'), RubyString('杏子'), RubyString('マコ'), RubyString('唯'), RubyString('梓'), RubyString('やよい'), RubyString('ぽぷら'), RubyString('エリオ'), RubyString('あかり'), RubyString('緒花'), RubyString('早苗'), RubyString('梨穂子'), RubyString('沙織'), RubyString('衣'), RubyString('ひな'), RubyString('こなた'), RubyString('ソーニャ'), RubyString('シャル'), RubyString('イリヤ'), RubyString('ナージャ'), RubyString('アリス'), RubyString('竜華'), RubyString('林檎'), RubyString('兎角'), RubyString('伊介'), RubyString('いなり'), RubyString('綾火'), RubyString('たんぽぽ'), RubyString('はじめ'), RubyString('うつつ'), RubyString('未来'), RubyString('皐月'), RubyString('シャロ'), RubyString('アーニャ'), RubyString('シルヴィア'), RubyString('レベッカ'), RubyString('ジェシカ'), RubyString('シノ'), RubyString('スズ'), RubyString('ケイト'), RubyString('るう子'), RubyString('クリス'), RubyString('そに子'), RubyString('イカロス'), RubyString('たまこ'), RubyString('響子'), RubyString('森夏'), RubyString('りんね'), RubyString('十香'), RubyString('狂三'), RubyString('涙子'), RubyString('月詠'), RubyString('夏目'), RubyString('春菜'), RubyString('モモ'), RubyString('万里花'), RubyString('ジブリール'), RubyString('ひより'), RubyString('リアス'), RubyString('魅音'), RubyString('ゆの'), RubyString('ティナ'), RubyString('律'), RubyString('智花'), RubyString('さやか'), RubyString('京子'), RubyString('小鳩'), RubyString('兼続'), RubyString('又兵衛'), RubyString('わたし'), RubyString('紅玉'), RubyString('星奈'), RubyString('夜空'), RubyString('和'), RubyString('摩耶花'), RubyString('雛菊'), RubyString('秋子'), RubyString('美鳥'), RubyString('春香'), RubyString('アサギ'), RubyString('伊織'), RubyString('直葉'), RubyString('紅莉栖'), RubyString('毛倡妓'), RubyString('チチ'), RubyString('四糸乃'), RubyString('市子'), RubyString('梵天丸'), RubyString('カナリア'), RubyString('飛鳥'), RubyString('とがめ'), RubyString('クドリャフカ'), RubyString('結衣')]))
        _aset(RANDOM_NAME, RubyString('アダ名'), Array([RubyString('おっぱい星人'), RubyString('エイリアン'), RubyString('バカ'), RubyString('お嬢'), RubyString('ネコ'), RubyString('ウサギ'), RubyString('シロ'), RubyString('ポチ'), RubyString('女豹'), RubyString('魔女'), RubyString('ダイヤ'), RubyString('カネカネ'), RubyString('ハナ'), RubyString('チュンチュン'), RubyString('尻穴'), RubyString('まな板'), RubyString('絶壁'), RubyString('アマゾネス'), RubyString('亡霊'), RubyString('ソロモン'), RubyString('豚'), RubyString('真珠'), RubyString('チビ'), RubyString('ふんどし'), RubyString('大根'), RubyString('ユニコーン'), RubyString('横綱'), RubyString('フナ虫'), RubyString('カマドウマ'), RubyString('レジェンド'), RubyString('冥王'), RubyString('ドルジ'), RubyString('将軍様'), RubyString('子羊'), RubyString('ゴッド'), RubyString('ジェロニモ'), RubyString('唇お化け'), RubyString('おばさん'), RubyString('男女'), RubyString('変態'), RubyString('イブ'), RubyString('ノーパン'), RubyString('ぬり壁'), RubyString('ナス'), RubyString('浅漬け'), RubyString('剛毛'), RubyString('天パ'), RubyString('鬼畜'), RubyString('畜生'), RubyString('クソ野郎'), RubyString('魔王'), RubyString('露出狂'), RubyString('エリンギ'), RubyString('キャバ嬢'), RubyString('ボインボイン'), RubyString('黒猫'), RubyString('ブルドッグ'), RubyString('イタチ'), RubyString('猿'), RubyString('デカ尻'), RubyString('顔ニンニク'), RubyString('フリーザ'), RubyString('デーブ'), RubyString('守銭奴'), RubyString('鹿児島'), RubyString('アンドロイド'), RubyString('おたふく'), RubyString('大仏'), RubyString('ゾンビ'), RubyString('不死鳥'), RubyString('チャオズ'), RubyString('一個師団'), RubyString('生物災害'), RubyString('腐ったミカン'), RubyString('リトルポニー'), RubyString('組長'), RubyString('お漏らし'), RubyString('メガネ'), RubyString('姐さん'), RubyString('兄貴'), RubyString('サブ'), RubyString('突発性絶頂症'), RubyString('奇跡の一本松'), RubyString('天災'), RubyString('神の手'), RubyString('ムッツリ'), RubyString('二枚舌'), RubyString('ガチムチ'), RubyString('大福'), RubyString('和菓子'), RubyString('狂犬'), RubyString('大阪顔'), RubyString('オカマ'), RubyString('艦隊'), RubyString('黄金バット'), RubyString('ゴジラ'), RubyString('亀仙人'), RubyString('雑草'), RubyString('キューピー'), RubyString('悪魔'), RubyString('天使'), RubyString('人妻'), RubyString('団地妻'), RubyString('蛇苺'), RubyString('プリンセス'), RubyString('姫'), RubyString('女王'), RubyString('進撃の巨人'), RubyString('寒ブリ'), RubyString('黒潮'), RubyString('マック'), RubyString('タチ'), RubyString('百合豚'), RubyString('貴腐人'), RubyString('やおい穴'), RubyString('エドモンド'), RubyString('クイーン'), RubyString('お姉さま'), RubyString('いもうと'), RubyString('ゲロ子'), RubyString('落ち武者'), RubyString('先生'), RubyString('谷間'), RubyString('乳オバケ'), RubyString('尻オバケ'), RubyString('シュレック'), RubyString('オーガ'), RubyString('妖精'), RubyString('アゲハ'), RubyString('リューサン'), RubyString('植物'), RubyString('フランケン'), RubyString('小人'), RubyString('フィリピン'), RubyString('親鸞上人'), RubyString('現実'), RubyString('レノン'), RubyString('エッチ'), RubyString('スケベ大仏'), RubyString('モアイ'), RubyString('世界の小澤'), RubyString('日本人'), RubyString('波動'), RubyString('音速'), RubyString('時の魔術師'), RubyString('暗黒の支配者'), RubyString('影の総理'), RubyString('聖騎士'), RubyString('しおれた花'), RubyString('ひまわり'), RubyString('権力の犬'), RubyString('剛毛'), RubyString('天パ'), RubyString('ビルマの虎'), RubyString('中原の狼'), RubyString('桃源郷'), RubyString('ＴＥＮＧＡ'), RubyString('本の虫'), RubyString('台所のアレ'), RubyString('天上のシミ'), RubyString('月光仮面'), RubyString('オマケ'), RubyString('ソフマップ'), RubyString('ごんぎつね'), RubyString('顔ダニ'), RubyString('美尻'), RubyString('カトレア'), RubyString('坊主の幽霊'), RubyString('ぷよぷよ'), RubyString('参加賞'), RubyString('ダメ金'), RubyString('金魚'), RubyString('ゆでダコ'), RubyString('偽善者'), RubyString('ゴマ'), RubyString('アナリスト'), RubyString('平成の怪物'), RubyString('マッサン'), RubyString('新人'), RubyString('お局'), RubyString('絡新婦'), RubyString('メデューサ'), RubyString('ヘラクレス'), RubyString('永遠の１７才'), RubyString('オバマ'), RubyString('ハンマー'), RubyString('エジプト'), RubyString('リモコン乳首'), RubyString('ダンディー'), RubyString('チチロー'), RubyString('ポカホンタス'), RubyString('ヒモ'), RubyString('シャイ子'), RubyString('抱き枕'), RubyString('丸出し'), RubyString('伊藤'), RubyString('アキバ'), RubyString('はんなり'), RubyString('ぶぶ漬け'), RubyString('反抗期'), RubyString('ミドリガメ'), RubyString('ヤング'), RubyString('イギリス'), RubyString('サウザー'), RubyString('モヒカン'), RubyString('氷河期'), RubyString('ラビリンス'), RubyString('アヘ顔'), RubyString('フライデー'), RubyString('コンビニ')]))
        VOCAB_FULL_SPACE = RubyString('全空')
        VOCAB_HALF_SPACE = RubyString('半空')
    NameInput = _reopen_class(NameInput, _base_NameInput)
CAO = _reopen_class(CAO, _base_CAO)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('name_mode')
    attr_accessor('name_empty')
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
Window_NameInput.TABLE = Array([])
if _ruby_truthy(CAO.NameInput.USE_HIRAGANA):
    Window_NameInput.TABLE << Array([RubyString('あ'), RubyString('い'), RubyString('う'), RubyString('え'), RubyString('お'), RubyString('が'), RubyString('ぎ'), RubyString('ぐ'), RubyString('げ'), RubyString('ご'), RubyString('か'), RubyString('き'), RubyString('く'), RubyString('け'), RubyString('こ'), RubyString('ざ'), RubyString('じ'), RubyString('ず'), RubyString('ぜ'), RubyString('ぞ'), RubyString('さ'), RubyString('し'), RubyString('す'), RubyString('せ'), RubyString('そ'), RubyString('だ'), RubyString('ぢ'), RubyString('づ'), RubyString('で'), RubyString('ど'), RubyString('た'), RubyString('ち'), RubyString('つ'), RubyString('て'), RubyString('と'), RubyString('ば'), RubyString('び'), RubyString('ぶ'), RubyString('べ'), RubyString('ぼ'), RubyString('な'), RubyString('に'), RubyString('ぬ'), RubyString('ね'), RubyString('の'), RubyString('ぱ'), RubyString('ぴ'), RubyString('ぷ'), RubyString('ぺ'), RubyString('ぽ'), RubyString('は'), RubyString('ひ'), RubyString('ふ'), RubyString('へ'), RubyString('ほ'), RubyString('ぁ'), RubyString('ぃ'), RubyString('ぅ'), RubyString('ぇ'), RubyString('ぉ'), RubyString('ま'), RubyString('み'), RubyString('む'), RubyString('め'), RubyString('も'), RubyString('っ'), RubyString('ゃ'), RubyString('ゅ'), RubyString('ょ'), RubyString('ゎ'), RubyString('や'), RubyString(''), RubyString('ゆ'), RubyString(''), RubyString('よ'), RubyString('わ'), RubyString('を'), RubyString('ん'), RubyString(''), RubyString('☆'), RubyString('ら'), RubyString('り'), RubyString('る'), RubyString('れ'), RubyString('ろ'), RubyString('ー'), RubyString('～'), RubyString('・'), RubyString(' '), RubyString('\u3000')])
if _ruby_truthy(CAO.NameInput.USE_KATAKANA):
    Window_NameInput.TABLE << Array([RubyString('ア'), RubyString('イ'), RubyString('ウ'), RubyString('エ'), RubyString('オ'), RubyString('ガ'), RubyString('ギ'), RubyString('グ'), RubyString('ゲ'), RubyString('ゴ'), RubyString('カ'), RubyString('キ'), RubyString('ク'), RubyString('ケ'), RubyString('コ'), RubyString('ザ'), RubyString('ジ'), RubyString('ズ'), RubyString('ゼ'), RubyString('ゾ'), RubyString('サ'), RubyString('シ'), RubyString('ス'), RubyString('セ'), RubyString('ソ'), RubyString('ダ'), RubyString('ヂ'), RubyString('ヅ'), RubyString('デ'), RubyString('ド'), RubyString('タ'), RubyString('チ'), RubyString('ツ'), RubyString('テ'), RubyString('ト'), RubyString('バ'), RubyString('ビ'), RubyString('ブ'), RubyString('ベ'), RubyString('ボ'), RubyString('ナ'), RubyString('ニ'), RubyString('ヌ'), RubyString('ネ'), RubyString('ノ'), RubyString('パ'), RubyString('ピ'), RubyString('プ'), RubyString('ペ'), RubyString('ポ'), RubyString('ハ'), RubyString('ヒ'), RubyString('フ'), RubyString('ヘ'), RubyString('ホ'), RubyString('ァ'), RubyString('ィ'), RubyString('ゥ'), RubyString('ェ'), RubyString('ォ'), RubyString('マ'), RubyString('ミ'), RubyString('ム'), RubyString('メ'), RubyString('モ'), RubyString('ッ'), RubyString('ャ'), RubyString('ュ'), RubyString('ョ'), RubyString('ヮ'), RubyString('ヤ'), RubyString(''), RubyString('ユ'), RubyString(''), RubyString('ヨ'), RubyString('ワ'), RubyString('ヲ'), RubyString('ン'), RubyString('ヴ'), RubyString('＝'), RubyString('ラ'), RubyString('リ'), RubyString('ル'), RubyString('レ'), RubyString('ロ'), RubyString('ー'), RubyString('～'), RubyString('・'), RubyString(' '), RubyString('\u3000')])
if _ruby_truthy(CAO.NameInput.USE_ALPHANUMERIC):
    Window_NameInput.TABLE << Array([RubyString('Ａ'), RubyString('Ｂ'), RubyString('Ｃ'), RubyString('Ｄ'), RubyString('Ｅ'), RubyString('ａ'), RubyString('ｂ'), RubyString('ｃ'), RubyString('ｄ'), RubyString('ｅ'), RubyString('Ｆ'), RubyString('Ｇ'), RubyString('Ｈ'), RubyString('Ｉ'), RubyString('Ｊ'), RubyString('ｆ'), RubyString('ｇ'), RubyString('ｈ'), RubyString('ｉ'), RubyString('ｊ'), RubyString('Ｋ'), RubyString('Ｌ'), RubyString('Ｍ'), RubyString('Ｎ'), RubyString('Ｏ'), RubyString('ｋ'), RubyString('ｌ'), RubyString('ｍ'), RubyString('ｎ'), RubyString('ｏ'), RubyString('Ｐ'), RubyString('Ｑ'), RubyString('Ｒ'), RubyString('Ｓ'), RubyString('Ｔ'), RubyString('ｐ'), RubyString('ｑ'), RubyString('ｒ'), RubyString('ｓ'), RubyString('ｔ'), RubyString('Ｕ'), RubyString('Ｖ'), RubyString('Ｗ'), RubyString('Ｘ'), RubyString('Ｙ'), RubyString('ｕ'), RubyString('ｖ'), RubyString('ｗ'), RubyString('ｘ'), RubyString('ｙ'), RubyString('Ｚ'), RubyString('［'), RubyString('］'), RubyString('＾'), RubyString('＿'), RubyString('ｚ'), RubyString('｛'), RubyString('｝'), RubyString('｜'), RubyString('～'), RubyString('０'), RubyString('１'), RubyString('２'), RubyString('３'), RubyString('４'), RubyString('！'), RubyString('＃'), RubyString('＄'), RubyString('％'), RubyString('＆'), RubyString('５'), RubyString('６'), RubyString('７'), RubyString('８'), RubyString('９'), RubyString('（'), RubyString('）'), RubyString('＊'), RubyString('＋'), RubyString('－'), RubyString('／'), RubyString('＝'), RubyString('＠'), RubyString('＜'), RubyString('＞'), RubyString('：'), RubyString('；'), RubyString('？'), RubyString(' '), RubyString('\u3000')])
_base_Window_NameEdit = globals().get('Window_NameEdit', Window_Base)

class Window_NameEdit(_base_Window_NameEdit):
    include(lambda: CAO.NameInput)
    MODO_NONE = 0
    MODE_FACE = 1
    MODE_CHARA = 2
    WORD_RANDNAME = '^<RN:(.+?)>$'

    def __init__(self, actor, max_char):
        mode = g.game_temp.name_mode() or self.DEFAULT_MODE
        super().__init__(0, 0, 496, 120 if _ruby_truthy(mode & self.MODE_FACE != 0) else 72)
        self.x = (Graphics.width() - self.width()) / 2
        self.y = (Graphics.height() - (self.height() + self.fitting_height(9) + 8)) / 2
        self._actor = actor
        self._max_char = max_char * 2
        self._mode = mode
        self._default_name = actor.name()
        self.name = actor.name()
        self.deactivate()

    def name_size(self):
        return self._size_table.inject('+') or 0

    def char_size(self, ch):
        return 1 if _ruby_truthy(ch['[!-~ ｦ-ﾟ]'] and len(ch) < 2) else 2

    def item_max(self):
        blank = self._max_char - self.name_size()
        return len(self._size_table) + blank / 2 + blank % 2

    def name(self):
        return self._name_table.join(RubyString(''))

    def set_name(self, new_name):
        self._name_table = str(new_name).scan('[ｦ-ﾝ][ﾞﾟ]|.')
        self._size_table = self._name_table.map()
        self._index = len(self._name_table)
        while _ruby_truthy(self._max_char < self.name_size()):
            if not _ruby_truthy(self.back()):
                break
        return self.refresh()

    def restore_default(self):
        self.name = self._default_name
        return not self._name_table.empty_is()

    def add(self, ch):
        ch_size = self.char_size(ch)
        if _ruby_truthy(self._max_char < self.name_size() + ch_size):
            return False
        self._name_table.push(ch)
        self._size_table.push(ch_size)
        self._index += 1
        self.refresh()
        return True

    def back(self):
        if _ruby_truthy(self._index == 0):
            return False
        self._name_table.pop()
        self._size_table.pop()
        self._index -= 1
        self.refresh()
        return True

    def face_width(self):
        return 96 if _ruby_truthy(self._mode & self.MODE_FACE != 0) else 32

    def char_width(self):
        try:
            self._char_width = self._char_width or self.text_size(RubyString('A')).width() * 2
        except Exception:
            self._char_width = self.text_size(RubyString('A')).width() * 2

    def char_margin(self):
        return 1

    def left(self):
        name_center = (self.contents_width() + self.face_width()) / 2
        name_width = (self._max_char / 2 + 1) * self.char_width()
        return Array([name_center - name_width / 2, self.contents_width() - name_width]).min()

    def item_rect(self, index):
        sizes = Array(index + 1, lambda i: self._size_table[i] or 2)

        def _block_1272(n):
            n == 2
            self.char_width()
            return self.char_width() / 2
        sizes.map_bang(_block_1272)
        rect = Rect(0, 0, 0, self.line_height())
        rect.x = self.left() + sizes.inject('+') - sizes.last()
        rect.y = (self.contents_height() - self.line_height()) / 2
        if _ruby_truthy(self.item_max() - index == 1 and self.name_size().odd_is()):
            rect.width = self.char_width() / 2
        else:
            rect.width = sizes.last()
        return rect

    def item_rect_for_text(self, index):
        rect = self.item_rect(index)
        rect.x -= 2
        rect.width += 4
        return rect

    def underline_rect(self, index):
        rect = self.item_rect(index)
        rect.x += 1 + self.char_margin()
        rect.y += rect.height() - 4
        rect.width -= 2 + self.char_margin() * 2
        rect.height = 2
        return rect

    def update_cursor(self):
        if _ruby_truthy(self._index < 0 or self.name_size() >= self._max_char):
            return self.cursor_rect().empty()
        else:
            return self.cursor_rect().set(self.item_rect(self._index))

    def refresh(self):
        self.contents().clear()
        self.draw_edit_face(0, 0)

        def _block_1273(i):
            return self.draw_underline(i)
        _RGSS.times(self.item_max(), _block_1273)

        def _block_1274(i):
            return self.draw_char(i)
        _RGSS.times(len(self._name_table), _block_1274)
        self.cursor_rect().set(self.item_rect(self._index))
        return self.update_cursor()

    def draw_char(self, index):
        self.change_color(self.normal_color())
        return self.draw_text(self.item_rect_for_text(index), self._name_table[index] or RubyString(''), 1)

    def draw_edit_face(self, x, y):
        if _ruby_truthy(self._mode & self.MODE_FACE != 0):
            self.draw_actor_face(self._actor, x, y)
            pos_chara = Array([x + 16, x + self.contents_height(), 0])
        if _ruby_truthy(self._mode & self.MODE_CHARA != 0):
            try:
                pos_chara = pos_chara or Array([x + 24, x + self.contents_height(), self.contents_height()])
            except Exception:
                pos_chara = Array([x + 24, x + self.contents_height(), self.contents_height()])
            return self.draw_actor_graphic(self._actor, *pos_chara)

    def draw_actor_graphic(self, actor, x, y, height=0):
        if not _ruby_truthy(actor.character_name()):
            return
        bitmap = Cache.character(actor.character_name())
        sign = actor.character_name()['^[\\\\!\\\\$].']
        if _ruby_truthy(sign and sign.include_is(RubyString('$'))):
            cw = bitmap.width() / 3
            ch = bitmap.height() / 4
        else:
            cw = bitmap.width() / 12
            ch = bitmap.height() / 8
        src_rect = Rect(0, 0, cw, ch)
        src_rect.x = (actor.character_index() % 4 * 3 + 1) * cw
        src_rect.y = actor.character_index() / 4 * 4 * ch
        if _ruby_truthy(height != 0):
            y += (ch - height) / 2 if _ruby_truthy(ch - height < 0) else ch - height
        return self.contents().blt(x - cw / 2, y - ch, bitmap, src_rect)

    def choose_name(self):
        ward = self._actor.actor().note()[self.WORD_RANDNAME, 1]
        if not _ruby_truthy(ward):
            ward = self._actor.class_().note()[self.WORD_RANDNAME, 1]
        if _ruby_truthy(self.RANDOM_NAME[ward]):
            self.name = self.RANDOM_NAME[ward].sample()
        else:
            return self.restore_default()
Window_NameEdit = _reopen_class(Window_NameEdit, _base_Window_NameEdit)
_base_Window_NameInput = globals().get('Window_NameInput', RubyObject)

class Window_NameInput(_base_Window_NameInput):
    include(lambda: CAO.NameInput)
    CHAR_FULL_SPACE = RubyString('\u3000')
    CHAR_HALF_SPACE = RubyString(' ')
    WORD_FULL_CHAR = '[ぁ-#{"\\\\343\\\\202\\\\224"}]'
    attr_reader('page')

    def __init__(self, edit_window):
        self._edit_window = edit_window
        self._page = 0
        self._category = 0
        self._last_index = 0
        x = edit_window.x()
        width = edit_window.width()
        if _ruby_truthy(self.SEPARATE_WINDOW):
            if _ruby_truthy(self.LEFT_MENU):
                x += Window_NameCommand.WIDTH
            width -= Window_NameCommand.WIDTH
        super().__init__(x, edit_window.y() + edit_window.height() + 8, width, self.fitting_height(9))
        if _ruby_truthy(self.LEFT_MENU):
            self.deactivate()
            self._index = -1
        else:
            self.activate()
            self._index = 0
        self.update_cursor()
        self.refresh()

    def contents_height(self):
        return self.item_max() / 10 * self.line_height()

    def refresh(self):
        self.create_contents()
        self.draw_characters_table()
        self.top_row = 0
        if _ruby_truthy(self._index > 0):
            self.index %= self.item_max()

    def draw_characters_table(self):
        self.change_color(self.normal_color())

        def _block_1275(c, i):
            if _ruby_truthy(self.CHANGE_KANA_COLOR and self.classificatory_is()):
                self.change_color(self.system_color() if _ruby_truthy(c.match(self.WORD_FULL_CHAR)) else self.normal_color())
            if isinstance(c, self.CHAR_FULL_SPACE):
                c = self.VOCAB_FULL_SPACE
            elif isinstance(c, self.CHAR_HALF_SPACE):
                c = self.VOCAB_HALF_SPACE
            return self.draw_text(self.item_rect(i), c, 1)
        return self.char_table().each_with_index(_block_1275)

    def left(self):
        return 128 if _ruby_truthy(not self.SEPARATE_WINDOW and self.LEFT_MENU) else 0

    def item_rect(self, index):
        rect = Rect()
        rect.x = index % 10 * 32 + index % 10 / 5 * 16 + self.left()
        rect.y = index / 10 * self.line_height()
        rect.width = 32
        rect.height = self.line_height()
        return rect

    def change_charcters_table(self, page):
        if _ruby_truthy(self._page == page):
            return
        if not _ruby_truthy(TABLE[page]):
            self.raise_(RubyString(f'指定された文字セットが見つかりません。({page})'))
        self._last_index = 0
        self._category = 0
        self._page = page
        return self.refresh()

    def restore_index(self):
        self._index = self._last_index

    def col_max(self):
        return 10

    def item_max(self):
        return len(self.char_table())

    def char_table(self):
        if _ruby_truthy(self.classificatory_is()):
            return TABLE[self._page][self._category]
        return TABLE[self._page]

    def table(self):
        return TABLE

    def character(self):
        return self.char_table()[self._index] or RubyString('')

    def classificatory_is(self):
        return isinstance(TABLE[self._page], Hash)

    def change_category_is(self):
        return (self.classificatory_is() and self._category == 0) and (not self.character().empty_is())

    def process_cursor_move(self):
        last_page = self._page
        super().process_cursor_move()
        self.update_cursor()
        if _ruby_truthy(self._page != last_page):
            return Sound.play_cursor()
    remove_method('update_cursor')

    def cursor_down(self, wrap=False):
        if _ruby_truthy(self.index() < self.item_max() - self.col_max() or wrap):
            return self.select((self.index() + self.col_max()) % self.item_max())

    def cursor_up(self, wrap=False):
        if _ruby_truthy(self.index() >= self.col_max() or wrap):
            return self.select((self.index() - self.col_max() + self.item_max()) % self.item_max())
    _cao_name_cursor_right = locals().get('cursor_right') or getattr(_base_Window_NameInput, 'cursor_right', None)

    def cursor_right(self, wrap):
        if _ruby_truthy((not self.SEPARATE_MENU and wrap) and self._index % self.col_max() == self.col_max() - 1):
            return self.call_handler('switching')
        else:
            return self._cao_name_cursor_right(wrap)
    _cao_name_cursor_left = locals().get('cursor_left') or getattr(_base_Window_NameInput, 'cursor_left', None)

    def cursor_left(self, wrap):
        if _ruby_truthy((not self.SEPARATE_MENU and wrap) and self._index % self.col_max() == 0):
            return self.call_handler('switching')
        else:
            return self._cao_name_cursor_left(wrap)
    next_charset = locals().get('cursor_pagedown') or getattr(_base_Window_NameInput, 'cursor_pagedown', None)
    prev_charset = locals().get('cursor_pageup') or getattr(_base_Window_NameInput, 'cursor_pageup', None)

    def cursor_pagedown(self):
        if not _ruby_truthy(self.PROCESS_BUTTON['R']):
            return super().cursor_pagedown()

    def cursor_pageup(self):
        if not _ruby_truthy(self.PROCESS_BUTTON['L']):
            return super().cursor_pageup()

    def process_handling(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(Input.repeat_is('B')):
            self.process_cancel()
        if _ruby_truthy(Input.trigger_is('C')):
            return self.process_ok()

    def process_ok(self):
        if _ruby_truthy(self.change_category_is()):
            Sound.play_cursor()
            self._category = self.character()
            self._last_index = self._index
            self._index = 0
            return self.refresh()
        elif _ruby_truthy(not self.character().empty_is()):
            self.on_name_add()
            if _ruby_truthy(self.AUTO_RETURN and self._category != 0):
                self._category = 0
                self.refresh()
                self.index = self._last_index
        elif True:
            pass

    def process_cancel(self):
        if _ruby_truthy(self.classificatory_is() and self._category != 0):
            Sound.play_cancel()
            self._category = 0
            self.refresh()
            self.index = self._last_index
        elif _ruby_truthy(self.SEPARATE_MENU):
            self._last_index = self._index
            self._category = 0
            self.refresh()
            return self.call_handler('switching')
        elif _ruby_truthy(self.INPUT_BUTTON_B):
            return self.call_handler(self.INPUT_BUTTON_B)
        elif True:
            pass
Window_NameInput = _reopen_class(Window_NameInput, _base_Window_NameInput)
_base_Window_NameCommand = globals().get('Window_NameCommand', Window_Selectable)

class Window_NameCommand(_base_Window_NameCommand):
    include(lambda: CAO.NameInput)
    WIDTH = 128

    def __init__(self, input_window):
        self._input_window = input_window
        super().__init__(input_window.x(), input_window.y(), self.WIDTH, input_window.height())
        if _ruby_truthy(self.SEPARATE_WINDOW):
            self.x += -self.WIDTH if _ruby_truthy(self.LEFT_MENU) else input_window.width()
        else:
            self.x += 12 if _ruby_truthy(self.LEFT_MENU) else input_window.width() - self.WIDTH - 12
        if not _ruby_truthy(self.SEPARATE_WINDOW):
            self.opacity = 0
        self.active = self.LEFT_MENU
        if _ruby_truthy(self.LEFT_MENU or self.SEPARATE_MENU):
            self.select(0)
        self.refresh()

    def item_max(self):
        return 9

    def select(self, index):
        if not _ruby_truthy(index):
            return
        index %= self.item_max()
        if _ruby_truthy(self.COMMANDS[index][1]):
            self.index = index
        elif _ruby_truthy(self._index < 0):
            result = self.COMMANDS[index, self.item_max()].index()
            try:
                result = result and Array([result + index, self.item_max() - 1]).min()
            except Exception:
                result = None
            try:
                result = result or self.COMMANDS.rindex()
            except Exception:
                result = self.COMMANDS.rindex()
            self.index = result
        else:
            method = 'index' if _ruby_truthy(self._index < index) else 'rindex'
            result = self.COMMANDS.rotate(index).send(method)
            self.index = (result + index) % self.item_max()

    def draw_item(self, index):
        if _ruby_truthy(self.COMMANDS[index][1]):
            rect = self.item_rect(index)
            rect.x += 2
            rect.width -= 4
            return self.draw_text(rect, self.COMMANDS[index][0], 1)

    def cursor_down(self, wrap=False):
        end_index = self.COMMANDS.rindex()
        if _ruby_truthy(self.index() < end_index or wrap):
            return self.select((self.index() + 1) % self.item_max())

    def cursor_up(self, wrap=False):
        start_index = self.COMMANDS.index()
        if _ruby_truthy(self.index() > start_index or wrap):
            return self.select((self.index() - 1 + self.item_max()) % self.item_max())

    def cursor_right(self, wrap=False):
        if not _ruby_truthy(self.SEPARATE_MENU):
            return self.call_handler('switching')

    def cursor_left(self, wrap=False):
        if not _ruby_truthy(self.SEPARATE_MENU):
            return self.call_handler('switching')

    def process_ok(self):
        if not _ruby_truthy(self.COMMANDS[self._index][1]):
            return
        if _ruby_truthy(isinstance(self.COMMANDS[self._index][1], Integer)):
            self._input_window.change_charcters_table(self.COMMANDS[self._index][1])
            if _ruby_truthy(self.SEPARATE_MENU or self.AUTO_SWITCH):
                Sound.play_cursor()
                return self.call_handler('switching')
        else:
            return self.call_handler(self.COMMANDS[self._index][1])

    def process_cancel(self):
        Input.update()
        return self.call_cancel_handler()
Window_NameCommand = _reopen_class(Window_NameCommand, _base_Window_NameCommand)
_base_Scene_Name = globals().get('Scene_Name', RubyObject)

class Scene_Name(_base_Scene_Name):
    include(lambda: CAO.NameInput)

    def start(self):
        super().start()
        self._actor = g.game_actors[self._actor_id]
        self._edit_window = Window_NameEdit(self._actor, self._max_char)
        self.create_input_window()
        self.create_command_window()
        if not _ruby_truthy(self.VISIBLE_BACKWINDOW):
            return self.hide_all_backwindows()

    def hide_all_backwindows(self):

        def _block_1276(varname):
            ivar = self.instance_variable_get(varname)
            if _ruby_truthy(isinstance(ivar, Window)):
                ivar.opacity = 0
        return _RGSS.each(self.instance_variables(), _block_1276)

    def terminate(self):
        super().terminate()
        g.game_temp.name_mode = None
        g.game_temp.name_empty = None

    def create_input_window(self):
        self._input_window = Window_NameInput(self._edit_window)
        self._input_window.set_handler('switching', self.method('activate_command_window'))
        self._input_window.set_handler('back', self.method('on_name_back'))
        if _ruby_truthy(self.INPUT_BUTTON_B):
            return self.set_handler(self._input_window, self.INPUT_BUTTON_B)

    def create_command_window(self):
        self._command_window = Window_NameCommand(self._input_window)
        self._command_window.set_handler('switching', self.method('activate_input_window'))
        if _ruby_truthy(self.COMMAND_BUTTON_B):
            name = '"on_name_#{COMMAND_BUTTON_B}"'
            self._command_window.set_handler('cancel', self.method(name))

        def _block_1277(a):
            if _ruby_truthy(isinstance(a[1], Symbol)):
                return self.set_handler(self._command_window, a[1])
        return _RGSS.each(self.COMMANDS, _block_1277)

    def create_background(self):
        if _ruby_truthy(self.FILE_BACKGROUND_NAME):
            self._background_sprite = Sprite()
            self._background_sprite.bitmap = Cache.system(self.FILE_BACKGROUND_NAME)
        else:
            super().create_background()
        if _ruby_truthy(self.FILE_BACKIMAGE_NAME):
            self._backimage_sprite = Sprite()
            self._backimage_sprite.bitmap = Cache.system(self.FILE_BACKIMAGE_NAME)
        if _ruby_truthy(self.FILE_FOREGROUND_NAME):
            self._foreground_sprite = Sprite()
            self._foreground_sprite.z = 500
            self._foreground_sprite.bitmap = Cache.system(self.FILE_FOREGROUND_NAME)

    def dispose_background(self):
        super().dispose_background()
        if _ruby_truthy(self._backimage_sprite):
            self._backimage_sprite.dispose()
        if _ruby_truthy(self._foreground_sprite):
            return self._foreground_sprite.dispose()

    def activate_command_window(self):
        self._command_window.activate()
        if not _ruby_truthy(self.SEPARATE_MENU):
            index = self._input_window.index() / 10 - self._input_window.top_row()
            self._command_window.select(index)
        self._input_window.deactivate()
        self._input_window.unselect()
        return Input.update()

    def activate_input_window(self):
        self._input_window.activate()
        if _ruby_truthy(self.SEPARATE_MENU):
            self._input_window.restore_index()
        else:
            index = (self._command_window.index() + self._input_window.top_row()) * 10
            if _ruby_truthy(Input.trigger_is('LEFT')):
                self._input_window.select(index + 9)
            elif _ruby_truthy(Input.trigger_is('RIGHT')):
                self._input_window.select(index)
            else:
                self._input_window.restore_index()
                self._input_window.update_cursor()
        self._command_window.deactivate()
        if not _ruby_truthy(self.SEPARATE_MENU):
            self._command_window.unselect()
        return Input.update()

    def update(self):
        super().update()
        return self.process_button()

    def process_button(self):

        def _block_1278(key, handle):
            if not _ruby_truthy(self.PROCESS_BUTTON[key] and Input.trigger_is(key)):
                raise NextFromBlock()
            return self.__send__(RubyString(f'on_name_{handle}'))
        return _RGSS.each(self.PROCESS_BUTTON, _block_1278)

    def set_handler(self, window, handle):
        return window.set_handler(handle, self.method('"on_name_#{handle}"'))

    def on_name_ok(self):
        if (self._edit_window.name().empty_is() and (g.game_temp.name_empty() or self.DEFAULT_EMPTY)) == 0 or (self._edit_window.name().empty_is() and (g.game_temp.name_empty() or self.DEFAULT_EMPTY)) == 1:
            return Sound.play_buzzer()
        elif (self._edit_window.name().empty_is() and (g.game_temp.name_empty() or self.DEFAULT_EMPTY)) == 1:
            if _ruby_truthy(self._edit_window.restore_default()):
                Sound.play_ok()
                return self.on_input_ok()
            else:
                return Sound.play_buzzer()
        else:
            Sound.play_ok()
            return self.on_input_ok()

    def on_name_cancel(self):
        if (self._edit_window.name().empty_is() and (g.game_temp.name_empty() or self.DEFAULT_EMPTY)) == 0 or (self._edit_window.name().empty_is() and (g.game_temp.name_empty() or self.DEFAULT_EMPTY)) == 1:
            return Sound.play_buzzer()
        else:
            Sound.play_cancel()
            return self.return_scene()

    def on_name_back(self):
        if _ruby_truthy(self._edit_window.back()):
            return Sound.play_cancel()

    def on_name_jump(self):
        index = self.COMMANDS.index()
        if not _ruby_truthy(index):
            return
        Sound.play_cursor()
        self._command_window.activate()
        self._command_window.select(index)
        self._input_window.deactivate()
        self._input_window.unselect()
        return Input.update()

    def on_name_now(self):
        index = self.COMMANDS.index()
        if not _ruby_truthy(index):
            return
        Sound.play_cursor()
        self._command_window.activate()
        self._command_window.select(index)
        self._input_window.deactivate()
        self._input_window.unselect()
        return Input.update()

    def on_name_default(self):
        Sound.play_cancel()
        return self._edit_window.restore_default()

    def on_name_random(self):
        Sound.play_ok()
        return self._edit_window.choose_name()

    def on_name_next(self):
        Sound.play_cursor()
        return self._input_window.next_charset()

    def on_name_prev(self):
        Sound.play_cursor()
        return self._input_window.prev_charset()
Scene_Name = _reopen_class(Scene_Name, _base_Scene_Name)
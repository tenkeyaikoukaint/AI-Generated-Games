import json
import os

SAVE_FILE = "frauenwald_save.json"

# ============================================================================
# 1. マップ・場所データ (全216地点)
# ============================================================================
plname = [
    "","村の入り口","広場","回廊","音楽ホール","中庭","図書館","中庭","木工ルーム","小広場","編集室",
    "印刷所","ギャラリー","広場","中庭","民家","回廊","動物小屋","民家","回廊","研究室",
    "中庭","療養所","畑","森の小径","バードサンクチュアリ","妖精の丘","丘の上","林道","林道","林道",
    "林道","鹿の苑","林道","林間学校","広場","乙女の丘","神殿","分かれ道","丘の上","林道",
    "森の小径","森の小径","泉","洞窟の入り口","お花畑","林道","林道","喫茶店","渓谷","水車小屋",
    "滝","渓谷","上り坂（天使の山）","隠者小屋","がけ道","峠","山道","預言の社","山頂","山道",
    "駅","街道","街道","街道","街道","街道","街道","街道","街道","街道",
    "街道","街道","街道","街道","街道","街道","街道","街道","街道","街道",
    "街道","町の入り口","細い坑道","壁画","細い坑道","水没した道","隠れ家のあと","細い坑道","細い坑道","のぼり坂",
    "崖のうえ","大ホール","鍾乳洞","鍾乳洞","くねった道","くねった道","くねった道","くねった道","中央の部屋","山道",
    "山道","山道","林道","林道","林道","街道","街道","街道","街道","街道",
    "村の入り口","広場","雑貨屋","民家","浜辺","浜辺","海","海","海","海",
    "海","海","海","海","海","海","海","海","海","海",
    "海","海","海","海","海","海","浜辺（島）","がけ道","灯台","森",
    "小屋","洞窟の入り口","洞窟","広場","裏通り","酒場の前","酒場","マーケット","町はずれ","裏通り",
    "林道","がけ","がけ","裏通り","登山口","水車の前","粉ひき小屋","急坂","門の前","林道",
    "くねった道","山道","急坂","山頂","下水道","下水道","厨房","食料庫","井戸","大広間",
    "エントランスホール","宮殿の前","寝室","回廊","兵舎","やぐらの中","見張り台","牢屋の前","牢屋","城壁",
    "城壁","城壁","城壁","塔（２Ｆ）","塔（１Ｆ）","地下室","地下道","地下道","地下道","地下道",
    "実験室","トラップルーム","宝物庫","坑道","坑道","坑道","貯水池（井戸の中）","貯水池","貯水池","歩道",
    "門の前","橋","鏡池","滝の前","神殿の前","神殿","像の前","あずまや","刺繍花壇","刺繍花壇",
    "わかれ道","グロッタ","グロッタ","パーゴラ","パーゴラ","歩道"
]

# 北 (North)
mapfw = [
    0, 2, 13, 0, 3, 12, 0, 5, 0, 7, 9,
    0, 0, 14, 18, 0, 19, 0, 0, 21, 0,
    22, 0, 1, 28, 26, 27, 0, 0, 40, 0,
    33, 0, 35, 0, 0, 38, 0, 39, 0, 46,
    42, 0, 45, 0, 0, 47, 52, 0, 53, 51,
    0, 0, 55, 0, 0, 60, 59, 0, 0, 100,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 84, 0, 83, 85, 86, 89, 90, 91,
    0, 93, 94, 0, 0, 95, 0, 97, 0, 101,
    0, 103, 104, 105, 106, 107, 108, 109, 110, 111,
    115, 113, 0, 112, 116, 117, 124, 123, 122, 125,
    126, 127, 128, 129, 130, 131, 132, 133, 134, 135,
    136, 0, 0, 137, 0, 0, 0, 140, 0, 0,
    142, 0, 0, 154, 144, 0, 146, 149, 150, 151,
    152, 153, 0, 155, 156, 158, 0, 159, 0, 161,
    162, 163, 164, 0, 0, 167, 170, 0, 0, 173,
    0, 0, 0, 0, 0, 0, 0, 176, 0, 177,
    180, 0, 182, 183, 184, 185, 0, 189, 199, 0,
    190, 194, 0, 195, 0, 0, 169, 197, 198, 202,
    216, 203, 0, 205, 206, 0, 208, 0, 172, 0,
    210, 0, 212, 211, 214, 213
]

# 東 (East)
maprt = [
    0, 61, 5, 2, 0, 6, 0, 8, 0, 0, 11,
    0, 0, 0, 16, 14, 17, 0, 0, 20, 0,
    0, 0, 0, 1, 24, 0, 0, 29, 30, 31,
    32, 0, 34, 0, 36, 0, 38, 0, 0, 0,
    40, 0, 42, 43, 0, 0, 0, 47, 52,
    49, 0, 0, 54, 0, 56, 57, 58, 0, 0, 0,
    62, 63, 64, 65, 66, 67, 68, 69, 70, 71,
    72, 73, 74, 75, 76, 77, 78, 79, 80, 81,
    82, 144, 44, 0, 0, 0, 0, 85, 0, 0,
    0, 88, 0, 0, 92, 97, 0, 0, 98, 0,
    102, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    112, 0, 0, 0, 0, 0, 120, 117, 118, 121,
    0, 123, 124, 125, 126, 0, 128, 129, 130, 131,
    0, 133, 134, 135, 136, 0, 138, 139, 0, 0,
    140, 143, 0, 148, 0, 145, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 156, 0, 0, 154,
    0, 0, 0, 0, 153, 165, 169, 167, 0, 174,
    170, 171, 0, 175, 176, 177, 0, 0, 178, 0,
    0, 181, 0, 0, 0, 0, 186, 187, 0, 189,
    0, 190, 192, 0, 0, 195, 0, 0, 0, 185,
    200, 0, 204, 0, 0, 0, 205, 0, 208, 209,
    212, 0, 0, 0, 216, 0
]

# 西 (West)
maplt = [
    0, 24, 3, 0, 0, 2, 5, 0, 7, 0, 0,
    10, 0, 0, 15, 0, 14, 16, 0, 0, 19,
    0, 0, 0, 25, 0, 0, 0, 0, 28, 29,
    30, 31, 0, 33, 0, 35, 0, 37, 0, 41,
    0, 43, 44, 83, 0, 0, 48, 0, 50, 0,
    0, 49, 0, 53, 0, 55, 56, 57, 0, 0,
    1, 61, 62, 63, 64, 65, 66, 67, 68, 69,
    70, 71, 72, 73, 74, 75, 76, 77, 78, 79,
    80, 81, 0, 0, 88, 0, 0, 92, 0, 0,
    0, 95, 0, 0, 0, 0, 96, 99, 0, 0,
    0, 101, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 111, 0, 0, 0, 0, 118, 119, 0, 117,
    120, 0, 122, 123, 124, 125, 0, 127, 128, 129,
    130, 0, 132, 133, 134, 135, 0, 137, 138, 141,
    0, 0, 142, 82, 146, 0, 0, 144, 0, 0,
    0, 0, 165, 160, 0, 157, 0, 0, 0, 0,
    0, 0, 0, 0, 166, 0, 168, 0, 167, 171,
    172, 0, 0, 170, 174, 175, 176, 179, 0, 0,
    182, 0, 0, 0, 200, 187, 188, 0, 190, 192,
    0, 193, 0, 0, 196, 162, 0, 0, 0, 201,
    0, 0, 0, 203, 207, 0, 212, 209, 210, 0,
    0, 211, 0, 0, 0, 215
]

# 南 (South)
mapbk = [
    0, 23, 1, 4, 0, 7, 0, 9, 0, 10, 0,
    0, 5, 2, 13, 0, 0, 0, 14, 16, 0,
    19, 21, 0, 0, 0, 25, 26, 24, 0, 0,
    0, 0, 31, 0, 33, 0, 0, 36, 38, 29,
    0, 41, 0, 0, 43, 40, 46, 0, 0, 0,
    50, 47, 49, 0, 53, 0, 0, 0, 57, 56,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 85, 83, 86, 87, 0, 0, 88, 89,
    90, 0, 92, 93, 96, 0, 98, 0, 0, 60,
    100, 0, 102, 103, 104, 105, 106, 107, 108, 109,
    110, 114, 112, 0, 111, 115, 116, 0, 0, 0,
    0, 119, 118, 117, 120, 121, 122, 123, 124, 125,
    126, 127, 128, 129, 130, 131, 134, 0, 0, 138,
    0, 141, 0, 145, 0, 147, 0, 0, 148, 149,
    150, 151, 152, 144, 154, 155, 0, 156, 158, 0,
    160, 161, 162, 163, 0, 0, 166, 0, 197, 167,
    0, 209, 170, 0, 0, 178, 180, 0, 0, 181,
    0, 183, 184, 185, 186, 0, 0, 0, 188, 191,
    0, 0, 0, 192, 194, 0, 198, 199, 189, 0,
    0, 200, 202, 0, 204, 205, 0, 207, 0, 211,
    214, 213, 216, 215, 0, 201
]

original_look = {
    1: "村の入り口です。北に村の広場があります。",
    4: "村の音楽ホールです。いつもは学生が練習しています。月に一度、都の楽団が演奏に来ます。",
    6: "村の図書館です。世界の神話や経典、村の賢者が書き残した文献などが保存されています。",
    10: "編集室です。ここでミニコミ誌を編集します。女性が多く働いています。",
    11: "印刷所です。新型のグーテンベルグ印刷機が２台あります。",
    12: "ギャラリーです。芸術家や一般の村人の作品を展示しています。",
    17: "動物小屋です。ウサギやニワトリ、ハトなどを飼っています。",
    20: "研究室です。薬草の研究をしています。",
    22: "療養所です。病気のひとや身寄りのないひとの世話をしています。",
    23: "村の畑です。野菜や穀類を作っています。",
    24: "森の小径です。この時期はさわやかな風が吹いて空気もきれいです。",
    25: "バードサンクチュアリです。さまざまな野鳥の鳴き声が聞こえてきます。",
    27: "丘のうえです。木々の隙間から光が射して神秘的な光景です。",
    32: "神聖な鹿が放し飼いにされています。近くの喫茶店でエサの鹿ビスケットを買うこともできます。",
    34: "林間学校です。子供が自然について学びます。観察道具や顕微鏡、木工用具などがあります。二階は宿泊施設になっていて、一階の台所では調理も学べます。",
    37: "女神さまがいらっしゃる神殿です。女神さまは休んでおいでです。",
    43: "清らかな水が湧き出している泉です。",
    44: "洞窟の入り口です。村で成人に達した者はかならずここを訪れます。",
    45: "お花畑です。さまざまな色彩の野草が咲いています。",
    48: "森のなかの喫茶店です。芸術家が芸術論を話すこともあります。ニスを塗った木材を基調にした内装です。コーヒー、自家製パン、鹿ビスケット、峠のバスケットランチなどを売っています。",
    52: "森の渓谷です。地形が起伏に富んできれいな景色です。",
    56: "森の北はずれにある峠です。山道は海の村まで続いています。",
    58: "預言を受ける社です。祭壇と夢の預言のための草のベッドがあります。人生に迷ったひとや芸術家が訪れます。",
    61: "村の駅です。馬車が停まっています。街道は城の町まで続いています。",
    82: "城の町の入り口です。",
    84: "洞窟のなかに古代の壁画があります。呪術的な模様です。",
    86: "洞窟の道が水没しています。泳げば南に渡れそうです。",
    87: "隠れ家の跡です。薪の燃えカスがあります。",
    91: "がけの上です。眼下に森の風景が見えます。村の様子も見えます。民家からはかまどの煙が立ち昇っています。",
    99: "洞窟の中央の部屋です。牛の仮面の男があぐらをかいて座っています。彼の姿をろうそくのあかりが照らしています。",
    113: "村の唯一の雑貨屋です。生活品はなんでも売っています。",
    116: "浜辺です。北には海がひろがっています。船があります。",
    137: "船で島にたどりつきました。ここには何があるでしょう。",
    139: "島の灯台です。海が広がっているむこうに岸辺と緑の森が見えます。",
    141: "島の小屋です。机の上に冒険者の日記が残っています。",
    149: "町はずれの通りです。山に向かって道が伸びています。",
    153: "がけに沿ってつづいている道です。西に岩にうがたれた下水溝があります。",
    159: "木に囲まれた門の前です。左右に城壁が伸びています。",
    166: "下水道です。北の、上の方から光がさしています。",
    167: "厨房です。流しが南にあり、下水溝が空いています。",
    169: "南に井戸があります。ロープを使えば井戸を降りられそうです。",
    176: "やぐらの中にいます。東に上り階段があります。",
    177: "見張り台です。西に下り階段があり、南から城壁の上にでられます。",
    180: "あなたは城壁の上を歩いています。遠くに山並みの景色が見えます。",
    184: "塔の二階にいます。南の階段から下におりられます。",
    185: "塔の一階にいます。西の出口から庭園に出られます。南の階段から地下に降りられます。",
    197: "貯水池のわきを通る地下通路にいます。北の、上のほうから井戸の桶が吊り下がっています。",
    209: "刺繍花壇です。花が作る模様が遠くから見ると絵のように見えます。",
    212: "グロッタ（装飾洞窟）です。ろうそくに照らされて光る壁画がつづいています。",
    214: "パーゴラ（つる棚の作る通路）です。アーチ状の棚から紫色の花が吊り下がっています。"
}

ITEMS_DB = {
    "sheet_music": ("森のセレナーデの楽譜", "図書館で見つけた古い三重奏の楽譜。"),
    "deer_biscuit": ("鹿ビスケット", "森の喫茶店の名物。鹿の苑の鹿たちの大好物。"),
    "basket_lunch": ("峠のバスケットランチ", "自家製パンと季節の果物が詰まったランチ。"),
    "deer_memo": ("鹿の観察メモ", "神聖な鹿と触れ合って書き留めた観察記録。"),
    "spring_water": ("泉の清らかな水", "森の泉で汲んだ透き通る湧き水。"),
    "dayflower_dew": ("ツユクサの雫", "妖精リトルブルーから授かった青い雫。"),
    "angel_herb": ("天使の薬草", "天使の山の山頂や島の森に自生する希少な薬草。"),
    "herb_tea": ("特製ハーブティー", "坂内循が調合してくれた香り高いハーブティー。"),
    "blue_paint": ("青い絵の具", "海の村の雑貨屋で手に入れた群青色の絵の具。"),
    "valley_sketch": ("渓谷のスケッチ", "少年トマスが描いた『渓谷の風』。"),
    "rope": ("丈夫なロープ", "雑貨屋で買った麻のロープ。井戸を降りられそう。"),
    "lantern": ("携帯ランタン", "暗い洞窟や地下通路を明るく照らすランタン。"),
    "island_treasure": ("島の宝（星見の羅針盤）", "孤島の洞窟に眠っていた古代の宝。"),
    "bull_emblem": ("自己発見の証", "牛の仮面の男の試練を乗り越えた証。"),
    "golden_harp": ("古代の金の竪琴", "宮殿の宝物庫に納められていた伝説の楽器。"),
    "goddess_blessing": ("パールデューの祝福", "女神パールデューから授かった永遠の光。")
}

# ============================================================================
# 2. ゲーム状態管理
# ============================================================================
def default_state():
    return {
        "pl": 1,
        "coins": 50,
        "visited": [1],
        "items": [],
        "flags": {
            "metYuena": False, "metMiyuki": False, "metSera": False,
            "metJun": False, "metThomas": False, "metFairy": False, "metBull": False,
            "foundSheetMusic": False, "gaveSheetMusic": False,
            "fedDeer": False, "helpedMiyuki": False, "helpedFairy": False,
            "helpedSera": False, "helpedJun": False, "helpedThomas": False,
            "exhibitedSketch": False, "sawMural": False, "sawHideout": False,
            "passedBullTrial": False, "concertDone": False, "goddessAwakened": False,
            "foundIslandTreasure": False, "foundGoldenHarp": False,
            "readDiary": False, "discoveredIsland": False, "discoveredTown": False
        }
    }

state = default_state()

def save_game(quiet=True):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
    if not quiet:
        print(">> 冒険の記録を保存しました。")

def load_game():
    global state
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            base = default_state()
            base.update(loaded)
            base["flags"].update(loaded.get("flags", {}))
            state = base
            return True
        except Exception:
            pass
    return False

def has_item(item_id):
    return item_id in state["items"]

def give_item(item_id):
    if not has_item(item_id):
        state["items"].append(item_id)
        print(f"★【入手】『{ITEMS_DB[item_id][0]}』を手に入れた！")

def remove_item(item_id):
    if item_id in state["items"]:
        state["items"].remove(item_id)

def add_coins(amount):
    state["coins"] += amount
    print(f"★【報酬】{amount} G を受け取った！（所持金: {state['coins']} G）")

def get_region_name(n):
    if 1 <= n <= 23: return "乙女の森の村"
    if (24 <= n <= 60) or (100 <= n <= 105): return "乙女の森・天使の山"
    if (61 <= n <= 81) or (106 <= n <= 110): return "街道・駅"
    if 83 <= n <= 99: return "試練の洞窟"
    if 111 <= n <= 116: return "海の村"
    if 117 <= n <= 143: return "海と孤島"
    if n == 82 or (144 <= n <= 164): return "城の町・山麓"
    if 165 <= n <= 199: return "宮殿・地下迷宮"
    return "王宮の庭園"

def get_npcs_at(n):
    res = []
    if n == 34: res.append(("miyuki", "藤沢美幸"))
    if n == 4:  res.append(("yuena", "ゆえな"))
    if n == 45: res.append(("sera", "セーラ"))
    if n == 20: res.append(("jun", "坂内循"))
    if n == 99: res.append(("bull", "牛の仮面の男"))
    if n == 52: res.append(("thomas", "少年トマス"))
    if n == 27: res.append(("fairy", "丘の妖精リトルブルー"))
    if n == 10: res.append(("editor", "編集室の女性たち"))
    if n == 37 and state["flags"]["concertDone"]:
        res.append(("goddess", "女神パールデュー"))
    return res

def get_quest_hint():
    f = state["flags"]
    if f["goddessAwakened"]:
        if not f["passedBullTrial"]: return "洞窟の中央の部屋(#99)で自己発見の試練を受けよう"
        if not f["foundIslandTreasure"]: return "海の村(#116)から船で孤島の宝(#143)を探そう"
        return "乙女の森の大きな物語をすべて紡ぎ終えた！自由探索を楽しもう"
    if f["concertDone"]: return "乙女の丘の奥、神殿(#37)へ行き女神パールデューに会おう！"
    if not f["metYuena"]: return "村の音楽ホール(#4)で「ゆえな」に話しかけてみよう"
    if not f["gaveSheetMusic"]: return "図書館(#6)で『森のセレナーデの楽譜』を探してゆえなに届けよう"
    if not f["helpedMiyuki"]: return "林間学校(#34)の藤沢美幸先生を訪ねよう"
    if not f["helpedSera"]: return "お花畑(#45)のセーラと、丘の上(#27)の妖精リトルブルーを訪ねよう"
    return "全員の準備が整った！音楽ホール(#4)で三重奏を始めよう！"

# ============================================================================
# 3. 選択プロンプト補助
# ============================================================================
def ask_choice(choices):
    """choices: list of (label, callback)"""
    for i, (label, _) in enumerate(choices, 1):
        print(f"  [{i}] {label}")
    while True:
        ans = input("番号を選択 > ").strip()
        if ans.isdigit() and 1 <= int(ans) <= len(choices):
            _, cb = choices[int(ans) - 1]
            if cb:
                cb()
            return
        print("有効な番号を入力してください。")

# ============================================================================
# 4. 調べる・移動・施設イベント
# ============================================================================
def do_move(d):
    pl = state["pl"]
    table = {"n": (mapfw, "北"), "s": (mapbk, "南"), "w": (maplt, "西"), "e": (maprt, "東")}
    arr, dname = table[d]
    nxt = arr[pl]
    if nxt > 0:
        state["pl"] = nxt
        if nxt not in state["visited"]:
            state["visited"].append(nxt)
        if nxt == 137: state["flags"]["discoveredIsland"] = True
        if nxt == 82: state["flags"]["discoveredTown"] = True
        print(f"\n>> {dname}へ進み、【{plname[nxt]}】に到着した。")
        save_game()
    else:
        print(">> そちらには進めない。")

def fast_travel(dest, msg):
    state["pl"] = dest
    if dest not in state["visited"]:
        state["visited"].append(dest)
    print(f"\n>> {msg}")
    save_game()

def do_look():
    pl = state["pl"]
    f = state["flags"]
    print(f"\n【{plname[pl]}を調べた】")
    print(original_look.get(pl, "特に変わったところはありません。周囲の静かな気配を感じます。"))

    if pl == 6 and not f["foundSheetMusic"]:
        f["foundSheetMusic"] = True
        print("古い神話の書棚のあいだから、美しく綴じられた楽譜が顔を覗かせている！")
        give_item("sheet_music")
    elif pl == 59 and not has_item("angel_herb") and not f["helpedJun"]:
        print("天使の山の山頂、澄んだ風に揺れる白い花をつけた希少な薬草を見つけた！")
        give_item("angel_herb")
    elif pl == 140 and not has_item("angel_herb") and not f["helpedJun"]:
        print("島の深い森の陽だまりに、希少な『天使の薬草』が群生しているのを見つけた！")
        give_item("angel_herb")
    elif pl == 84 and not f["sawMural"]:
        f["sawMural"] = True
        print("古代の壁画には「森と星と牛の仮面」が描かれている。")
    elif pl == 87 and not f["sawHideout"]:
        f["sawHideout"] = True
        print("隠れ家の跡に「恐れず己を見つめよ」という言葉が刻まれている。")
    elif pl == 141 and not f["readDiary"]:
        f["readDiary"] = True
        print("『冒険者の日記』：「島の洞窟の奥に、星見の羅針盤を納めた。真に森を愛する者へ託す……」")
    elif pl == 143 and not f["foundIslandTreasure"]:
        f["foundIslandTreasure"] = True
        print("洞窟の奥の石台の上で、まばゆく輝く箱を見つけた！")
        give_item("island_treasure")
        add_coins(100)
    elif pl == 193 and not f["foundGoldenHarp"]:
        f["foundGoldenHarp"] = True
        print("王宮の宝物庫の奥で、埃をかぶった美しい金の竪琴を発見した！")
        give_item("golden_harp")
    elif pl == 191:
        print("古い実験台の上に、乙女の森の薬草と王宮の泉の成分を記した研究ノートが残されている。")
    elif pl == 203:
        print("鏡池の水面が青空と雲をそのまま映し出している。")
    save_game()

def get_facility(pl):
    f = state["flags"]
    if pl == 48: return ("喫茶店メニュー", open_cafe)
    if pl == 113: return ("雑貨屋でお買い物", open_store)
    if pl == 58: return ("夢の預言を受ける", open_prophecy)
    if pl == 10: return ("ミニコミ誌を読む", open_zine)
    if pl == 61: return ("馬車で城の町へ", lambda: fast_travel(82, "馬車に揺られ、城の町の入り口に到着した。"))
    if pl == 82: return ("馬車で乙女の森の村へ", lambda: fast_travel(61, "馬車に揺られ、乙女の森の村の駅へ戻ってきた。"))
    if pl == 116 and f["discoveredIsland"]: return ("船で島へ直行", lambda: fast_travel(137, "帆を張り、孤島の浜辺へと渡った。"))
    if pl == 137: return ("船で海の村へ戻る", lambda: fast_travel(116, "潮風を受けながら、海の村の浜辺へ戻った。"))
    if pl == 169: return ("井戸を降りる", use_well_rope)
    if pl == 32 and has_item("deer_biscuit") and not f["fedDeer"]: return ("鹿にビスケットをあげる", feed_deer)
    if pl == 43 and not has_item("spring_water") and not f["helpedFairy"]: return ("泉の水を汲む", draw_water)
    if pl == 12 and has_item("valley_sketch") and not f["exhibitedSketch"]: return ("トマスの絵を展示する", exhibit_sketch)
    if pl == 4 and f["gaveSheetMusic"] and f["helpedMiyuki"] and f["helpedSera"] and not f["concertDone"]:
        return ("三重奏を演奏する！", play_concert)
    return None

def open_cafe():
    print(f"\n--- 森の喫茶店 (所持金: {state['coins']} G) ---")
    def buy(item_id, price):
        if state["coins"] < price:
            print(">> 所持金が足りない。")
            return
        state["coins"] -= price
        give_item(item_id)
        save_game()
    def coffee():
        if state["coins"] >= 5: state["coins"] -= 5
        print("香り高いコーヒーを飲んだ。店主「海の村の雑貨屋には絵の具やロープも売っているよ」")
        save_game()
    ask_choice([
        ("鹿ビスケットを買う (10 G)", lambda: buy("deer_biscuit", 10)),
        ("峠のバスケットランチを買う (20 G)", lambda: buy("basket_lunch", 20)),
        ("コーヒーを飲む (5 G)", coffee),
        ("お店を出る", None)
    ])

def open_store():
    print(f"\n--- 海の村の雑貨屋 (所持金: {state['coins']} G) ---")
    def buy(item_id, price):
        if state["coins"] < price:
            print(">> 所持金が足りない。")
            return
        state["coins"] -= price
        give_item(item_id)
        save_game()
    ask_choice([
        ("青い絵の具を買う (15 G)", lambda: buy("blue_paint", 15)),
        ("丈夫なロープを買う (20 G)", lambda: buy("rope", 20)),
        ("携帯ランタンを買う (25 G)", lambda: buy("lantern", 25)),
        ("お店を出る", None)
    ])

def open_prophecy():
    print("\n--- 預言の社 ---")
    print("草のベッドに横たわると、遠い夢の声が響いてくる……")
    print(f"『夢の預言』: {get_quest_hint()}")

def open_zine():
    f = state["flags"]
    print("\n--- フラウエンヴァルト通信 ---")
    print("・音楽ホールでゆえなさんたちが三重奏を企画中！" + (" → 大盛況！" if f["concertDone"] else ""))
    print("・藤沢美幸先生の自然観察クラスが好評。" + (" 鹿の観察メモが話題に！" if f["helpedMiyuki"] else ""))
    print("・ギャラリー：" + ("少年トマスの『渓谷の風』が展示中！" if f["exhibitedSketch"] else "作品募集中。"))
    print("・療養所：" + ("坂内先生の薬草研究が実を結びました！" if f["helpedJun"] else "希少な薬草を探しています。"))
    print("・海の噂：孤島の洞窟に古代の宝があるとか……？" + (" → ついに発見！" if f["foundIslandTreasure"] else ""))

def feed_deer():
    remove_item("deer_biscuit")
    state["flags"]["fedDeer"] = True
    print("神聖な鹿にビスケットをあげると、穏やかな瞳で寄り添ってきた。")
    give_item("deer_memo")
    save_game()

def draw_water():
    give_item("spring_water")
    save_game()

def exhibit_sketch():
    remove_item("valley_sketch")
    state["flags"]["exhibitedSketch"] = True
    print("トマスの『渓谷の風』をギャラリーに展示した！村人たちから感嘆の声が上がった。")
    add_coins(50)
    save_game()

def use_well_rope():
    if has_item("rope"):
        fast_travel(197, "丈夫なロープを井戸に結びつけ、貯水池の地下通路(#197)へと降り立った！")
    else:
        print(">> 井戸は深い。海の村の雑貨屋(#113)で『丈夫なロープ』を買えば降りられそうだ。")

def play_concert():
    state["flags"]["concertDone"] = True
    print("\n♪ 音楽ホールで、ゆえな（フルート）・セーラ（ハープ）・藤沢美幸（チェロ）による")
    print("  『森のセレナーデ』三重奏が響き渡った！")
    print("  遠く乙女の丘の奥、神殿(#37)から温かな光が立ち昇るのが見える！")
    print("  女神パールデューさまが目覚められたようだ！")
    save_game()

# ============================================================================
# 5. 会話イベント
# ============================================================================
def do_talk():
    npcs = get_npcs_at(state["pl"])
    if not npcs:
        print(">> 何に話しかけているのですか？")
        return
    npc_id, _ = npcs[0]
    f = state["flags"]

    if npc_id == "yuena":
        f["metYuena"] = True
        print("\n【ゆえな】")
        if f["concertDone"]:
            print("「さっきの三重奏、本当に素敵だったね！女神パールデューさまも神殿(#37)で微笑んでくださっているはずだよ。」")
            return
        print("「あたし、ゆえな。これから美幸先生と演奏の練習をするの。あたしがフルート、セーラがハープ、美幸先生はチェロよ。」")
        choices = []
        if not f["gaveSheetMusic"]:
            print("「でも大切な『森のセレナーデの楽譜』が見当たらないの……図書館(#6)にあるはずなんだけど。」")
            if has_item("sheet_music"):
                def give_music():
                    remove_item("sheet_music")
                    f["gaveSheetMusic"] = True
                    print("ゆえな「わあっ、見つけてくれたんだね！あとは美幸先生(#34)とセーラ(#45)を呼んできて！」")
                    add_coins(30)
                    save_game()
                choices.append(("『森のセレナーデの楽譜』を渡す", give_music))
        elif f["helpedMiyuki"] and f["helpedSera"]:
            print("「みんな揃ったね！さあ、三重奏を始めよう！」")
            choices.append(("三重奏を始める！", play_concert))
        else:
            print(f"「楽譜はばっちり！あとは美幸先生({'OK' if f['helpedMiyuki'] else '#34'})とセーラ({'OK' if f['helpedSera'] else '#45'})待ちだよ。」")
        choices.append(("また来るね", None))
        ask_choice(choices)

    elif npc_id == "miyuki":
        f["metMiyuki"] = True
        print("\n【藤沢美幸】")
        if f["helpedMiyuki"]:
            print("「おかげで準備万端よ。いつでも音楽ホール(#4)へ向かえるわ！」")
            return
        print("「あたしは小学校教師の藤沢美幸。子供の世話はたいへん。」")
        print("「喫茶店(#48)の『峠のバスケットランチ』と、鹿の苑(#32)の『鹿の観察メモ』が揃うまで手が離せなくてね……」")
        choices = []
        if has_item("basket_lunch") and has_item("deer_memo"):
            def give_miyuki():
                remove_item("basket_lunch")
                remove_item("deer_memo")
                f["helpedMiyuki"] = True
                print("美幸「両方揃えてきてくれたの！？ありがとう！音楽ホール(#4)へ向かう準備をしておくわ！」")
                add_coins(40)
                save_game()
            choices.append(("ランチと鹿の観察メモを渡す", give_miyuki))
        choices.append(("また来ます", None))
        ask_choice(choices)

    elif npc_id == "sera":
        f["metSera"] = True
        print("\n【セーラ】")
        if f["helpedSera"]:
            print("「ツユクサの雫をありがとうございます。音楽ホール(#4)での演奏、心を込めて奏でますね。」")
            return
        print("「私はセーラです。これからお花を摘んで女神さまに差し上げるのです。」")
        print("「丘の上(#27)の妖精リトルブルーの『ツユクサの雫』があると一番良いのですが……」")
        choices = []
        if has_item("dayflower_dew"):
            def give_sera():
                remove_item("dayflower_dew")
                f["helpedSera"] = True
                print("セーラ「まあ、透き通った青い雫！これで音楽ホール(#4)へ行く準備が整いました！」")
                add_coins(40)
                save_game()
            choices.append(("『ツユクサの雫』を渡す", give_sera))
        choices.append(("妖精の丘へ行ってみるよ", None))
        ask_choice(choices)

    elif npc_id == "fairy":
        f["metFairy"] = True
        print("\n【丘の妖精 リトルブルー】")
        if f["helpedFairy"]:
            print("「泉のお水はおいしかったわ。女神パールデューさまが目覚める日も近いわね。」")
            return
        print("「わたしはツユクサの妖精のリトルブルー。森の泉(#43)の清らかなお水を分けてくれたら『ツユクサの雫』をあげるわ！」")
        choices = []
        if has_item("spring_water"):
            def give_water():
                remove_item("spring_water")
                f["helpedFairy"] = True
                print("リトルブルー「冷たいお水、ありがとう！お礼に『ツユクサの雫』をあげるわ！」")
                give_item("dayflower_dew")
                save_game()
            choices.append(("泉の清らかな水を渡す", give_water))
        choices.append(("森の泉(#43)へ行ってくるよ", None))
        ask_choice(choices)

    elif npc_id == "jun":
        f["metJun"] = True
        print("\n【坂内循】")
        if f["helpedJun"]:
            print("「『天使の薬草』のおかげで療養所のみんなも元気になったよ。宮殿の地下に古い実験室(#191)があるらしいよ。」")
            return
        print("「ぼくは坂内循。療養所のために『天使の薬草』を探しているんだ。天使の山の山頂(#59)か島の森(#140)にあるらしい。」")
        choices = []
        if has_item("angel_herb"):
            def give_herb():
                remove_item("angel_herb")
                f["helpedJun"] = True
                print("坂内循「本当に見つけてきたんだね！お礼に特製ハーブティーを受け取ってくれ。」")
                give_item("herb_tea")
                add_coins(50)
                save_game()
            choices.append(("『天使の薬草』を渡す", give_herb))
        choices.append(("探してみるよ", None))
        ask_choice(choices)

    elif npc_id == "thomas":
        f["metThomas"] = True
        print("\n【少年トマス】")
        if f["helpedThomas"]:
            print("「ぼくの絵、村のギャラリー(#12)に飾ってもらえたらうれしいな！孤島(#143)に宝があるって噂もあるよ。」")
            return
        print("「ぼくはトマス。谷の景色を描いているんだ。海の村の雑貨屋(#113)の『青い絵の具』が欲しいんだけど……」")
        choices = []
        if has_item("blue_paint"):
            def give_paint():
                remove_item("blue_paint")
                f["helpedThomas"] = True
                print("トマス「わあ、鮮やかな青だ！……よし完成したよ！よかったら村のギャラリー(#12)に飾ってくれる？」")
                give_item("valley_sketch")
                add_coins(30)
                save_game()
            choices.append(("『青い絵の具』を渡す", give_paint))
        choices.append(("海の村で探してみるよ", None))
        ask_choice(choices)

    elif npc_id == "bull":
        f["metBull"] = True
        print("\n【牛の仮面の男】")
        print("「よくここへやってきた。洞窟の旅は自己を発見する旅。それがおまえの得た『宝』だ。」")
        if f["passedBullTrial"]:
            print("「『自己発見の証』を持つおまえなら、この森のどんな謎も解き明かせるだろう。」")
            return
        print("「問に答えよ。――この洞窟の暗闇の中で、おまえが見出したものは何か？」")
        def pass_trial():
            f["passedBullTrial"] = True
            print("「見事だ。さあ、森へ還り、おまえの物語を紡ぐがよい。」")
            give_item("bull_emblem")
            add_coins(60)
            save_game()
        ask_choice([
            ("「恐れず己を見つめる心だ」", pass_trial),
            ("「まだ考え中だ」", None)
        ])

    elif npc_id == "editor":
        open_zine()

    elif npc_id == "goddess":
        print("\n【女神パールデュー】")
        if not f["goddessAwakened"]:
            f["goddessAwakened"] = True
            give_item("goddess_blessing")
            save_game()
        print("「美しい三重奏の音色に導かれ、深い眠りから目覚めました……」")
        print("「あなたの優しさが、この『女の森（Der Frauenwald）』に新しい朝をもたらしたのです。」")
        if f["passedBullTrial"] and f["foundIslandTreasure"] and f["helpedJun"] and f["exhibitedSketch"]:
            print("「さらにすべての試練と願いを叶えてくれましたね。真の『森の語り部』として永遠の祝福を授けます！」")

# ============================================================================
# 6. 画面表示 & メインループ
# ============================================================================
def show_status():
    pl = state["pl"]
    print("\n" + "=" * 56)
    print(f" [{get_region_name(pl)}] #{pl} {plname[pl]}  |  発見: {len(state['visited'])}/216  |  {state['coins']} G")
    print("=" * 56)

    dirs = []
    if mapfw[pl]: dirs.append(f"北(n):{plname[mapfw[pl]]}")
    if mapbk[pl]: dirs.append(f"南(s):{plname[mapbk[pl]]}")
    if maplt[pl]: dirs.append(f"西(w):{plname[maplt[pl]]}")
    if maprt[pl]: dirs.append(f"東(e):{plname[maprt[pl]]}")
    print(" 移動: " + (" / ".join(dirs) if dirs else "行き止まり"))

    npcs = get_npcs_at(pl)
    if npcs:
        print(" 人物: " + "、".join(name for _, name in npcs))
    if pl == 143 and not state["flags"]["foundIslandTreasure"]:
        print(" 発見: 島の宝がある！")

    fac = get_facility(pl)
    if fac:
        print(f" 施設/イベント(f): {fac[0]}")

def show_items():
    print("\n--- 持ち物 ---")
    if not state["items"]:
        print(" (何も持っていない)")
    else:
        for item_id in state["items"]:
            name, desc = ITEMS_DB[item_id]
            print(f" ・{name}: {desc}")

def main():
    print("========================================================")
    print("   Der Frauenwald — 乙女の森の冒険 (Python Text Ver.)   ")
    print("========================================================")
    if load_game():
        print(">> セーブデータを読み込みました。")
    else:
        print("あなたは村の入り口に立っている。まずは音楽ホール(#4)のゆえなに話しかけてみよう。")

    print("コマンド: n/s/w/e(移動) t(話す) l(調べる) f(施設) i(持ち物) h(ヒント) save reset q(終了)")

    while True:
        show_status()
        cmd = input("\nコマンド > ").strip().lower()
        if cmd in ("n", "s", "w", "e"):
            do_move(cmd)
        elif cmd in ("t", "talk"):
            do_talk()
        elif cmd in ("l", "look"):
            do_look()
        elif cmd in ("f", "fac"):
            fac = get_facility(state["pl"])
            if fac:
                fac[1]()
            else:
                print(">> ここには特別な施設やイベントはない。")
        elif cmd in ("i", "item", "items"):
            show_items()
        elif cmd in ("h", "hint"):
            print(f">> ヒント: {get_quest_hint()}")
        elif cmd == "save":
            save_game(quiet=False)
        elif cmd == "reset":
            if input("本当に初期化しますか？ (y/n) > ").strip().lower() == "y":
                if os.path.exists(SAVE_FILE):
                    os.remove(SAVE_FILE)
                state.clear()
                state.update(default_state())
                print(">> 冒険を初期化しました。")
        elif cmd in ("q", "quit", "exit"):
            save_game()
            print("冒険の記録を保存して終了します。")
            break
        else:
            print("コマンド: n/s/w/e(移動) t(話す) l(調べる) f(施設) i(持ち物) h(ヒント) save reset q(終了)")

if __name__ == "__main__":
    main()
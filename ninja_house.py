# 忍者屋敷潜入ゲーム Ver.3（部屋拡張・見張りの状態遷移追加）

rooms = {
    "garden": {
        "name": "屋敷の裏庭",
        "desc": "月明かりが差す静かな裏庭だ。北に『鶯張りの廊下』、東に『庭の池』がある。西の茂みには古い井戸が隠れている。",
        "exits": {"north": "corridor", "east": "pond", "west": "well"},
        "items": ["stone"],
    },
    "pond": {
        "name": "庭の池",
        "desc": "鯉が泳ぐ静かな池だ。水底に何かが沈んでいる。西は裏庭、北の縁側から『書院の間』へ上がれる。",
        "exits": {"west": "garden", "north": "study"},
        "items": ["bamboo"],  # 水遁の術用の竹筒
    },
    "well": {
        "name": "隠し井戸の底",
        "desc": "枯れた古井戸の底だ。石垣を登れば上（up）の裏庭へ戻れる。東に水が滴る横穴が空いている。",
        "exits": {"up": "garden", "east": "underground"},
        "items": [],
    },
    "underground": {
        "name": "地下水路",
        "desc": "ひんやりとした地下通路だ。西は隠し井戸、南は落とし穴の底、東は深い水場へ続いている。頭上の石組みが脆そうだ。",
        "exits": {"west": "well", "south": "pit", "east": "deep_water"},
        "items": [],
        "secret_open": False,
    },
    "deep_water": {
        "name": "水路の奥（水没通路）",
        "desc": "天井まで水で満たされた水路だ。息継ぎなしで進むのは危険だが、東の先に『書院の間』の床下へ抜ける光が見える。",
        "exits": {"west": "underground", "east": "study"},
        "items": [],
    },
    "pit": {
        "name": "落とし穴の底",
        "desc": "茶室の床下に仕掛けられた落とし穴だ。北に『地下水路』へ続く抜け穴がある。",
        "exits": {"north": "underground"},
        "items": ["smoke"],
    },
    "corridor": {
        "name": "鶯張りの廊下",
        "desc": "歩くたびに鳥の鳴き声のように床が軋む廊下だ。北は大広間、南は裏庭。頭上に天井裏へ続く隙間（up）がある。",
        "exits": {"south": "garden", "north": "hall", "up": "attic"},
        "items": [],
    },
    "attic": {
        "name": "天井裏の梁",
        "desc": "埃っぽい天井裏だ。北の奥へ梁が続いており、下（down）は鶯張りの廊下だ。",
        "exits": {"down": "corridor", "north": "attic_inner"},
        "items": ["smoke"],
    },
    "hall": {
        "name": "大広間",
        "desc": "広い畳の間だ。東に茶室、西に書院の間、南に鶯張りの廊下がある。",
        "exits": {"south": "corridor", "east": "tea_room", "west": "study"},
        "items": [],
    },
    "study": {
        "name": "書院の間",
        "desc": "文机と本棚が並ぶ静かな部屋だ。東は大広間、南は庭の池。床板の一部（down）が外れて水路へ降りられるようだ。",
        "exits": {"east": "hall", "south": "pond", "down": "deep_water"},
        "items": ["key"],  # 隠し蔵の鍵
    },
    "tea_room": {
        "name": "茶室",
        "desc": "薄暗い茶室だ。入り口の畳が少し浮いている（落とし穴の気配）。床の間に古い掛け軸が掛かっている。",
        "exits": {"west": "hall"},
        "items": [],
        "secret_open": False,
    },
    "attic_inner": {
        "name": "奥の天井裏",
        "desc": "南は廊下上の天井裏だ。床板の隙間から下（down）を覗くと、鍵のかかった『隠し蔵』が見える。",
        "exits": {"south": "attic", "down": "vault"},
        "items": [],
    },
    "vault": {
        "name": "隠し蔵",
        "desc": "重厚な土壁に囲まれた隠し蔵だ。天井の抜け穴（up）から梁へ戻れる。",
        "exits": {"up": "attic_inner"},
        "items": ["scroll"],
    },
}

item_names = {
    "stone": "小石 (stone)",
    "smoke": "煙玉 (smoke)",
    "bamboo": "竹筒 (bamboo)",
    "key": "蔵の鍵 (key)",
    "scroll": "極秘の巻物 (scroll)",
}

dir_map = {"n": "north", "s": "south", "e": "east", "w": "west", "u": "up", "d": "down"}
MAX_ALERT = 3


def show_help():
    print("\n--- 忍びの心得（英語コマンド） ---")
    print("  go <方向>     : 移動 (n, s, e, w, up, down / 方向のみでも可)")
    print("  sneak <方向>  : 気配を殺して移動（罠や見張りの察知を回避）")
    print("  wait          : 物陰に潜んで1ターンやり過ごす（見張りの巡回を進める）")
    print("  search        : 部屋を調べ、からくりや抜け道を探す")
    print("  take <物>     : 道具や巻物を手に入れる")
    print("  use <物>      : 忍具を使う (smoke: 目くらまし / bamboo: 水遁の術)")
    print("  throw <物>    : 物を投げて見張りの気を引く (例: throw stone)")
    print("  escape        : 裏庭の塀を越えて任務を完了する")
    print("  look / inv    : 周囲を見る / 持ち物を確認")
    print("  quit          : 任務を放棄する")
    print("----------------------------------\n")


def describe_room(room_id, guard, alert):
    room = rooms[room_id]
    print(f"\n【{room['name']}】 [警戒度: {alert}/{MAX_ALERT}]")
    print(room["desc"])

    # 同じ部屋に見張りがいる場合の描写
    if guard["room"] == room_id:
        if guard["state"] == "patrol":
            print("！ 見張りの侍が巡回している。物音を立てるな！")
        elif guard["state"] == "alerted":
            print("！！ 侍が刀の柄に手をかけ、周囲を鋭く睨んでいる！")
        elif guard["state"] == "blinded":
            print("※ 侍は煙に巻かれて咳き込んでいる（残り{}ターン）。".format(guard["timer"]))
    # 隣の部屋に見張りがいる場合の気配描写
    elif guard["room"] in room["exits"].values():
        print("……隣の部屋から見張りの足音が聞こえる。")

    if room["items"]:
        names = [item_names[i] for i in room["items"]]
        print(f"落ちているもの: {', '.join(names)}")
    exits = ", ".join(room["exits"].keys())
    print(f"進める方向: {exits}")


def update_guard(guard, player_room, alert):
    """見張りの状態遷移と巡回処理"""
    # 1. 無力化（煙玉）状態からの回復カウント
    if guard["state"] == "blinded":
        guard["timer"] -= 1
        if guard["timer"] <= 0:
            guard["state"] = "alerted"
            guard["timer"] = 2
            if guard["room"] == player_room:
                print("煙が晴れ、侍が咳き込みながら周囲を警戒し始めた！")
        return alert

    # 2. 警戒（alerted）状態：その場に留まって周囲を探る
    if guard["state"] == "alerted":
        guard["timer"] -= 1
        if guard["room"] == player_room:
            alert += 1
            print(f"！ 警戒中の侍と鉢合わせた！（警戒度 +1 -> {alert}/{MAX_ALERT}）")
        if guard["timer"] <= 0:
            guard["state"] = "patrol"
            if guard["room"] == player_room:
                print("侍は「気のせいか……」と呟き、巡回に戻った。")
        return alert

    # 3. 通常巡回（patrol）状態：ルートに沿って1部屋移動
    if guard["state"] == "patrol":
        prev_room = guard["room"]
        guard["route_idx"] = (guard["route_idx"] + 1) % len(guard["route"])
        next_room = guard["route"][guard["route_idx"]]
        guard["room"] = next_room

        if next_room == player_room:
            print("！ 隣の部屋から見張りの侍が巡回してきた！")
            alert += 1
            guard["state"] = "alerted"
            guard["timer"] = 2
            print(f"「何者だ！」姿を見られ、侍が警戒態勢に入った！（警戒度 +1 -> {alert}/{MAX_ALERT}）")
        elif prev_room == player_room:
            print("見張りの侍は別の部屋へ巡回していった。")

    return alert


def main():
    current_room = "garden"
    inventory = []
    alert = 0
    bamboo_active = False  # 水遁の術（息継ぎ）が有効か

    # 見張りの状態管理辞書
    guard = {
        "room": "hall",
        "state": "patrol",  # "patrol"（巡回）, "alerted"（警戒・追跡）, "blinded"（煙で無力化）
        "timer": 0,
        "route": ["hall", "study", "hall", "corridor"],
        "route_idx": 0,
    }

    print("=== 忍びの潜入：極秘の巻物を奪え（巡回・水遁編） ===")
    print("任務：『極秘の巻物』を奪い、裏庭から生還せよ。見張りは屋敷内を巡回している。")
    show_help()
    describe_room(current_room, guard, alert)

    while True:
        if alert >= MAX_ALERT:
            print("\n『カン！カン！カン！』屋敷中に半鐘が鳴り響いた！")
            print("大勢の侍に取り囲まれ、逃げ場を失った……。")
            print("=== MISSION FAILED ===")
            break

        try:
            raw = input(f"\n[警戒:{alert}/{MAX_ALERT} | 侍:{guard['state']}] > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n闇に紛れて撤退した。")
            break

        if not raw:
            continue

        parts = raw.split()
        cmd = parts[0]
        arg = parts[1] if len(parts) > 1 else ""
        turn_passed = False  # この行動で1ターン経過するか

        if cmd in ("quit", "exit"):
            print("任務を放棄し、闇夜へ消えた。")
            break

        elif cmd == "help":
            show_help()

        elif cmd == "look":
            describe_room(current_room, guard, alert)

        elif cmd in ("inv", "inventory"):
            if inventory:
                print("持ち物: " + ", ".join(item_names[i] for i in inventory))
            else:
                print("持ち物は何もない。")

        elif cmd == "wait":
            print("物陰に身を潜め、気配を消して様子を窺った……。")
            turn_passed = True

        # 移動（通常 / 忍び足）
        elif cmd in ("go", "sneak") or cmd in dir_map or cmd in dir_map.values():
            is_sneak = (cmd == "sneak")
            direction = arg if cmd in ("go", "sneak") else cmd
            direction = dir_map.get(direction, direction)

            if direction not in rooms[current_room]["exits"]:
                print("そちらには進めない。")
                continue

            next_room = rooms[current_room]["exits"][direction]

            # 1. 水没通路の判定（竹筒による水遁の術が必要）
            if next_room == "deep_water" and not bamboo_active:
                print("水路の先は天井まで水没している！息継ぎ用の道具（竹筒など）を使わなければ溺れてしまう。")
                continue

            # 2. 鶯張りの廊下の判定
            if current_room == "corridor" and direction == "north" and not is_sneak:
                print("『キュッ、キュッ……』鶯張りの床が鳴り響いた！")
                alert += 1
                print(f"！ 物音を聞きつけ、見張りが大広間へ急行する！（警戒度 +1 -> {alert}/{MAX_ALERT}）")
                guard["room"] = "hall"
                guard["state"] = "alerted"
                guard["timer"] = 2

            # 3. 茶室の落とし穴判定
            if next_room == "tea_room" and not is_sneak:
                print("茶室に踏み込んだ瞬間、足元の畳がパカッと開いた！『落とし穴』だ！")
                alert += 1
                print(f"！ 落下音が屋敷に響いた！（警戒度 +1 -> {alert}/{MAX_ALERT}）")
                current_room = "pit"
                turn_passed = True
            else:
                if is_sneak:
                    print("気配を殺し、足元を確かめながら移動した……。")
                current_room = next_room
                turn_passed = True

            # 移動先に巡回中の侍がいた場合（忍び足なら回避可能）
            if guard["room"] == current_room and guard["state"] != "blinded":
                if is_sneak:
                    print("物陰に素早く滑り込み、見張りの視線をやり過ごした！")
                else:
                    alert += 1
                    guard["state"] = "alerted"
                    guard["timer"] = 2
                    print(f"！ 見張りの侍と正面から鉢合わせた！（警戒度 +1 -> {alert}/{MAX_ALERT}）")

            if alert < MAX_ALERT:
                describe_room(current_room, guard, alert)

        # からくり探し
        elif cmd == "search":
            turn_passed = True
            if current_room == "tea_room" and not rooms["tea_room"]["secret_open"]:
                print("掛け軸の裏を押すと、壁がくるりと回転した！『どんでん返し』だ。北の隠し蔵へ道が開いた。")
                rooms["tea_room"]["secret_open"] = True
                rooms["tea_room"]["exits"]["north"] = "vault"
                rooms["vault"]["exits"]["south"] = "tea_room"
            elif current_room == "underground" and not rooms["underground"]["secret_open"]:
                print("頭上の脆い石組みを外すと、真上の『隠し蔵』へ通じる抜け穴（up）が見つかった！")
                rooms["underground"]["secret_open"] = True
                rooms["underground"]["exits"]["up"] = "vault"
                rooms["vault"]["exits"]["down"] = "underground"
            else:
                print("床板や壁を慎重に探ったが、怪しいからくりは見当たらない。")

        # 拾う
        elif cmd == "take":
            if arg in rooms[current_room]["items"]:
                rooms[current_room]["items"].remove(arg)
                inventory.append(arg)
                print(f"{item_names[arg]} を懐に収めた。")
                turn_passed = True
            else:
                print(f"ここに '{arg}' はない。")

        # 投げる（見張りを指定の部屋へ誘い出す）
        elif cmd == "throw":
            if arg not in inventory:
                print(f"'{arg}' は持っていない。")
            elif arg == "stone":
                inventory.remove("stone")
                # 隣接する部屋へ小石を投げて見張りを引き寄せる
                adjacent = list(rooms[current_room]["exits"].values())
                if guard["room"] in adjacent or guard["room"] == current_room:
                    guard["room"] = current_room
                    guard["state"] = "alerted"
                    guard["timer"] = 2
                    print("小石を物陰へ投げた。『カラン……』")
                    print("侍が音のした場所へ引き寄せられ、周囲を探り始めた！今のうちに別の部屋へ抜けろ！")
                else:
                    print("小石を投げたが、近くに侍はおらず虚しく響いただけだった。")
                turn_passed = True
            else:
                print(f"{item_names[arg]} を投げても意味がなさそうだ。")

        # 忍具を使う
        elif cmd == "use":
            if arg not in inventory:
                print(f"'{arg}' は持っていない。")
            elif arg == "smoke":
                inventory.remove("smoke")
                print("煙玉を叩きつけた！『ボンッ！』白煙が周囲を包み込む。")
                if guard["room"] == current_room:
                    guard["state"] = "blinded"
                    guard["timer"] = 3
                    print("侍は白煙に巻かれ、3ターンの間視界を失った！")
                if alert > 0:
                    alert -= 1
                    print(f"煙に紛れて気配を断った。（警戒度 -1 -> {alert}/{MAX_ALERT}）")
                turn_passed = True
            elif arg == "bamboo":
                bamboo_active = True
                print("竹筒を口にくわえた。これで水没した通路でも息継ぎができる（水遁の術）！")
            elif arg == "key" and current_room in ("attic_inner", "tea_room", "underground"):
                print("蔵の鍵を構えたが、ここは扉ではないようだ。隠し蔵はからくりか天井から侵入できる。")
            else:
                print("ここでは使う必要がないようだ。")

        # 脱出（クリア判定）
        elif cmd == "escape":
            if current_room != "garden":
                print("ここからは外へ出られない。裏庭へ戻れ。")
            elif "scroll" in inventory:
                print("\n極秘の巻物を懐に、裏庭の塀を軽々と飛び越えた。")
                print(f"最終警戒度: {alert}/{MAX_ALERT} ……見事、任務完了！")
                print("=== MISSION COMPLETE ===")
                break
            else:
                print("まだ『極秘の巻物』を手に入れていない。手ぶらでは戻れぬ。")

        else:
            print("その所作は分からぬ。'help' で心得を確認せよ。")

        # ターン経過による見張りの状態遷移と移動
        if turn_passed and alert < MAX_ALERT:
            alert = update_guard(guard, current_room, alert)


if __name__ == "__main__":
    main()
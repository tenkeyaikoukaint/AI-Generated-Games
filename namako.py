import sys

class Game:
    def __init__(self):
        self.current_room = "beach"
        self.inventory = []
        self.turns = 0
        self.max_turns = 40  # 干潮が極まるまでの制限ターン
        self.flags = {
            "shrine_unlocked": False,
            "gate_open": False,
            "hermit_traded": False,
            "cave_lit": False,
            "game_over": False,
            "victory": False,
        }
        self.setup_world()

    def setup_world(self):
        self.rooms = {
            "beach": {
                "name": "静かな砂浜 (Quiet Beach)",
                "desc": (
                    "潮の引いた入江の砂浜。波打ち際には海藻が打ち上げられている。\n"
                    "北には古い桟橋、東には潮だまり、西には海神の祠が見える。"
                ),
                "exits": {"north": "pier", "east": "tide_pool", "west": "shrine"},
                "items": ["bottle"],
                "npcs": [],
            },
            "tide_pool": {
                "name": "きらめく潮だまり (Sparkling Tide Pool)",
                "desc": (
                    "岩場に囲まれた小さな潮だまり。色とりどりのイソギンチャクが揺れている。\n"
                    "岩陰で大きなヤドカリの商人 [hermit] が店を開いているようだ。\n"
                    "西は砂浜、北は深い昆布の森へと続いている。"
                ),
                "exits": {"west": "beach", "north": "kelp_forest"},
                "items": ["seaweed"],
                "npcs": ["hermit"],
            },
            "kelp_forest": {
                "name": "ゆらめく昆布の森 (Kelp Forest)",
                "desc": (
                    "背の高い昆布が鬱蒼と茂る浅瀬。水面から差し込む光が神秘的だ。\n"
                    "昆布の隙間で、小さな光るクラゲ [jellyfish] がふわりと漂っている。\n"
                    "足元の砂地には何か白いものが埋まっているようだ。\n"
                    "南に戻ると潮だまりがある。"
                ),
                "exits": {"south": "tide_pool"},
                "items": ["pearl", "jellyfish"],
                "npcs": [],
            },
            "pier": {
                "name": "古い桟橋 (Old Pier)",
                "desc": (
                    "潮風で白く朽ちかけた木造の桟橋。波の音が足元から響く。\n"
                    "桟橋の端では、老いた釣り人 [angler] がのんびりと海を眺めている。\n"
                    "北の海上には立派な門が見え、南は砂浜へ戻る道だ。"
                ),
                "exits": {"south": "beach", "north": "palace_gate"},
                "items": [],
                "npcs": ["angler"],
            },
            "shrine": {
                "name": "海神の祠 (Sea God's Shrine)",
                "desc": (
                    "苔むした石造りの小さな祠。中央に古い石碑 [monument] が立っている。\n"
                    "祠の奥（北）には、重厚な鉄格子のある洞窟の入り口がある。\n"
                    "東へ戻ると砂浜だ。"
                ),
                "exits": {"east": "beach", "north": "cove_cave"},
                "items": [],
                "npcs": [],
            },
            "cove_cave": {
                "name": "入江の洞窟 (Cove Cave)",
                "desc": (
                    "波の浸食によって作られた深い洞窟。ひんやりとした潮風が吹いている。\n"
                    "奥の祭壇で、青白く輝く雫が静かに光を放っている。\n"
                    "南へ戻ると海神の祠がある。"
                ),
                "exits": {"south": "shrine"},
                "items": ["tide_drop", "dried_crab"],
                "npcs": [],
            },
            "palace_gate": {
                "name": "なまこ御殿の門 (Palace Gate)",
                "desc": (
                    "珊瑚と貝殻で飾られた美しい門。ここが入江の国の中心への入り口だ。\n"
                    "門の前には、腕を組んだ厳つい門番のタコ [octopus] が立ちはだかっている。\n"
                    "北は御殿の玉座、南は古い桟橋へと続いている。"
                ),
                "exits": {"south": "pier", "north": "palace"},
                "items": [],
                "npcs": ["octopus"],
            },
            "palace": {
                "name": "なまこ姫の玉座 (Throne of Princess Namako)",
                "desc": (
                    "真珠貝の玉座が置かれた広間。しかし今は水が干上がりつつある。\n"
                    "玉座の上で、入江の国の象徴である「なまこ姫」 [princess] が\n"
                    "少しシワシワになってぐったりとしている……！\n"
                    "南へ戻ると御殿の門だ。"
                ),
                "exits": {"south": "palace_gate"},
                "items": [],
                "npcs": ["princess"],
            },
        }

        self.items_info = {
            "bottle": {
                "name": "空き瓶 [bottle]",
                "desc": "コルク栓のついた透明なガラス瓶。中に何か小さな生き物や液体を入れられそうだ。",
                "takeable": True,
            },
            "seaweed": {
                "name": "ぬめりのある海藻 [seaweed]",
                "desc": "入江で採れた新鮮な海藻。ちょっとしょっぱい。",
                "takeable": True,
            },
            "pearl": {
                "name": "輝く真珠 [pearl]",
                "desc": "昆布の森の砂地で見つけた、見事な光沢を放つ大粒の真珠。",
                "takeable": True,
            },
            "jellyfish": {
                "name": "光るクラゲ [jellyfish]",
                "desc": "ぼんやりと青白く発光する小さなクラゲ。素手で持つのは難しそうだが、瓶があれば入れられそうだ。",
                "takeable": False,
            },
            "glowing_jar": {
                "name": "光るクラゲの瓶 [glowing_jar]",
                "desc": "空き瓶の中でクラゲが元気に光っている。ランタン代わりに暗い場所を照らせそうだ。",
                "takeable": True,
            },
            "rusty_key": {
                "name": "錆びた鍵 [rusty_key]",
                "desc": "海風に晒されて赤く錆びた重い鉄の鍵。古い錠前を開けられそうだ。",
                "takeable": True,
            },
            "tide_drop": {
                "name": "満潮の雫 [tide_drop]",
                "desc": "海の生命力が凝縮された伝説の雫。これがあれば、乾きかけたなまこ姫を救えるはずだ！",
                "takeable": True,
            },
            "dried_crab": {
                "name": "秘伝の干しガニ [dried_crab]",
                "desc": "洞窟の隅に置かれていた高級な干しガニ。香ばしい匂いがして、タコが大好物らしい。",
                "takeable": True,
            },
        }

    def print_intro(self):
        print("=" * 60)
        print("        入江の国のなまこ姫 (Princess Namako)")
        print("=" * 60)
        print(
            "穏やかな『入江の国』に、未曾有の危機が訪れていた。\n"
            "奇妙な大干潮によって海水が引き、国の象徴である『なまこ姫』が\n"
            "このままでは『干しなまこ』になってしまうのだ！\n\n"
            "あなたは入江の番人。伝説の『満潮の雫』を探し出し、\n"
            "潮が完全に引ききる前（40ターン以内）に姫を救い出さねばならない。\n"
        )
        print("【操作方法】英語でコマンドを入力してください (例: north, look, take bottle)")
        print("困ったら 'help' と入力するとコマンド一覧が表示されます。\n")

    def print_help(self):
        print("\n--- コマンド一覧 (English Commands) ---")
        print("  n / s / e / w (または go north 等) : 移動する")
        print("  look (l)                           : 周囲を見渡す")
        print("  examine <対象> (x <対象>)          : アイテムやオブジェクトを詳しく調べる")
        print("  take <アイテム> (get <アイテム>)   : アイテムを拾う")
        print("  inventory (i)                      : 持ち物を確認する")
        print("  talk <相手>                        : キャラクターと話す")
        print("  use <アイテム>                     : アイテムを使う")
        print("  use <アイテム> on <対象>           : アイテムを対象に使う")
        print("  give <アイテム> to <相手>          : アイテムを相手に渡す")
        print("  help                               : このヘルプを表示")
        print("  quit                               : ゲームを終了する")
        print("---------------------------------------\n")

    def look(self):
        room = self.rooms[self.current_room]
        print(f"\n【{room['name']}】 (残りターン: {self.max_turns - self.turns})")

        # 洞窟が暗い場合の特殊描写
        if self.current_room == "cove_cave" and not self.flags["cave_lit"]:
            if "glowing_jar" in self.inventory:
                print("真っ暗な洞窟だが、持っている [glowing_jar] が青白く周囲を照らし出した！")
                self.flags["cave_lit"] = True
            else:
                print("洞窟の中は漆黒の闇に包まれている。明かりがないと何も見えないし、奥へも進めない。")
                print("南 (south) へ戻ることしかできなさそうだ。")
                return

        print(room["desc"])

        if room["items"]:
            item_names = [self.items_info[i]["name"] for i in room["items"]]
            print("落ちているもの: " + "、".join(item_names))

        exits_str = ", ".join(room["exits"].keys())
        print(f"出口: {exits_str}")

    def move(self, direction):
        dir_map = {"n": "north", "s": "south", "e": "east", "w": "west"}
        direction = dir_map.get(direction, direction)

        room = self.rooms[self.current_room]
        if direction not in room["exits"]:
            print("その方向には進めないようだ。")
            return

        next_room = room["exits"][direction]

        # 祠から洞窟への鍵チェック
        if self.current_room == "shrine" and next_room == "cove_cave":
            if not self.flags["shrine_unlocked"]:
                print("洞窟の入り口は錆びた鉄格子で固く閉ざされている。鍵が必要だ。")
                return

        # 門から玉座への門番チェック
        if self.current_room == "palace_gate" and next_room == "palace":
            if not self.flags["gate_open"]:
                print("門番のタコ [octopus] が8本の足で通せんぼした！")
                print("タコ「おい待て！今は姫様がご療養中だ。怪しい奴は通せん！……腹減ったなぁ」")
                return

        self.current_room = next_room
        self.turns += 1
        self.look()

    def take(self, item_id):
        if self.current_room == "cove_cave" and not self.flags["cave_lit"]:
            print("暗すぎて何も探せない！")
            return

        room = self.rooms[self.current_room]
        if item_id not in room["items"]:
            print(f"ここには '{item_id}' は見当たらない。")
            return

        if not self.items_info[item_id]["takeable"]:
            if item_id == "jellyfish":
                print("光るクラゲはぷるぷるしていて素手では掴めない。何か入れ物を使えないだろうか？")
            else:
                print("それは持ち運べないようだ。")
            return

        room["items"].remove(item_id)
        self.inventory.append(item_id)
        print(f"{self.items_info[item_id]['name']} を手に入れた！")
        self.turns += 1

    def show_inventory(self):
        if not self.inventory:
            print("持ち物は何もない。")
        else:
            print("【持ち物】")
            for item_id in self.inventory:
                print(f"  - {self.items_info[item_id]['name']}")

    def examine(self, target):
        if target in self.inventory or target in self.rooms[self.current_room]["items"]:
            print(self.items_info[target]["desc"])
        elif target == "monument" and self.current_room == "shrine":
            print(
                "古い石碑にはこう刻まれている：\n"
                "『入江が渇くとき、闇の洞窟に眠る「満潮の雫」を姫に捧げよ。\n"
                "  闇を払うは昆布の森の蒼き光。扉を開くは商人の持つ古き鉄なり。』"
            )
        elif target in self.rooms[self.current_room]["npcs"]:
            self.talk(target)
        else:
            print(f"'{target}' というものはここに見当たらない。")

    def talk(self, npc):
        room = self.rooms[self.current_room]
        if npc not in room["npcs"]:
            print(f"ここには '{npc}' はいないようだ。")
            return

        if npc == "hermit":
            if not self.flags["hermit_traded"]:
                print(
                    "ヤドカリの商人「へい、いらっしゃい！\n"
                    "  あんた、海神の祠の鍵 [rusty_key] を探してるのかい？\n"
                    "  あいにくタダじゃ渡せねぇな。昆布の森あたりにあるって噂の『真珠』[pearl] と交換なら考えてやるよ！」"
                )
            else:
                print("ヤドカリの商人「いい真珠をありがとうよ！姫様を頼んだぜ！」")

        elif npc == "angler":
            print(
                "老いた釣り人「やあ、番人さん。大変な干潮じゃな。\n"
                "  御殿の門番のタコは頑固者だが、洞窟にある『干しガニ』には目がないんじゃ。\n"
                "  それと、洞窟は真っ暗だから明かりを忘れんようにな。」"
            )

        elif npc == "octopus":
            if not self.flags["gate_open"]:
                print(
                    "門番のタコ「ここはなまこ御殿だ。姫様が干からびそうで俺も気が気じゃないんだ。\n"
                    "  ……それにしても、見張り番は腹が減るな。旨い『干しガニ』でも食いたいもんだ……」"
                )
            else:
                print("門番のタコ「むしゃむしゃ……うまい！さあ、早く姫様のところへ行ってくれ！」")

        elif npc == "princess":
            print(
                "なまこ姫「うぅ……番人さん……体が、カサカサしてきましたわ……。\n"
                "  このままでは、高級食材の干しなまこになってしまいます……。\n"
                "  お願い、『満潮の雫』 [tide_drop] を……わたくしに……」"
            )

    def use_item(self, item_id, target=None):
        if item_id not in self.inventory:
            print(f"'{item_id}' は持っていない。")
            return

        # 空き瓶をクラゲに使う -> 光るクラゲの瓶
        if item_id == "bottle" and (target == "jellyfish" or (target is None and self.current_room == "kelp_forest")):
            if "jellyfish" in self.rooms[self.current_room]["items"]:
                self.inventory.remove("bottle")
                self.rooms[self.current_room]["items"].remove("jellyfish")
                self.inventory.append("glowing_jar")
                print("空き瓶をそっと水中に沈め、光るクラゲを海水ごとすくい入れた！")
                print("光るクラゲの瓶 [glowing_jar] を手に入れた！")
                self.turns += 1
                return

        # 錆びた鍵を祠で使う
        if item_id == "rusty_key" and self.current_room == "shrine":
            if not self.flags["shrine_unlocked"]:
                self.flags["shrine_unlocked"] = True
                self.inventory.remove("rusty_key")
                print("ギギギ……と重い音を立てて、洞窟の鉄格子が開いた！これで北 (north) へ進める。")
                self.turns += 1
                return

        # 光る瓶を洞窟で使う
        if item_id == "glowing_jar" and self.current_room == "cove_cave":
            if not self.flags["cave_lit"]:
                self.flags["cave_lit"] = True
                print("光るクラゲの瓶を掲げると、洞窟の奥まで明るく照らし出された！")
                self.look()
                return
            else:
                print("洞窟はすでに明るく照らされている。")
                return

        # 満潮の雫を姫に使う -> クリア！
        if item_id == "tide_drop" and self.current_room == "palace":
            self.trigger_victory()
            return

        # 海藻を姫に使う（お遊び要素）
        if item_id == "seaweed" and self.current_room == "palace":
            print("なまこ姫「わたくしに海藻を巻いてどうするんですの！？ お寿司ではありませんわ！」")
            return

        print("ここではうまく使えないようだ。")

    def give_item(self, item_id, npc):
        if item_id not in self.inventory:
            print(f"'{item_id}' は持っていない。")
            return

        if npc not in self.rooms[self.current_room]["npcs"]:
            print(f"ここには '{npc}' はいないようだ。")
            return

        # ヤドカリに真珠を渡す
        if item_id == "pearl" and npc == "hermit":
            self.inventory.remove("pearl")
            self.inventory.append("rusty_key")
            self.flags["hermit_traded"] = True
            print("ヤドカリの商人「おおっ、こいつは極上の真珠だ！約束通り、こいつを譲ってやるよ！」")
            print("錆びた鍵 [rusty_key] を手に入れた！")
            self.turns += 1
            return

        # タコに干しガニを渡す
        if item_id == "dried_crab" and npc == "octopus":
            self.inventory.remove("dried_crab")
            self.flags["gate_open"] = True
            print("門番のタコ「おぉっ！！これは秘伝の干しガニじゃないか！」")
            print("タコは8本の足を器用に使って干しガニを食べ始めた。門の道が開いたぞ！(north)")
            self.turns += 1
            return

        # 姫に満潮の雫を渡す -> クリア！
        if item_id == "tide_drop" and npc == "princess":
            self.trigger_victory()
            return

        print(f"{npc} はそれには興味がないようだ。")

    def trigger_victory(self):
        print("\n" + "=" * 60)
        print("あなたは『満潮の雫』をなまこ姫の頭上にそっと垂らした！")
        print("まばゆい青い光が御殿を満たし、ザザァァァ……と心地よい満潮の波音が響き渡る！")
        print("\nなまこ姫「まぁ……！ 体がぷるぷるに戻りましたわ！！」")
        print("姫は元のツヤツヤで瑞々しい姿を取り戻し、入江の国に豊かな海水が戻ってきた。")
        print(f"\n【GAME CLEAR!】 クリアターン数: {self.turns} / {self.max_turns}")
        print("入江の国の平和は守られた。おめでとうございます！")
        print("=" * 60)
        self.flags["victory"] = True
        self.flags["game_over"] = True

    def trigger_game_over(self):
        print("\n" + "=" * 60)
        print("潮が完全に引ききってしまった……。")
        print("遠くの御殿から、なまこ姫がカピカピになる悲鳴が聞こえた気がする。")
        print("\n【GAME OVER - 干しなまこエンド】")
        print("もう一度挑戦して、姫を救い出そう！")
        print("=" * 60)
        self.flags["game_over"] = True

    def parse_command(self, raw_input):
        tokens = raw_input.strip().lower().split()
        if not tokens:
            return

        cmd = tokens[0]

        if cmd in ("quit", "exit"):
            print("ゲームを終了します。また入江の国でお会いしましょう！")
            self.flags["game_over"] = True
        elif cmd == "help":
            self.print_help()
        elif cmd in ("look", "l"):
            self.look()
        elif cmd in ("inventory", "i"):
            self.show_inventory()
        elif cmd in ("n", "s", "e", "w", "north", "south", "east", "west"):
            self.move(cmd)
        elif cmd == "go" and len(tokens) >= 2:
            self.move(tokens[1])
        elif cmd in ("take", "get") and len(tokens) >= 2:
            self.take(tokens[1])
        elif cmd in ("examine", "x") and len(tokens) >= 2:
            self.examine(tokens[1])
        elif cmd == "talk":
            if len(tokens) >= 2:
                # "talk to hermit" のような入力にも対応
                target = tokens[2] if tokens[1] == "to" and len(tokens) >= 3 else tokens[1]
                self.talk(target)
            else:
                npcs = self.rooms[self.current_room]["npcs"]
                if len(npcs) == 1:
                    self.talk(npcs[0])
                else:
                    print("誰と話しますか？ (例: talk hermit)")
        elif cmd == "use" and len(tokens) >= 2:
            if "on" in tokens:
                on_idx = tokens.index("on")
                if on_idx + 1 < len(tokens):
                    self.use_item(tokens[1], tokens[on_idx + 1])
                else:
                    print("何に対して使いますか？")
            else:
                self.use_item(tokens[1])
        elif cmd == "give" and len(tokens) >= 2:
            if "to" in tokens:
                to_idx = tokens.index("to")
                if to_idx + 1 < len(tokens):
                    self.give_item(tokens[1], tokens[to_idx + 1])
                else:
                    print("誰に渡しますか？")
            else:
                print("誰に渡しますか？ (例: give pearl to hermit)")
        else:
            print("そのコマンドは理解できませんでした。'help' でコマンド一覧を確認してください。")

    def run(self):
        self.print_intro()
        self.look()

        while not self.flags["game_over"]:
            if self.turns >= self.max_turns:
                self.trigger_game_over()
                break

            try:
                user_input = input("\n> ")
            except (EOFError, KeyboardInterrupt):
                print("\nゲームを終了します。")
                break

            self.parse_command(user_input)


if __name__ == "__main__":
    game = Game()
    game.run()
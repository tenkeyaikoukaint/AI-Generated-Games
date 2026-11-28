import random
import sys
import pygame

# ==========================================
# 定数・設定
# ==========================================
TILE_SIZE = 32
MAP_COLS = 20
MAP_ROWS = 15
MAP_W = MAP_COLS * TILE_SIZE  # 640
MAP_H = MAP_ROWS * TILE_SIZE  # 480
SIDE_W = 240
LOG_H = 120
SCREEN_W = MAP_W + SIDE_W     # 880
SCREEN_H = MAP_H + LOG_H      # 600
FPS = 60

# 色定義
BLACK = (18, 18, 24)
WHITE = (240, 240, 245)
GRAY = (120, 125, 135)
DARK_UI = (26, 30, 44)
BORDER_UI = (210, 215, 230)
YELLOW = (245, 210, 70)
RED = (230, 75, 75)
GREEN = (75, 200, 100)
BLUE = (80, 150, 245)
CYAN = (90, 220, 230)

# タイル種別
T_TOWN = "."      # 街の地面
T_WALL = "#"      # 壁・柵
T_INN = "I"       # 宿屋
T_WEP = "W"       # 武器屋
T_ARM = "A"       # 防具屋
T_ITM = "S"       # 道具屋
T_ROAD = "="      # 道
T_PLAIN = ","     # 平原
T_FOREST = "f"    # 森
T_TREE = "T"      # 深い木（通行不可）
T_WATER = "~"     # 水（通行不可）
T_BOSS = "B"      # ボス

# 1画面マップ (20x15)
WORLD_MAP = [
    "######,,,,,ffffTTTTT",
    "#I..W#,,,,,ffTfffBTT",
    "#....=,,,,,fffTffffT",
    "#A..S#==,,,ffffTTffT",
    "######,=,,,ffTfffffT",
    ",,,,,,,=,,,,fffffffT",
    ",~~,,,,=====fffffffT",
    ",~~,,,,,,,,=ffTffffT",
    ",,,,,,,,,,,=fffffffT",
    ",,,,~~,,,,,=ffTTfffT",
    ",,,,~~,,,,,,fffffffT",
    ",,,,,,,,,,,,ffTffffT",
    ",,,,,,,~~,,,fffffffT",
    ",,,,,,,~~,,,ffTffffT",
    ",,,,,,,,,,,,TTTTTTTT",
]

# ==========================================
# データ定義（武器・防具・アイテム・敵）
# ==========================================
WEAPONS = [
    {"name": "すで", "atk": 0, "price": 0},
    {"name": "ひのきのぼう", "atk": 4, "price": 30},
    {"name": "どうのつるぎ", "atk": 9, "price": 90},
    {"name": "はがねのつるぎ", "atk": 16, "price": 220},
    {"name": "でんせつのけん", "atk": 28, "price": 520},
]

ARMORS = [
    {"name": "ふだんぎ", "def": 0, "price": 0},
    {"name": "ぬののふく", "def": 3, "price": 25},
    {"name": "かわのよろい", "def": 7, "price": 80},
    {"name": "てつのよろい", "def": 14, "price": 200},
    {"name": "りゅうのよろい", "def": 24, "price": 480},
]

ITEMS = [
    {"name": "やくそう", "type": "hp", "power": 35, "price": 15, "desc": "HPを35かいふく"},
    {"name": "じょうやくそう", "type": "hp", "power": 90, "price": 45, "desc": "HPを90かいふく"},
    {"name": "まほうのせいすい", "type": "mp", "power": 18, "price": 30, "desc": "MPを18かいふく"},
]

SPELLS = [
    {"name": "ファイア", "mp": 5, "type": "dmg", "power": 22, "desc": "てきに ほのおダメージ"},
    {"name": "ヒール", "mp": 4, "type": "heal", "power": 40, "desc": "HPを かいふく"},
]

ENEMIES_PLAIN = [
    {"name": "スライム", "hp": 22, "atk": 7, "def": 2, "exp": 8, "gold": 12, "color": (70, 160, 240), "shape": "slime"},
    {"name": "ゴブリン", "hp": 34, "atk": 10, "def": 3, "exp": 14, "gold": 20, "color": (120, 190, 80), "shape": "goblin"},
    {"name": "のらオオカミ", "hp": 42, "atk": 13, "def": 4, "exp": 19, "gold": 28, "color": (175, 165, 150), "shape": "wolf"},
]

ENEMIES_FOREST = [
    {"name": "オーク", "hp": 65, "atk": 19, "def": 7, "exp": 32, "gold": 48, "color": (100, 150, 75), "shape": "orc"},
    {"name": "ダークエルフ", "hp": 58, "atk": 23, "def": 6, "exp": 38, "gold": 60, "color": (155, 90, 200), "shape": "elf"},
    {"name": "トレント", "hp": 85, "atk": 21, "def": 11, "exp": 46, "gold": 72, "color": (120, 85, 50), "shape": "treant"},
]

BOSS_ENEMY = {
    "name": "森の守護竜", "hp": 220, "atk": 36, "def": 16,
    "exp": 200, "gold": 500, "color": (210, 55, 65), "shape": "dragon", "boss": True
}


def get_japanese_font(size):
    """OSに応じた日本語フォントを自動検出"""
    candidates = [
        "meiryo", "yugothic", "msgothic",
        "hiraginosans", "hiraginokakugothicpron",
        "notosanscjkjp", "ipagothic", "takao"
    ]
    for name in candidates:
        path = pygame.font.match_font(name)
        if path:
            return pygame.font.Font(path, size)
    return pygame.font.SysFont(None, size)


# ==========================================
# プレイヤークラス
# ==========================================
class Player:
    def __init__(self):
        self.x = 2
        self.y = 2
        self.lv = 1
        self.exp = 0
        self.next_exp = 20
        self.max_hp = 45
        self.hp = 45
        self.max_mp = 15
        self.mp = 15
        self.base_atk = 7
        self.base_def = 3
        self.gold = 50
        self.weapon = WEAPONS[0]
        self.armor = ARMORS[0]
        self.owned_weapons = [WEAPONS[0]]
        self.owned_armors = [ARMORS[0]]
        self.inventory = {"やくそう": 2}
        self.boss_defeated = False

    @property
    def atk(self):
        return self.base_atk + self.weapon["atk"]

    @property
    def defense(self):
        return self.base_def + self.armor["def"]

    def add_item(self, name, count=1):
        self.inventory[name] = self.inventory.get(name, 0) + count

    def use_item(self, name):
        if self.inventory.get(name, 0) <= 0:
            return None
        item_data = next(i for i in ITEMS if i["name"] == name)
        self.inventory[name] -= 1
        if self.inventory[name] <= 0:
            del self.inventory[name]
        if item_data["type"] == "hp":
            healed = min(self.max_hp - self.hp, item_data["power"])
            self.hp += healed
            return f"{name}をつかった！ HPが{healed}かいふくした。"
        else:
            healed = min(self.max_mp - self.mp, item_data["power"])
            self.mp += healed
            return f"{name}をつかった！ MPが{healed}かいふくした。"

    def gain_exp(self, amount):
        self.exp += amount
        msgs = []
        while self.exp >= self.next_exp:
            self.exp -= self.next_exp
            self.lv += 1
            self.next_exp = int(self.next_exp * 1.45) + 12
            hp_up = random.randint(8, 13)
            mp_up = random.randint(3, 5)
            atk_up = random.randint(2, 4)
            def_up = random.randint(1, 3)
            self.max_hp += hp_up
            self.max_mp += mp_up
            self.base_atk += atk_up
            self.base_def += def_up
            self.hp = self.max_hp
            self.mp = self.max_mp
            msgs.append(
                f"レベルアップ！ LV.{self.lv} (HP+{hp_up} MP+{mp_up} 攻撃+{atk_up} 防御+{def_up})"
            )
        return msgs


# ==========================================
# ゲーム本体
# ==========================================
class RPGGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        pygame.display.set_caption("1画面ミニRPG - 街・平原・森")
        self.clock = pygame.time.Clock()
        self.font_s = get_japanese_font(15)
        self.font_m = get_japanese_font(18)
        self.font_l = get_japanese_font(24)

        self.player = Player()
        self.logs = [
            "冒険のはじまりだ！ 矢印/WASDで移動、Iキーでメニュー。",
            "街で装備を整え、東の森の奥にいる「森の守護竜」を倒そう！"
        ]

        self.state = "FIELD"  # FIELD, BATTLE, SHOP, INN, MENU
        self.move_cooldown = 0

        # ショップ / メニュー用
        self.shop_type = None
        self.shop_cursor = 0
        self.menu_tab = 0     # 0:アイテム, 1:武器, 2:防具
        self.menu_cursor = 0

        # バトル用
        self.enemy = None
        self.battle_phase = "CMD"  # CMD, SUB_SPELL, SUB_ITEM, END
        self.battle_cursor = 0
        self.sub_cursor = 0
        self.battle_msg = ""

    def log(self, text):
        self.logs.append(text)
        if len(self.logs) > 5:
            self.logs.pop(0)

    def get_area_name(self, x, y):
        tile = WORLD_MAP[y][x]
        if tile in (T_TOWN, T_INN, T_WEP, T_ARM, T_ITM):
            return "はじまりの街"
        if tile in (T_FOREST, T_BOSS):
            return "深き森"
        return "みどりの平原"

    # ------------------------------------------
    # 入力処理
    # ------------------------------------------
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if self.state == "FIELD":
                    self.handle_field_key(event.key)
                elif self.state == "BATTLE":
                    self.handle_battle_key(event.key)
                elif self.state == "SHOP":
                    self.handle_shop_key(event.key)
                elif self.state == "INN":
                    self.handle_inn_key(event.key)
                elif self.state == "MENU":
                    self.handle_menu_key(event.key)

        # フィールド長押し移動
        if self.state == "FIELD":
            if self.move_cooldown > 0:
                self.move_cooldown -= 1
            else:
                keys = pygame.key.get_pressed()
                dx, dy = 0, 0
                if keys[pygame.K_UP] or keys[pygame.K_w]:
                    dy = -1
                elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                    dy = 1
                elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    dx = -1
                elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    dx = 1
                if dx != 0 or dy != 0:
                    self.try_move(dx, dy)
                    self.move_cooldown = 8
        return True

    def handle_field_key(self, key):
        if key in (pygame.K_i, pygame.K_e, pygame.K_TAB):
            self.state = "MENU"
            self.menu_tab = 0
            self.menu_cursor = 0

    def try_move(self, dx, dy):
        nx, ny = self.player.x + dx, self.player.y + dy
        if not (0 <= nx < MAP_COLS and 0 <= ny < MAP_ROWS):
            return
        tile = WORLD_MAP[ny][nx]
        if tile in (T_WALL, T_TREE, T_WATER):
            return

        self.player.x, self.player.y = nx, ny

        # 街の施設
        if tile == T_INN:
            self.state = "INN"
            return
        if tile == T_WEP:
            self.open_shop("WEAPON")
            return
        if tile == T_ARM:
            self.open_shop("ARMOR")
            return
        if tile == T_ITM:
            self.open_shop("ITEM")
            return

        # ボス
        if tile == T_BOSS:
            if not self.player.boss_defeated:
                self.start_battle(BOSS_ENEMY)
            else:
                self.log("森の守護竜の巣跡だ。静けさが戻っている。")
            return

        # ランダムエンカウント
        if tile == T_PLAIN and random.random() < 0.13:
            self.start_battle(random.choice(ENEMIES_PLAIN))
        elif tile == T_FOREST and random.random() < 0.18:
            self.start_battle(random.choice(ENEMIES_FOREST))

    # ------------------------------------------
    # 宿屋・ショップ・メニュー
    # ------------------------------------------
    def handle_inn_key(self, key):
        if key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_y):
            cost = 10
            if self.player.gold >= cost:
                self.player.gold -= cost
                self.player.hp = self.player.max_hp
                self.player.mp = self.player.max_mp
                self.log("宿屋でぐっすり眠った！ HP・MPが全回復した。")
            else:
                self.log("ゴールドが足りない！(10G必要)")
            self.state = "FIELD"
        elif key in (pygame.K_ESCAPE, pygame.K_n, pygame.K_x):
            self.state = "FIELD"

    def open_shop(self, shop_type):
        self.state = "SHOP"
        self.shop_type = shop_type
        self.shop_cursor = 0

    def get_shop_list(self):
        if self.shop_type == "WEAPON":
            return WEAPONS[1:]
        if self.shop_type == "ARMOR":
            return ARMORS[1:]
        return ITEMS

    def handle_shop_key(self, key):
        items = self.get_shop_list()
        if key in (pygame.K_UP, pygame.K_w):
            self.shop_cursor = (self.shop_cursor - 1) % len(items)
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.shop_cursor = (self.shop_cursor + 1) % len(items)
        elif key in (pygame.K_ESCAPE, pygame.K_x):
            self.state = "FIELD"
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            item = items[self.shop_cursor]
            if self.player.gold < item["price"]:
                self.log("ゴールドが足りない！")
                return
            if self.shop_type == "WEAPON":
                if item in self.player.owned_weapons:
                    self.log("その武器はすでに持っている！")
                    return
                self.player.gold -= item["price"]
                self.player.owned_weapons.append(item)
                self.player.weapon = item
                self.log(f"{item['name']}を買って装備した！(攻撃+{item['atk']})")
            elif self.shop_type == "ARMOR":
                if item in self.player.owned_armors:
                    self.log("その防具はすでに持っている！")
                    return
                self.player.gold -= item["price"]
                self.player.owned_armors.append(item)
                self.player.armor = item
                self.log(f"{item['name']}を買って装備した！(防御+{item['def']})")
            else:
                self.player.gold -= item["price"]
                self.player.add_item(item["name"])
                self.log(f"{item['name']}を1つ買った！")

    def handle_menu_key(self, key):
        if key in (pygame.K_ESCAPE, pygame.K_i, pygame.K_x):
            self.state = "FIELD"
            return
        if key in (pygame.K_LEFT, pygame.K_a):
            self.menu_tab = (self.menu_tab - 1) % 3
            self.menu_cursor = 0
        elif key in (pygame.K_RIGHT, pygame.K_d):
            self.menu_tab = (self.menu_tab + 1) % 3
            self.menu_cursor = 0

        entries = self.get_menu_entries()
        if not entries:
            return
        if key in (pygame.K_UP, pygame.K_w):
            self.menu_cursor = (self.menu_cursor - 1) % len(entries)
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.menu_cursor = (self.menu_cursor + 1) % len(entries)
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            selected = entries[self.menu_cursor]
            if self.menu_tab == 0:
                msg = self.player.use_item(selected)
                if msg:
                    self.log(msg)
                self.menu_cursor = max(0, min(self.menu_cursor, len(self.get_menu_entries()) - 1))
            elif self.menu_tab == 1:
                self.player.weapon = selected
                self.log(f"{selected['name']}を装備した！")
            elif self.menu_tab == 2:
                self.player.armor = selected
                self.log(f"{selected['name']}を装備した！")

    def get_menu_entries(self):
        if self.menu_tab == 0:
            return list(self.player.inventory.keys())
        if self.menu_tab == 1:
            return self.player.owned_weapons
        return self.player.owned_armors

    # ------------------------------------------
    # バトルシステム
    # ------------------------------------------
    def start_battle(self, template):
        self.enemy = dict(template)
        self.enemy["max_hp"] = self.enemy["hp"]
        self.state = "BATTLE"
        self.battle_phase = "CMD"
        self.battle_cursor = 0
        self.battle_msg = f"{self.enemy['name']}があらわれた！"
        self.log(self.battle_msg)

    def handle_battle_key(self, key):
        if self.battle_phase == "END":
            if key in (pygame.K_RETURN, pygame.K_SPACE):
                self.state = "FIELD"
            return

        if self.battle_phase == "CMD":
            if key in (pygame.K_UP, pygame.K_w):
                self.battle_cursor = (self.battle_cursor - 1) % 4
            elif key in (pygame.K_DOWN, pygame.K_s):
                self.battle_cursor = (self.battle_cursor + 1) % 4
            elif key in (pygame.K_RETURN, pygame.K_SPACE):
                if self.battle_cursor == 0:
                    self.battle_player_attack()
                elif self.battle_cursor == 1:
                    self.battle_phase = "SUB_SPELL"
                    self.sub_cursor = 0
                elif self.battle_cursor == 2:
                    if not self.player.inventory:
                        self.battle_msg = "使えるアイテムがない！"
                    else:
                        self.battle_phase = "SUB_ITEM"
                        self.sub_cursor = 0
                elif self.battle_cursor == 3:
                    self.battle_run()

        elif self.battle_phase == "SUB_SPELL":
            if key in (pygame.K_ESCAPE, pygame.K_x):
                self.battle_phase = "CMD"
            elif key in (pygame.K_UP, pygame.K_w):
                self.sub_cursor = (self.sub_cursor - 1) % len(SPELLS)
            elif key in (pygame.K_DOWN, pygame.K_s):
                self.sub_cursor = (self.sub_cursor + 1) % len(SPELLS)
            elif key in (pygame.K_RETURN, pygame.K_SPACE):
                self.battle_cast_spell(SPELLS[self.sub_cursor])

        elif self.battle_phase == "SUB_ITEM":
            inv_names = list(self.player.inventory.keys())
            if key in (pygame.K_ESCAPE, pygame.K_x) or not inv_names:
                self.battle_phase = "CMD"
            elif key in (pygame.K_UP, pygame.K_w):
                self.sub_cursor = (self.sub_cursor - 1) % len(inv_names)
            elif key in (pygame.K_DOWN, pygame.K_s):
                self.sub_cursor = (self.sub_cursor + 1) % len(inv_names)
            elif key in (pygame.K_RETURN, pygame.K_SPACE):
                msg = self.player.use_item(inv_names[self.sub_cursor])
                self.battle_phase = "CMD"
                self.battle_msg = msg
                self.log(msg)
                self.battle_enemy_turn()

    def battle_player_attack(self):
        base = max(1, self.player.atk - self.enemy["def"] // 2)
        crit = random.random() < 0.15
        dmg = int(base * (1.8 if crit else random.uniform(0.85, 1.15)))
        dmg = max(1, dmg)
        self.enemy["hp"] = max(0, self.enemy["hp"] - dmg)
        prefix = "かいしんのいちげき！ " if crit else ""
        self.battle_msg = f"{prefix}{self.enemy['name']}に {dmg} のダメージ！"
        self.log(self.battle_msg)
        if self.enemy["hp"] <= 0:
            self.battle_victory()
        else:
            self.battle_enemy_turn()

    def battle_cast_spell(self, spell):
        if self.player.mp < spell["mp"]:
            self.battle_msg = "MPが足りない！"
            self.battle_phase = "CMD"
            return
        self.player.mp -= spell["mp"]
        self.battle_phase = "CMD"
        if spell["type"] == "dmg":
            dmg = int((spell["power"] + self.player.lv * 3) * random.uniform(0.9, 1.15))
            self.enemy["hp"] = max(0, self.enemy["hp"] - dmg)
            self.battle_msg = f"{spell['name']}！ {self.enemy['name']}に {dmg} のダメージ！"
            self.log(self.battle_msg)
            if self.enemy["hp"] <= 0:
                self.battle_victory()
                return
        else:
            heal = min(self.player.max_hp - self.player.hp, spell["power"] + self.player.lv * 4)
            self.player.hp += heal
            self.battle_msg = f"{spell['name']}！ HPが {heal} かいふくした！"
            self.log(self.battle_msg)
        self.battle_enemy_turn()

    def battle_run(self):
        if self.enemy.get("boss"):
            self.battle_msg = "ボスからは逃げられない！"
            self.battle_enemy_turn()
            return
        if random.random() < 0.7:
            self.log("うまく逃げ切った！")
            self.state = "FIELD"
        else:
            self.battle_msg = "回り込まれて逃げられなかった！"
            self.battle_enemy_turn()

    def battle_enemy_turn(self):
        is_heavy = self.enemy.get("boss") and random.random() < 0.3
        atk_val = int(self.enemy["atk"] * (1.4 if is_heavy else 1.0))
        base = max(1, atk_val - self.player.defense // 2)
        dmg = max(1, int(base * random.uniform(0.85, 1.15)))
        self.player.hp = max(0, self.player.hp - dmg)
        move = "の もうれつなブレス！" if is_heavy else "の こうげき！"
        msg = f"{self.enemy['name']}{move} {dmg} のダメージを受けた。"
        self.battle_msg = msg
        self.log(msg)
        if self.player.hp <= 0:
            lost = self.player.gold // 2
            self.player.gold -= lost
            self.player.hp = self.player.max_hp
            self.player.mp = self.player.max_mp
            self.player.x, self.player.y = 2, 2
            self.battle_msg = f"ちからつきた… {lost}G失い、街で目が覚めた。(Enter)"
            self.log(self.battle_msg)
            self.battle_phase = "END"

    def battle_victory(self):
        exp = self.enemy["exp"]
        gold = self.enemy["gold"]
        self.player.gold += gold
        win_msg = f"{self.enemy['name']}をたおした！ EXP+{exp}, {gold}G獲得！(Enter)"
        self.log(win_msg)
        lv_msgs = self.player.gain_exp(exp)
        for m in lv_msgs:
            self.log(m)
        if self.enemy.get("boss"):
            self.player.boss_defeated = True
            win_msg = "おめでとう！ 森の守護竜を討伐し、世界に平和が戻った！(Enter)"
            self.log(win_msg)
        self.battle_msg = win_msg
        self.battle_phase = "END"

    # ------------------------------------------
    # 描画処理
    # ------------------------------------------
    def draw_box(self, rect, bg=DARK_UI, border=BORDER_UI):
        pygame.draw.rect(self.screen, bg, rect, border_radius=6)
        pygame.draw.rect(self.screen, border, rect, 2, border_radius=6)

    def draw_map(self):
        for y, row in enumerate(WORLD_MAP):
            for x, tile in enumerate(row):
                r = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if tile == T_TOWN:
                    pygame.draw.rect(self.screen, (150, 145, 130), r)
                elif tile == T_WALL:
                    pygame.draw.rect(self.screen, (90, 80, 75), r)
                    pygame.draw.rect(self.screen, (60, 50, 45), r, 2)
                elif tile == T_ROAD:
                    pygame.draw.rect(self.screen, (190, 170, 120), r)
                elif tile == T_PLAIN:
                    pygame.draw.rect(self.screen, (95, 175, 85), r)
                    if (x + y) % 3 == 0:
                        pygame.draw.circle(self.screen, (115, 195, 95), r.center, 3)
                elif tile == T_FOREST:
                    pygame.draw.rect(self.screen, (40, 110, 55), r)
                    pygame.draw.polygon(self.screen, (25, 80, 40), [
                        (r.centerx, r.top + 4), (r.left + 6, r.bottom - 6), (r.right - 6, r.bottom - 6)
                    ])
                elif tile == T_TREE:
                    pygame.draw.rect(self.screen, (25, 70, 35), r)
                    pygame.draw.circle(self.screen, (15, 50, 25), r.center, 12)
                elif tile == T_WATER:
                    pygame.draw.rect(self.screen, (55, 125, 210), r)
                elif tile in (T_INN, T_WEP, T_ARM, T_ITM):
                    colors = {T_INN: (210, 120, 140), T_WEP: (200, 110, 60), T_ARM: (90, 140, 200), T_ITM: (90, 180, 120)}
                    labels = {T_INN: "宿", T_WEP: "武", T_ARM: "防", T_ITM: "道"}
                    pygame.draw.rect(self.screen, colors[tile], r)
                    pygame.draw.rect(self.screen, WHITE, r, 1)
                    txt = self.font_m.render(labels[tile], True, WHITE)
                    self.screen.blit(txt, txt.get_rect(center=r.center))
                elif tile == T_BOSS:
                    pygame.draw.rect(self.screen, (40, 110, 55), r)
                    if not self.player.boss_defeated:
                        pygame.draw.circle(self.screen, RED, r.center, 12)
                        txt = self.font_s.render("竜", True, YELLOW)
                        self.screen.blit(txt, txt.get_rect(center=r.center))

        # プレイヤー描画
        px = self.player.x * TILE_SIZE + TILE_SIZE // 2
        py = self.player.y * TILE_SIZE + TILE_SIZE // 2
        pygame.draw.circle(self.screen, BLUE, (px, py), 11)
        pygame.draw.circle(self.screen, WHITE, (px, py), 11, 2)
        pygame.draw.circle(self.screen, YELLOW, (px, py - 3), 4)

    def draw_sidebar(self):
        rect = pygame.Rect(MAP_W + 6, 6, SIDE_W - 12, SCREEN_H - 12)
        self.draw_box(rect)
        p = self.player
        x = MAP_W + 18
        y = 18

        area = self.get_area_name(p.x, p.y)
        self.screen.blit(self.font_m.render(f"【{area}】", True, YELLOW), (x, y))
        y += 32

        stats = [
            (f"LV: {p.lv}", WHITE),
            (f"HP: {p.hp} / {p.max_hp}", GREEN if p.hp > p.max_hp * 0.3 else RED),
            (f"MP: {p.mp} / {p.max_mp}", CYAN),
            (f"EXP: {p.exp} / {p.next_exp}", WHITE),
            (f"GOLD: {p.gold} G", YELLOW),
            ("", WHITE),
            (f"攻撃力: {p.atk}", WHITE),
            (f"防御力: {p.defense}", WHITE),
            ("", WHITE),
            ("▼ 装備中", GRAY),
            (f"武: {p.weapon['name']}", WHITE),
            (f"防: {p.armor['name']}", WHITE),
        ]
        for text, col in stats:
            if text:
                self.screen.blit(self.font_s.render(text, True, col), (x, y))
            y += 23

        y += 16
        guides = [
            "--- 操作方法 ---",
            "移動: 矢印 / WASD",
            "決定: Enter / Space",
            "戻る: Esc / X",
            "装備・道具: Iキー",
            "",
            "--- 街の施設 ---",
            "宿: 宿屋(10G全回復)",
            "武: 武器屋 / 防: 防具屋",
            "道: 道具屋",
        ]
        for g in guides:
            self.screen.blit(self.font_s.render(g, True, GRAY), (x, y))
            y += 20

    def draw_log_panel(self):
        rect = pygame.Rect(6, MAP_H + 6, MAP_W - 12, LOG_H - 12)
        self.draw_box(rect)
        for idx, msg in enumerate(self.logs):
            col = WHITE if idx == len(self.logs) - 1 else GRAY
            self.screen.blit(self.font_s.render(msg, True, col), (18, MAP_H + 14 + idx * 20))

    def draw_enemy_sprite(self, cx, cy, enemy):
        col = enemy["color"]
        shape = enemy["shape"]
        if shape == "slime":
            pygame.draw.ellipse(self.screen, col, (cx - 40, cy - 20, 80, 55))
            pygame.draw.circle(self.screen, WHITE, (cx - 14, cy + 2), 6)
            pygame.draw.circle(self.screen, WHITE, (cx + 14, cy + 2), 6)
            pygame.draw.circle(self.screen, BLACK, (cx - 14, cy + 2), 3)
            pygame.draw.circle(self.screen, BLACK, (cx + 14, cy + 2), 3)
        elif shape == "dragon":
            pygame.draw.polygon(self.screen, (150, 30, 40), [(cx - 90, cy - 30), (cx - 25, cy - 5), (cx - 60, cy + 35)])
            pygame.draw.polygon(self.screen, (150, 30, 40), [(cx + 90, cy - 30), (cx + 25, cy - 5), (cx + 60, cy + 35)])
            pygame.draw.circle(self.screen, col, (cx, cy), 45)
            pygame.draw.polygon(self.screen, YELLOW, [(cx - 25, cy - 35), (cx - 35, cy - 65), (cx - 10, cy - 42)])
            pygame.draw.polygon(self.screen, YELLOW, [(cx + 25, cy - 35), (cx + 35, cy - 65), (cx + 10, cy - 42)])
            pygame.draw.circle(self.screen, YELLOW, (cx - 16, cy - 8), 7)
            pygame.draw.circle(self.screen, YELLOW, (cx + 16, cy - 8), 7)
        else:
            pygame.draw.rect(self.screen, col, (cx - 35, cy - 35, 70, 70), border_radius=12)
            pygame.draw.circle(self.screen, YELLOW, (cx - 14, cy - 8), 6)
            pygame.draw.circle(self.screen, YELLOW, (cx + 14, cy - 8), 6)
            pygame.draw.rect(self.screen, BLACK, (cx - 16, cy + 12, 32, 8))

    def draw_battle(self):
        overlay = pygame.Rect(16, 16, MAP_W - 32, MAP_H - 32)
        self.draw_box(overlay, bg=(20, 22, 36))

        # 敵情報とグラフィック
        e = self.enemy
        title = self.font_l.render(e["name"], True, YELLOW if e.get("boss") else WHITE)
        self.screen.blit(title, title.get_rect(center=(MAP_W // 2, 52)))

        # 敵HPバー
        bar_w = 240
        hp_ratio = e["hp"] / e["max_hp"]
        pygame.draw.rect(self.screen, (60, 30, 30), (MAP_W // 2 - bar_w // 2, 76, bar_w, 16))
        pygame.draw.rect(self.screen, RED, (MAP_W // 2 - bar_w // 2, 76, int(bar_w * hp_ratio), 16))
        pygame.draw.rect(self.screen, WHITE, (MAP_W // 2 - bar_w // 2, 76, bar_w, 16), 1)
        hp_txt = self.font_s.render(f"HP {e['hp']} / {e['max_hp']}", True, WHITE)
        self.screen.blit(hp_txt, hp_txt.get_rect(center=(MAP_W // 2, 106)))

        self.draw_enemy_sprite(MAP_W // 2, 200, e)

        # バトルメッセージ枠
        self.draw_box(pygame.Rect(36, 285, MAP_W - 72, 48))
        self.screen.blit(self.font_s.render(self.battle_msg, True, WHITE), (50, 300))

        # コマンド枠
        cmd_box = pygame.Rect(36, 342, 180, 108)
        self.draw_box(cmd_box)
        cmds = ["たたかう", "まほう", "アイテム", "にげる"]
        for i, c in enumerate(cmds):
            col = YELLOW if (self.battle_phase == "CMD" and i == self.battle_cursor) else WHITE
            prefix = "▶ " if (self.battle_phase == "CMD" and i == self.battle_cursor) else "  "
            self.screen.blit(self.font_m.render(prefix + c, True, col), (50, 350 + i * 24))

        # サブコマンド枠
        if self.battle_phase in ("SUB_SPELL", "SUB_ITEM"):
            sub_box = pygame.Rect(228, 342, 376, 108)
            self.draw_box(sub_box)
            if self.battle_phase == "SUB_SPELL":
                for i, sp in enumerate(SPELLS):
                    col = YELLOW if i == self.sub_cursor else WHITE
                    prefix = "▶ " if i == self.sub_cursor else "  "
                    line = f"{prefix}{sp['name']} (MP:{sp['mp']}) - {sp['desc']}"
                    self.screen.blit(self.font_s.render(line, True, col), (242, 354 + i * 28))
            else:
                inv = list(self.player.inventory.items())
                for i, (name, cnt) in enumerate(inv):
                    col = YELLOW if i == self.sub_cursor else WHITE
                    prefix = "▶ " if i == self.sub_cursor else "  "
                    self.screen.blit(self.font_s.render(f"{prefix}{name} ×{cnt}", True, col), (242, 354 + i * 26))

    def draw_inn(self):
        box = pygame.Rect(140, 160, 360, 140)
        self.draw_box(box)
        self.screen.blit(self.font_l.render("宿屋", True, YELLOW), (165, 178))
        self.screen.blit(self.font_m.render("10Gで一晩休みますか？(HP/MP全回復)", True, WHITE), (165, 218))
        self.screen.blit(self.font_s.render("[Enter] はい   /   [Esc] いいえ", True, CYAN), (165, 260))

    def draw_shop(self):
        box = pygame.Rect(80, 70, 480, 320)
        self.draw_box(box)
        titles = {"WEAPON": "武器屋", "ARMOR": "防具屋", "ITEM": "道具屋"}
        self.screen.blit(self.font_l.render(f"{titles[self.shop_type]} (所持金: {self.player.gold}G)", True, YELLOW), (105, 88))
        items = self.get_shop_list()
        for i, item in enumerate(items):
            col = YELLOW if i == self.shop_cursor else WHITE
            prefix = "▶ " if i == self.shop_cursor else "  "
            if self.shop_type == "WEAPON":
                owned = " [所持]" if item in self.player.owned_weapons else ""
                line = f"{prefix}{item['name']} (攻撃+{item['atk']}) - {item['price']}G{owned}"
            elif self.shop_type == "ARMOR":
                owned = " [所持]" if item in self.player.owned_armors else ""
                line = f"{prefix}{item['name']} (防御+{item['def']}) - {item['price']}G{owned}"
            else:
                line = f"{prefix}{item['name']} ({item['desc']}) - {item['price']}G"
            self.screen.blit(self.font_m.render(line, True, col), (105, 138 + i * 38))
        self.screen.blit(self.font_s.render("[Enter] 購入   /   [Esc] 店を出る", True, GRAY), (105, 355))

    def draw_menu(self):
        box = pygame.Rect(80, 60, 480, 350)
        self.draw_box(box)
        tabs = ["アイテム", "武器", "防具"]
        for i, t in enumerate(tabs):
            col = YELLOW if i == self.menu_tab else GRAY
            self.screen.blit(self.font_m.render(f"[{t}]", True, col), (110 + i * 130, 80))

        entries = self.get_menu_entries()
        if not entries:
            self.screen.blit(self.font_m.render("なにも持っていない。", True, GRAY), (110, 140))
        else:
            for i, e in enumerate(entries):
                col = YELLOW if i == self.menu_cursor else WHITE
                prefix = "▶ " if i == self.menu_cursor else "  "
                if self.menu_tab == 0:
                    line = f"{prefix}{e} ×{self.player.inventory[e]}"
                elif self.menu_tab == 1:
                    eq = " [E]" if e == self.player.weapon else ""
                    line = f"{prefix}{e['name']} (攻撃+{e['atk']}){eq}"
                else:
                    eq = " [E]" if e == self.player.armor else ""
                    line = f"{prefix}{e['name']} (防御+{e['def']}){eq}"
                self.screen.blit(self.font_m.render(line, True, col), (110, 135 + i * 34))

        self.screen.blit(self.font_s.render("[←/→] タブ切替  [Enter] 使用/装備  [Esc/I] 閉じる", True, GRAY), (105, 375))

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.screen.fill(BLACK)
            self.draw_map()
            self.draw_sidebar()
            self.draw_log_panel()

            if self.state == "BATTLE":
                self.draw_battle()
            elif self.state == "INN":
                self.draw_inn()
            elif self.state == "SHOP":
                self.draw_shop()
            elif self.state == "MENU":
                self.draw_menu()

            pygame.display.flip()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    RPGGame().run()
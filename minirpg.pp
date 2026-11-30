program SimpleTextRPG;

{$mode objfpc}{$H+}

uses
  SysUtils;

type
  TPlayer = record
    Name: string;
    Level: Integer;
    HP, MaxHP: Integer;
    MP, MaxMP: Integer;
    Atk: Integer;
    Exp, NextExp: Integer;
    Gold: Integer;
    Potions: Integer;
  end;

  TEnemy = record
    Name: string;
    HP, MaxHP: Integer;
    Atk: Integer;
    ExpReward: Integer;
    GoldReward: Integer;
  end;

var
  Player: TPlayer;
  IsRunning: Boolean;

{ 安全に整数入力を受け取るヘルパー関数 }
function GetInputInt(const Prompt: string): Integer;
var
  InputStr: string;
  ValInt: Integer;
begin
  while True do
  begin
    Write(Prompt);
    ReadLn(InputStr);
    if TryStrToInt(Trim(InputStr), ValInt) then
      Exit(ValInt)
    else
      WriteLn('数字を入力してください。');
  end;
end;

{ プレイヤーの初期化 }
procedure InitPlayer;
begin
  Write('勇者の名前を入力してください: ');
  ReadLn(Player.Name);
  if Trim(Player.Name) = '' then
    Player.Name := 'アレス';

  Player.Level := 1;
  Player.MaxHP := 50;
  Player.HP := Player.MaxHP;
  Player.MaxMP := 20;
  Player.MP := Player.MaxMP;
  Player.Atk := 10;
  Player.Exp := 0;
  Player.NextExp := 20;
  Player.Gold := 30;
  Player.Potions := 2;
end;

{ ステータス表示 }
procedure ShowStatus;
begin
  WriteLn('----------------------------------------');
  WriteLn(Format('%s (Lv.%d)', [Player.Name, Player.Level]));
  WriteLn(Format('HP: %d / %d   MP: %d / %d', [Player.HP, Player.MaxHP, Player.MP, Player.MaxMP]));
  WriteLn(Format('攻撃力: %d   EXP: %d / %d', [Player.Atk, Player.Exp, Player.NextExp]));
  WriteLn(Format('所持金: %d G   ポーション: %d 個', [Player.Gold, Player.Potions]));
  WriteLn('----------------------------------------');
end;

{ レベルアップ判定 }
procedure CheckLevelUp;
begin
  while Player.Exp >= Player.NextExp do
  begin
    Player.Exp := Player.Exp - Player.NextExp;
    Inc(Player.Level);
    Player.NextExp := Round(Player.NextExp * 1.5);
    Player.MaxHP := Player.MaxHP + 12;
    Player.MaxMP := Player.MaxMP + 5;
    Player.Atk := Player.Atk + 4;
    Player.HP := Player.MaxHP;
    Player.MP := Player.MaxMP;
    WriteLn('');
    WriteLn(Format('★ レベルアップ！ Lv.%d になった！', [Player.Level]));
    WriteLn('HP・MPが全回復し、ステータスが上昇した！');
  end;
end;

{ 敵の生成 }
function SpawnEnemy: TEnemy;
var
  Roll: Integer;
begin
  Roll := Random(100);
  if (Player.Level >= 4) and (Roll < 20) then
  begin
    Result.Name := 'レッドドラゴン';
    Result.MaxHP := 110;
    Result.Atk := 22;
    Result.ExpReward := 80;
    Result.GoldReward := 120;
  end
  else if (Player.Level >= 2) and (Roll < 55) then
  begin
    Result.Name := 'ゴブリン';
    Result.MaxHP := 45;
    Result.Atk := 12;
    Result.ExpReward := 25;
    Result.GoldReward := 35;
  end
  else
  begin
    Result.Name := 'スライム';
    Result.MaxHP := 25;
    Result.Atk := 7;
    Result.ExpReward := 12;
    Result.GoldReward := 15;
  end;
  Result.HP := Result.MaxHP;
end;

{ 戦闘処理 }
procedure Battle;
var
  Enemy: TEnemy;
  Choice, Dmg, Heal: Integer;
  Escaped: Boolean;
begin
  Enemy := SpawnEnemy;
  Escaped := False;
  WriteLn('');
  WriteLn(Format('【%s】が現れた！ (HP: %d)', [Enemy.Name, Enemy.HP]));

  while (Player.HP > 0) and (Enemy.HP > 0) and (not Escaped) do
  begin
    WriteLn('');
    WriteLn(Format('[%s HP:%d/%d MP:%d/%d] vs [%s HP:%d/%d]',
      [Player.Name, Player.HP, Player.MaxHP, Player.MP, Player.MaxMP,
       Enemy.Name, Enemy.HP, Enemy.MaxHP]));
    WriteLn('1. 攻撃  2. ファイア(MP5)  3. ポーション  4. 逃げる');
    Choice := GetInputInt('行動を選択 > ');

    case Choice of
      1: { 通常攻撃 }
        begin
          Dmg := Player.Atk + Random(5) - 2;
          if Dmg < 1 then Dmg := 1;
          Enemy.HP := Enemy.HP - Dmg;
          WriteLn(Format('%s の攻撃！ %s に %d のダメージ！', [Player.Name, Enemy.Name, Dmg]));
        end;
      2: { 魔法攻撃 }
        begin
          if Player.MP >= 5 then
          begin
            Player.MP := Player.MP - 5;
            Dmg := Round(Player.Atk * 1.8) + Random(6);
            Enemy.HP := Enemy.HP - Dmg;
            WriteLn(Format('%s はファイアを唱えた！ %s に %d の大ダメージ！', [Player.Name, Enemy.Name, Dmg]));
          end
          else
          begin
            WriteLn('MPが足りない！');
            Continue; { ターンを消費しない }
          end;
        end;
      3: { ポーション }
        begin
          if Player.Potions > 0 then
          begin
            Dec(Player.Potions);
            Heal := 30;
            Player.HP := Player.HP + Heal;
            if Player.HP > Player.MaxHP then Player.HP := Player.MaxHP;
            WriteLn(Format('ポーションを使った！ HPが %d 回復した。(残り %d 個)', [Heal, Player.Potions]));
          end
          else
          begin
            WriteLn('ポーションを持っていない！');
            Continue;
          end;
        end;
      4: { 逃走 }
        begin
          if Random(100) < 60 then
          begin
            WriteLn('うまく逃げ切った！');
            Escaped := True;
            Continue;
          end
          else
            WriteLn('逃げられなかった！');
        end;
      else
        begin
          WriteLn('1〜4の数字を選んでください。');
          Continue;
        end;
    end;

    { 敵のターン }
    if Enemy.HP > 0 then
    begin
      Dmg := Enemy.Atk + Random(5) - 2;
      if Dmg < 1 then Dmg := 1;
      Player.HP := Player.HP - Dmg;
      WriteLn(Format('%s の攻撃！ %s は %d のダメージを受けた！', [Enemy.Name, Player.Name, Dmg]));
    end;
  end;

  { 戦闘結果 }
  if Player.HP <= 0 then
  begin
    WriteLn('');
    WriteLn('目の前が真っ暗になった…… GAME OVER');
    IsRunning := False;
  end
  else if Enemy.HP <= 0 then
  begin
    WriteLn('');
    WriteLn(Format('%s を倒した！ EXP +%d, %d G を獲得！', [Enemy.Name, Enemy.ExpReward, Enemy.GoldReward]));
    Player.Exp := Player.Exp + Enemy.ExpReward;
    Player.Gold := Player.Gold + Enemy.GoldReward;
    CheckLevelUp;
  end;
end;

{ 宿屋 }
procedure VisitInn;
const
  InnCost = 15;
begin
  WriteLn(Format('宿屋: 1泊 %d G です。', [InnCost]));
  if Player.Gold >= InnCost then
  begin
    Player.Gold := Player.Gold - InnCost;
    Player.HP := Player.MaxHP;
    Player.MP := Player.MaxMP;
    WriteLn('ぐっすり眠った。HPとMPが全回復した！');
  end
  else
    WriteLn('お金が足りません。');
end;

{ ショップ }
procedure VisitShop;
var
  Choice: Integer;
begin
  WriteLn('');
  WriteLn(Format('--- ショップ (所持金: %d G) ---', [Player.Gold]));
  WriteLn('1. ポーションを買う (20 G)');
  WriteLn('2. 武器を鍛える: 攻撃力+3 (50 G)');
  WriteLn('0. 店を出る');
  Choice := GetInputInt('選択 > ');

  case Choice of
    1:
      if Player.Gold >= 20 then
      begin
        Player.Gold := Player.Gold - 20;
        Inc(Player.Potions);
        WriteLn('ポーションを購入した！');
      end
      else
        WriteLn('お金が足りません。');
    2:
      if Player.Gold >= 50 then
      begin
        Player.Gold := Player.Gold - 50;
        Player.Atk := Player.Atk + 3;
        WriteLn(Format('武器を強化した！ 現在の攻撃力: %d', [Player.Atk]));
      end
      else
        WriteLn('お金が足りません。');
  end;
end;

{ メインループ }
var
  MenuChoice: Integer;
begin
  Randomize;
  WriteLn('=== PASCAL テキストRPG ===');
  InitPlayer;
  IsRunning := True;

  while IsRunning do
  begin
    WriteLn('');
    ShowStatus;
    WriteLn('1. 冒険に出る  2. 宿屋で休む(15G)  3. ショップ  0. 終了');
    MenuChoice := GetInputInt('どうする？ > ');

    case MenuChoice of
      1: Battle;
      2: VisitInn;
      3: VisitShop;
      0:
        begin
          WriteLn('冒険を終了します。またね！');
          IsRunning := False;
        end;
      else
        WriteLn('無効な選択です。');
    end;
  end;
end.
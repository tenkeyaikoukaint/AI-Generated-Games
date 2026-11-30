\ === ゲームの状態管理 ===
variable room       \ 現在の部屋 (0:牢屋, 1:廊下, 2:宝物庫)
variable has-key    \ 鍵を持っているか (0:なし, -1:あり)
variable game-over  \ 終了フラグ

: init-game ( -- )
  0 room !
  0 has-key !
  0 game-over ! ;

\ === 各部屋の描写 ===
: look-cell ( -- )
  cr ." 【薄暗い牢屋】"
  cr ." 冷たい石壁に囲まれている。北に鉄格子、足元に何か光るものがある。"
  has-key @ 0= if
    cr ." [n]北へ進む  [t]光るものを拾う  [q]終了"
  else
    cr ." [n]北へ進む  [q]終了"
  then ;

: look-hall ( -- )
  cr ." 【地下廊下】"
  cr ." 松明が揺れている。南に牢屋、東に重厚な扉がある。"
  cr ." [s]南へ戻る  [e]東の扉を開ける  [q]終了" ;

: look-vault ( -- )
  cr ." 【宝物庫】"
  cr ." 眩い財宝の山だ！地上への階段も見つけた。脱出成功！"
  -1 game-over ! ;

: describe-room ( -- )
  room @ case
    0 of look-cell  endof
    1 of look-hall  endof
    2 of look-vault endof
  endcase ;

\ === アクション処理 ===
: act-cell ( char -- )
  case
    [char] n of 1 room ! endof
    [char] t of
      has-key @ 0= if
        -1 has-key !
        cr ." >> 錆びた鉄の鍵を手に入れた！"
      then
    endof
    [char] q of -1 game-over ! endof
    cr ." >> その行動はできない。"
  endcase ;

: act-hall ( char -- )
  case
    [char] s of 0 room ! endof
    [char] e of
      has-key @ if
        cr ." >> 鍵を使って重厚な扉を開けた！"
        2 room !
      else
        cr ." >> 鍵がかかっていて開かない。"
      then
    endof
    [char] q of -1 game-over ! endof
    cr ." >> その行動はできない。"
  endcase ;

: handle-input ( -- )
  cr ." > "
  key dup emit cr   \ 1文字入力を受け取ってエコーバック
  room @ case
    0 of act-cell endof
    1 of act-hall endof
  endcase ;

\ === メインループ ===
: play ( -- )
  init-game
  cr ." === FORTH DUNGEON ==="
  begin
    describe-room
    game-over @ 0=
  while
    handle-input
  repeat
  cr ." === GAME OVER ===" cr ;

play
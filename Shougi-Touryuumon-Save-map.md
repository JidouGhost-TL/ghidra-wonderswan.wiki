# Shougi Touryuumon: save map

Part of [Shougi Touryuumon](Shougi-Touryuumon#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (26 fields, 9 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 7e00 | working memory | The running game's work area (stack ends at 7DE0, variables, board being played). Battery-backed but not part of the save: at power-on nothing here is read before being rewritten | raw | confirmed |
| cartridge SRAM | 7e00 | 4 | signature | Save signature 'MS' 01 03, checked at power-on; a mismatch rewrites it, clears the four game flags and shows a 'save data initialised' message | ascii+u8 | confirmed |
| cartridge SRAM | 7e04 | 1 | reserved flag | Cleared together with the game flags when the save is initialised; never read by the game | u8 | likely |
| cartridge SRAM | 7e05 | 1 | standard shogi vs computer: game saved | 1 = an unfinished standard-shogi game against the computer is stored; the mode menu then enables 'continue' (COM対戦 続きから). Cleared when the game ends or 'start from the beginning' is chosen | u8 bool | confirmed |
| cartridge SRAM | 7e06 | 2 | standard shogi: computer level | Computer strength (思考レベル) chosen in the match settings; 0 = beginner (初級), higher = stronger | u16le | confirmed |
| cartridge SRAM | 7e08 | 1 | standard shogi: player moves first/second | 0 = the player moves first (先手), 1 = the player moves second (後手); decides which side the computer plays | u8 bool | confirmed |
| cartridge SRAM | 7e09 | 1 | standard shogi: time limit | Time limit (制限時間) setting: 0 and 1 = a per-move clock (reset after each move), 2 and 3 = a total clock (2 = half the time of 3), 4 = no limit (無制限) | u8 enum | likely |
| cartridge SRAM | 7e0a | 1 | standard shogi: handicap | Handicap (ハンデ): 0 = even game (平手), 1 = one lance removed, 2 = bishop removed, 3 = rook removed, 4 = rook and lance removed, 5 = rook and bishop removed, 6 = rook, bishop and both lances removed (pieces removed from the side at the bottom of the board) | u8 enum | likely |
| cartridge SRAM | 7e0b | 51 | standard shogi: board | 9x9 board, row by row from the top of the screen (index = row*9 + column, column 0 = left edge of the screen). 0 = empty; piece codes 1 king, 2 rook, 3 bishop, 4 gold, 5 silver, 6 knight, 7 lance, 8 pawn, 9 promoted rook, 10 promoted bishop, 11 promoted silver, 12 promoted knight, 13 promoted lance, 14 promoted pawn; positive = the side that starts at the bottom, negative (two's complement, e.g. F8 = -8) = the side at the top. 9D in the first cell means no board to resume | s8 grid | confirmed |
| cartridge SRAM | 7e5c | 9 | standard shogi: pieces in hand, bottom side | Captured pieces held by the side that started at the bottom, one count per piece code (index 2 = rooks ... 8 = pawns; indexes 0 and 1 unused) | u8 x9 | likely |
| cartridge SRAM | 7e65 | 9 | standard shogi: pieces in hand, top side | As 7E5C, for the side that started at the top | u8 x9 | likely |
| cartridge SRAM | 7e6e | 1 | standard shogi: side to move | 0 = bottom side to move, 1 = top side to move (saving happens only when it is the human player's turn) | u8 | likely |
| cartridge SRAM | 7e6f | 1 | standard shogi: bottom side controller | Who plays the bottom side: 0 = the player, 1 = the computer, 2 = link-cable opponent (link games are never saved) | u8 enum | confirmed |
| cartridge SRAM | 7e70 | 1 | standard shogi: top side controller | Who plays the top side, as 7E6F | u8 enum | confirmed |
| cartridge SRAM | 7e71 | 1 | standard shogi: board turned | 1 = the board is shown turned round (the player moves second and plays from the bottom of the screen), 0 = normal | u8 bool | likely |
| cartridge SRAM | 7e72 | 1 | standard shogi: unknown | Byte of the game state stored and restored with the game; meaning not found | u8 | guessed |
| cartridge SRAM | 7e73 | 2 | standard shogi: move count | Number of moves played so far (shown as 'NNN手' under the board) | u16le | confirmed |
| cartridge SRAM | 7e75 | 4 | standard shogi: clock | Remaining time on the clock in game ticks; FFFFFFFF = no time limit | u32le | likely |
| cartridge SRAM | 7e79 | 1 | hasami shogi: game saved | 1 = an unfinished game of the second mode with a computer opponent (most likely はさみ将棋) is stored | u8 bool | likely |
| cartridge SRAM | 7e7a | 73 | hasami shogi: game | Same layout as 7E06-7E78 (settings, board, hands, turn, controllers, move count, clock) | as 7E06 | likely |
| cartridge SRAM | 7eed | 1 | winning-streak mode: in progress | Non-zero while a winning-streak run (勝ち抜き戦) is in progress; 1 after a game position is stored, 2 set on the round result screen | u8 | likely |
| cartridge SRAM | 7eee | 1 | winning-streak mode: stage | Current stage / rank in the winning-streak mode; shown on screen and lowered by one after a lost round | u8 count | likely |
| cartridge SRAM | 7eef | 73 | winning-streak mode: game | Same layout as 7E06-7E78; a 9D in the first board cell (7EF4) means between rounds, no board to resume | as 7E06 | likely |
| cartridge SRAM | 7f62 | 1 | tactics-study mode: game saved | 1 = an unfinished game of the fourth mode (most likely 戦法の研究) is stored | u8 bool | likely |
| cartridge SRAM | 7f63 | 73 | tactics-study mode: game | Same layout as 7E06-7E78 | as 7E06 | likely |
| cartridge SRAM | 7fd6 | 2a | unused | Not referenced by the game; stays zero | - | likely |

## Saved fields (11)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x17e00 | 4 | save_signature | code 8000:0E44 write, 8000:0EDF check; diff boot->a test save; load trace | 8000:0E44 |
| 0x17e04 | 1 | save_reserved_flag | code 8000:0E76 only | 8000:0E76 |
| 0x17e05 | 1 | slot0_saved | code; diff test saves; verify a test save | 8000:365F,8000:0E8A,8000:510C |
| 0x17e06 | 115 | slot0_block | code 8000:362E/375A; diff test saves | 8000:362E |
| 0x17e79 | 1 | slot1_saved | code | 8000:366A,8000:0E9E,8000:5113 |
| 0x17e7a | 115 | slot1_block | code | 8000:362E |
| 0x17eed | 1 | slot2_state | code | 8000:3675,8000:BD0C,8000:0EB2 |
| 0x17eee | 1 | streak_stage | code | 8000:5155,8000:BDCE,8000:0EB2 |
| 0x17eef | 115 | slot2_block | code | 8000:362E,8000:511A,8000:BDDE |
| 0x17f62 | 1 | slot3_saved | code | 8000:3680,8000:0ECB,8000:5121 |
| 0x17f63 | 115 | slot3_block | code | 8000:362E |

## Game code that changes saved values (12)

| Address | Name | Updates |
|---|---|---|
| 8000:362E | shogi_autosave | slot flag (17e05\|17e79\|17eed\|17f62)=1,  block +00..+72 |
| 8000:375A | shogi_resume_load | obj+24..28,  11de4 board,  11e54/11e66,  10910,  10912,  10918,  1091a,  1091c,  1091e/10920,  obj+35 |
| 8000:4587 | clock_and_save_on_turn | 1091e/10920 clock; calls 8000:362E |
| 8000:0E44 | save_sig_write | 17e00-17e03 |
| 8000:0EDF | save_sig_check | calls wipe (8000:0F19-0F32: 0E44,  0E76,  0E8A,  0E9E,  0EB2,  0ECB) |
| 8000:50F2 | game_end_clear_slot | 17e05\|17e79\|17f62=0,  or 17ef4=9D; 17eee+1 (mode 3 branch) |
| 8000:C2A6 | new_game_clear_slot | slot flag=0 via 0E8A/0E9E/0EB2/0ECB |
| 8000:5352 | game_setup_from_settings | obj+24..28,  10918/1091a |
| 8000:6283 | game_setup_alt | obj+24..28 (defaults 0, 0, 4, 0 or tournament: time limit 3) |
| 8000:DDCA | make_move | 11de4 board,  11e54/11e66 hands,  10912 |
| 8000:39B8 | turn_board_round | 11de4 board rotated,  1091c toggled |
| 8000:BD0C | streak_round_result | 17eed=2,  17eee-1,  17ef4=9D |

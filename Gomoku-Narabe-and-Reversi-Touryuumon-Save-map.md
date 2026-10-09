# Gomoku Narabe & Reversi Touryuumon: save map

Part of [Gomoku Narabe & Reversi Touryuumon](Gomoku-Narabe-and-Reversi-Touryuumon#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (30 fields, 20 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 7d00 | working memory | The running game's work area (stack, variables, board being played, computer-player tables). Battery-backed but not part of the save: nothing here is read back before being rewritten at power-on | raw | confirmed |
| cartridge SRAM | 7d00 | 4 | signature | Save signature 'MS' 01 03, checked at power-on; a mismatch wipes the save area and shows a 'save data initialised' message | ascii+u8 | confirmed |
| cartridge SRAM | 7d04 | 1 | background music | Option screen BGM: 1 = ON, 0 = OFF | u8 bool | confirmed |
| cartridge SRAM | 7d05 | 1 | sound effects | Option screen sound effects: 1 = ON, 0 = OFF | u8 bool | confirmed |
| cartridge SRAM | 7d06 | 1 | cursor style | Option screen board cursor: 0 = frame, 1 = arrow, 2 = hand | u8 enum | confirmed |
| cartridge SRAM | 7d07 | 1 | options saved | 1 once the option screen has been confirmed; while 0 the game uses defaults (BGM on, effects on, frame cursor) | u8 bool | confirmed |
| cartridge SRAM | 7d08 | 1 | gomoku free match: game saved | 1 = an unfinished Gomoku free match against the computer is stored (menu offers start over / continue); cleared when that game ends | u8 bool | confirmed |
| cartridge SRAM | 7d09 | 1 | gomoku free match: level | Computer strength chosen in match settings: 0 = beginner, 1 = intermediate, 2 = advanced | u8 enum | confirmed |
| cartridge SRAM | 7d0a | 1 | gomoku free match: side to move | Whose turn it is when saved: 1 = black, 0 = white (always equals the player's colour, since saving happens on the player's turn) | u8 | confirmed |
| cartridge SRAM | 7d0b | 1 | gomoku free match: player colour | 1 = the player has black, 0 = the player has white | u8 bool | confirmed |
| cartridge SRAM | 7d0c | 1 | gomoku free match: rule set | 1 = plain gomoku rules, 2 = renju rules | u8 enum | confirmed |
| cartridge SRAM | 7d0d | e1 | gomoku free match: board | 15x15 board, row by row (index = row*15 + column): 0 = empty, 1 = black stone, 2 = white stone. A 3 in the first cell means no resumable board | u8 grid | confirmed |
| cartridge SRAM | 7dee | 1 | reversi free match: game saved | 1 = an unfinished Reversi free match against the computer is stored; cleared when that game ends | u8 bool | confirmed |
| cartridge SRAM | 7def | 1 | reversi free match: level | Computer strength (same meaning as the gomoku level) | u8 enum | likely |
| cartridge SRAM | 7df0 | 1 | reversi free match: side to move | Whose turn it is when saved | u8 | likely |
| cartridge SRAM | 7df1 | 1 | reversi free match: player colour | Which colour the player has | u8 | guessed |
| cartridge SRAM | 7df2 | 40 | reversi free match: board | 8x8 board, row by row (index = row*8 + column); stone codes as on the gomoku board (0 empty). A 3 in the first cell means no resumable board | u8 grid | likely |
| cartridge SRAM | 7e32 | 1 | gomoku tournament: in progress | 1 = a Gomoku tournament (勝ち抜き戦) has been started and can be continued | u8 bool | confirmed |
| cartridge SRAM | 7e33 | 1 | gomoku tournament: level | Computer strength for the current round | u8 | likely |
| cartridge SRAM | 7e34 | 1 | gomoku tournament: side to move | As 7D0A, for the tournament round | u8 | confirmed |
| cartridge SRAM | 7e35 | 1 | gomoku tournament: player colour | As 7D0B; in the tournament the colour is picked at random each round | u8 bool | confirmed |
| cartridge SRAM | 7e36 | 1 | gomoku tournament: rule set | Always 2 (renju rules) in the tournament | u8 enum | confirmed |
| cartridge SRAM | 7e37 | e1 | gomoku tournament: board | 15x15 board of the current round, same coding as 7D0D. First cell 3 = between rounds (no board to resume); leftover stones may remain after it | u8 grid | confirmed |
| cartridge SRAM | 7f18 | 1 | gomoku tournament: rounds won | Number of tournament rounds the player has won; resets to 0 on a new tournament | u8 count | likely |
| cartridge SRAM | 7f19 | 1 | reversi tournament: in progress | 1 = a Reversi tournament has been started and can be continued | u8 bool | confirmed |
| cartridge SRAM | 7f1a | 3 | reversi tournament: header | Level, side to move and player colour of the current round, as 7DEF-7DF1 | u8 x3 | likely |
| cartridge SRAM | 7f1d | 40 | reversi tournament: board | 8x8 board of the current round, as 7DF2; first cell 3 = between rounds | u8 grid | likely |
| cartridge SRAM | 7f5d | 1 | reversi tournament: rounds won | Reversi tournament rounds won | u8 count | likely |
| cartridge SRAM | 7f5e | a2 | unused | Not referenced by the game; stays zero | - | likely |
| built-in EEPROM | 0000 | 80 | console owner data | The console's own owner profile; this game does not write it | raw | confirmed |

## Saved fields (19)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x17d00 | 4 | save_signature | code 8000:0743 write, 8000:0802 check; load trace a test save | 8000:0743 |
| 0x17d04 | 1 | opt_bgm_on | code 8000:B129; shot a test save | 8000:AD3E |
| 0x17d05 | 1 | opt_se_on | code 8000:B130; diff test saves | 8000:AD3E |
| 0x17d06 | 1 | opt_cursor_style | code 8000:B121; diff test saves | 8000:AD3E |
| 0x17d07 | 1 | opt_saved | code 8000:B133, 8000:077B | 8000:AD3E,8000:0775 |
| 0x17d08 | 1 | gomoku_free_saved | code 8000:609F/60F4/078F; diff test saves | 8000:6005,8000:60A9,8000:0789 |
| 0x17d09 | 4 | gomoku_free_header | code 8000:606E-6082 | 8000:6005 |
| 0x17d0d | 225 | gomoku_free_board | code 8000:6034-6068; diff test saves | 8000:6005 |
| 0x17dee | 1 | reversi_free_saved | code 8000:7A5C/7AB1/07A3 | 8000:79C7,8000:7A66,8000:079D |
| 0x17def | 3 | reversi_free_header | code 8000:7A31-7A3F | 8000:79C7 |
| 0x17df2 | 64 | reversi_free_board | code 8000:79F2-7A2E | 8000:79C7 |
| 0x17e32 | 1 | gomoku_tour_active | code 8000:B51C/6098/07BC; diff test saves | 8000:B47B,8000:6005,8000:07B1 |
| 0x17e33 | 4 | gomoku_tour_header | code 8000:606E-6082 | 8000:6005 |
| 0x17e37 | 225 | gomoku_tour_board | code 8000:6034-6068, 8000:B50D | 8000:6005,8000:60A9,8000:B47B |
| 0x17f18 | 1 | gomoku_tour_wins | code 8000:7798 inc | 8000:754D,8000:B47B,8000:07B1 |
| 0x17f19 | 1 | reversi_tour_active | code 8000:B549/7A55/07D5 | 8000:B47B,8000:79C7,8000:07CA |
| 0x17f1a | 3 | reversi_tour_header | code 8000:7A31-7A3F | 8000:79C7 |
| 0x17f1d | 64 | reversi_tour_board | code 8000:79F2-7A2E, 8000:B53A | 8000:79C7,8000:7A66,8000:B47B |
| 0x17f5d | 1 | reversi_tour_wins | code 8000:99C7 inc | 8000:99C7,8000:B47B,8000:07CA |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| 8000:6005 | gomoku_autosave | 17d08\|17e32,  17d09-17d0c\|17e33-17e36,  17d0d+225\|17e37+225 |
| 8000:60A9 | gomoku_game_over_clear | 17d08=0 (free) or 17e37=3 (tournament) |
| 8000:60FB | gomoku_resume_load | work board 12788,  obj+0a/15/17,  132d8 |
| 8000:79C7 | reversi_autosave | 17dee\|17f19,  17def-17df1\|17f1a-17f1c,  17df2+64\|17f1d+64 |
| 8000:7A66 | reversi_game_over_clear | 17dee=0 or 17f1d=3 |
| 8000:7AB8 | reversi_resume_load | work board 1115c,  1067e,  obj fields |
| 8000:0743 | save_write_signature | 17d00-17d03 |
| 8000:0802 | save_check_signature | (wipe via 8000:07E3 on mismatch) |
| 8000:07E3 | save_wipe | 17d00-17d03,  17d07,  17d08,  17dee,  17e32,  17f18,  17f19,  17f5d |
| 8000:AD3E | options_screen | 17d04-17d07 |
| 8000:B47B | tournament_start | 17e32,  17e37,  17f18 / 17f19,  17f1d,  17f5d |
| 8000:69A6 | game_setup | obj+0a,  obj+17,  132d8,  obj+15=0 |
| 8000:6CBD | place_stone | work board 12788 cell obj+19 = 1 (black) or 2 (white) |
| 8000:754D | gomoku_game_loop | calls autosave / game-over; 17f18 inc on won round |

# Mahjong Touryuumon: save map

Part of [Mahjong Touryuumon](Mahjong-Touryuumon#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (46 fields, 35 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| SRAM | 7e00 | 2 | magic | Save marker: the two letters "MS". If they are missing at power-on the game formats the save area (writes the marker, default options and three empty player files). | ascii | confirmed |
| SRAM | 7e02 | 1 | opt bgm | Option: background music on/off (1 = on). | u8 0/1 | confirmed |
| SRAM | 7e03 | 1 | opt se | Option: sound effects on/off (1 = on). | u8 0/1 | confirmed |
| SRAM | 7e04 | 1 | opt match bgm | Option: which of the 3 in-match music tracks plays (0 = track 1, 1 = track 2, 2 = track 3). | u8 0..2 | confirmed |
| SRAM | 7e05 | 1 | header pad | Fourth header byte; default 0, no reader found. | u8 | unknown |
| SRAM | 7e06 | 12 | p1 name | Player file 1: player name, 6 characters, 2 bytes each. Kana are stored as 0xFF followed by the half-width katakana byte (for example 0xFFB1 = a); the game shows them as hiragana. Unused characters are 0. | u16le x6 | confirmed |
| SRAM | 7e12 | 4 | p1 money | Player file 1: money (shown as 万円 on the file screen). Earned as tournament prize money; capped at 9999. | u32le | confirmed |
| SRAM | 7e16 | 2 | p1 games total | Player file 1: number of half-games (hanchan) started in any mode (半荘回数 on the file screen); capped at 9999. | u16le | confirmed |
| SRAM | 7e18 | 2 | p1 in use | Player file 1: file in use (1) or empty (0, shown as NO DATA). | u16le 0/1 | confirmed |
| SRAM | 7e1a | 14 | p1 rules tournament | Player file 1: rule set used in Tournament mode (same 14-byte layout as the free-match rule set below; its first byte is 0, which locks the rules so they cannot be changed). | 14 x u8 | likely |
| SRAM | 7e28 | 1 | p1 rules free editable | Free-match rule set: 1 = player may change these rules. | u8 0/1 | likely |
| SRAM | 7e29 | 1 | p1 rules free kuitan | Free-match rule: 喰い断 (open tanyao): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e2a | 1 | p1 rules free sanrenkou | Free-match rule: 三連刻 (three consecutive triplets yaku): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e2b | 1 | p1 rules free tsumo pinfu | Free-match rule: ツモピンフ (pinfu allowed on self-draw): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e2c | 1 | p1 rules free ippatsu | Free-match rule: イッパツ (ippatsu yaku): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e2d | 1 | p1 rules free south noten | Free-match rule: 南場ノーテン (dealer not ready in the South round): 0 = dealer passes, 1 = dealer stays. | u8 | confirmed |
| SRAM | 7e2e | 1 | p1 rules free dobon | Free-match rule: ドボン (game ends when a player goes below zero): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e2f | 1 | p1 rules free west round | Free-match rule: 西入 (play on into the West round): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e30 | 1 | p1 rules free two han min | Free-match rule: 二翻しばり (two-han minimum rule): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e31 | 1 | p1 rules free ura dora | Free-match rule: ウラドラ (ura dora): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e32 | 1 | p1 rules free kan ura | Free-match rule: カンウラ (kan ura dora): 0 = no, 1 = yes. | u8 | confirmed |
| SRAM | 7e33 | 1 | p1 rules free uma | Free-match rule: ウマ (placement bonus): 0 = none, 1 = 5-10, 2 = 1-2, 3 = 1-3. | u8 | confirmed |
| SRAM | 7e34 | 1 | p1 rules free start points | Free-match rule: 持ち点 (starting points): 0 = 25000, 1 = 26000, 2 = 27000, 3 = 30000. | u8 | confirmed |
| SRAM | 7e35 | 1 | p1 rules free unused | Free-match rule set: last byte, always 0; a 13th option slot on the rule screen layout but no rule is shown for it. | u8 | unknown |
| SRAM | 7e36 | 14 | p1 rules set2 | Player file 1: rule set number 2 (same layout), selected by the menu code at 4000:244a; probably the score calculation mode. | 14 x u8 | guessed |
| SRAM | 7e44 | 14 | p1 rules versus | Player file 1: rule set used in Versus (link) mode (same layout). | 14 x u8 | likely |
| SRAM | 7e52 | 2 | p1 rec free games | Free-match record: half-games (hanchan) played (総半荘); capped at 999. | u16le | confirmed |
| SRAM | 7e54 | 2 | p1 rec free hands | Free-match record: hands (kyoku) played; the win rate is hands won / hands played. Capped at 999. | u16le | confirmed |
| SRAM | 7e56 | 1 | p1 rec free place1 | Free-match record: times finished 1st (成績, first number); capped at 99. | u8 | confirmed |
| SRAM | 7e57 | 1 | p1 rec free place2 | Free-match record: times finished 2nd; capped at 99. | u8 | confirmed |
| SRAM | 7e58 | 1 | p1 rec free place3 | Free-match record: times finished 3rd; capped at 99. | u8 | confirmed |
| SRAM | 7e59 | 1 | p1 rec free place4 | Free-match record: times finished 4th; capped at 99. | u8 | confirmed |
| SRAM | 7e5a | 2 | p1 rec free score total | Free-match record: sum of final scores in thousands of points (signed). 平均得点 = this / half-games x 1000. Capped at +9999. | s16le | confirmed |
| SRAM | 7e5c | 2 | p1 rec free score best | Free-match record: best final score of one half-game, in thousands of points (半荘最高得点). Starts at 0 and only goes up, so it stays 0 while every result is negative. | s16le | confirmed |
| SRAM | 7e5e | 2 | p1 rec free hands won | Free-match record: hands won by the player (和了率 = this / hands played); capped at 999. | u16le | confirmed |
| SRAM | 7e60 | 1 | p1 rec free beat seat3 | Free-match record: half-games where the player finished above the player in the opposite seat (in versus mode: the other human); capped at 99. Only shown on the versus record. | u8 | confirmed |
| SRAM | 7e61 | 1 | p1 rec free lost seat3 | Free-match record: half-games where the player in the opposite seat finished above the player; capped at 99. | u8 | confirmed |
| SRAM | 7e62 | 16 | p1 rec tournament | Player file 1: Tournament-mode record, same 16-byte layout as the free-match record. | 16 bytes | likely |
| SRAM | 7e72 | 16 | p1 rec versus | Player file 1: Versus-mode record against the current link opponent, same layout; cleared when a new opponent is linked. The record screen also shows bytes 14-15 (wins/losses against that opponent) here. | 16 bytes | likely |
| SRAM | 7e82 | 16 | p1 rec versus total | Player file 1: Versus-mode lifetime totals, same layout; updated together with the versus record but never cleared. | 16 bytes | likely |
| SRAM | 7e92 | 16 | p1 unlocks | Player file 1: 16 flags (1 = unlocked) for opponents number 9 to 24 on the free-match opponent select screen; set when a tournament is won (each tournament unlocks its own group). | 16 x u8 0/1 | confirmed |
| SRAM | 7ea2 | 12 | p1 versus name | Player file 1: name of the last Versus (link) opponent, 6 characters in the same format as the player name. | u16le x6 | likely |
| SRAM | 7eae | 168 | p2 file | Player file 2: same 168-byte layout as player file 1 (offset +0xA8). | as file 1 | confirmed |
| SRAM | 7f56 | 168 | p3 file | Player file 3: same layout as player file 1 (offset +0x150). | as file 1 | confirmed |
| SRAM | 7ffe | 2 | tail unused | Last 2 bytes of the cartridge memory, not used. | - | unknown |
| SRAM | 0000 | 32256 | work area | Rest of the cartridge memory (0000-7DFF) is the game's working memory, not part of the save: it is rewritten at every power-on before being read. | - | confirmed |

## Saved fields (40)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x7e00-7e05 | 6 | save_header | code 4000:102c, 4000:f2db; diff test saves | 4000:102c(format),4000:f2db(option screen) |
| 0x7e06-7ead | 168 | player_file_1 | code 0x7e06 + file x 0xA8 everywhere; diff test saves | 4000:0ff1,4000:f5e9,4000:dda9,4000:de36,4000:df4a,4000:587c,4000:5910,4000:ee0a |
| 0x7eae-7f55 | 168 | player_file_2 | code | same as file 1 |
| 0x7f56-7ffd | 168 | player_file_3 | code | same as file 1 |
| 0x0400-040d | 14 | sram_7ca8 | - | 2 |
| 0x0410-0427 | 24 | sram_7cb8 | - | 2 |
| 0x2044-2058 | 21 | sram_215e | - | 6 |
| 0x2384-23b2 | 47 | sram_249e | - | 7 |
| 0x23b6-23ec | 55 | sram_24d0 | - | 7 |
| 0x2574-258a | 23 | sram_268e | - | 7 |
| 0x258e-25b6 | 41 | sram_26a8 | - | 8 |
| 0x269a-26d2 | 57 | sram_27b4 | - | 5 |
| 0x26d6-2700 | 43 | sram_27f0 | - | 5 |
| 0x2712-2726 | 21 | sram_282c | - | 6 |
| 0x27b0-27c0 | 17 | sram_28ca | - | 6 |
| 0x2adc-2b1a | 63 | sram_2bf6 | - | 6 |
| 0x2b24-2b48 | 37 | sram_2c3e | - | 7 |
| 0x2cac-2ccc | 33 | sram_2dc6 | - | 6 |
| 0x2ce6-2cfc | 23 | sram_2e00 | - | 6 |
| 0x2df2-2e3e | 77 | sram_2f0b | - | 6 |
| 0x2e42-2e56 | 21 | sram_2f5c | - | 6 |
| 0x2e9c-2eb0 | 21 | sram_2fb6 | - | 6 |
| 0x2eea-2efa | 17 | sram_3004 | - | 6 |
| 0x3242-32b0 | 111 | sram_335c | - | 6 |
| 0x3424-3442 | 31 | sram_353e | - | 6 |
| 0x3444-3462 | 31 | sram_355e | - | 6 |
| 0x346e-347c | 15 | sram_3588 | - | 6 |
| 0x3558-35ba | 99 | sram_3672 | - | 7 |
| 0x360a-3618 | 15 | sram_3724 | - | 7 |
| 0x3636-3646 | 17 | sram_3750 | - | 6 |
| 0x3658-3668 | 17 | sram_3772 | - | 6 |
| 0x39ae-39ec | 63 | sram_3ac8 | - | 5 |
| 0x39f0-3a16 | 39 | sram_3b0a | - | 5 |
| 0x3b8c-3b9c | 17 | sram_3ca6 | - | 5 |
| 0x3ba8-3bc2 | 27 | sram_3cc2 | - | 5 |
| 0x3bca-3be6 | 29 | sram_3ce4 | - | 5 |
| 0x3cc6-3d34 | 111 | sram_3de0 | - | 5 |
| 0x3d68-3d78 | 17 | sram_3e82 | - | 5 |
| 0x3d7c-3d8e | 19 | sram_3e96 | - | 5 |
| 0x3de6-3df4 | 15 | sram_3eff | - | 6 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 4000:102c | save_check_format | 7e00-7e05,  all 3 player files (via 4000:0ff1) |
| 4000:0ff1 | file_reset | player file N (168 bytes) |
| 4000:f5e9 | file_new_player | file+00 name,  +0c money=0,  +10 games=0,  +12 in_use=1 |
| 4000:f938 | file_screen_draw | - |
| 4000:dda9 | record_match_start | file+10 games_total,  rec[n]+0 games,  rec3+0 (versus) |
| 4000:de36 | record_hand_end | rec[n]+2 hands,  rec[n]+0c hands_won,  rec3 same |
| 4000:df4a | record_match_end | rec[n]+8 score_total,  +0a score_best,  +4..+7 places,  +0e/+0f vs seat 3; rec3 same in versus |
| 4000:54d2 | tournament_result | file+0c money,  file+8c..9b unlock flags |
| 4000:f2db | option_screen (part) | 7e02 BGM,  7e03 SE,  7e04 match music |
| 4000:ee0a | versus_link_setup | file rule set 3 (12 bytes),  rec2 cleared,  file+9c opponent name |
| 4000:e53d | rule_screen_draw | - |
| - | writes_34_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:0000 reset | reset | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:c6cb | writes_34_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:cd73 | load_sram_7ca8_etc_from_rom *(guessed)* | sram_7ca8, sram_7cb8 |
| 4000:fee8 | writes_25_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:ff3f | writes_34_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |

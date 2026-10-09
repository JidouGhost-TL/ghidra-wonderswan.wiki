# Tetris: save map

Part of [Tetris](Tetris#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (54 fields, 42 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x00 | 1 | ghost piece | Ghost piece option: 0 = ON, 1 = OFF | u8 | confirmed |
| cartridge EEPROM | 0x01 | 1 | hold | Hold option: 0 = ON, 1 = OFF | u8 | likely |
| cartridge EEPROM | 0x02 | 1 | next piece | Number of next pieces shown: 0 = OFF, 1-3 (default 3) | u8 | confirmed |
| cartridge EEPROM | 0x03 | 1 | option cursor | Position of the OPTION menu cursor when the save was made (0-9; 9 = EXIT). Loaded back but reset when the menu opens; not a setting | u8 | confirmed |
| cartridge EEPROM | 0x04 | 1 | bgm | Music option: 0 = ON, 1 = OFF | u8 | likely |
| cartridge EEPROM | 0x05 | 1 | se | Sound effects option: 0 = ON, 1 = OFF | u8 | likely |
| cartridge EEPROM | 0x06 | 3 | marathon 1 name | Marathon ranking, place 1: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x09 | 1 | marathon 1 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x0a | 4 | marathon 1 score | Marathon ranking, place 1: score (max 999,999,999) | u32le | confirmed |
| cartridge EEPROM | 0x0e | 3 | marathon 1 time | Marathon ranking, place 1: play time as hours, minutes, seconds | u8 x3 (h,m,s) | confirmed |
| cartridge EEPROM | 0x11 | 1 | marathon 1 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x12 | 2 | marathon 1 lines | Marathon ranking, place 1: lines | u16le | confirmed |
| cartridge EEPROM | 0x14 | 3 | marathon 2 name | Marathon ranking, place 2: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x17 | 1 | marathon 2 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x18 | 4 | marathon 2 score | Marathon ranking, place 2: score (max 999,999,999) | u32le | confirmed |
| cartridge EEPROM | 0x1c | 3 | marathon 2 time | Marathon ranking, place 2: play time as hours, minutes, seconds | u8 x3 (h,m,s) | confirmed |
| cartridge EEPROM | 0x1f | 1 | marathon 2 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x20 | 2 | marathon 2 lines | Marathon ranking, place 2: lines | u16le | confirmed |
| cartridge EEPROM | 0x22 | 3 | marathon 3 name | Marathon ranking, place 3: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x25 | 1 | marathon 3 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x26 | 4 | marathon 3 score | Marathon ranking, place 3: score (max 999,999,999) | u32le | confirmed |
| cartridge EEPROM | 0x2a | 3 | marathon 3 time | Marathon ranking, place 3: play time as hours, minutes, seconds | u8 x3 (h,m,s) | confirmed |
| cartridge EEPROM | 0x2d | 1 | marathon 3 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x2e | 2 | marathon 3 lines | Marathon ranking, place 3: lines | u16le | confirmed |
| cartridge EEPROM | 0x30 | 3 | 40lines 1 name | 40 lines ranking, place 1: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x33 | 1 | 40lines 1 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x34 | 4 | 40lines 1 score | 40 lines ranking, place 1: score | u32le | confirmed |
| cartridge EEPROM | 0x38 | 3 | 40lines 1 time | 40 lines ranking, place 1: clear time as hours, minutes, seconds (ranked by minutes then seconds; the hours byte is not updated) | u8 x3 (h,m,s) | confirmed |
| cartridge EEPROM | 0x3b | 1 | 40lines 1 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x3c | 3 | 40lines 2 name | 40 lines ranking, place 2: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x3f | 1 | 40lines 2 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x40 | 4 | 40lines 2 score | 40 lines ranking, place 2: score | u32le | confirmed |
| cartridge EEPROM | 0x44 | 3 | 40lines 2 time | 40 lines ranking, place 2: clear time as hours, minutes, seconds (ranked by minutes then seconds; the hours byte is not updated) | u8 x3 (h,m,s) | confirmed |
| cartridge EEPROM | 0x47 | 1 | 40lines 2 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x48 | 3 | 40lines 3 name | 40 lines ranking, place 3: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x4b | 1 | 40lines 3 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x4c | 4 | 40lines 3 score | 40 lines ranking, place 3: score | u32le | confirmed |
| cartridge EEPROM | 0x50 | 3 | 40lines 3 time | 40 lines ranking, place 3: clear time as hours, minutes, seconds (ranked by minutes then seconds; the hours byte is not updated) | u8 x3 (h,m,s) | confirmed |
| cartridge EEPROM | 0x53 | 1 | 40lines 3 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x54 | 3 | 3min 1 name | 3 minutes ranking, place 1: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x57 | 1 | 3min 1 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x58 | 4 | 3min 1 score | 3 minutes ranking, place 1: score | u32le | confirmed |
| cartridge EEPROM | 0x5c | 2 | 3min 1 lines | 3 minutes ranking, place 1: lines | u16le | confirmed |
| cartridge EEPROM | 0x5e | 3 | 3min 2 name | 3 minutes ranking, place 2: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x61 | 1 | 3min 2 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x62 | 4 | 3min 2 score | 3 minutes ranking, place 2: score | u32le | confirmed |
| cartridge EEPROM | 0x66 | 2 | 3min 2 lines | 3 minutes ranking, place 2: lines | u16le | confirmed |
| cartridge EEPROM | 0x68 | 3 | 3min 3 name | 3 minutes ranking, place 3: player initials, three letter codes | u8 x3 (letter index) | likely |
| cartridge EEPROM | 0x6b | 1 | 3min 3 pad | unused, always 0 | zero | confirmed |
| cartridge EEPROM | 0x6c | 4 | 3min 3 score | 3 minutes ranking, place 3: score | u32le | confirmed |
| cartridge EEPROM | 0x70 | 2 | 3min 3 lines | 3 minutes ranking, place 3: lines | u16le | confirmed |
| cartridge EEPROM | 0x72 | 2 | unused 72 | unused word: the writer stores the checksum one word past the data, skipping this word | never written | confirmed |
| cartridge EEPROM | 0x74 | 2 | checksum | XOR of the 57 data words (bytes 0x00-0x71) and the 8 words of the ROM text "Vanguard" (UTF-16, XOR 0x003c) | u16le | confirmed |
| cartridge EEPROM | 0x76 | 10 | unused 76 | unused | never written | confirmed |

## Saved fields (14)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x054e-05bf | 114 | save_image | code 4000:77b6/7a8d/7a41; diff s126/s127/s128 | 4000:77b6,4000:7a41,4000:9f58 |
| 0x054e | 1 | sv_ghost | code 4000:77d1; diff s127->s128 | 4000:77b6 |
| 0x054f | 1 | sv_hold | code 4000:77d7 | 4000:77b6 |
| 0x0550 | 1 | sv_next | code 4000:77dd; diff s126->s127 | 4000:77b6 |
| 0x0551 | 1 | sv_opt_cursor | code 4000:77e3 | 4000:77b6 |
| 0x0552 | 1 | sv_bgm | code 4000:77e9 | 4000:77b6 |
| 0x0553 | 1 | sv_se | code 4000:77ef | 4000:77b6 |
| 0x0554-05bf | 108 | sv_rankings | code 4000:77f2-79e0 | 4000:77b6 |
| 0x054e-054f | 2 | eep_000 | earlier: treated as one 2-byte field; DISPROVEN: bytes 054e/054f are two separate options (ghost, hold) | 18 |
| 0x0550 | 1 | eep_002 |  [earlier row; superseded by row above] | 7 |
| 0x0551 | 1 | eep_003 |  [earlier row; superseded by row above] | 2 |
| 0x0552 | 1 | eep_004 |  [earlier row; superseded by row above] | 3 |
| 0x0553 | 1 | eep_005 |  [earlier row; superseded by row above] | 2 |
| 0x0554-05be | 107 | eep_006 | earlier: one 107-byte field; refined: 0554-05bf rankings (see sv_rankings) | 2 |

## Game code that changes saved values (31)

| Address | Name | Updates |
|---|---|---|
| 4000:005f | eep_read_word | - |
| 4000:0106 | eep_write_word | - |
| 4000:7a41 | save_read_block | save_image 054e |
| 4000:7a8d | save_write_block | EEPROM words 0x00-0x38,  0x3a |
| 4000:7ad7 | save_check_verify | - |
| 4000:7b0c | save_check_compute | check word |
| 4000:77b6 | save_build_and_write | save_image 054e-05bf |
| 4000:72cb | save_load_or_default | options + ranking tables |
| 4000:6151 | option_menu | 0426, 0429, 042a, 042b, 042c, 042d |
| 4000:4e6b | rank_store_result | ranking record |
| 4000:4c20 | rank_find_place | 0536,  shifts records |
| 4000:3bb7 | name_entry | record name bytes,  then 4000:4e6b + 4000:77b6 |
| 4000:35fc | score_lines_update | 040f-0412,  0423 |
| 4000:a3d5 | play_clock | 0419, 041a, 041b |
| 4000:0d18 | set_v0423_const *(guessed)* | - |
| 4000:1b5a | set_v041b_const *(guessed)* | - |
| 4000:1c24 | set_v041b_const *(guessed)* | - |
| 4000:1cf6 | set_v0419_const *(guessed)* | - |
| 4000:326f | load_eep_000_from_rom *(guessed)* | eep_000 |
| 4000:3380 | set_eep_000_const *(guessed)* | eep_000 |
| 4000:35fc | add_to_eep_000 *(guessed)* | -, eep_000 |
| 4000:3aa6 | set_eep_000_const *(guessed)* | eep_000 |
| 4000:3bb7 | add_sub_eep_000_work *(guessed)* | -, eep_000_work |
| 4000:4e6b | update_eep_000_work_etc *(guessed)* | eep_000_work, eep_002_work |
| 4000:6151 | add_sub_eep_002_work_etc *(guessed)* | eep_000_work, eep_002_work, eep_003_work, eep_004_work, eep_005_work |
| 4000:72cb | update_eep_000_work_etc *(guessed)* | eep_000_work, eep_002_work, eep_003_work, eep_004_work, eep_005_work |
| 4000:77b6 | update_eep_000_etc *(guessed)* | eep_000, eep_002, eep_003, eep_004, eep_005 |
| 4000:7a41 | write_eep_000_etc *(guessed)* | eep_000, eep_002, eep_004, eep_006 |
| 4000:9f20 | write_eep_000_work_etc *(guessed)* | eep_000_work, eep_002_work |
| 4000:9f58 | writes_6_vars_eep_000_etc *(guessed)* | eep_000, eep_002, eep_003, eep_004, eep_005, eep_006 |
| 4000:a3d5 | add_sub_v0419 *(guessed)* | - |

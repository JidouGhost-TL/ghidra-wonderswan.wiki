# Taikyoku Igo: Heisei Kiin: save map

Part of [Taikyoku Igo: Heisei Kiin](Taikyoku-Igo-Heisei-Kiin#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (52 fields, 26 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x12 | init data a | Program data filled from the cartridge at a fresh start (no valid key); kept as-is when a suspended game is resumed | mixed | confirmed |
| cartridge SRAM | 0x0012 | 0x4 | random seed | Random number state used by the game (changes almost every frame); restored on resume | u32le | confirmed |
| cartridge SRAM | 0x0016 | 0x2 | unknown 0016 | Not decoded (read at power-on by 8330:0027, zero in all saves) | u16le | guessed |
| cartridge SRAM | 0x0018 | 0x6 | display layers | Copy of which screen layers (background, foreground, sprites) are switched on, one word each | u16le[3] | confirmed |
| cartridge SRAM | 0x001e | 0x1c6 | init data b | Rest of the program data filled from the cartridge at a fresh start; not decoded | mixed | likely |
| cartridge SRAM | 0x01e4 | 0x20 | resume key | Save marker: the Shift-JIS text ワンダースワン版囲碁のキーワード. Written only by 保存終了. At power-on it is compared with the copy in the cartridge program: if equal the game resumes from memory, otherwise all memory from 0x01e4 to 0xcad3 is cleared and a new session starts. Either way it is overwritten with 0xFF right after the check, so a suspended game can be resumed once | sjis[32] | confirmed |
| cartridge SRAM | 0x0204 | 0x10 | unknown 0204 | Not decoded; zero in all saves | - | guessed |
| cartridge SRAM | 0x0214 | 0x2 | halted after save | 1 after 保存終了: the main loop stops running the game so the player can switch off. Reset to 0 at every power-on | u16le | confirmed |
| cartridge SRAM | 0x0216 | 0x2 | resumed flag | 1 when this power-on found a valid key and is resuming; 0 for a new session (value in the save is the one from the session that saved, overwritten at boot) | u16le | confirmed |
| cartridge SRAM | 0x0218 | 0x112 | system area a | Not decoded: sound, timers and task bookkeeping | mixed | guessed |
| cartridge SRAM | 0x032a | 0x4 | frame counter | Frame counter increased by the vertical blank interrupt; used to time the main loop | u32le | confirmed |
| cartridge SRAM | 0x032e | 0x2 | tick counter | Second counter increased every interrupt | u16le | likely |
| cartridge SRAM | 0x0330 | 0x6e4 | system area b | Not decoded: display, input and task records of the running screens | mixed | guessed |
| cartridge SRAM | 0x0a14 | 0x18 | menu task | Record of the in-game function menu (機能メニュー): +0 state word (0x0a28 menu open, 0x1b58 saved and halted), +0x12 sound/flag word, +0x16 cursor item (5 = 保存終了). This is why a resumed game reopens with the menu on screen | struct | confirmed |
| cartridge SRAM | 0x0a2c | 0xbd | unknown 0a2c | Not decoded; part of it differs between the 9-line and 13-line games | mixed | guessed |
| cartridge SRAM | 0x0ae9 | 0x169 | board | The Go board as shown on screen: one byte per point, 0 empty, 1 black, 2 white, 0xFF off the board. Point (x, y) is at 0x0ae9 + 19*y + x with y = 0 the bottom row as shown; rows are 19 bytes long whatever the board size, the unused part of each row is 0xFF | u8[19*19] | likely |
| cartridge SRAM | 0x0c52 | 0x3c | unknown 0c52 | Not decoded | mixed | guessed |
| cartridge SRAM | 0x0c8e | 0x172 | board copy 1 | Second copy of the board in the same layout (0x0c8e + 0x50 = centre point); likely the computer player's working copy | u8[] | likely |
| cartridge SRAM | 0x0e00 | 0x74e | unknown 0e00 | Not decoded (includes buffers for the link cable game settings at 0x134a/0x144a) | mixed | guessed |
| cartridge SRAM | 0x154e | 0x4 | size record ptr | Far pointer to the cartridge record for the chosen board size (offset 0x000c for 9 lines, 0x001e for 13 lines, segment 0xc1be); word +8 of that record is the line count | u16le offset + u16le segment | confirmed |
| cartridge SRAM | 0x1552 | 0x2 | play mode | Play mode; 0 in every save made against the computer (another value is set by the title menu, probably the two-player link mode) | u16le | guessed |
| cartridge SRAM | 0x1554 | 0x2 | unknown 1554 | Not decoded; zero | u16le | guessed |
| cartridge SRAM | 0x1556 | 0x2 | music on | Background music switch from 各種設定 (1 = on): when 0 the tune is not started | u16le | likely |
| cartridge SRAM | 0x1558 | 0x2 | sound effects on | Sound effect switch from 各種設定 (1 = on) | u16le | likely |
| cartridge SRAM | 0x155a | 0x2 | black is computer | Who plays black: 0 = the player (1P), 1 = the computer | u16le | confirmed |
| cartridge SRAM | 0x155c | 0x2 | com level | Computer strength, 0-3 shown as level 1-4 | u16le | confirmed |
| cartridge SRAM | 0x155e | 0x2 | board size index | Board size choice: 0 = 9 lines, 1 = 13 lines | u16le | confirmed |
| cartridge SRAM | 0x1560 | 0x2 | handicap index | Handicap choice 0-9: 0 = even game (互先, komi 6), 1 = 定先 (no komi), 2-9 = that many handicap stones | u16le | confirmed |
| cartridge SRAM | 0x1562 | 0x2 | setting 5 | Fifth setup value sent with the link cable settings; default 10; meaning not decoded | u16le | guessed |
| cartridge SRAM | 0x1564 | 0x8 | music state | Current tune number, its length and a countdown to restart it | u16le[4] | likely |
| cartridge SRAM | 0x156c | 0x2 | clock running | 1 while a player's clock is running, 0 when stopped (menus, end of game) | u16le | likely |
| cartridge SRAM | 0x156e | 0x2 | clock side | Whose clock is counting: 0 = black, 1 = white, 0xFFFF = none | u16le | confirmed |
| cartridge SRAM | 0x1570 | 0x4 | black time | Black's total thinking time in frames (about 75 per second), shown as hh:mm:ss | u32le | confirmed |
| cartridge SRAM | 0x1574 | 0x4 | white time | White's total thinking time in frames | u32le | confirmed |
| cartridge SRAM | 0x1578 | 0x12 | unknown 1578 | Not decoded; small counters that change after moves | mixed | guessed |
| cartridge SRAM | 0x158a | 0x2 | move count | Number of moves played (passes included); the undo command 待った takes 2 off | u16le | confirmed |
| cartridge SRAM | 0x158c | 0x1a6 | side record black | Game record block 1 (0x1a5 bytes cleared at game start, plus one spare byte); contains a board copy at 0x158d + 19*y + x | struct | likely |
| cartridge SRAM | 0x1732 | 0x1a6 | side record white | Game record block 2, same shape as block 1, board copy at 0x1733 | struct | likely |
| cartridge SRAM | 0x18d8 | 0x2 | side to move | Colour to move: 1 = black, 2 = white | u16le | likely |
| cartridge SRAM | 0x18da | 0x4 | unknown 18da | Two words set to 2 and 1 at game start; not decoded | u16le[2] | guessed |
| cartridge SRAM | 0x18de | 0x2 | board lines | Board size in lines (9 or 13), copied from the board size record | u16le | confirmed |
| cartridge SRAM | 0x18e0 | 0x2 | handicap stones | Number of handicap stones from the handicap table | u16le | confirmed |
| cartridge SRAM | 0x18e2 | 0x2 | komi | Komi in whole points from the handicap table (6 for an even game, 0 otherwise) | u16le | confirmed |
| cartridge SRAM | 0x18e4 | 0x14 | game counters | Ten words cleared at game start (one set to 1); probably captured stone counts (揚浜) and pass/end flags; not separated | u16le[10] | guessed |
| cartridge SRAM | 0x18f8 | 0x1c | unknown 18f8 | Not decoded | mixed | guessed |
| cartridge SRAM | 0x1914 | 0x2 | com random | Random number used by the computer player | u16le | confirmed |
| cartridge SRAM | 0x1916 | 0x2 | com random calls | Number of random draws since seeding | u16le | confirmed |
| cartridge SRAM | 0x1918 | 0xb1bc | work area | Large working area: evaluation boards and lists of the computer player, move lists and display buffers (many board-shaped tables change after each move). Not decoded field by field; the game needs all of it to resume | mixed | guessed |
| cartridge SRAM | 0xcad4 | 0x252c | unused | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0xf000 | 0xae0 | stack | Processor stack area; contents are left over from the moment of saving and are not used on resume (the stack is reset at power-on) | - | confirmed |
| cartridge SRAM | 0xfae0 | 0x10520 | unused high | Not used; stays zero (cartridge memory is 1 Mbit, the game only uses the first 64 KB window) | - | confirmed |
| built-in EEPROM | 0x0000 | 0x80 | not used | Not written by this game (only the console owner data is there); identical before and after saving | - | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x101e4 | 0x20 | sram_resume_key | code 8000:0122 write, 8000:002b compare, 8000:0038 wipe FF; diff test saves/test saves/test saves | 8000:0122,8000:0038 |
| 0x10214 | 2 | halted_after_save | code 8c79:03ea, 8000:00cf, 8000:010f | 8c79:03ea,8000:00cf |
| 0x10216 | 2 | resumed_flag | code 8000:00d5, 8c79:04b8 | 8000:00d5 |

## Game code that changes saved values (10)

| Address | Name | Updates |
|---|---|---|
| 8000:0122 | save_write_resume_key | sram_resume_key |
| 8000:0000 | boot_check_resume | resumed_flag, halted_after_save, sram 0000-01e3 (init copy), sram 01e4-cad3 (clear) |
| 8c79:0122 | ingame_menu_task | menu_task, halted_after_save, sram_resume_key (via 8000:0122) |
| 8a24:01ba | apply_setup_settings | black_is_com, com_level, board_size_idx, handicap_idx, size_record_ptr |
| 8a24:038a | apply_link_settings | black_is_com, com_level, board_size_idx, handicap_idx, setting5, size_record_ptr |
| 89da:0002 | new_game_init | move_count, side_record_1, side_record_2, side_to_move, board_lines, handicap_stones, komi, game_counters |
| 8937:023d | clock_tick | player_time[clock_side] |
| 8b26:02a5 | end_turn | move_count, turn record fields |
| 8e32:015d | com_random_next | com_rng, com_rng_count |
| 82aa:0505 | random_next | rng_seed |

# Uchuu Senkan Yamato: save map

Part of [Uchuu Senkan Yamato](Uchuu-Senkan-Yamato#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (48 fields, 20 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Unused; zero in every observed state, no code reads it | - | likely |
| cartridge SRAM | 0x0010 | 2 | file1 check | File 1 check word: low byte = XOR of the 0x1A3 bytes from 0x0012, high byte = 8-bit sum of the same bytes | u16le (xor8 \| sum8<<8) | confirmed |
| cartridge SRAM | 0x0012 | 6 | file1 magic | Signature "YAMATO"; a file is valid only when the check word and this text both match | ascii | confirmed |
| cartridge SRAM | 0x0018 | 1 | f1 unknown 18 | Unknown (zero in all observed states; cleared at new game) | u8 | guessed |
| cartridge SRAM | 0x0019 | 1 | f1 stage | Current stage number (2 = the stage shown as STAGE 02-1); also picks the stage title on the load screen | u8 | confirmed |
| cartridge SRAM | 0x001a | 1 | f1 stage part | Part within the stage (the "-1" of STAGE 02-1); reset to 1 whenever the stage changes | u8 | likely |
| cartridge SRAM | 0x001b | 1 | f1 unknown 1b | Unknown (zero; cleared at new game) | u8 | guessed |
| cartridge SRAM | 0x001c | 1 | f1 unknown 1c | Unknown; set to 1 when a new game starts | u8 | guessed |
| cartridge SRAM | 0x001d | 2 | f1 turn | Battle turn number (set to 1 at battle start, counts up during the battle) | u16le | likely |
| cartridge SRAM | 0x001f | 1 | f1 battle phase | Battle phase / side flag (0 at battle start, toggles 0/1 during battle) | u8 | guessed |
| cartridge SRAM | 0x0020 | 1 | f1 units active | Number of own units still in action (recounted over the 49 unit records) | u8 | likely |
| cartridge SRAM | 0x0021 | 1 | f1 units start | Number of own units at battle start | u8 | likely |
| cartridge SRAM | 0x0022 | 1 | f1 units pct | Remaining force in percent: 100 * units_active / units_start | u8 | confirmed |
| cartridge SRAM | 0x0023 | 2 | f1 unknown 23 | Unknown (zero) | - | guessed |
| cartridge SRAM | 0x0025 | 1 | f1 unknown 25 | Unknown; set to 0x20 at new game | u8 | guessed |
| cartridge SRAM | 0x0026 | 1 | f1 unknown 26 | Unknown; set to 0x20 at new game | u8 | guessed |
| cartridge SRAM | 0x0027 | 2 | f1 day index a | Day counter, first part: (this + next field) indexes the calendar table that gives days left and the date | u16le | likely |
| cartridge SRAM | 0x0029 | 2 | f1 day index b | Day counter, second part (see above) | u16le | likely |
| cartridge SRAM | 0x002b | 2 | f1 days left | Days left until Earth is destroyed (shown as "あと369日") | u16le | confirmed |
| cartridge SRAM | 0x002d | 2 | f1 year | In-game calendar year (2199) | u16le | confirmed |
| cartridge SRAM | 0x002f | 1 | f1 month | In-game calendar month (10) | u8 | confirmed |
| cartridge SRAM | 0x0030 | 1 | f1 day | In-game calendar day of month (3) | u8 | confirmed |
| cartridge SRAM | 0x0031 | 2 | f1 unknown 31 | Unknown (zero) | - | guessed |
| cartridge SRAM | 0x0033 | 1 | f1 unknown 33 | Unknown; 0xFF at new game | u8 | guessed |
| cartridge SRAM | 0x0034 | 0x91 | f1 unknown 34 | Unknown (zero in all observed states) | - | guessed |
| cartridge SRAM | 0x00c5 | 0x20 | f1 stage flags | Per-stage flags: entry picked through a ROM table by stage number is set to 1 (byte 0x00C6 = 1 after stage 1) | u8 array | likely |
| cartridge SRAM | 0x00e5 | 1 | f1 cleared flag | Game-cleared flag: when set the title/load menus offer an extra entry and the 16 bytes that follow are all set to 1 | u8 bool | likely |
| cartridge SRAM | 0x00e6 | 0x10 | f1 unlock flags | 16 unlock flags (3 set at new game, all set once the game is cleared); probably the bonus menu contents | u8 array | likely |
| cartridge SRAM | 0x00f6 | 0x19 | f1 unknown f6 | Unknown (zero in all observed states) | - | guessed |
| cartridge SRAM | 0x010f | 2 | f1 settings copy | Copy of two always-1 game bytes (RAM 0x13dd/0x13de) taken at save time and restored on load; if the second is 0 the game runs an extra init on load | u8,u8 | likely |
| cartridge SRAM | 0x0111 | 1 | f1 unknown 111 | Unknown; 0xFF from early in stage 1 | u8 | guessed |
| cartridge SRAM | 0x0112 | 2 | f1 materials | MATERIALS (shown on the load screen, 4 digits) | u16le | confirmed |
| cartridge SRAM | 0x0114 | 1 | f1 crew | CREW count (114 at new game) | u8 | confirmed |
| cartridge SRAM | 0x0115 | 1 | f1 lost | LOST count (crew lost) | u8 | confirmed |
| cartridge SRAM | 0x0116 | 0x1a | f1 unknown 116 | Unknown (zero) | - | guessed |
| cartridge SRAM | 0x0130 | 7 | f1 unknown 130 | Unknown; set to 06 01 00 08 08 08 08 at new game | u8 x7 | guessed |
| cartridge SRAM | 0x0137 | 0x66 | f1 unknown 137 | Unknown (zero) | - | guessed |
| cartridge SRAM | 0x019d | 0x16 | f1 ship slots | 22-entry table: battle unit number assigned to each ship, 0xFF = none (first entry 0xFF, second 1 in a test save) | u8 array | likely |
| cartridge SRAM | 0x01b3 | 2 | f1 unknown 1b3 | Unknown; cleared by c000:4333 | u16le | guessed |
| cartridge SRAM | 0x01b5 | 0x1a5 | file2 | File 2: same layout as File 1 (0x0010-0x01B4) shifted by 0x1A5; check word at 0x01B5, "YAMATO" at 0x01B7 | as File 1 | confirmed |
| cartridge SRAM | 0x035a | 0x1a5 | file1 backup | Backup copy of File 1, written right after it; used to restore File 1 at power-on if File 1 fails its check (both erased if both fail) | as File 1 | confirmed |
| cartridge SRAM | 0x04ff | 0x1a5 | file2 backup | Backup copy of File 2 (same rule) | as File 1 | confirmed |
| cartridge SRAM | 0x06a4 | 2 | suspend check | Suspend (中断) record check word: XOR8 \| SUM8<<8 over the 0xCEE bytes from 0x06A6 | u16le | confirmed |
| cartridge SRAM | 0x06a6 | 6 | suspend magic | Signature "YAMATO" of the suspend record; when valid the title offers 再開 (resume) | ascii | confirmed |
| cartridge SRAM | 0x06ac | 0xf9 | suspend main | Same main game block as File 1 0x0018-0x0110 | as File 1 | confirmed |
| cartridge SRAM | 0x07a5 | 0xa4 | suspend fleet | Same block as File 1 0x0111-0x01B4 | as File 1 | confirmed |
| cartridge SRAM | 0x0849 | 0xb4b | suspend battle | Full battle/map state at the moment of suspending (unit records etc.) | raw | confirmed |
| cartridge SRAM | 0x1394 | 0x6c6c | work memory | Not save data: the game uses the rest of the cartridge RAM as working memory (the live copy of the save blocks sits at 0x13DF/0x14D8/0x1697) | - | confirmed |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010-101b4 | 0x1a5 | sram_file1 | code c000:cb3d; recomputed check a test save; boot read trace c000:cabd | c000:cb3d |
| 0x101b5-10359 | 0x1a5 | sram_file2 | code c000:cbcf; extra natural save a test save | c000:cb3d |
| 0x1035a-104fe | 0x1a5 | sram_file1_backup | code c000:cbb1, c000:cd4f | c000:cb3d,c000:cd4f |
| 0x104ff-106a3 | 0x1a5 | sram_file2_backup | code c000:cc2d, c000:cd4f | c000:cb3d,c000:cd4f |
| 0x106a4-11393 | 0xcf0 | sram_suspend | code c000:ce9c/c000:cf2b; recomputed a test save | c000:ce9c |

## Game code that changes saved values (23)

| Address | Name | Updates |
|---|---|---|
| c000:cb3d | save_file_write | sram_file1\|sram_file2 (BL=0/1) and its backup |
| c000:cc4d | load_file | game_block_a, game_block_b, game_flag_13dd/13de |
| c000:ca85 | file_check_calc (far entry, sets DS) | AX |
| c000:caa2 | file_check_calc_body | AX = xor8 \| sum8<<8 |
| c000:cac6 | file_is_valid (CF=1 valid) | CF |
| c000:cce5 | file_erase | file and its backup (BL=0/1) |
| c000:cd4f | power_on_check_repair | sram_file1/2 and backups |
| c000:ce02 | copy_file_to_backup | sram_file1_backup\|sram_file2_backup |
| c000:ce42 | suspend_check_calc | AX |
| c000:ce5a | suspend_is_valid | CF |
| c000:ce9c | suspend_write | sram_suspend |
| c000:cf2b | suspend_load | game_block_a, game_block_b, battle_state |
| d000:0822 | cleared_unlock_all | file 0xe6-0xf5 (+backup,  check) |
| d000:06c2 | title_menu_build | menu flags 1000:3ca7.. |
| 4000:84c6 | load_screen_fill (inside a larger routine) | screen |
| 6000:1dc5 | new_game_init | game_block_a, game_block_b (defaults: stage 1,  part 1,  crew 114 ...) |
| c000:4195 | stage_advance | stage_no, stage_part |
| c000:4177 | mark_stage_flag | stage_flags |
| c000:b9a3 | calendar_from_day | days_left, cal_year, cal_month, cal_day |
| c000:ba92 | count_active_units | units_active |
| c000:bac4 | units_percent | units_pct |
| c000:c1ee | battle_setup | battle_state cleared,  units_start |
| 6000:2188 | battle_turn_init | battle_turn=1, battle_phase=0 |

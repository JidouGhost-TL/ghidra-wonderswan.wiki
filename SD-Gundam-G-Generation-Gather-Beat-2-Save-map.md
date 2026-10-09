# SD Gundam G Generation: Gather Beat 2: save map

Part of [SD Gundam G Generation: Gather Beat 2](SD-Gundam-G-Generation-Gather-Beat-2#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (34 fields, 13 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x3000 | work area | Scratch memory the game uses while running (map, units, menus). Rebuilt at power-on; not part of a save file, but the save copies several of its tables. | mixed | confirmed |
| cartridge SRAM | 0x3000 | 0x2 | magic | Save file marker, the letters "MT". A file without it shows NO DATA. | ascii | confirmed |
| cartridge SRAM | 0x3002 | 0x1 | format version | Always 4; files with another value are ignored. | u8 | confirmed |
| cartridge SRAM | 0x3003 | 0x1 | turn | Battle turn at the moment of saving (1-99). 0 means the file was saved between stages, outside a battle. | u8 | confirmed |
| cartridge SRAM | 0x3004 | 0x1 | settings | Two on/off settings (bit 0 and bit 1), toggled on a settings screen. | bitflags | likely |
| cartridge SRAM | 0x3005 | 0x1 | stage | Current stage number; the file screen prints the stage name from it (0 = Earth orbit, the first stage). | u8 | confirmed |
| cartridge SRAM | 0x3006 | 0x4 | play time | Total play time in frames (75 per second), shown as hours and minutes; stops at 27,000,000 (100 hours). | u32le | confirmed |
| cartridge SRAM | 0x300A | 0x320 | list A (80 x 10 bytes) | 80 entries of 10 bytes, copied from the first 10 bytes of each 16-byte entry of a work table; 4 entries used in this save. Meaning not yet identified (probably the player's units/pilots taking part). | records | guessed |
| cartridge SRAM | 0x332A | 0xa00 | map units (80 x 32 bytes) | Table of up to 80 units on the battle map (kind, position, status flags), copied whole. | records | likely |
| cartridge SRAM | 0x3D2A | 0x410 | unit index list (104 x 10 bytes) | 104 entries of 10 bytes linking map slots to the unit table (byte 4 of each entry = unit number). | records | likely |
| cartridge SRAM | 0x413A | 0x168 | list B (120 x 3 bytes) | 120 entries of 3 bytes (first 3 of each 4-byte work entry); 0xFF = empty. All empty in this save. Meaning not identified. | records | guessed |
| cartridge SRAM | 0x42A2 | 0x60 | teams (3 x 32 bytes) | Three team records of 32 bytes; each has its own number (or 0xFF if unused) and 5 member places (0xFF = empty). | records | likely |
| cartridge SRAM | 0x4302 | 0x28 | list C (40 bytes) | 40 one-byte values, all set to 1 at new game. Meaning not identified. All 0 in this save. | u8[40] | guessed |
| cartridge SRAM | 0x432A | 0x4 | supply points | Supply points (the money used between stages); shown on the file screen. A new campaign starts with 90000. | u32le | confirmed |
| cartridge SRAM | 0x432E | 0x66 | block D (102 bytes) | 102 bytes copied whole from a work area. Meaning not identified. | bytes | guessed |
| cartridge SRAM | 0x4394 | 0x9 | block E (9 bytes) | Nine single-byte values from RAM 0x06FC and 0x06FE-0x0705 (0x06FD is skipped). Meaning not identified. | u8[9] | guessed |
| cartridge SRAM | 0x439D | 0x64 | progress flags | Story/event flags (800 bits), cleared at new game. Bit 7 of byte 0x1A marks a cleared game (mark on the file screen); bit 5 of byte 0x10 is also checked when picking files. | bitflags | likely |
| cartridge SRAM | 0x4401 | 0x8 | two totals | Two 32-bit running totals kept by the battle code (meaning not identified; possibly score-type tallies). | u32le x2 | guessed |
| cartridge SRAM | 0x4409 | 0x9 | block F (9 bytes) | Nine bytes copied from a work area. Meaning not identified. | bytes | guessed |
| cartridge SRAM | 0x4412 | 0x100 | stage block | Stage-specific block whose source and length come from a pointer the stage script sets (RAM 0x1820); at most up to 0x4511. Meaning not identified. | bytes | guessed |
| cartridge SRAM | 0x4512 | 0x2 | value G | 16-bit value from work 0x2C10 (reset to 0xFF at battle start; set by b000:11ff and b000:6043). test save: 0x0040. | u16le | guessed |
| cartridge SRAM | 0x4514 | 0x1 | counter H | Counter from work 0x2C1A (counts up in b000:185c, reset in d000:d3c8). | u8 | guessed |
| cartridge SRAM | 0x4515 | 0x4 | total I | 32-bit total from work 0x2C1C (added to in d000:b058, zeroed in 8000:0d07). | u32le | guessed |
| cartridge SRAM | 0x4519 | 0x2 | value J | 16-bit value from work 0x29F4, added to unit numbers when the stage places units. | u16le | guessed |
| cartridge SRAM | 0x451B | 0xb4 | battle unit list (up to 60 x 3 bytes) | Three bytes (bytes 2, 4, 5 of each 10-byte work entry) for each entry counted at 0x45CF; written only when the turn byte is not 0 (in battle). | records | likely |
| cartridge SRAM | 0x45CF | 0x1 | battle unit count | Number of entries used in the list at 0x451B (stage loader: units placed minus 80). | u8 | confirmed |
| cartridge SRAM | 0x45D0 | 0x1 | difficulty | Difficulty/mode; the file screen shows one of two labels from it (0 = Normal). Set to 1 when a new game is started from cleared data. | u8 | likely |
| cartridge SRAM | 0x45D1 | 0x1 | event pick | Event/message number chosen by b000:1607 (0x1E, 0x21 or a random pick). Meaning not identified. | u8 | guessed |
| cartridge SRAM | 0x45D2 | 0x2c | unused | Not written; zero (the whole file is cleared before writing). | zero | confirmed |
| cartridge SRAM | 0x45FE | 0x2 | check value | CRC-16 (reflected CCITT polynomial, start 0xFFFF, result inverted; same as CRC-16/X-25) over the 0x15FE bytes from 0x3000 to 0x45FD. Bad value = NO DATA. | u16le | confirmed |
| cartridge SRAM | 0x4600 | 0x1600 | file 2 (DATA2) | Second save file, same layout as 0x3000-0x45FF. Empty in this save. | slot | confirmed |
| cartridge SRAM | 0x5C00 | 0x1600 | file 3 (DATA3) | Third save file, same layout. Empty in this save. | slot | confirmed |
| cartridge SRAM | 0x7200 | 0xe00 | work area 2 | A few bytes change here during play (opening scenes); not part of any save file. | unknown | likely |
| built-in EEPROM | 0x0000 | 0x800 | not used | The game does not save to the console's internal memory. | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x13000-145ff | 5632 | save_file_1 | code d000:b6bc/b6ff; diff a test save vs blank; CRC recomputed | d000:b6bc,d000:b6ff |
| 0x145fe | 2 | save_crc16 | recomputed test saves | d000:b6bc |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| d000:b6bc | save_file_write | save_file (clear 0x1600),  save_crc16 |
| d000:b6ff | save_file_fill | save header,  all blocks |
| d000:bacf | save_list_a | save+0x000a |
| d000:bc47 | save_list_b | save+0x113a |
| d000:bd55 | save_block_e | save+0x1394 |
| d000:be48 | save_flags_and_stage_block | save+0x139d, save+0x1412 |
| d000:bed6 | save_block_f_value_g | save+0x1409, save+0x1512 |
| d000:bf58 | save_battle_units | save+0x151b |
| 8000:0114 | crc16_x25 | - |
| d000:b8bc | load_file | all RAM sources |
| d000:b919 | load_file_restore | inverse of d000:b6ff |
| d000:c10b | any_valid_file | - |
| d000:c75d | file_screen_entry | - |
| d000:c1ff | file_menu | current_file |
| a000:c4e9 | battle_menu_save | save_file |
| 8000:04fd | frame_interrupt | play_time_frames |
| 8000:0e63 | battle_loop | battle_turn |
| 7000:1a5e | new_campaign_setup | supply_points, team_records, list_c |
| 7000:2750 | new_game_start | progress_flags, stage_number, difficulty_mode |
| 7000:4883 | spend_supply_points | supply_points |
| b000:1e54 | stage_unit_setup | map_units, unit_index_list, battle_unit_count |

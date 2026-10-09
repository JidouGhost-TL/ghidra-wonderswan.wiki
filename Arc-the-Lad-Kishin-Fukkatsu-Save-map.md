# Arc the Lad: Kishin Fukkatsu: save map

Part of [Arc the Lad: Kishin Fukkatsu](Arc-the-Lad-Kishin-Fukkatsu#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (56 fields, 17 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 16 | unused | Never written; zero in every state | - | likely |
| cartridge SRAM | 0010 | 16 | signature | Fixed text ' sweet-and-sour ' marking the memory as formatted. Checked at every power-on; if it does not match, all 32 KB are cleared and the signature is written again | ascii | confirmed |
| cartridge SRAM | 0020 | 8 | file 1 marker | Text 'CHONGARA' written when file 1 is saved; file 1 counts as present only if this marker and the checksum both match | ascii | confirmed |
| cartridge SRAM | 0028 | 2 | location | Map the party is on: high byte = area, low byte = room/sub-map (0x0702 in the natural save, the bedroom). The area picks the place name shown in the save list and the field menu (here ギスレム) | u16le | confirmed |
| cartridge SRAM | 002a | 2 | unknown (word after location) | Set to 0 when a new game starts; 0 in the natural save | u16le | guessed |
| cartridge SRAM | 002c | 2 | current music (probably) | Number passed to the music/sound starter; 0x0c in the natural save | u16le | guessed |
| cartridge SRAM | 002e | 96 | unknown (story/event area) | Mostly zero; one byte (0x35 = f0) set in the natural save. Probably story progress flags | bytes | guessed |
| cartridge SRAM | 008e | 9 | three 3-byte entries | Table of three entries of 3 bytes; the game searches the first byte of each for an id, 0 = free entry. Meaning not identified (all zero in the natural save) | 3 x 3 bytes | likely |
| cartridge SRAM | 0097 | 4 | unknown | Zero in the natural save | bytes | guessed |
| cartridge SRAM | 009b | 3 | unknown (ff ff ff) | Set to ff ff ff when a new game starts | bytes | likely |
| cartridge SRAM | 009e | 7 | unknown | Zero in the natural save | bytes | guessed |
| cartridge SRAM | 00a5 | 1 | extra-block flag | When set, the 56-byte block at 055e-0595 is shown with the save list entry; cleared or set by the save menu. Meaning not identified; 0 in the natural save | u8 | guessed |
| cartridge SRAM | 00a6 | 2 | unknown setting (0x0100 at start) | Set to 0x0100 at new game; subtracted from screen values by f000:6834 | u16le | guessed |
| cartridge SRAM | 00a8 | 2 | window colour | Colour of the message/menu windows as a 12-bit colour (0x666 grey at new game). Written into the palette each time windows are drawn | u16le (0x0RGB) | confirmed |
| cartridge SRAM | 00aa | 1 | flags | Bit flags; bit 2 changes how the save/load menu behaves. 0 in the natural save | bitflags | guessed |
| cartridge SRAM | 00ab | 1 | unknown setting (7 at start) | Set to 7 at new game, 1 in the natural save | u8 | guessed |
| cartridge SRAM | 00ac | 6 | party | The three party places, each the number of a character record (0-7), ffff = empty. Natural save: 0000 ffff ffff (one member). The save list shows the level/HP/MP of these characters | 3 x u16le | confirmed |
| cartridge SRAM | 00b2 | 498 | unknown (items/flags area) | Mostly zero; 0189 = 02 and 01aa = d7 in the natural save. A byte table starting at 00b2 is read and written by the game (b000:0397-047c); probably items and story flags | bytes | guessed |
| cartridge SRAM | 02a4 | 1 | play time: hours | Hours of play time (shown in the save list as HH:MM) | u8 | confirmed |
| cartridge SRAM | 02a5 | 1 | play time: minutes | Minutes 0-59 | u8 | confirmed |
| cartridge SRAM | 02a6 | 1 | play time: seconds | Seconds 0-59 | u8 | confirmed |
| cartridge SRAM | 02a7 | 1 | play time: 1/76 s | Frame counter within the second (0-75) | u8 | confirmed |
| cartridge SRAM | 02a8 | 1 | party X position | Party column on the map in 24-pixel tiles | u8 | likely |
| cartridge SRAM | 02a9 | 1 | party Y position | Party row on the map in 24-pixel tiles | u8 | likely |
| cartridge SRAM | 02aa | 1 | unknown | Zero | u8 | guessed |
| cartridge SRAM | 02ab | 1 | unknown (entry/facing number) | Copied from a value 0-5 when a map is entered; used to pick the spot on one special map | u8 (written as a word) | guessed |
| cartridge SRAM | 02ac | 688 | character records | Eight character records of 86 bytes (0x56), character n at 02ac + n*0x56. Record 0 is the hero; the others hold the prologue characters. Rows below give the offsets inside one record | 8 x 86 bytes | confirmed |
| cartridge SRAM | 02ac+n*56+00 | 1 | character: unknown | 0 in all records (in record 0 this byte is also the high byte of the word at 02ab) | u8 | guessed |
| cartridge SRAM | 02ac+n*56+01 | 1 | character: level | Character level (LV in the save list and status) | u8 | confirmed |
| cartridge SRAM | 02ac+n*56+02 | 2 | character: unknown | 0 in all records | u16le | guessed |
| cartridge SRAM | 02ac+n*56+04 | 2 | character: experience | Experience points: 0 at level 1, 104 at level 2, 348-1851 at levels 10-20 | u16le | likely |
| cartridge SRAM | 02ac+n*56+06 | 2 | character: HP (second value) | Equal to the shown HP in every record; probably maximum HP | u16le | guessed |
| cartridge SRAM | 02ac+n*56+08 | 2 | character: MP (second value) | Equal to the shown MP in every record; probably maximum MP | u16le | guessed |
| cartridge SRAM | 02ac+n*56+0a | 2 | character: stat | Grows with level; probably a battle stat (attack/defence) | u16le | guessed |
| cartridge SRAM | 02ac+n*56+0c | 2 | character: stat | Grows with level; probably a battle stat | u16le | guessed |
| cartridge SRAM | 02ac+n*56+0e | 9 | character: stats | Small per-character numbers; probably further stats | bytes | guessed |
| cartridge SRAM | 02ac+n*56+17 | 2 | character: HP | HP shown in the save list and status (34 for the hero) | u16le | confirmed |
| cartridge SRAM | 02ac+n*56+19 | 2 | character: MP | MP shown in the save list and status (25 for the hero) | u16le | confirmed |
| cartridge SRAM | 02ac+n*56+1b | 3 | character: unknown (per character) | Different for every character; looks like a pointer into game data | bytes | guessed |
| cartridge SRAM | 02ac+n*56+1e | 14 | character: unknown | Small values | bytes | guessed |
| cartridge SRAM | 02ac+n*56+2c | 1 | character: character number | Equals the record number | u8 | likely |
| cartridge SRAM | 02ac+n*56+2d | 13 | character: unknown | Zero | bytes | guessed |
| cartridge SRAM | 02ac+n*56+3a | 1 | character: character number (copy) | Equals the record number | u8 | likely |
| cartridge SRAM | 02ac+n*56+3b | 6 | character: unknown | Zero | bytes | guessed |
| cartridge SRAM | 02ac+n*56+41 | 6 | character: unknown (ff x6) | ff in every record; probably empty equipment or item places | bytes | guessed |
| cartridge SRAM | 02ac+n*56+47 | 15 | character: unknown | Zero | bytes | guessed |
| cartridge SRAM | 055c | 2 | unknown | Zero | bytes | guessed |
| cartridge SRAM | 055e | 56 | extra block | 56-byte block shown with the save list entry when the flag at 00a5 is set. Zero in the natural save | bytes | likely |
| cartridge SRAM | 0596 | 2 | file 1 checksum | 16-bit sum of all bytes 0020-0595 (marker + data). Recomputed: 0x5b88 on the natural save | u16le | confirmed |
| cartridge SRAM | 0598 | 1400 | file 2 | Same layout as file 1 (0020-0597) shifted by 0x578; marker 'DIECBECK'; empty in the natural save | as file 1 | confirmed |
| cartridge SRAM | 0b10 | 1400 | file 3 | Same layout as file 1 shifted by 0xaf0; marker 'TEO(^o^)'; empty in the natural save | as file 1 | confirmed |
| cartridge SRAM | 1088 | 1677 | suspend record | Marker '.SHANTE.' (8 bytes), then 0x683 bytes of game data (the same data as a file plus 0x115 more bytes), then a 16-bit byte-sum at 1713. The title menu offers Continue when it is valid and no file is. Empty in the natural save; not seen being written | marker + data + sum16 | likely |
| cartridge SRAM | 1715 | 26827 | unused | Never written | - | likely |
| cartridge SRAM | 7fe0 | 16 | signature copy | Second copy of ' sweet-and-sour '. If the first copy matches but this one does not, the game stops at power-on | ascii | confirmed |
| cartridge SRAM | 7ff0 | 16 | unused | Never written | - | likely |
| built-in EEPROM | 0000 | 2048 | unused | Not used for saves: identical to the blank state in the natural save | - | likely |

## Saved fields (6)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010-1001f | 16 | sram_signature | code f000:30d4; boot-time reads a test save f000:30f7 | f000:313b |
| 0x17fe0-17fef | 16 | sram_signature_copy | code f000:30d4; boot-time reads f000:3113 | f000:3150 |
| 0x10020-10027 | 8 | sram_file1_marker | code f000:31a0; boot-time reads f000:31da | f000:322e |
| 0x10028-10595 | 1390 | sram_file1_data | code f000:3283/f000:32b1 | f000:32b1 |
| 0x10596-10597 | 2 | sram_file1_sum | code f000:32fa; recomputed a test save 0x5b88 | f000:3255 |
| 0x11088-11714 | 1677 | sram_suspend_slot | code f000:31a0 slot 3; d000:6824 | f000:316c? (not seen) |

## Game code that changes saved values (13)

| Address | Name | Updates |
|---|---|---|
| f000:30d4 | check_or_format_sram | sram_signature, sram_signature_copy, whole SRAM cleared |
| f000:31a0 | slot_op(BX slot 0-3, CX op: 0 verify,1 write marker,2 write sum,3 load to RAM 0800,4 save RAM 0800) | slot marker,  slot data,  slot sum,  RAM 0800.. |
| f000:32fa | byte_sum16(SI,CX) | BX |
| f000:316c | save_file(BL) | slot via ops 1, 4, 2 |
| f000:3185 | verify_and_load_slot(BL) | RAM 0800-0d6d (or 0e82) |
| b000:498a | save_load_menu | 087d, 0d36 cleared, 11a0..11a6 |
| b000:3773 | draw_file_list | 11a2, 11ee list, 3800 buffer |
| d000:47e5 | set_location | 0800 |
| b000:e12a | play_time_tick | 0a7c-0a7f |
| e000:2fbe | update_party_tile | 0a80, 0a81 |
| d000:1134 | map_enter_entry | 0a83 |
| f000:0c20 | new_game_init | 0800, 0802, 087e, 0880, 0882, 0883, 0884-0889, 0873, 0875 |
| b000:41fa | new_game_from_menu | RAM 0800-0eff cleared + same defaults |

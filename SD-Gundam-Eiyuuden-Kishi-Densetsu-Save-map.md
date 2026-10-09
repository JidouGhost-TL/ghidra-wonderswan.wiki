# SD Gundam Eiyuuden: Kishi Densetsu: save map

Part of [SD Gundam Eiyuuden: Kishi Densetsu](SD-Gundam-Eiyuuden-Kishi-Densetsu#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (71 fields, 19 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 3320 | work memory low | game working memory (battery-backed but not part of the save record; holds the live copy of block 2 at 0x06A0-0x0CF7) | - | confirmed |
| cartridge SRAM | 0x0CF8 | 1 | copy0 marker B | start marker of save copy 0, always 0x42 (ASCII B) | u8 const | confirmed |
| cartridge SRAM | 0x0CF9 | 32 | obj x px | map object X position in pixels, 16 objects (object 0 = player party); equals tile X*16+8 [copied from memory 0x3980] | u16le[16] | likely |
| cartridge SRAM | 0x0D19 | 32 | obj y px | map object Y position in pixels, 16 objects; equals tile Y*16+8 [copied from memory 0x39A0] | u16le[16] | likely |
| cartridge SRAM | 0x0D39 | 32 | obj x px 2 | second X position per object (same value as X when standing); camera follows it [copied from memory 0x39C0] | u16le[16] | likely |
| cartridge SRAM | 0x0D59 | 32 | obj y px 2 | second Y position per object (same value as Y when standing); camera follows it [copied from memory 0x39E0] | u16le[16] | likely |
| cartridge SRAM | 0x0D79 | 64 | unknown obj a | unknown per-object data [copied from memory 0x3A00] | - | guessed |
| cartridge SRAM | 0x0DB9 | 32 | obj tile x | map object X position in tiles, 16 objects [copied from memory 0x3A40] | u16le[16] | likely |
| cartridge SRAM | 0x0DD9 | 32 | obj tile y | map object Y position in tiles, 16 objects [copied from memory 0x3A60] | u16le[16] | likely |
| cartridge SRAM | 0x0DF9 | 256 | unknown obj b | unknown per-object data (0xFFFF entries present) [copied from memory 0x3A80] | - | guessed |
| cartridge SRAM | 0x0EF9 | 32 | obj facing | facing direction number per object (0-3) [copied from memory 0x3B80] | u16le[16] | likely |
| cartridge SRAM | 0x0F19 | 32 | unknown obj c | unknown [copied from memory 0x3BA0] | - | guessed |
| cartridge SRAM | 0x0F39 | 2 | map request | map number the script asks for; when it differs from current_map the game loads that map [copied from memory 0x3BC0] | u8 (+u8) | likely |
| cartridge SRAM | 0x0F3B | 16 | unknown c2 | unknown [copied from memory 0x3BC2] | - | guessed |
| cartridge SRAM | 0x0F4B | 6 | shake state | screen shake counters (two words) and step [copied from memory 0x3BD2] | u16le x3 | likely |
| cartridge SRAM | 0x0F51 | 8 | unknown d8 | unknown [copied from memory 0x3BD8] | - | guessed |
| cartridge SRAM | 0x0F59 | 1 | camera mode | camera mode (0 follow object, 1 fixed position) [copied from memory 0x3BE0] | u8 | likely |
| cartridge SRAM | 0x0F5A | 28 | unknown e1 | unknown [copied from memory 0x3BE1] | - | guessed |
| cartridge SRAM | 0x0F76 | 1 | camera moved | camera-moved flag result [copied from memory 0x3BFD] | u8 | likely |
| cartridge SRAM | 0x0F77 | 1 | unknown fe | unknown [copied from memory 0x3BFE] | - | guessed |
| cartridge SRAM | 0x0F78 | 2 | camera follow | object number the camera follows (0xFF none) [copied from memory 0x3BFF] | u16le | likely |
| cartridge SRAM | 0x0F7A | 2 | camera y | camera Y position [copied from memory 0x3C01] | u16le | likely |
| cartridge SRAM | 0x0F7C | 2 | camera x | camera X position [copied from memory 0x3C03] | u16le | likely |
| cartridge SRAM | 0x0F7E | 203 | unknown 105 | unknown [copied from memory 0x3C05] | - | guessed |
| cartridge SRAM | 0x1049 | 1 | script result | result value of the last script command (menu choice, yes/no, check result) [copied from memory 0x3CD0] | u8 | confirmed |
| cartridge SRAM | 0x104A | 5 | unknown 351 | unknown (script state words) [copied from memory 0x3CD1] | - | guessed |
| cartridge SRAM | 0x104F | 2 | facing mask | player facing as a bit (1,2,4,8) [copied from memory 0x3CD6] | u16le | likely |
| cartridge SRAM | 0x1051 | 4 | script pc | event script position (ROM address) at the moment of saving; same value in all three saves (the save command) [copied from memory 0x3CD8] | u32le | confirmed |
| cartridge SRAM | 0x1055 | 4 | script resume | script address to continue at after loading (differs between saves made from different events) [copied from memory 0x3CDC] | u32le | guessed |
| cartridge SRAM | 0x1059 | 32 | script stack | event script call stack, 8 return addresses [copied from memory 0x3CE0] | u32le[8] | confirmed |
| cartridge SRAM | 0x1079 | 2 | script stack index | index of the top call-stack entry (counts down, 0-7) [copied from memory 0x3D00] | u16le | confirmed |
| cartridge SRAM | 0x107B | 4 | unknown 382 | unknown script state [copied from memory 0x3D02] | - | guessed |
| cartridge SRAM | 0x107F | 2 | current map | current map number; on load the game rebuilds this map [copied from memory 0x3D06] | u8 (+u8) | likely |
| cartridge SRAM | 0x1081 | 4 | battle counters | counters advanced by the battle code [copied from memory 0x3D08] | u16le x2 | guessed |
| cartridge SRAM | 0x1085 | 2 | battle index | index used by the battle code [copied from memory 0x3D0C] | u16le | guessed |
| cartridge SRAM | 0x1087 | 131 | unknown 38e | unknown [copied from memory 0x3D0E] | - | guessed |
| cartridge SRAM | 0x110A | 1 | menu sel | menu selection byte used by script commands [copied from memory 0x3D91] | u8 | guessed |
| cartridge SRAM | 0x110B | 10 | shop scratch | shop and item command parameters (item, price) left over from the last menu [copied from memory 0x3D92] | u16le x5 | likely |
| cartridge SRAM | 0x1115 | 8 | unknown 41c | unknown [copied from memory 0x3D9C] | - | guessed |
| cartridge SRAM | 0x111D | 1 | copy0 marker E | middle marker, always 0x45 (ASCII E) | u8 const | confirmed |
| cartridge SRAM | 0x111E | 1 | team count | number of entries in the team list [copied from memory 0x06A0] | u8 | confirmed |
| cartridge SRAM | 0x111F | 11 | team list | team member character numbers, 11 places, 0xFF = empty [copied from memory 0x06A1] | u8[11] | likely |
| cartridge SRAM | 0x112A | 11 | unknown 6ac | unknown (zero in all saves) [copied from memory 0x06AC] | - | guessed |
| cartridge SRAM | 0x1135 | 2 | money | money, at most 9999; buying subtracts the price, selling adds half the price [copied from memory 0x06B7] | u16le | confirmed |
| cartridge SRAM | 0x1137 | 7 | unknown 6b9 | unknown (zero in all saves) [copied from memory 0x06B9] | - | guessed |
| cartridge SRAM | 0x113E | 2 | enemy level a | set by story events; (A+B)*2 plus a random 1-6 gives the enemy strength in random battles [copied from memory 0x06C0] | s16le | likely |
| cartridge SRAM | 0x1140 | 2 | enemy level b | second story value added to the one above [copied from memory 0x06C2] | s16le | likely |
| cartridge SRAM | 0x1142 | 4 | unknown 6c4 | unknown [copied from memory 0x06C4] | - | guessed |
| cartridge SRAM | 0x1146+n*0x42 | 2 | char rec 00 | character record n (n=0-10, 11 records of 66 bytes): unit form / suit number [copied from memory 0x06C8+n*0x42] | u16le | likely |
| cartridge SRAM | 0x1148+n*0x42 | 2 | char rec 02 | character record n (n=0-10, 11 records of 66 bytes): current HP [copied from memory 0x06CA+n*0x42] | u16le | likely |
| cartridge SRAM | 0x114A+n*0x42 | 2 | char rec 04 | character record n (n=0-10, 11 records of 66 bytes): maximum HP [copied from memory 0x06CC+n*0x42] | u16le | likely |
| cartridge SRAM | 0x114C+n*0x42 | 2 | char rec 06 | character record n (n=0-10, 11 records of 66 bytes): current second points (EN) [copied from memory 0x06CE+n*0x42] | u16le | likely |
| cartridge SRAM | 0x114E+n*0x42 | 2 | char rec 08 | character record n (n=0-10, 11 records of 66 bytes): maximum second points [copied from memory 0x06D0+n*0x42] | u16le | likely |
| cartridge SRAM | 0x1150+n*0x42 | 2 | char rec 0a | character record n (n=0-10, 11 records of 66 bytes): level [copied from memory 0x06D2+n*0x42] | u16le | confirmed |
| cartridge SRAM | 0x1152+n*0x42 | 8 | char rec 0c | character record n (n=0-10, 11 records of 66 bytes): four battle stats, recomputed from level and growth table [copied from memory 0x06D4+n*0x42] | u16le[4] | confirmed |
| cartridge SRAM | 0x115A+n*0x42 | 2 | char rec 14 | character record n (n=0-10, 11 records of 66 bytes): unknown (cleared when the character joins) [copied from memory 0x06DC+n*0x42] | u16le | guessed |
| cartridge SRAM | 0x115C+n*0x42 | 2 | char rec 16 | character record n (n=0-10, 11 records of 66 bytes): experience (starts at level squared) [copied from memory 0x06DE+n*0x42] | u16le | confirmed |
| cartridge SRAM | 0x115E+n*0x42 | 2 | char rec 18 | character record n (n=0-10, 11 records of 66 bytes): stat bonus added to all four stats [copied from memory 0x06E0+n*0x42] | u16le | likely |
| cartridge SRAM | 0x1160+n*0x42 | 36 | char rec 1a | character record n (n=0-10, 11 records of 66 bytes): four equipped parts, 9 bytes each (same layout as the parts list) [copied from memory 0x06E2+n*0x42] | 9-byte x4 | confirmed |
| cartridge SRAM | 0x1184+n*0x42 | 2 | char rec 3e | character record n (n=0-10, 11 records of 66 bytes): unknown [copied from memory 0x0706+n*0x42] | u16le | guessed |
| cartridge SRAM | 0x1186+n*0x42 | 2 | char rec 40 | character record n (n=0-10, 11 records of 66 bytes): flag set to 1 when the character joins [copied from memory 0x0708+n*0x42] | u16le | likely |
| cartridge SRAM | 0x141C | 1 | item count | number of entries in the item list (buying refuses at 39) [copied from memory 0x099E] | u8 | confirmed |
| cartridge SRAM | 0x141D | 400 | item list | item list, 2 bytes per entry: item number, quantity [copied from memory 0x099F] | u8 id,u8 qty | likely |
| cartridge SRAM | 0x15AD | 1 | parts count | number of entries in the parts list (40 places) [copied from memory 0x0B2F] | u8 | confirmed |
| cartridge SRAM | 0x15AE | 360 | parts list | parts list, 40 entries of 9 bytes: kind, number, three rolled values, a word value, a word parameter [copied from memory 0x0B30] | 9-byte x40 | likely |
| cartridge SRAM | 0x1716 | 48 | catalogue flags a | one bit per unit/part number (384), set when one is obtained, cleared on loss [copied from memory 0x0C98] | bitflags | likely |
| cartridge SRAM | 0x1746 | 48 | catalogue flags b | one bit per unit/part number, set only (record of ever obtained) [copied from memory 0x0CC8] | bitflags | likely |
| cartridge SRAM | 0x1776 | 1 | copy0 marker C | end marker, always 0x43 (ASCII C) | u8 const | confirmed |
| cartridge SRAM | 0x1777 | 2 | copy0 checksum | 16-bit sum of all data bytes of copy 0 (0x0CF9-0x111C and 0x111E-0x1775, markers not included) | u16le | confirmed |
| cartridge SRAM | 0x1779 | 2689 | copy1 | second save copy, same layout as copy 0 (0x1779-0x21F9); every save so far wrote it with identical content | same as copy 0 | confirmed |
| cartridge SRAM | 0x21FA | 24070 | work memory high | game working memory (not part of the save record; holds the live copy of block 1 at 0x3980-0x3DA3) | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10cf8-11778 | 2689 | save_copy0 | code: d000:9082-90d7 writes (base n*0xA81); recomputed checksum s26/s61/s109 | d000:905b |
| 0x11779-121f9 | 2689 | save_copy1 | diff: identical to copy 0 in all saved states; code: same writer with n=1 | d000:905b |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| d000:8940 | event_script_interpreter | field_script_state, money, team_list, char_records, enemy_level_a/b |
| d000:905b (handler in d000:8940) | script_cmd_save | save_copy0/save_copy1 (slot = operand) |
| d000:90f5 (handler in d000:8940) | script_cmd_load | field_script_state,  party_inventory_block |
| d000:9136 (handler in d000:8940) | script_cmd_check_save | script branch |
| d000:7e94 | script_call_push | script_stack, script_stack_index, script_pc |
| d000:a82b | camera_update | camera_x, camera_y, camera_moved, shake_state |
| f000:b1d7 | new_game_clear_inventory | item_list, parts_list, catalogue_flags |
| f000:b654 | parts_add | parts_list, parts_count |
| f000:b6b8 | parts_remove | parts_list, parts_count |
| f000:b19d | parts_make_entry | 9-byte part entry |
| f000:b99d | equip_part | char_records equip slots, parts_list |
| f000:bba6 | char_recalc_stats | char_records +0x0C..0x13 |
| f000:bcd6 | catalogue_flag_set | catalogue_flags_a/b |
| d000:f2ec | item_name_for_menu | shop_scratch (state+0x412) |

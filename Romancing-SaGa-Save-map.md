# Romancing SaGa: save map

Part of [Romancing SaGa](Romancing-SaGa#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (64 fields, 28 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x10 | signature | Text ROMASAGA-R-1.0.0; checked at power-on, and if it does not match the whole save area is wiped and re-formatted | ascii | confirmed |
| cartridge SRAM | 0x0020 | 0x1 | last slot | Number of the slot last saved or loaded (0-3); used as the default cursor position in the save/load list | u8 | confirmed |
| cartridge SRAM | 0x0021 | 0x1 | pad 21 | Filler, left as 0xCC by the format | - | confirmed |
| cartridge SRAM | 0x0022 | 0x2 | slot1 checksum | Check value of slot 1: 16-bit sum of all 0xEAC bytes of the slot | u16le | confirmed |
| cartridge SRAM | 0x0024 | 0x1 | slot1 used | 1 when slot 1 holds a save, 0 when empty | u8 | confirmed |
| cartridge SRAM | 0x0025 | 0x1 | pad 25 | Filler, 0xCC | - | confirmed |
| cartridge SRAM | 0x0026 | 0x2 | slot2 checksum | Check value of slot 2: 16-bit sum of all 0xEAC bytes of the slot | u16le | confirmed |
| cartridge SRAM | 0x0028 | 0x1 | slot2 used | 1 when slot 2 holds a save, 0 when empty | u8 | confirmed |
| cartridge SRAM | 0x0029 | 0x1 | pad 29 | Filler, 0xCC | - | confirmed |
| cartridge SRAM | 0x002a | 0x2 | slot3 checksum | Check value of slot 3: 16-bit sum of all 0xEAC bytes of the slot | u16le | confirmed |
| cartridge SRAM | 0x002c | 0x1 | slot3 used | 1 when slot 3 holds a save, 0 when empty | u8 | confirmed |
| cartridge SRAM | 0x002d | 0x1 | pad 2d | Filler, 0xCC | - | confirmed |
| cartridge SRAM | 0x002e | 0x2 | slot4 checksum | Check value of slot 4: 16-bit sum of all 0xEAC bytes of the slot | u16le | confirmed |
| cartridge SRAM | 0x0030 | 0x1 | slot4 used | 1 when slot 4 holds a save, 0 when empty | u8 | confirmed |
| cartridge SRAM | 0x0031 | 0x1 | pad 31 | Filler, 0xCC | - | confirmed |
| cartridge SRAM | 0x0034 | 0xc | pad 34 | Filler between the slot table and slot 1, 0xCC | - | confirmed |
| cartridge SRAM | 0x0040 | 0x3ab0 | slots | Four save slots of 0xEAC bytes; slot n (n=1..4) at 0x40 + (n-1)*0xEAC. Each slot is a straight copy of the game state block kept in work RAM at 0xC60E-0xD4B9. Rows below give the layout using slot 1 (add 0xEAC per further slot) | struct[4] | confirmed |
| cartridge SRAM | 0x0040 | 0x4 | options a | Four option values, each 1-8 (new game default 7,8,1,6), set from the options menu; reset to the defaults if out of range | u8[4] | likely |
| cartridge SRAM | 0x0044 | 0x6 | options b | Small per-index value table read/written by index (purpose not identified) | u8[6] | guessed |
| cartridge SRAM | 0x004a | 0x1 | option sound | Option value; changing it switches a sound/driver mode (calls 4000:0959 or 4000:0961); new game sets 0 | u8 | likely |
| cartridge SRAM | 0x004b | 0x1 | option b | Option value; new game sets 1 | u8 | likely |
| cartridge SRAM | 0x004c | 0x1 | option c | Option value; new game sets 0 | u8 | likely |
| cartridge SRAM | 0x004d | 0x13 | unknown 0d | Not identified; all zero in the verified save | ? | guessed |
| cartridge SRAM | 0x0060 | 0x288 | party | Up to 6 party members, records of 0x6C bytes (member n at slot offset 0x20 + n*0x6C); unused records are zero. Record layout in the rows below (member 1) | struct[6] | confirmed |
| cartridge SRAM | 0x0060 | 0xa | m1 name | Character name, up to 8 letters in the game's own 1-byte character set, padded with 0xFF | game charset | confirmed |
| cartridge SRAM | 0x006a | 0x1 | m1 char id | Character number (which of the playable characters this record is); shown in the load list (portrait) | u8 | likely |
| cartridge SRAM | 0x006b | 0x1 | m1 flags b | Flag bits (0x40/0x80 seen) | bitflags | guessed |
| cartridge SRAM | 0x006c | 0x2 | m1 flags | Status flag word; bit 0x4000 is passed to the load list as a marker | bitflags | likely |
| cartridge SRAM | 0x006e | 0x2 | m1 hp | Current HP | u16le | confirmed |
| cartridge SRAM | 0x0070 | 0x2 | m1 hp max | Maximum HP | u16le | confirmed |
| cartridge SRAM | 0x0072 | 0x4 | m1 unknown 12 | Not identified (small values, differ per character) | ? | guessed |
| cartridge SRAM | 0x0076 | 0x8 | m1 stats base | Eight base attribute values | u8[8] | likely |
| cartridge SRAM | 0x007e | 0x8 | m1 stats cur | Eight current attribute values (restored from the base values) | u8[8] | likely |
| cartridge SRAM | 0x0086 | 0x1f | m1 unknown 26 | Not identified (zero for normal characters; probably skill/experience values) | ? | guessed |
| cartridge SRAM | 0x00a5 | 0x18 | m1 equipment | Equipment / carried item slots, item numbers (0xFFFF = empty) with some small count-like values | u16le[12] | guessed |
| cartridge SRAM | 0x00bd | 0x9 | m1 unknown 5d | Not identified; bytes 0x66-0x6B are cleared to 0 by the restore routine | ? | guessed |
| cartridge SRAM | 0x02e8 | 0xa20 | roster | 24 records of the other playable characters, same 0x6C-byte layout as a party member (name, number, HP, attributes, equipment); one record (index 19) is zero | struct[24] | likely |
| cartridge SRAM | 0x0d08 | 0x6 | party order | Formation/order number of each party member (smallest free number given to a new member) | u8[6] | likely |
| cartridge SRAM | 0x0d0e | 0x2 | gold | Money (きんか), capped at 9999 | u16le | confirmed |
| cartridge SRAM | 0x0d10 | 0x1 | jewels | Jewels (ジュエル), capped at 199 | u8 | likely |
| cartridge SRAM | 0x0d11 | 0x2 | map id | Current map number; the load list turns it into the place name | u16le | confirmed |
| cartridge SRAM | 0x0d13 | 0x1 | pos x | Player map X position | u8 | likely |
| cartridge SRAM | 0x0d14 | 0x1 | pos y | Player map Y position | u8 | likely |
| cartridge SRAM | 0x0d15 | 0x10 | unknown cd5 | Not identified; zero | ? | guessed |
| cartridge SRAM | 0x0d25 | 0x80 | bag | Item bag: 64 item numbers (0xFFFF = empty) | u16le[64] | likely |
| cartridge SRAM | 0x0da5 | 0xa0 | event flags | Event / progress flag bits (bit 0x40 of slot offset 0xD7A is passed to the load list) | bitflags | likely |
| cartridge SRAM | 0x0e45 | 0x2 | map state e05 | Map state word copied from RAM E07B | u16le | likely |
| cartridge SRAM | 0x0e47 | 0x2 | map state e07 | Two map state bytes copied from RAM E07D/E07E | u8[2] | likely |
| cartridge SRAM | 0x0e49 | 0x1 | unknown e09 | Not identified | ? | guessed |
| cartridge SRAM | 0x0e4a | 0x1 | option speed | Option value used as an index into a speed table (new game sets 5) | u8 | likely |
| cartridge SRAM | 0x0e4b | 0x4 | unknown e0b | Not identified | ? | guessed |
| cartridge SRAM | 0x0e4f | 0x5d | map objects | 31 map object records of 3 bytes (taken from object table RAM E089, stride 0x7B, bytes +54/+56/+59) | u8[31][3] | likely |
| cartridge SRAM | 0x0eac | 0x1 | unknown e6c | Not identified | ? | guessed |
| cartridge SRAM | 0x0ead | 0x1 | facing | Player facing direction (from RAM F042) | u8 | likely |
| cartridge SRAM | 0x0eae | 0x17 | unknown e6e | Not identified | ? | guessed |
| cartridge SRAM | 0x0ec5 | 0x1 | party count | Number of party members (max 6) | u8 | confirmed |
| cartridge SRAM | 0x0ec6 | 0x4 | play time | Play time in frames (75 per second), capped at 26,999,999 (about 99:59:59) | u32le | confirmed |
| cartridge SRAM | 0x0eca | 0x1 | unknown e8a | Not identified | ? | guessed |
| cartridge SRAM | 0x0ecb | 0x1 | map state e8b | Map state byte copied from RAM E07F | u8 | likely |
| cartridge SRAM | 0x0ecc | 0x1f | map object state | 31 bytes, one per map object (object table +5A) | u8[31] | likely |
| cartridge SRAM | 0x0eeb | 0x1 | unknown eab | Last byte of the slot; not identified | ? | guessed |
| cartridge SRAM | 0x3af0 | 0x510 | tail | Not part of the save; zero (the format stops at 0x3AEE, so the very last byte of slot 4 at 0x3AEF also starts as zero) | - | confirmed |
| cartridge SRAM | 0x4000 | 0x4000 | work area | Not save data: the game uses this half of the cartridge RAM as extra working memory (map buffers etc.); it changes during play without saving and is never checked | - | confirmed |

## Saved fields (4)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010 | 0x10 | sram_signature | code c000:1257 (check), c000:1296 (format); diff boot->a test save | c000:1296 |
| 0x10020 | 1 | sram_last_slot | code c000:034f, c000:03f1, c000:0408 | c000:02d2,c000:036f |
| 0x10022 | 0x10 | sram_slot_table | code c000:02d2 write, c000:12e7/c000:036f check; recomputed 0xCBD2 | c000:02d2,c000:135b,c000:1296 |
| 0x10040 | 0x3ab0 | sram_slots | code c000:02d2 (rep movsb), c000:036f; diff test saves | c000:02d2 |

## Game code that changes saved values (114)

| Address | Name | Updates |
|---|---|---|
| c000:02d2 | save_slot | sram_slots, sram_slot_table, sram_last_slot |
| c000:036f | load_slot | game_state |
| c000:1257 | boot_check_save | sram_slots, sram_slot_table |
| c000:12e7 | slot_sum_ok | - |
| c000:135b | erase_slot | sram_slots, sram_slot_table |
| c000:0428 | slot_summary | - |
| c000:0417 | slot_used | - |
| c000:0408 | last_slot | - |
| c000:05ff | add_gold | gold |
| c000:0625 | add_party_member | party_count, party_order, party_records |
| c000:0f3d | tick_play_time | play_time, play_time_last_tick |
| c000:0d16 | set_option | opt_values |
| e000:04e1 | store_map_state | saved_map_id, saved_pos, saved_map_objects, d493.. |
| e000:056a | restore_map_state | cur_map_id, cur_pos_x, cur_facing |
| e000:6d37 | battle_reward | gold, jewels |
| f000:1cbc | frame_tick | frame_counter |
| - | add_to_scratch_005d_etc *(guessed)* | -, dyn_17800_work, scratch_005d, scratch_050a |
| 4000:04e0 | write_v0140 *(guessed)* | - |
| 4000:065f | load_v0140_from_rom *(guessed)* | - |
| 4000:08b9 | write_v005c *(guessed)* | - |
| 4000:0a4b | set_v0140_const *(guessed)* | - |
| 4000:0e18 | set_v0140_const *(guessed)* | - |
| 4000:114b | write_v0140 *(guessed)* | - |
| 5000:0000 | set_party_gap3a80_const *(guessed)* | party_gap3a80 |
| 5000:011e | write_scratch_050a *(guessed)* | scratch_050a |
| 5000:133d | set_v0046_const *(guessed)* | - |
| 5000:2490 | set_v0506_const *(guessed)* | - |
| 7000:013d | set_v0506_const *(guessed)* | - |
| 7000:0336 | set_v0506_const *(guessed)* | - |
| 8000:01ed | write_scratch_050a *(guessed)* | scratch_050a |
| 8000:0229 | write_scratch_050a *(guessed)* | scratch_050a |
| 8000:02f7 | sub_from_scratch_005d_etc *(guessed)* | -, scratch_005d, scratch_050a |
| 8000:0503 | update_party_gap3a80_etc *(guessed)* | -, party_gap3a80, scratch_005d, scratch_050a |
| 8000:07d0 | set_scratch_005d_const *(guessed)* | -, scratch_005d |
| 8000:092d | set_v8000_const *(guessed)* | - |
| 8000:0972 | write_vf1fe *(guessed)* | - |
| 8000:09ff | copy_into_party_gap3a80 *(guessed)* | party_gap3a80 |
| 8000:184d | write_v8020 *(guessed)* | - |
| 8000:206e | copy_into_ve0dd *(guessed)* | - |
| 8000:29ec | update_dyn_17800_work *(guessed)* | -, dyn_17800_work |
| 8000:2f87 | copy_into_scratch_0056 *(guessed)* | scratch_0056 |
| 8000:35bb | write_scratch_050a *(guessed)* | scratch_050a |
| 8000:4ae3 | set_vf03d_const *(guessed)* | - |
| 8000:4bc1 | set_vf03d_const *(guessed)* | - |
| 9000:4c2c | set_v0508_const *(guessed)* | - |
| 9000:5c08 | set_v0140_const *(guessed)* | - |
| 9000:7a66 | write_v0140 *(guessed)* | - |
| a000:5c82 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:5f80 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:6014 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:60e2 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:6197 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:a99f | set_v8000_const *(guessed)* | - |
| a000:a9c2 | set_v8000_const *(guessed)* | - |
| a000:c741 | write_dyn_17800_work *(guessed)* | -, dyn_17800_work |
| a000:c91e | write_scratch_050a *(guessed)* | scratch_050a |
| a000:c9eb | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cc0c | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cef3 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cf5c | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cfd8 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d04a | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d0bc | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d138 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d1d0 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d425 | write_scratch_050a *(guessed)* | scratch_050a |
| b000:34ba | write_scratch_050a *(guessed)* | scratch_050a |
| c000:0428 | set_bits_scratch_005d *(guessed)* | -, scratch_005d |
| c000:0ae2 | write_v0046 *(guessed)* | - |
| c000:17d5 | load_v0052_from_rom *(guessed)* | - |
| c000:1a05 | write_v0052 *(guessed)* | - |
| e000:0251 | copy_into_v8000 *(guessed)* | - |
| e000:0278 | set_vde6a_const *(guessed)* | - |
| e000:02bb | modify_dyn_17000_etc *(guessed)* | dyn_17000, dyn_17400 |
| e000:04e1 | copy_into_v013f *(guessed)* | - |
| e000:056a | update_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:09b6 | load_scratch_005d_etc_from_rom *(guessed)* | -, scratch_0056, scratch_005d |
| e000:1908 | set_v1900_const *(guessed)* | - |
| e000:19ce | set_vf03d_const *(guessed)* | - |
| e000:1ada | copy_into_vf03d *(guessed)* | - |
| e000:204c | add_sub_vf03d *(guessed)* | - |
| e000:21f7 | add_sub_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:245b | modify_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:2c12 | update_scratch_050a_etc *(guessed)* | -, scratch_0056, scratch_050a |
| e000:3f46 | add_sub_scratch_0056 *(guessed)* | scratch_0056 |
| e000:447a | add_sub_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:4bc6 | load_ve077_from_rom *(guessed)* | - |
| e000:5275 | add_to_scratch_005d *(guessed)* | -, scratch_005d |
| e000:5d3f | set_vdd27_const *(guessed)* | - |
| e000:5e3c | update_party_gap3a80 *(guessed)* | -, party_gap3a80 |
| e000:614f | set_bits_v8000 *(guessed)* | - |
| e000:62c5 | update_scratch_005d_etc *(guessed)* | -, scratch_0056, scratch_005d |
| e000:65e7 | set_bits_v8000 *(guessed)* | - |
| e000:679e | write_v8000 *(guessed)* | - |
| e000:69fa | copy_into_dyn_17800 *(guessed)* | dyn_17800 |
| e000:6a3c | copy_into_party_gap3a80 *(guessed)* | party_gap3a80 |
| e000:ba57 | add_sub_vf03d *(guessed)* | - |
| e000:bf4c | add_sub_vf03d *(guessed)* | - |
| e000:c165 | add_sub_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:c388 | set_bits_dyn_148c2_etc *(guessed)* | dyn_148c2, dyn_17800 |
| e000:c3eb | clear_bits_dyn_148c2 *(guessed)* | dyn_148c2 |
| e000:c450 | set_dyn_148c2_etc_const *(guessed)* | dyn_148c2, dyn_17800 |
| e000:e024 | set_clear_bits_vddea *(guessed)* | - |
| e000:ef56 | set_dyn_17800_work_const *(guessed)* | -, dyn_17800_work |
| e000:f02e | set_v0140_const *(guessed)* | - |
| e000:f296 | set_vf03d_const *(guessed)* | - |
| f000:1a31 | write_party_gap3a80_etc *(guessed)* | -, party_gap3a80, scratch_050a |
| f000:1bcf | set_v0506_const *(guessed)* | - |
| f000:284c | write_v8000 *(guessed)* | - |
| f000:4b4b | set_v0506_const *(guessed)* | - |
| f000:4b81 | write_scratch_050a *(guessed)* | scratch_050a |
| f000:4e45 | load_party_gap3a80_from_rom *(guessed)* | party_gap3a80 |
| f000:4f1f | load_party_gap3a80_from_rom *(guessed)* | party_gap3a80 |
| f000:5004 | copy_into_party_gap3a80 *(guessed)* | party_gap3a80 |

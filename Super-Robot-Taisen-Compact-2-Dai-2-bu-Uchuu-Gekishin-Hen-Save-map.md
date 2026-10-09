# Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen: save map

Part of [Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen](Super-Robot-Taisen-Compact-2-Dai-2-bu-Uchuu-Gekishin-Hen#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (79 fields, 13 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 13287 | work memory | Live game state kept in battery memory (battle unit records, unit, pilot and item tables, text, map work). The save slots are copies of parts of it; it is not a save by itself | mixed | confirmed |
| cartridge SRAM | 33e7 | 2 | signature | Save-area signature, value 007B. If this or its copy at 7424 is wrong, or the area sum fails, the game rebuilds the save area with all slots empty at power-on | u16le | confirmed |
| cartridge SRAM | 33e9 | 2 | area checksum | Checksum of the whole save area 33EB-741A: 16-bit sum of little-endian words, carry dropped. Copy at 7426 | u16le sum16 | confirmed |
| cartridge SRAM | 33eb | 4 | suspend: money | Money (資金) at the moment of the battle save | u32le | confirmed |
| cartridge SRAM | 33ef | 4 | suspend: counter | Second 32-bit counter kept next to money; 0 in these saves | u32le | guessed |
| cartridge SRAM | 33f3 | 2 | suspend: battle value A | Battle-only value (unknown); 0 in these saves | u16le | guessed |
| cartridge SRAM | 33f5 | 2 | suspend: battle value B | Battle-only value (unknown); 0 in these saves | u16le | guessed |
| cartridge SRAM | 33f7 | 2 | suspend: battle value C | Battle-only value (unknown); 0 in these saves | u16le | guessed |
| cartridge SRAM | 33f9 | 2 | suspend: battle flags | Battle state flags (1000h in these saves); on resume the game adds flag 0400h | u16le bitflags | likely |
| cartridge SRAM | 33fb | 2 | suspend: map turn | Turns played on the current map, starting at 0 | u16le | likely |
| cartridge SRAM | 33fd | 32 | suspend: battle work block | Battle-only work values (byte 340d = 3 in these saves) | bytes | guessed |
| cartridge SRAM | 341d | 2 | suspend: map cursor | Map cursor position: byte 341D one coordinate, byte 341E the other (start of map: 4 and 7) | u8 x2 | likely |
| cartridge SRAM | 341f | 12 | suspend: battle values | Six more battle-only 16-bit values; zero in these saves | u16le x6 | guessed |
| cartridge SRAM | 342b | 2 | suspend: total turns | Total turns (ターン数); the screen shows this value plus 1 | u16le | confirmed |
| cartridge SRAM | 342d | 32 | suspend: story progress | Story progress block (scene index, cleared-map bits, event flags); all zero in these saves (first map) | bytes | likely |
| cartridge SRAM | 344d | 16 | suspend: owner name | Owner name copied from the console profile at new game | console name codes | confirmed |
| cartridge SRAM | 345d | 2 | suspend: owner birth year | Owner birth year from the console profile (0 here: profile empty) | u16le | likely |
| cartridge SRAM | 345f | 1 | suspend: owner birth month | Owner birth month from the console profile | u8 | likely |
| cartridge SRAM | 3460 | 1 | suspend: owner birth day | Owner birth day from the console profile | u8 | likely |
| cartridge SRAM | 3461 | 1 | suspend: owner sex | Owner sex from the console profile | u8 | likely |
| cartridge SRAM | 3462 | 1 | suspend: owner blood type | Owner blood type from the console profile | u8 | likely |
| cartridge SRAM | 3463 | 3132 | suspend: battle units | 54 on-map unit records of 58 bytes (position, HP, energy and other per-unit battle state) | records | confirmed |
| cartridge SRAM | 409f | 896 | suspend: battle objects | 64 records of 14 bytes (battle map objects) | records | confirmed |
| cartridge SRAM | 441f | 2091 | suspend: unit table | 123 unit (robot) records of 17 bytes: flags, index, unit type, upgrade levels, assigned pilot, equipped parts, story-group mask | records | likely |
| cartridge SRAM | 4c4a | 855 | suspend: pilot table | 95 pilot records of 9 bytes: in army, unit ridden, pilot id, points, availability flags | records | likely |
| cartridge SRAM | 4fa1 | 896 | suspend: word table | 448 16-bit values (meaning not traced) | u16le x448 | guessed |
| cartridge SRAM | 5321 | 20 | suspend: item stock | 20 small counters (probably strengthening-part stock); zero here | u8 x20 | guessed |
| cartridge SRAM | 5335 | 136 | suspend: text | Text strings in the game's own character codes, FF-terminated (probably names) | game text codes | guessed |
| cartridge SRAM | 53bd | 1 | suspend: story group flags | Story-route / party-group flags (01 here) | u8 bitflags | likely |
| cartridge SRAM | 53be | 2 | suspend: marker | Battle save in use: 007B = valid, FFFF = empty. コンティニュー (Continue) on the title menu is only selectable when this is valid | u16le | confirmed |
| cartridge SRAM | 53c0 | 2 | suspend: checksum | Battle save checksum: 16-bit sum of little-endian words over 33EB-53BA (the last 3 data bytes are not covered) | u16le sum16 | confirmed |
| cartridge SRAM | 53c2 | 4 | Data 1: money | Money (資金) | u32le | likely |
| cartridge SRAM | 53c6 | 4 | Data 1: counter | Second 32-bit counter kept next to money | u32le | guessed |
| cartridge SRAM | 53ca | 2 | Data 1: total turns | Total turns; the screen shows this value plus 1 | u16le | likely |
| cartridge SRAM | 53cc | 32 | Data 1: story progress | Story progress block (scene index, cleared-map bits, event flags) | bytes | likely |
| cartridge SRAM | 53ec | 16 | Data 1: owner name | Owner name from the console profile | console name codes | likely |
| cartridge SRAM | 53fc | 6 | Data 1: owner profile | Owner birth year (u16), month, day, sex, blood type from the console profile | u16le+u8 x4 | likely |
| cartridge SRAM | 5402 | 2091 | Data 1: unit table | 123 unit records of 17 bytes (as in the battle save) | records | likely |
| cartridge SRAM | 5c2d | 855 | Data 1: pilot table | 95 pilot records of 9 bytes | records | likely |
| cartridge SRAM | 5f84 | 896 | Data 1: word table | 448 16-bit values (meaning not traced) | u16le x448 | guessed |
| cartridge SRAM | 6304 | 20 | Data 1: item stock | 20 small counters | u8 x20 | guessed |
| cartridge SRAM | 6318 | 136 | Data 1: text | Text strings (probably names) | game text codes | guessed |
| cartridge SRAM | 63a0 | 1 | Data 1: story group flags | Story-route / party-group flags | u8 bitflags | likely |
| cartridge SRAM | 63a1 | 2 | Data 1: marker | Slot in use: 007B = saved, FFFF = empty | u16le | likely |
| cartridge SRAM | 63a3 | 2 | Data 1: checksum | 16-bit word sum over the first FD0h bytes of the slot (last 0Eh data bytes not covered) | u16le sum16 | likely |
| cartridge SRAM | 63a5 | 4 | Data 2: money | Money (資金) | u32le | likely |
| cartridge SRAM | 63a9 | 4 | Data 2: counter | Second 32-bit counter kept next to money | u32le | guessed |
| cartridge SRAM | 63ad | 2 | Data 2: total turns | Total turns; the screen shows this value plus 1 | u16le | likely |
| cartridge SRAM | 63af | 32 | Data 2: story progress | Story progress block (scene index, cleared-map bits, event flags) | bytes | likely |
| cartridge SRAM | 63cf | 16 | Data 2: owner name | Owner name from the console profile | console name codes | likely |
| cartridge SRAM | 63df | 6 | Data 2: owner profile | Owner birth year (u16), month, day, sex, blood type from the console profile | u16le+u8 x4 | likely |
| cartridge SRAM | 63e5 | 2091 | Data 2: unit table | 123 unit records of 17 bytes (as in the battle save) | records | likely |
| cartridge SRAM | 6c10 | 855 | Data 2: pilot table | 95 pilot records of 9 bytes | records | likely |
| cartridge SRAM | 6f67 | 896 | Data 2: word table | 448 16-bit values (meaning not traced) | u16le x448 | guessed |
| cartridge SRAM | 72e7 | 20 | Data 2: item stock | 20 small counters | u8 x20 | guessed |
| cartridge SRAM | 72fb | 136 | Data 2: text | Text strings (probably names) | game text codes | guessed |
| cartridge SRAM | 7383 | 1 | Data 2: story group flags | Story-route / party-group flags | u8 bitflags | likely |
| cartridge SRAM | 7384 | 2 | Data 2: marker | Slot in use: 007B = saved, FFFF = empty | u16le | likely |
| cartridge SRAM | 7386 | 2 | Data 2: checksum | 16-bit word sum over the first FD0h bytes of the slot (last 0Eh data bytes not covered) | u16le sum16 | likely |
| cartridge SRAM | 7388 | 26 | clear record 1: data | Record kept for transfer to the next part of the series (written when the part is finished; never written in these states) | bytes | likely |
| cartridge SRAM | 73a2 | 9 | clear record 1: turns and money | Packed summary: bits 0-9 total turns, bits 10-19 money in units of 5000 (rest not traced) | bitfields | likely |
| cartridge SRAM | 73ab | 2 | clear record 1: marker | Record in use: 007B = written, FFFF = empty | u16le | likely |
| cartridge SRAM | 73ad | 2 | clear record 1: checksum | 16-bit sum of the 17 little-endian words at the start of the record (byte 22h not covered) | u16le sum16 | likely |
| cartridge SRAM | 73af | 26 | clear record 2: data | Record kept for transfer to the next part of the series (written when the part is finished; never written in these states) | bytes | likely |
| cartridge SRAM | 73c9 | 9 | clear record 2: turns and money | Packed summary: bits 0-9 total turns, bits 10-19 money in units of 5000 (rest not traced) | bitfields | likely |
| cartridge SRAM | 73d2 | 2 | clear record 2: marker | Record in use: 007B = written, FFFF = empty | u16le | likely |
| cartridge SRAM | 73d4 | 2 | clear record 2: checksum | 16-bit sum of the 17 little-endian words at the start of the record (byte 22h not covered) | u16le sum16 | likely |
| cartridge SRAM | 73d6 | 26 | clear record 3: data | Record kept for transfer to the next part of the series (written when the part is finished; never written in these states) | bytes | likely |
| cartridge SRAM | 73f0 | 9 | clear record 3: turns and money | Packed summary: bits 0-9 total turns, bits 10-19 money in units of 5000 (rest not traced) | bitfields | likely |
| cartridge SRAM | 73f9 | 2 | clear record 3: marker | Record in use: 007B = written, FFFF = empty | u16le | likely |
| cartridge SRAM | 73fb | 2 | clear record 3: checksum | 16-bit sum of the 17 little-endian words at the start of the record (byte 22h not covered) | u16le sum16 | likely |
| cartridge SRAM | 73fd | 26 | clear record 4: data | Record kept for transfer to the next part of the series (written when the part is finished; never written in these states) | bytes | likely |
| cartridge SRAM | 7417 | 9 | clear record 4: turns and money | Packed summary: bits 0-9 total turns, bits 10-19 money in units of 5000 (rest not traced) | bitfields | likely |
| cartridge SRAM | 7420 | 2 | clear record 4: marker | Record in use: 007B = written, FFFF = empty | u16le | likely |
| cartridge SRAM | 7422 | 2 | clear record 4: checksum | 16-bit sum of the 17 little-endian words at the start of the record (byte 22h not covered) | u16le sum16 | likely |
| cartridge SRAM | 7424 | 2 | signature copy | Second copy of the signature 007B | u16le | confirmed |
| cartridge SRAM | 7426 | 2 | area checksum copy | Second copy of the whole-area checksum; both copies must match | u16le | confirmed |
| cartridge SRAM | 7428 | 3032 | unused | Not used (zero) | - | likely |
| built-in EEPROM | 0000 | 128 | console profile | Console owner profile in internal memory (not written by this game; read for the owner fields) | - | confirmed |

## Saved fields (14)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x133eb-133ee | 4 | susp_money | diff test saves 500->1000 = screen; code d000:a726 <- 0244 | d000:a726 |
| 0x133f3-133fc | 10 | susp_battle_vars | code d000:a4ac <- 096f,0971,0248,024a,0242; diff 33fb 2->3 | d000:a4ac |
| 0x133fd-1341c | 32 | susp_battle_block | code d000:a4ac <- 08dc | d000:a4ac |
| 0x1341d-1341e | 2 | susp_map_cursor | code d000:a4ac <- 02fc/02fb; diff test saves | d000:a4ac |
| 0x1341f-1342a | 12 | susp_battle_words | code d000:a4ac <- 0179-0184 | d000:a4ac |
| 0x1342b-1342c | 2 | susp_total_turns | diff test saves 2->3 vs screen 3->4; code d000:a726 <- 0240 | d000:a726 |
| 0x13463-1409e | 3132 | susp_battle_units | code d000:a4ac <- sram 1515 (54x3a); equals live bytes in a test save | d000:a4ac |
| 0x1409f-1441e | 896 | susp_battle_objects | code d000:a4ac <- sram 2151 (64x0e); equals live bytes | d000:a4ac |
| 0x1441f-153bd | 3999 | susp_campaign_tables | code d000:a726 slot 0 <- sram 24d1/2cfc/3053/33d3/0ec9, 0960 | d000:a726 |
| 0x153be-153bf | 2 | susp_marker | diff test saves ffff->007b; code d000:b046 | d000:a726,d000:af3c |
| 0x153c0-153c1 | 2 | susp_sum | code d000:b0a6 AX=0; recomputed test saves | d000:a726,d000:af3c |
| 0x153c2-163a4 | 4067 | save_data1 | code d000:a726 table d000:a43c; empty in all states | d000:a726 |
| 0x17388-17423 | 156 | clear_records | code c000:4de2 <- 0f19, 0926; readers c000:4e73/4e94 | c000:4de2,d000:af3c |
| 0x133e7-133ea | 4 | save_signature_and_sum | code d000:af3c; recomputed | d000:a726,c000:4de2,d000:af3c |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| d000:a4ac | battle_save_write | battle save slot 33eb-53c1 (battle part) then calls a726(0); area sum |
| d000:a726 | save_slot_write | slot AX (0 battle save,  1 Data 1,  2 Data 2) + marker 7b + slot sum + area sum |
| d000:aa08 | battle_save_read | RAM 096f, 0971, 0248, 024a(\|400), 0242, 08dc, 02fb, 0179-0184; SRAM 1515, 2151 |
| d000:ac94 | save_slot_read | RAM/SRAM vars of a726 |
| d000:b0a6 | save_sum16 | - |
| d000:b046 | save_slot_valid | - |
| d000:af3c | save_area_check_or_init | signature 33e7/7424,  area sum 33e9/7426,  all markers/sums ffff,  default slot and record bodies |
| c000:4de2 | clear_record_write | clear record AX (7388/73af/73d6/73fd),  marker,  sum,  area sum |
| c000:4d5a | clear_record_sum16 | - |
| c000:4e73 | clear_record_turns | - |
| c000:4e94 | clear_record_money | - |
| f000:8b5b | money_add | RAM 0244 (u32,  capped 9999999) |
| c000:004e | map_start_init | RAM 0242=0,  024a=0,  02fb=7,  02fc=4 |
| d000:c9cb | new_game_setup | RAM 0240 (from carried-over 047f & 3ff),  money,  tables |

# Super Robot Taisen Compact 2 Dai-3-bu: Ginga Kessen Hen: save map

Part of [Super Robot Taisen Compact 2 Dai-3-bu: Ginga Kessen Hen](Super-Robot-Taisen-Compact-2-Dai-3-bu-Ginga-Kessen-Hen#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (70 fields, 27 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 13287 | work memory | Live game state kept in battery memory (unit, pilot and item tables, text, map work). The save slots are copies of parts of it; it is not a save by itself | mixed | confirmed |
| cartridge SRAM | 33e7 | 2 | signature | Save-area signature, value 007B. If this or its copy at 7424 is wrong, or the area sum fails, the game rebuilds the save area with all slots empty at power-on | u16le | confirmed |
| cartridge SRAM | 33e9 | 2 | area checksum | Checksum of the whole save area 33EB-741A: 16-bit sum of little-endian words, carry dropped. Copy at 7426 | u16le sum16 | confirmed |
| cartridge SRAM | 33eb | 4 | suspend: money | Battle suspend slot (Continue): money | u32le | likely |
| cartridge SRAM | 33ef | 4 | suspend: counter | Battle suspend slot: second 32-bit counter (same meaning as slot +04) | u32le | guessed |
| cartridge SRAM | 33f3 | 56 | suspend: battle state | Battle suspend slot: battle-only values (map position, phase and similar); restored by the suspend loader | mixed | likely |
| cartridge SRAM | 342b | 56 | suspend: campaign header | Battle suspend slot: total turns, story progress, owner profile (same fields as slot +08..+3F) | mixed | likely |
| cartridge SRAM | 3463 | 3132 | suspend: battle units | Battle suspend slot: 54 on-map unit records of 58 bytes | records | likely |
| cartridge SRAM | 409f | 896 | suspend: battle table | Battle suspend slot: 64 records of 14 bytes (battle map objects) | records | likely |
| cartridge SRAM | 441f | 3999 | suspend: campaign tables | Battle suspend slot: unit, pilot, upgrade, item and text tables and story flags (same layout as slot +40..+FDE) | records | likely |
| cartridge SRAM | 53be | 2 | suspend: marker | Suspend slot in use: 007B = valid, FFFF = empty (Continue is skipped when not 007B) | u16le | confirmed |
| cartridge SRAM | 53c0 | 2 | suspend: checksum | Suspend slot checksum: 16-bit word sum over 33EB-53BA | u16le sum16 | likely |
| cartridge SRAM | 53c2 | 4 | Data 1: money | Money (資金) shown on the save list | u32le | confirmed |
| cartridge SRAM | 53c6 | 4 | Data 1: counter | Second 32-bit counter, cleared with money at new game; 0 in this save | u32le | guessed |
| cartridge SRAM | 53ca | 2 | Data 1: total turns | Total turns (総ターン数); the screen shows this value plus 1 | u16le | confirmed |
| cartridge SRAM | 53cc | 1 | Data 1: scene | Current scene index (0 = scene 1) | u8 | likely |
| cartridge SRAM | 53cd | 1 | Data 1: unknown | unknown (part of story progress block) | u8 | guessed |
| cartridge SRAM | 53ce | 2 | Data 1: maps cleared | Maps cleared in the current scene, one bit per map; the save list shows the number of cleared stages | u16le bitflags | likely |
| cartridge SRAM | 53d0 | 28 | Data 1: story progress | Rest of the story progress block (event flags) | bytes | guessed |
| cartridge SRAM | 53ec | 16 | Data 1: owner name | Owner name copied from the console profile at new game | console name codes | confirmed |
| cartridge SRAM | 53fc | 2 | Data 1: owner birth year | Owner birth year from the console profile, converted from BCD | u16le | confirmed |
| cartridge SRAM | 53fe | 1 | Data 1: owner birth month | Owner birth month from the console profile | u8 | confirmed |
| cartridge SRAM | 53ff | 1 | Data 1: owner birth day | Owner birth day from the console profile | u8 | confirmed |
| cartridge SRAM | 5400 | 1 | Data 1: owner sex | Owner sex from the console profile (0-2) | u8 | confirmed |
| cartridge SRAM | 5401 | 1 | Data 1: owner blood type | Owner blood type from the console profile (0-4); with the birthday it feeds a per-character value (d000:9cb8) | u8 | confirmed |
| cartridge SRAM | 5402 | 2091 | Data 1: unit table | 123 unit (robot) records of 17 bytes: +0 flags (bit0 in your army, bit7 usable now), +1 index, +2 unit type, +3..+5 upgrade levels (one nibble each), +6..+9 zero, +A assigned pilot (FF none), +B..+F equipped parts (FF none), +10 story-group mask | records | likely |
| cartridge SRAM | 5c2d | 855 | Data 1: pilot table | 95 pilot records of 9 bytes: +0 in army, +1 unit ridden (u16, FFFF none), +3 pilot id, +4 points (u16, new game from previous part adds 500 per step), +8 availability flags | records | likely |
| cartridge SRAM | 5f84 | 896 | Data 1: word table | 448 16-bit values (probably per-unit/weapon upgrade or growth data) | u16le x448 | guessed |
| cartridge SRAM | 6304 | 20 | Data 1: item stock | 20 small counters 0-7 (probably strengthening-part stock) | u8 x20 | guessed |
| cartridge SRAM | 6318 | 136 | Data 1: text | Text strings in the game's own character codes, FF-terminated (probably names) | game text codes | guessed |
| cartridge SRAM | 63a0 | 1 | Data 1: story group flags | Story-route / party-group flags; units whose group mask matches become usable | u8 bitflags | likely |
| cartridge SRAM | 63a1 | 2 | Data 1: marker | Slot in use: 007B = saved, FFFF = empty (save list shows ----) | u16le | confirmed |
| cartridge SRAM | 63a3 | 2 | Data 1: checksum | Slot checksum: 16-bit sum of little-endian words over the first FD0h bytes of the slot (the last 0Eh data bytes are not covered) | u16le sum16 | confirmed |
| cartridge SRAM | 63a5 | 4 | Data 2: money | Money (資金) shown on the save list | u32le | confirmed |
| cartridge SRAM | 63a9 | 4 | Data 2: counter | Second 32-bit counter, cleared with money at new game; 0 in this save | u32le | guessed |
| cartridge SRAM | 63ad | 2 | Data 2: total turns | Total turns (総ターン数); the screen shows this value plus 1 | u16le | confirmed |
| cartridge SRAM | 63af | 1 | Data 2: scene | Current scene index (0 = scene 1) | u8 | likely |
| cartridge SRAM | 63b0 | 1 | Data 2: unknown | unknown (part of story progress block) | u8 | guessed |
| cartridge SRAM | 63b1 | 2 | Data 2: maps cleared | Maps cleared in the current scene, one bit per map; the save list shows the number of cleared stages | u16le bitflags | likely |
| cartridge SRAM | 63b3 | 28 | Data 2: story progress | Rest of the story progress block (event flags) | bytes | guessed |
| cartridge SRAM | 63cf | 16 | Data 2: owner name | Owner name copied from the console profile at new game | console name codes | confirmed |
| cartridge SRAM | 63df | 2 | Data 2: owner birth year | Owner birth year from the console profile, converted from BCD | u16le | confirmed |
| cartridge SRAM | 63e1 | 1 | Data 2: owner birth month | Owner birth month from the console profile | u8 | confirmed |
| cartridge SRAM | 63e2 | 1 | Data 2: owner birth day | Owner birth day from the console profile | u8 | confirmed |
| cartridge SRAM | 63e3 | 1 | Data 2: owner sex | Owner sex from the console profile (0-2) | u8 | confirmed |
| cartridge SRAM | 63e4 | 1 | Data 2: owner blood type | Owner blood type from the console profile (0-4); with the birthday it feeds a per-character value (d000:9cb8) | u8 | confirmed |
| cartridge SRAM | 63e5 | 2091 | Data 2: unit table | 123 unit (robot) records of 17 bytes: +0 flags (bit0 in your army, bit7 usable now), +1 index, +2 unit type, +3..+5 upgrade levels (one nibble each), +6..+9 zero, +A assigned pilot (FF none), +B..+F equipped parts (FF none), +10 story-group mask | records | likely |
| cartridge SRAM | 6c10 | 855 | Data 2: pilot table | 95 pilot records of 9 bytes: +0 in army, +1 unit ridden (u16, FFFF none), +3 pilot id, +4 points (u16, new game from previous part adds 500 per step), +8 availability flags | records | likely |
| cartridge SRAM | 6f67 | 896 | Data 2: word table | 448 16-bit values (probably per-unit/weapon upgrade or growth data) | u16le x448 | guessed |
| cartridge SRAM | 72e7 | 20 | Data 2: item stock | 20 small counters 0-7 (probably strengthening-part stock) | u8 x20 | guessed |
| cartridge SRAM | 72fb | 136 | Data 2: text | Text strings in the game's own character codes, FF-terminated (probably names) | game text codes | guessed |
| cartridge SRAM | 7383 | 1 | Data 2: story group flags | Story-route / party-group flags; units whose group mask matches become usable | u8 bitflags | likely |
| cartridge SRAM | 7384 | 2 | Data 2: marker | Slot in use: 007B = saved, FFFF = empty (save list shows ----) | u16le | confirmed |
| cartridge SRAM | 7386 | 2 | Data 2: checksum | Slot checksum: 16-bit sum of little-endian words over the first FD0h bytes of the slot (the last 0Eh data bytes are not covered) | u16le sum16 | confirmed |
| cartridge SRAM | 7388 | 35 | extra block 1: data | unknown (small block with its own marker; never used in these states) | bytes | guessed |
| cartridge SRAM | 73ab | 2 | extra block 1: marker | Block marker, FFFF = empty | u16le | likely |
| cartridge SRAM | 73ad | 2 | extra block 1: check | Block check word, FFFF while empty | u16le | likely |
| cartridge SRAM | 73af | 35 | extra block 2: data | unknown (small block with its own marker; never used in these states) | bytes | guessed |
| cartridge SRAM | 73d2 | 2 | extra block 2: marker | Block marker, FFFF = empty | u16le | likely |
| cartridge SRAM | 73d4 | 2 | extra block 2: check | Block check word, FFFF while empty | u16le | likely |
| cartridge SRAM | 73d6 | 35 | extra block 3: data | unknown (small block with its own marker; never used in these states) | bytes | guessed |
| cartridge SRAM | 73f9 | 2 | extra block 3: marker | Block marker, FFFF = empty | u16le | likely |
| cartridge SRAM | 73fb | 2 | extra block 3: check | Block check word, FFFF while empty | u16le | likely |
| cartridge SRAM | 73fd | 35 | extra block 4: data | unknown (small block with its own marker; never used in these states) | bytes | guessed |
| cartridge SRAM | 7420 | 2 | extra block 4: marker | Block marker, FFFF = empty | u16le | likely |
| cartridge SRAM | 7422 | 2 | extra block 4: check | Block check word, FFFF while empty | u16le | likely |
| cartridge SRAM | 7424 | 2 | signature copy | Second copy of the signature 007B | u16le | confirmed |
| cartridge SRAM | 7426 | 2 | area checksum copy | Second copy of the whole-area checksum; both copies must match | u16le | confirmed |
| cartridge SRAM | 7428 | 3032 | unused | Not used (zero) | - | likely |
| built-in EEPROM | 0000 | 128 | console profile | Console owner profile in internal memory (not written by this game; read for the owner fields above) | - | confirmed |

## Saved fields (15)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x153c2-153c5 | 4 | save_money | code d000:a608 <- 0244; recomputed sum | d000:a608 |
| 0x153ca-153cb | 2 | save_total_turns | code d000:a608 <- 0240; d000:b0ee prints +1 | d000:a608 |
| 0x153cc-153eb | 32 | save_progress | code d000:a608 <- 08fc | d000:a608 |
| 0x153ec-153fb | 16 | save_owner_name | code d000:a608 <- 093b | d000:a608 |
| 0x153fc-15401 | 6 | save_owner_profile | code d000:a608 <- 094b/094d/094e/094f/0950 | d000:a608 |
| 0x15402-15c2c | 2091 | save_unit_table | code d000:a608 <- sram 124d1 | d000:a608 |
| 0x15c2d-15f83 | 855 | save_pilot_table | code d000:a608 <- sram 12cfc | d000:a608 |
| 0x15f84-16303 | 896 | save_word_table | code d000:a608 <- sram 13053 | d000:a608 |
| 0x16304-16317 | 20 | save_item_stock | code d000:a608 <- sram 133d3 | d000:a608 |
| 0x16318-1639f | 136 | save_text | code d000:a608 <- sram 10ec9 | d000:a608 |
| 0x163a0 | 1 | save_group_flags | code d000:a608 <- 0960 | d000:a608 |
| 0x163a1-163a2 | 2 | save_slot_marker | code d000:a608, d000:af28 | d000:a608,d000:ae1e |
| 0x163a3-163a4 | 2 | save_slot_sum | code d000:af88; recomputed | d000:a608,d000:ae1e |
| 0x133e7-133e8 | 2 | save_signature | code d000:ae1e | d000:ae1e |
| 0x133e9-133ea | 2 | save_area_sum | code d000:af88 AX=ff; recomputed | d000:a608,d000:ae1e |

## Game code that changes saved values (11)

| Address | Name | Updates |
|---|---|---|
| d000:a608 | save_slot_write | save slot AX (1=Data 1,  2=Data 2,  0=suspend part) + slot marker/sum + area sum |
| d000:ab76 | save_slot_read | same RAM/SRAM vars |
| d000:af88 | save_sum16 | - |
| d000:af28 | save_slot_valid | - |
| d000:ae1e | save_area_check_or_init | signature 33e7/7424,  area sum 33e9/7426,  all markers |
| d000:a8ea | suspend_read | RAM 0248, 024a, 0242, 0179-0183, 02fb, 08dc, 096f; battle tables |
| d000:b1d4 | save_list_show_turns_money | screen |
| d000:b046 | progress_cleared_count | - |
| d000:9d1e | owner_profile_read | 093b, 094b-0950 |
| d000:c8f3 | new_game_setup | 0244 money,  0240 turns,  pilot points,  33d3 stock |
| e000:7da4 - | event_script_group_flags | 0960 |

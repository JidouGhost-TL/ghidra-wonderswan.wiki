# Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen: save map

Part of [Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen](Super-Robot-Taisen-Compact-2-Dai-1-bu-Chijou-Gekidou-Hen#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (67 fields, 16 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 16458 | work memory | Live game state kept in battery memory (map, unit, pilot and item tables, names). The save slots are copies of parts of it; it is not a save by itself | mixed | confirmed |
| cartridge SRAM | 404A | 2 | signature | Save-area signature, value 007B. If this or its copy at 7D84 is wrong, or the area checksum fails, the game wipes all slots to empty at power-on | u16le | confirmed |
| cartridge SRAM | 404C | 2 | area checksum | Checksum of the whole save area 404E-7D7D: 16-bit sum of little-endian words, carry dropped. Copy at 7D86 | u16le sum16 | confirmed |
| cartridge SRAM | 404E | 4 | battle save: money | Money (資金) at the time of the battle-map save | u32le | confirmed |
| cartridge SRAM | 4052 | 4 | battle save: counter | Second 32-bit counter, cleared with money at new game; 0 here | u32le | guessed |
| cartridge SRAM | 4056 | 4 | battle save: battle values | Two 16-bit battle values, restored on Continue | u16le x2 | guessed |
| cartridge SRAM | 405A | 2 | battle save: battle value | Battle value restored on Continue | u16le | guessed |
| cartridge SRAM | 405C | 2 | battle save: battle mode flags | Battle mode bits; the loader sets bit 0400 when resuming | u16le bitflags | guessed |
| cartridge SRAM | 405E | 2 | battle save: battle value | Battle value restored on Continue | u16le | guessed |
| cartridge SRAM | 4060 | 32 | battle save: battle work block | 32-byte battle work block (phase/map state); byte 4074 = 3 in a test save | bytes | guessed |
| cartridge SRAM | 4080 | 1 | battle save: cursor row | Map cursor row (Y) when saved | u8 | likely |
| cartridge SRAM | 4081 | 1 | battle save: cursor column | Map cursor column (X) when saved | u8 | likely |
| cartridge SRAM | 4082 | 12 | battle save: battle values | Six 16-bit battle values restored on Continue | u16le x6 | guessed |
| cartridge SRAM | 408E | 2 | battle save: total turns | Total turns (ターン数); the screen shows this value plus 1 | u16le | confirmed |
| cartridge SRAM | 4090 | 32 | battle save: story progress | Story progress block (scene number, cleared maps, event flags); read to show the scene/stage on the save list; all zero in the first map | bytes | likely |
| cartridge SRAM | 40B0 | 16 | battle save: owner name | Owner name copied from the console owner profile | console name codes | confirmed |
| cartridge SRAM | 40C0 | 2 | battle save: owner birth year | Owner birth year from the console profile, converted from BCD (0 when not set) | u16le | confirmed |
| cartridge SRAM | 40C2 | 1 | battle save: owner birth month | Owner birth month from the console profile | u8 | confirmed |
| cartridge SRAM | 40C3 | 1 | battle save: owner birth day | Owner birth day from the console profile | u8 | confirmed |
| cartridge SRAM | 40C4 | 1 | battle save: owner sex | Owner sex from the console profile | u8 | confirmed |
| cartridge SRAM | 40C5 | 1 | battle save: owner blood type | Owner blood type from the console profile | u8 | confirmed |
| cartridge SRAM | 40C6 | 3132 | battle save: units on the map | 54 records of 58 bytes, one per unit on the battle map: +0 side (00 player, 09 enemy), +1 flags (80 present, 30 set after the unit has moved), +6 unit type, +9 index, +A pilot, +C moves left this turn, +11 column, +12 row, +13 HP, +15 EN, +17 max HP, +19 max EN (u16le); unused records FF/00 | records | likely |
| cartridge SRAM | 4D02 | 896 | battle save: pilots on the map | 64 records of 14 bytes for the pilots on the battle map (+2 pilot id, +4 u16 value, +8 spirit points, +B second copy of a counter cleared after acting) | records | guessed |
| cartridge SRAM | 5082 | 1870 | battle save: unit table | 110 unit (robot) records of 17 bytes: +0 flags (bit0 in your army), +1 index, +2 unit type, +A assigned pilot (FF none), +B..+F parts (FF none), +10 story-group mask | records | likely |
| cartridge SRAM | 57D0 | 819 | battle save: pilot table | 91 pilot records of 9 bytes: +0 flag, +1 unit ridden (u16le, FFFF none), +3 pilot id, +4 points (u16le), +8 availability flag | records | likely |
| cartridge SRAM | 5B03 | 896 | battle save: word table | 448 16-bit values (probably upgrade or growth data) | u16le x448 | guessed |
| cartridge SRAM | 5E83 | 20 | battle save: item stock | 20 small counters (probably part stock); all zero here | u8 x20 | guessed |
| cartridge SRAM | 5E97 | 136 | battle save: names | Text strings in the game's own character codes, FF-terminated (probably the protagonist and other entered names) | game text codes | guessed |
| cartridge SRAM | 5F1F | 1 | battle save: story group flags | Story-route / party-group flags (1 at new game) | u8 bitflags | guessed |
| cartridge SRAM | 5F20 | 2 | battle save: marker | Battle save in use: 007B = valid, FFFF = empty. The title menu only offers コンティニュー when this is valid and the checksum matches | u16le | confirmed |
| cartridge SRAM | 5F22 | 2 | battle save: checksum | Battle save checksum: 16-bit sum of little-endian words over 404E-5F1D (the last 2 data bytes are not covered) | u16le sum16 | confirmed |
| cartridge SRAM | 5F24 | 4 | Data 1: money | Money (資金) shown on the save list | u32le | likely |
| cartridge SRAM | 5F28 | 4 | Data 1: counter | Second 32-bit counter | u32le | guessed |
| cartridge SRAM | 5F2C | 2 | Data 1: total turns | Total turns; the screen shows this value plus 1 | u16le | likely |
| cartridge SRAM | 5F2E | 32 | Data 1: story progress | Story progress block (scene, cleared maps, event flags) | bytes | likely |
| cartridge SRAM | 5F4E | 16 | Data 1: owner name | Owner name from the console profile | console name codes | likely |
| cartridge SRAM | 5F5E | 6 | Data 1: owner birthday, sex, blood type | Birth year (u16le), month, day, sex, blood type from the console profile | u16le+u8x4 | likely |
| cartridge SRAM | 5F64 | 1870 | Data 1: unit table | 110 unit records of 17 bytes (same layout as the battle save) | records | likely |
| cartridge SRAM | 66B2 | 819 | Data 1: pilot table | 91 pilot records of 9 bytes | records | likely |
| cartridge SRAM | 69E5 | 896 | Data 1: word table | 448 16-bit values | u16le x448 | guessed |
| cartridge SRAM | 6D65 | 20 | Data 1: item stock | 20 small counters | u8 x20 | guessed |
| cartridge SRAM | 6D79 | 136 | Data 1: names | Name strings in game text codes | game text codes | guessed |
| cartridge SRAM | 6E01 | 1 | Data 1: story group flags | Story-route / party-group flags | u8 bitflags | guessed |
| cartridge SRAM | 6E02 | 2 | Data 1: marker | Slot in use: 007B = saved, FFFF = empty | u16le | likely |
| cartridge SRAM | 6E04 | 2 | Data 1: checksum | 16-bit sum of little-endian words over the first ED0h bytes of the slot (last 0Eh data bytes not covered) | u16le sum16 | likely |
| cartridge SRAM | 6E06 | 4 | Data 2: money | Money (資金) shown on the save list | u32le | likely |
| cartridge SRAM | 6E0A | 4 | Data 2: counter | Second 32-bit counter | u32le | guessed |
| cartridge SRAM | 6E0E | 2 | Data 2: total turns | Total turns; the screen shows this value plus 1 | u16le | likely |
| cartridge SRAM | 6E10 | 32 | Data 2: story progress | Story progress block (scene, cleared maps, event flags) | bytes | likely |
| cartridge SRAM | 6E30 | 16 | Data 2: owner name | Owner name from the console profile | console name codes | likely |
| cartridge SRAM | 6E40 | 6 | Data 2: owner birthday, sex, blood type | Birth year (u16le), month, day, sex, blood type from the console profile | u16le+u8x4 | likely |
| cartridge SRAM | 6E46 | 1870 | Data 2: unit table | 110 unit records of 17 bytes (same layout as the battle save) | records | likely |
| cartridge SRAM | 7594 | 819 | Data 2: pilot table | 91 pilot records of 9 bytes | records | likely |
| cartridge SRAM | 78C7 | 896 | Data 2: word table | 448 16-bit values | u16le x448 | guessed |
| cartridge SRAM | 7C47 | 20 | Data 2: item stock | 20 small counters | u8 x20 | guessed |
| cartridge SRAM | 7C5B | 136 | Data 2: names | Name strings in game text codes | game text codes | guessed |
| cartridge SRAM | 7CE3 | 1 | Data 2: story group flags | Story-route / party-group flags | u8 bitflags | guessed |
| cartridge SRAM | 7CE4 | 2 | Data 2: marker | Slot in use: 007B = saved, FFFF = empty | u16le | likely |
| cartridge SRAM | 7CE6 | 2 | Data 2: checksum | 16-bit sum of little-endian words over the first ED0h bytes of the slot (last 0Eh data bytes not covered) | u16le sum16 | likely |
| cartridge SRAM | 7CE8 | 39 | record 1 (carry-over) | Small record: 26 bytes copied from the names area (work memory 1CFF) + 9 bytes packed from RAM 0923 (turns in 10 bits, money/5000 in 10 bits), marker 007B/FFFF at +23, word sum of +0..+21 at +25. The fourth title-menu entry is only offered when one is valid. Probably finished-game data passed on to the next part; empty in all states | mixed | guessed |
| cartridge SRAM | 7D0F | 39 | record 2 (carry-over) | Small record: 26 bytes copied from the names area (work memory 1CFF) + 9 bytes packed from RAM 0923 (turns in 10 bits, money/5000 in 10 bits), marker 007B/FFFF at +23, word sum of +0..+21 at +25. The fourth title-menu entry is only offered when one is valid. Probably finished-game data passed on to the next part; empty in all states | mixed | guessed |
| cartridge SRAM | 7D36 | 39 | record 3 (carry-over) | Small record: 26 bytes copied from the names area (work memory 1CFF) + 9 bytes packed from RAM 0923 (turns in 10 bits, money/5000 in 10 bits), marker 007B/FFFF at +23, word sum of +0..+21 at +25. The fourth title-menu entry is only offered when one is valid. Probably finished-game data passed on to the next part; empty in all states | mixed | guessed |
| cartridge SRAM | 7D5D | 39 | record 4 (carry-over) | Small record: 26 bytes copied from the names area (work memory 1CFF) + 9 bytes packed from RAM 0923 (turns in 10 bits, money/5000 in 10 bits), marker 007B/FFFF at +23, word sum of +0..+21 at +25. The fourth title-menu entry is only offered when one is valid. Probably finished-game data passed on to the next part; empty in all states | mixed | guessed |
| cartridge SRAM | 7D84 | 2 | signature copy | Copy of the signature 007B | u16le | confirmed |
| cartridge SRAM | 7D86 | 2 | area checksum copy | Copy of the area checksum at 404C | u16le sum16 | confirmed |
| cartridge SRAM | 7D88 | 632 | unused | Not written by the game (zero) | - | unknown |
| built-in EEPROM | 0000 | 128 | owner profile (not save data) | Console owner profile in the console memory; the game only reads it (owner name, birthday, sex, blood type) and never writes it | console format | confirmed |

## Saved fields (4)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xsram:404a | 2 | save_signature | code d000:adfe | d000:adfe |
| 0xsram:404c | 2 | area_sum | code d000:af68; recomputed | d000:a5e8, c000:282a, d000:adfe |
| 0xsram:5f20 | 2 | battle_save_marker | code d000:af08; diff test saves | d000:a5e8 (slot 0) |
| 0xsram:5f22 | 2 | battle_save_sum | code d000:af68; recomputed test saves | d000:a5e8 |

## Game code that changes saved values (12)

| Address | Name | Updates |
|---|---|---|
| d000:a36e | save_battle | sram 4056-408d,  40c6-5081 (battle save) then calls d000:a5e8 slot 0 |
| d000:a5e8 | save_slot | slot fields (tables d000:a2fc-a357),  slot sum (a2ee),  marker (a2e0),  area sum 404c/7d86 |
| d000:af68 | save_checksum | returns sum |
| d000:af08 | save_slot_valid | - |
| d000:adfe | save_poweron_check | rebuilds area (a36e,  a5e8,  c000:282a,  all markers ffff,  signature,  sums) when invalid |
| d000:a8ca | load_battle | ram 096c/096e/0248/024a/0242/08da/02fb/02fc/0179-0184; sram 2279/2eb5; then d000:ab56(0) |
| d000:ab56 | load_slot | ram 0244/0968/0240/... and work tables |
| c000:282a | save_carryover_record | sram 7ce8+27*n records,  marker,  sum,  area sum |
| c000:27a2 | carryover_checksum / area_checksum | returns sum |
| d000:9cee | read_owner_profile | ram 0938-094d |
| 5000:1809 | map_menu_save_handler | calls d000:a36e on はい |
| f000:0572 | title_menu | selects コンティニュー only when d000:af08(0) valid; 4th entry only when a carry-over record is valid |

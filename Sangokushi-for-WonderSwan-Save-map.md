# Sangokushi for WonderSwan: save map

Part of [Sangokushi for WonderSwan](Sangokushi-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (67 fields, 34 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 8192 | work area | Live game state while playing (the game keeps its working tables in this part of the cartridge memory). Not a save slot: the save copies parts of it (see the slot rows) and loading copies them back | - | confirmed |
| cartridge SRAM | 0x2000 | 288 | unused pre | Unused, stays zero | zero | confirmed |
| cartridge SRAM | 0x2120 | 3362 | slot1 | Save slot 1 (3362 bytes, layout below; offsets in the following rows are relative to the slot start) | record | confirmed |
| cartridge SRAM | 0x2e42 | 3362 | slot2 | Save slot 2, same layout | record | confirmed |
| cartridge SRAM | 0x3b64 | 3362 | slot3 | Save slot 3, same layout | record | confirmed |
| cartridge SRAM | 0x4886 | 14202 | unused post | Unused, stays zero | zero | confirmed |
| cartridge SRAM | slot+0x000 | 4 | magic | Text "KOEI"; a slot is only treated as used when this and the next 4 bytes match | ascii | confirmed |
| cartridge SRAM | slot+0x004 | 2 | maker code | Always 4 (the publisher number in the cartridge header) | u16le | confirmed |
| cartridge SRAM | slot+0x006 | 1 | game code | Always 2 (the game number in the cartridge header) | u8 | confirmed |
| cartridge SRAM | slot+0x007 | 1 | format code | Always 0x10 | u8 | confirmed |
| cartridge SRAM | slot+0x008 | 456 | provinces | 19 province records of 24 bytes; copy of working table 0x11c8-0x138f | record | confirmed |
| cartridge SRAM | slot+0x008+24n+0x00 | 1 | prov officer list | First officer (officer number) of the list of officers serving in this province; 0xff = none. The list continues through each officer record byte +0x00 | u8 | likely |
| cartridge SRAM | slot+0x008+24n+0x01 | 1 | prov free list | First officer of a second list in this province (officers with no force); 0xff = none | u8 | likely |
| cartridge SRAM | slot+0x008+24n+0x02 | 4 | gold | Gold of the province (capped at 60000) | u32le | confirmed |
| cartridge SRAM | slot+0x008+24n+0x06 | 4 | food | Food of the province (capped at 60000) | u32le | confirmed |
| cartridge SRAM | slot+0x008+24n+0x0a | 2 | soldiers | Soldiers in the province (capped at 999) | u16le | confirmed |
| cartridge SRAM | slot+0x008+24n+0x0c | 1 | land | Land development value (first bar on the right of the province screen, rice-plant icon) | u8 | confirmed |
| cartridge SRAM | slot+0x008+24n+0x0d | 1 | flood control | Flood control value (second bar, waves icon) | u8 | confirmed |
| cartridge SRAM | slot+0x008+24n+0x0e | 1 | people loyalty | Loyalty of the people (third bar, ruler-and-people icon) | u8 | confirmed |
| cartridge SRAM | slot+0x008+24n+0x0f | 4 | population | Population figure shown on the province screen (capped at 50000); stored unaligned | u32le | confirmed |
| cartridge SRAM | slot+0x008+24n+0x13 | 1 | army value | Fourth bar on the province screen (soldier icon; most likely training or arms of the army) | u8 | likely |
| cartridge SRAM | slot+0x008+24n+0x14 | 1 | owner force | Force (0-18) that owns the province; 0xff = nobody | u8 | confirmed |
| cartridge SRAM | slot+0x008+24n+0x15 | 1 | governor | Officer number of the governor; 0xff = none | u8 | confirmed |
| cartridge SRAM | slot+0x008+24n+0x16 | 2 | prov changed flags | Bit flags set by every change to the record (for example 0x0800 when gold changes); meaning of the use not traced | u16le | likely |
| cartridge SRAM | slot+0x1d0 | 2376 | officers | 198 officer records of 12 bytes; copy of working table 0x0698-0x0fdf | record | confirmed |
| cartridge SRAM | slot+0x1d0+12n+0x00 | 1 | next officer | Next officer in the same province list (see province +0x00/+0x01); 0xff = end of list | u8 | likely |
| cartridge SRAM | slot+0x1d0+12n+0x01 | 1 | officer value 1 | A 0-100 value (capped at 100). One command lowers it by 5 or 10 and runs a separate routine when it reaches 0; most likely health. Did not change in 5 months of play | u8 | guessed |
| cartridge SRAM | slot+0x1d0+12n+0x02 | 1 | force | Force (0-18) the officer serves; 0xff = no force | u8 | confirmed |
| cartridge SRAM | slot+0x1d0+12n+0x03 | 1 | officer value 3 | Small value (2-15 seen); meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0x1d0+12n+0x04 | 1 | officer value 4 | Small value (0-12 seen); went from 0 to 1-11 for 40 officers in 5 months; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0x1d0+12n+0x05 | 1 | officer value 5 | 0-3, 0xff for force rulers; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0x1d0+12n+0x06 | 1 | officer status | 0 for force rulers, 1 for most serving officers, 3-5 for officers with no force; most likely a status/rank class | u8 | likely |
| cartridge SRAM | slot+0x1d0+12n+0x07 | 1 | officer value 7 | 0-3; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0x1d0+12n+0x08 | 1 | province | Province (0-18) where the officer is | u8 | confirmed |
| cartridge SRAM | slot+0x1d0+12n+0x09 | 1 | officer value 9 | Mostly 0xff; a province or force number (0-18) when set; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0x1d0+12n+0x0a | 2 | officer changed flags | Bit flags set by every change to the record | u16le | likely |
| cartridge SRAM | slot+0xb18 | 475 | forces | 19 force (ruler) records of 25 bytes; copy of working table 0x0fec-0x11c6 | record | confirmed |
| cartridge SRAM | slot+0xb18+25n+0x00 | 1 | ruler | Officer number of the force ruler; 0xff = force not in play (12 forces used in this scenario) | u8 | confirmed |
| cartridge SRAM | slot+0xb18+25n+0x01 | 19 | relations | One byte per force 0-18: attitude of this force toward that force (0xff for itself and for unused forces; starts at 50 for most pairs); exact meaning (friendship or hostility) not confirmed | u8[19] | likely |
| cartridge SRAM | slot+0xb18+25n+0x14 | 1 | force value 14 | 0xff in all records; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0xb18+25n+0x15 | 1 | force value 15 | 0 in all records seen; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0xb18+25n+0x16 | 1 | force value 16 | Small counter (0 at start, 1 and 3 after 5 months for two forces); meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0xb18+25n+0x17 | 1 | force number | Number of the force (equals the record index) | u8 | likely |
| cartridge SRAM | slot+0xb18+25n+0x18 | 1 | force changed flags | Bit flags set by every change to the record | u8 | likely |
| cartridge SRAM | slot+0xcf3 | 35 | game state | Game progress and settings; copy of the 35-byte state block in console memory at 0x04c1 | record | confirmed |
| cartridge SRAM | slot+0xcf3+0x00 | 2 | screen id | Number of the current game screen/phase | u16le | likely |
| cartridge SRAM | slot+0xcf3+0x02 | 2 | prev screen id | Number of the previous game screen/phase | u16le | likely |
| cartridge SRAM | slot+0xcf3+0x04 | 1 | state flags | Bit flags; bit 0 and bit 7 select how a loaded game is resumed (one- or two-player); bit 6 changes during play | bitflags | guessed |
| cartridge SRAM | slot+0xcf3+0x05 | 1 | year | Years since the scenario start year (shown year = start year + this) | u8 | confirmed |
| cartridge SRAM | slot+0xcf3+0x06 | 1 | month | Month 1-12 | u8 | confirmed |
| cartridge SRAM | slot+0xcf3+0x07 | 1 | game speed | Game speed setting, 0-5 shown as 1-6 (default 3, shown 4) | u8 | confirmed |
| cartridge SRAM | slot+0xcf3+0x08 | 1 | state value 08 | Set to 10 at new game; 0x18 in January, 0x28 in June of the first year | u8 | guessed |
| cartridge SRAM | slot+0xcf3+0x09 | 1 | scenario | Scenario: 0 = start year 190, 1 = second scenario (start year from another ROM table) | u8 | confirmed |
| cartridge SRAM | slot+0xcf3+0x0a | 1 | state value 0a | 0 at new game, 1 here | u8 | guessed |
| cartridge SRAM | slot+0xcf3+0x0b | 1 | player1 force | Force played by player 1 | u8 | confirmed |
| cartridge SRAM | slot+0xcf3+0x0c | 1 | player2 force | Force played by player 2; 0xff = one-player game. The load list shows "1 PLAY" when 0xff, else "2 PLAY" | u8 | confirmed |
| cartridge SRAM | slot+0xcf3+0x0d | 1 | turn force | Force whose turn it is | u8 | likely |
| cartridge SRAM | slot+0xcf3+0x0e | 1 | state value 0e | Set from a menu result just before saving (0x0c here) | u8 | guessed |
| cartridge SRAM | slot+0xcf3+0x0f | 1 | state flags 0f | Bit flags; bit 7 cleared when a one-player game is loaded | bitflags | guessed |
| cartridge SRAM | slot+0xcf3+0x10 | 1 | state value 10 | 0xfe or 0xfd, changes between saves without player action (counter or random value) | u8 | guessed |
| cartridge SRAM | slot+0xcf3+0x11 | 4 | state value 11 | Zero here; meaning not identified | bytes | guessed |
| cartridge SRAM | slot+0xcf3+0x15 | 1 | state value 15 | 6 here; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0xcf3+0x16 | 1 | state value 16 | Zero here; meaning not identified | u8 | guessed |
| cartridge SRAM | slot+0xcf3+0x17 | 12 | state words | Six 16-bit values, cleared at new game, zero here; meaning not identified | u16le[6] | guessed |
| cartridge SRAM | slot+0xd16 | 12 | pairs6 | Six 2-byte entries: (officer number or 0xff, province or 0xff); copy of working table 0x0fe0-0x0feb; set from a ROM table at new game; meaning not identified | u8 pairs | guessed |
| cartridge SRAM | - | 0 | checksum | No checksum: a slot is valid when its 8-byte header matches; contents are not verified | - | confirmed |
| cartridge SRAM | 0x11c7 | 1 | work gap | Byte between the force table and the province table in the work area; not saved | - | confirmed |

## Saved fields (72)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1038b | 908 | sram_0000 | - | 3 |
| 0x103b0-103df | 48 | sram_03b0 | - | 22 |
| 0x103ee | 1 | sram_03ee | - | 1 |
| 0x103fd | 1 | sram_03fd | - | 1 |
| 0x1040c | 1 | sram_040c | - | 1 |
| 0x1041b | 1 | sram_041b | - | 1 |
| 0x1042a | 1 | sram_042a | - | 1 |
| 0x10439 | 1 | sram_0439 | - | 1 |
| 0x10448 | 1 | sram_0448 | - | 1 |
| 0x10457 | 1 | sram_0457 | - | 1 |
| 0x10466 | 1 | sram_0466 | - | 1 |
| 0x10475 | 1 | sram_0475 | - | 1 |
| 0x10484 | 1 | sram_0484 | - | 1 |
| 0x10493 | 1 | sram_0493 | - | 1 |
| 0x104a2 | 1 | sram_04a2 | - | 1 |
| 0x104b1 | 1 | sram_04b1 | - | 1 |
| 0x104c0 | 1 | sram_04c0 | - | 1 |
| 0x104cf | 1 | sram_04cf | - | 1 |
| 0x104de | 1 | sram_04de | - | 1 |
| 0x104ed | 1 | sram_04ed | - | 1 |
| 0x104fc | 1 | sram_04fc | - | 1 |
| 0x1050b | 1 | sram_050b | - | 1 |
| 0x1051a | 1 | sram_051a | - | 1 |
| 0x10529 | 1 | sram_0529 | - | 1 |
| 0x10538 | 1 | sram_0538 | - | 1 |
| 0x10547 | 1 | sram_0547 | - | 1 |
| 0x10556 | 1 | sram_0556 | - | 1 |
| 0x10565 | 1 | sram_0565 | - | 1 |
| 0x10574 | 1 | sram_0574 | - | 1 |
| 0x10583 | 1 | sram_0583 | - | 1 |
| 0x10592 | 1 | sram_0592 | - | 1 |
| 0x105a1 | 1 | sram_05a1 | - | 1 |
| 0x105b0-105c0 | 17 | sram_05b0 | - | 13 |
| 0x105d0 | 1 | sram_05d0 | - | 1 |
| 0x105e0 | 1 | sram_05e0 | - | 1 |
| 0x105e1-105e2 | 2 | sram_05e1 | - | 1 |
| 0x105e3-105e4 | 2 | sram_05e3 | - | 1 |
| 0x105e5-105e6 | 2 | sram_05e5 | - | 1 |
| 0x105e7-105e8 | 2 | sram_05e7 | - | 1 |
| 0x105e9-105ea | 2 | sram_05e9 | - | 3 |
| 0x105eb-105ec | 2 | sram_05eb | - | 3 |
| 0x105ed-105ee | 2 | sram_05ed | - | 6 |
| 0x105ef | 1 | sram_05ef | - | 0 |
| 0x105f0 | 1 | sram_05f0 | - | 1 |
| 0x105f1-105f2 | 2 | sram_05f1 | - | 1 |
| 0x105f3-105f4 | 2 | sram_05f3 | - | 1 |
| 0x105f5-105f6 | 2 | sram_05f5 | - | 1 |
| 0x105f7-105f8 | 2 | sram_05f7 | - | 1 |
| 0x105f9-105fa | 2 | sram_05f9 | - | 3 |
| 0x105fb-105fc | 2 | sram_05fb | - | 3 |
| 0x105fd-105fe | 2 | sram_05fd | - | 6 |
| 0x105ff | 1 | sram_05ff | - | 0 |
| 0x10600 | 1 | sram_0600 | - | 1 |
| 0x10601-10602 | 2 | sram_0601 | - | 1 |
| 0x10603-10604 | 2 | sram_0603 | - | 1 |
| 0x10605-10606 | 2 | sram_0605 | - | 1 |
| 0x10607-10608 | 2 | sram_0607 | - | 1 |
| 0x10609-1060a | 2 | sram_0609 | - | 1 |
| 0x1060b-1060c | 2 | sram_060b | - | 1 |
| 0x1060d-1060e | 2 | sram_060d | - | 1 |
| 0x1060f | 1 | sram_060f | - | 0 |
| 0x10610-10611 | 2 | sram_0610 | - | 2 |
| 0x10612-10613 | 2 | sram_0612 | - | 2 |
| 0x10614-10615 | 2 | sram_0614 | - | 2 |
| 0x10616-10617 | 2 | sram_0616 | - | 2 |
| 0x10618-10627 | 16 | sram_0618 | - | 1 |
| 0x10698-1138f | 3320 | sram_0698 | - | 93 |
| 0x11a82-11a83 | 2 | sram_1a82 | - | 4 |
| 0x11a84-11a85 | 2 | sram_1a84 | - | 4 |
| 0x11a86-11a87 | 2 | sram_1a86 | - | 4 |
| 0x11a88 | 1 | sram_1a88 | - | 1 |
| 0x12120-14885 | 10086 | save_slots | code 9545:00c9/0178/0244; diff test saves | 9545:023b,9545:0076 |

## Game code that changes saved values (94)

| Address | Name | Updates |
|---|---|---|
| 8000:175a | writes_62_vars_sram_0000_etc *(guessed)* | sram_0000, sram_03b0, sram_03ee, sram_03fd, sram_040c, sram_041b, sram_042a, sram_0439, sram_0448, sram_0457, sram_0466, sram_0475, sram_0484, sram_0493, sram_04a2, sram_04b1, sram_04c0, sram_04cf, sram_04de, sram_04ed,  |
| 8000:2b41 | load_sram_0610_etc_from_rom *(guessed)* | sram_0610, sram_0612, sram_0614, sram_0616 |
| 8000:35ab | write_sram_05b0 *(guessed)* | sram_05b0 |
| 8000:3c4d | write_sram_0618 *(guessed)* | sram_0618 |
| 8000:48bb | write_sram_0000 *(guessed)* | sram_0000 |
| 8000:4909 | set_sram_0000_const *(guessed)* | sram_0000 |
| 8000:493e | writes_7_vars_sram_03b0_etc *(guessed)* | sram_03b0, sram_05e9, sram_05eb, sram_05ed, sram_05f9, sram_05fb, sram_05fd |
| 8000:49ac | writes_7_vars_sram_03b0_etc *(guessed)* | sram_03b0, sram_05e9, sram_05eb, sram_05ed, sram_05f9, sram_05fb, sram_05fd |
| 8000:49f3 | write_sram_03b0 *(guessed)* | sram_03b0 |
| 8000:4a88 | set_sram_03b0_etc_const *(guessed)* | sram_03b0, sram_05b0 |
| 8000:4bc1 | write_sram_03b0 *(guessed)* | sram_03b0 |
| 8000:4c54 | load_sram_03b0_etc_from_rom *(guessed)* | sram_03b0, sram_05ed, sram_05fd |
| 8000:4f49 | write_sram_03b0_etc *(guessed)* | sram_03b0, sram_05b0, sram_05ed, sram_05fd |
| 8000:5017 | write_sram_05b0 *(guessed)* | sram_05b0 |
| 8000:5159 | write_sram_03b0_etc *(guessed)* | sram_03b0, sram_05ed, sram_05fd |
| 8000:63f0 | write_sram_0698 *(guessed)* | sram_0698 |
| 8000:6436 | write_sram_0698 *(guessed)* | sram_0698 |
| 8000:647b | write_sram_0698 *(guessed)* | sram_0698 |
| 8000:8970 | write_sram_1a82_etc *(guessed)* | sram_1a82, sram_1a84, sram_1a86 |
| 8000:8d7b | write_sram_1a82_etc *(guessed)* | sram_1a82, sram_1a84 |
| 9000:58b7 | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:5960 | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:5a11 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5ac1 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5b6d | add_sub_sram_0698 *(guessed)* | sram_0698 |
| 9000:5bea | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5c63 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5cdc | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5e05 | add_sub_sram_0698 *(guessed)* | sram_0698 |
| 9000:5e7e | add_to_sram_0698 *(guessed)* | sram_0698 |
| 9000:5ef7 | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:5fbf | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:66b8 | load_sram_0698_from_rom *(guessed)* | sram_0698 |
| 9000:6867 | add_to_sram_0698 *(guessed)* | sram_0698 |
| 9000:6bae | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:6bf2 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:6d1a | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:6e1b | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:6f54 | add_to_sram_0698 *(guessed)* | sram_0698 |
| 9000:7053 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:70c8 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:74e1 | load_sram_0698_from_rom *(guessed)* | sram_0698 |
| 9000:790f | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7a18 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7a9e | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7af2 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7d8d | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:9a40 | set_sram_1a88_work_const *(guessed)* | sram_1a88_work |
| 9000:adb3 | write_sram_1a82_work_etc *(guessed)* | sram_1a82_work, sram_1a84_work |
| 9000:b0e2 | write_sram_1a82_work_etc *(guessed)* | sram_1a82_work, sram_1a84_work |
| 9000:bc3a | copy_into_sram_1a86 *(guessed)* | sram_1a86 |
| 9000:bd42 | update_sram_1a82_etc *(guessed)* | sram_1a82, sram_1a84, sram_1a88 |
| b000:9ac3 | load_sram_0698_from_rom *(guessed)* | sram_0698 |
| 9545:023b (lin 9568b) | save_write_slot | slot n header + 5 blocks |
| 9545:016b (lin 955bb) | save_load_slot | work tables + game state |
| 9545:000e (lin 9545e) | save_check_header | - |
| 9545:0076 (lin 954c6) | save_write_header | slot header |
| 9545:00be (lin 9550e) | save_slot_summary | summary (year,  month,  players) |
| 9545:014d (lin 9559d) | save_list_slots | 3 summaries |
| 9000:51a3 | save_menu_call | - |
| 9000:51b1 | save_menu | game state +0xe |
| 8000:6276 | load_game | game state +4/+0xb/+0xc/+0xf |
| 8000:6232 | new_game_init_date | game state +5/+6/+9 |
| 8000:5654 | new_game_init_settings | game state +7..+0xb, +0x17..+0x22 |
| 9000:229f | advance_month | game state +6/+5 |
| 9000:5772 | new_game_load_provinces | province table |
| 9000:7f38 | new_game_load_pairs6 | pairs table 0fe0 |
| 97ee:0005 | scenario_start_year | - |
| b9a8:0043 | far_copy | dst bx:ax |
| 8528:000e | game_state_ptr | - |
| 9000:5a11 | set_prov_gold | prov +2 (u32,  cap 60000) in work table (and dirty flags) |
| 9000:5ac1 | set_prov_food | prov +6 (cap 60000) in work table (and dirty flags) |
| 9000:5b6d | set_prov_soldiers | prov +0xa (cap 999) in work table (and dirty flags) |
| 9000:5bea | set_prov_land | prov +0xc in work table (and dirty flags) |
| 9000:5c63 | set_prov_flood | prov +0xd in work table (and dirty flags) |
| 9000:5cdc | set_prov_loyalty | prov +0xe in work table (and dirty flags) |
| 9000:5d59 | set_prov_population | prov +0xf (cap 50000) in work table (and dirty flags) |
| 9000:5e05 | set_prov_army_value | prov +0x13 in work table (and dirty flags) |
| 9000:5e7e | set_prov_owner | prov +0x14 in work table (and dirty flags) |
| 9000:5ef7 | set_prov_governor | prov +0x15 in work table (and dirty flags) |
| 9000:58b7 | set_prov_officer_list | prov +0 in work table (and dirty flags) |
| 9000:5960 | set_prov_free_list | prov +1 in work table (and dirty flags) |
| 9000:6867 | set_off_next | officer +0 in work table (and dirty flags) |
| 9000:6da2 | set_off_value1 | officer +1 (cap 100) in work table (and dirty flags) |
| 9000:6e1b | set_off_force | officer +2 in work table (and dirty flags) |
| 9000:6e94 | set_off_value3 | officer +3 in work table (and dirty flags) |
| 9000:6f54 | set_off_value4 | officer +4 in work table (and dirty flags) |
| 9000:6fda | set_off_value5 | officer +5 in work table (and dirty flags) |
| 9000:7053 | set_off_status | officer +6 in work table (and dirty flags) |
| 9000:6aea | set_off_value7 | officer +7 in work table (and dirty flags) |
| 9000:70c8 | set_off_province | officer +8 in work table (and dirty flags) |
| 9000:6bae | set_off_value9 | officer +9 in work table (and dirty flags) |
| 9000:7994 | set_force_ruler | force +0 in work table (and dirty flags) |
| 9000:7a9e | set_force_value16 | force +0x16 in work table (and dirty flags) |

# Neon Genesis Evangelion: Shito Ikusei: save map

Part of [Neon Genesis Evangelion: Shito Ikusei](Neon-Genesis-Evangelion-Shito-Ikusei#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (52 fields, 15 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 0x6000 | work area | The game keeps its running state in cart SRAM 0x0000-0x5FFF (the live copy of the save block is at 0x101E). This area is not loaded as a save; only the block below is | work memory | confirmed |
| cartridge SRAM | 6000 | 2 | save kind | Save type. 1 = normal save (automatic save after a scheduled event, and the save-and-return-to-title choice); 4 = save made at a special scene, resumed at the scene number in the next field; 5 = save written when a raising run ends and the game resets | u16le | confirmed (values); likely (meaning of 4 and 5) |
| cartridge SRAM | 6002 | 2 | resume scene | Scene to resume at when save type is 4 (copied from the current scene number); 0 otherwise | u16le | likely |
| cartridge SRAM | 6004 | 2 | clock flags | Clock/status bits: bit0 clock running, bit1 a minute passed, bit2 an hour passed, bit3 it is 9:00, bit4 it is 21:00, bit5 alarm hour reached. Transient bits are cleared each frame, so the save normally holds 0 | bitflags16 | confirmed |
| cartridge SRAM | 6006 | 2 | clock speed | Clock speed: amount added to the sub-second counter each frame (default 0x38); set from a table by a menu choice | u16le | likely |
| cartridge SRAM | 6008 | 2 | clock subtick | Sub-second accumulator of the game clock; one clock tick each time it passes 75 | u16le | confirmed |
| cartridge SRAM | 600a | 2 | clock ticks | Clock tick counter (bit3 blinks the clock colon) | u16le | confirmed |
| cartridge SRAM | 600c | 2 | clock seconds | Game clock seconds 0-59 | u16le | confirmed |
| cartridge SRAM | 600e | 2 | clock minutes | Game clock minutes 0-59 | u16le | confirmed |
| cartridge SRAM | 6010 | 2 | clock hours | Game clock hours 0-23 (activity runs from 9:00 to 21:00) | u16le | confirmed |
| cartridge SRAM | 6012 | 2 | clock day | Day counter, +1 each time the clock passes midnight; also selects the day's scheduled events | u16le | confirmed |
| cartridge SRAM | 6014 | 2 | unknown 14 | Unknown; 0x2240 from new-game setup, never seen changing | u16le | guessed |
| cartridge SRAM | 6016 | 2 | unknown 16 | Unknown; 0x2440 from new-game setup, never seen changing | u16le | guessed |
| cartridge SRAM | 6018 | 8 | unknown 18 | Unknown; four words 0xFFFF from new-game setup, never seen changing | u16le x4 | guessed |
| cartridge SRAM | 6020 | 2 | unknown 20 | Unknown value, compared and updated by the facility routines (4000:4795/47c4) | u16le | guessed |
| cartridge SRAM | 6022 | 2 | growth stage | Growth stage index of the creature; selects per-stage tables for the hourly changes | u16le | likely |
| cartridge SRAM | 6024 | 2 | condition flags | Condition bits set by the simulation (bit0 when the 180-minute counter fills, bit2 random event, bit3, bit4 between 10:00 and 20:00 under a stage condition, bit6) | bitflags16 | likely (bits), guessed (meanings) |
| cartridge SRAM | 6026 | 2 | selected item | Index into the 48-byte table at 0x090 | u16le | likely |
| cartridge SRAM | 6028 | 2 | modifier flags | Modifier bits for the three meters (bit0 halves one decay, bit1 freezes meter C, bits4/6 freeze or boost meter A, bits5/7 for meter B) | bitflags16 | confirmed (use), guessed (in-game meaning) |
| cartridge SRAM | 602a | 2 | meter d | Meter 0-0xA00: lowered each hour by a per-stage amount, +0x200 by an action | u16le | likely |
| cartridge SRAM | 602c | 2 | counter 2c | Counter 0-15: -1 each hour, +1 per stat gain | u16le | likely |
| cartridge SRAM | 602e | 2 | random 2e | Random value 0-59 set when condition bit2 fires | u16le | likely |
| cartridge SRAM | 6030 | 2 | action count | Counter raised by an action (+1 at 4000:384f) and lowered at 4000:3812; while nonzero the 180-minute counter runs | u16le | likely |
| cartridge SRAM | 6032 | 2 | minute count 180 | Minutes counted (+1, or +2 when action_count > 2) up to 180, then sets condition bit0 and restarts | u16le | confirmed |
| cartridge SRAM | 6034 | 2 | minutes meter d empty | Minutes counted while meter_d is 0; reset when it is not | u16le | confirmed |
| cartridge SRAM | 6036 | 2 | stat 1 | Stat 0-400; gains double when growth_type is 1 | u16le | likely |
| cartridge SRAM | 6038 | 2 | stat 2 | Stat 0-400; gains double when growth_type is 3 | u16le | likely |
| cartridge SRAM | 603a | 2 | stat 3 | Stat 0-400; gains double when growth_type is 2 | u16le | likely |
| cartridge SRAM | 603c | 2 | meter a | Meter 0-25600 (starts 12800), changed every game minute between 9:00 and 21:00 by a rate picked by mode_a | u16le | confirmed (mechanics), guessed (in-game name) |
| cartridge SRAM | 603e | 2 | meter b | Meter 0-25600 (starts 12800), changed every game minute by a rate picked by mode_b; equal to meter_a in all saves seen | u16le | confirmed (mechanics), guessed (in-game name) |
| cartridge SRAM | 6040 | 2 | meter c | Meter 0-25600 (starts 0), +42 every game minute unless frozen; +0xA00 and -0x1400 by actions | u16le | confirmed (mechanics), guessed (in-game name) |
| cartridge SRAM | 6042 | 2 | mode a | Rate selector 0-2 for meter_a (default 2) | u16le | likely |
| cartridge SRAM | 6044 | 2 | mode b | Rate selector 0-2 for meter_b (default 2) | u16le | likely |
| cartridge SRAM | 6046 | 6 | hourly totals | Three running totals, each hour adding the high byte of meter_a, meter_b and meter_c | u16le x3 | confirmed |
| cartridge SRAM | 604c | 4 | unknown 4c | Unknown; two words cleared at new game | u16le x2 | guessed |
| cartridge SRAM | 6050 | 8 | flags 50 | Bit flags (8 bytes) set/cleared/tested by the flag helpers near 4000:7cc1 | bitflags | likely |
| cartridge SRAM | 6058 | 56 | entry states | 56 one-byte entry states (0, 1, 2 or 0xFF) | u8 x56 | likely |
| cartridge SRAM | 6090 | 48 | item table | 48-byte table indexed by selected_item; first byte 0x84 from new-game setup | u8 x48 | likely |
| cartridge SRAM | 60c0 | 12 | list c0 | 12 bytes cleared/filled by the routines at 4000:3329, 33bd, 8012 | u8 x12 | guessed |
| cartridge SRAM | 60cc | 2 | event flags cc | Start of a bit-flag area used by the flag helper at 4000:7c1a (byte-indexed from here) | bitflags | likely |
| cartridge SRAM | 60ce | 2 | growth type | Selects which of the three stats gains double (1, 2 or 3); 3 from new-game setup | u16le | likely |
| cartridge SRAM | 60d0 | 4 | pair d0 | Pair of words (0xFF, 0) reset together and compared at 4000:7f86-7fc8 | u16le x2 | guessed |
| cartridge SRAM | 60d4 | 4 | seen flags | Bit flags tested and set by the scheduled-event code (4000:ee31/ee5c, 80e1) | bitflags | likely |
| cartridge SRAM | 60d8 | 2 | unknown d8 | Unknown word, compared at 4000:80fc | u16le | guessed |
| cartridge SRAM | 60da | 2 | ending counter | Counter +1 at a scheduled point (4000:ee37); at 23 the run ends and the game resets with a type-5 save | u16le | likely |
| cartridge SRAM | 60dc | 2 | run count | Raising runs started: +1 at New Game, -1 before the type-5 reset save | u16le | likely |
| cartridge SRAM | 60de | 896 | records | 32 records of 28 bytes. On loading, if any record's first word is nonzero the title screen uses a different menu state (2 instead of 1) | 28-byte records x32 | guessed (contents) |
| cartridge SRAM | 645e | 2 | save counter | Copy of a running system counter (word at work RAM 0x042a, +1 each frame) taken at save time; grows with every save | u16le | likely |
| cartridge SRAM | 6460 | 1 | check | Check byte = XOR of bytes 0x000-0x45F, then XOR 0x04 | u8 | confirmed |
| cartridge SRAM | 6461 | 927 | unused a | Unused, always 0 | - | confirmed |
| cartridge SRAM | 6800 | 0x461 | backup copy | Second copy of the whole block 0x6000-0x6460, written right after the first; loaded only if the first copy fails its check byte | same as 0x6000 | confirmed |
| cartridge SRAM | 6c61 | 0x139f | unused b | Unused, always 0 | - | confirmed |

## Saved fields (231)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10014 | 1 | sram_0014 | - | 1 |
| 0x10114 | 1 | sram_0114 | - | 1 |
| 0x10214 | 1 | sram_0214 | - | 1 |
| 0x10314 | 1 | sram_0314 | - | 1 |
| 0x10414 | 1 | sram_0414 | - | 1 |
| 0x10514 | 1 | sram_0514 | - | 1 |
| 0x10614 | 1 | sram_0614 | - | 1 |
| 0x10714 | 1 | sram_0714 | - | 1 |
| 0x10814 | 1 | sram_0814 | - | 1 |
| 0x10900-10914 | 21 | sram_0900 | - | 16 |
| 0x10a00-10a17 | 24 | sram_0a00 | - | 18 |
| 0x10a20-10a2f | 16 | sram_0a20 | - | 42 |
| 0x10a34-10a43 | 16 | sram_0a34 | - | 30 |
| 0x10b00-10b17 | 24 | sram_0b00 | - | 35 |
| 0x10b20-10b61 | 66 | sram_0b20 | - | 136 |
| 0x10c00-10c61 | 98 | sram_0c00 | - | 150 |
| 0x10c66-10c85 | 32 | sram_0c66 | - | 39 |
| 0x10d00-10d61 | 98 | sram_0d00 | - | 175 |
| 0x10d66-10d85 | 32 | sram_0d66 | - | 35 |
| 0x10e00 | 1 | sram_0e00 | - | 3 |
| 0x10e01 | 1 | sram_0e01 | - | 6 |
| 0x10e02 | 1 | sram_0e02 | - | 4 |
| 0x10e03 | 1 | sram_0e03 | - | 4 |
| 0x10e04 | 1 | sram_0e04 | - | 5 |
| 0x10e05 | 1 | sram_0e05 | - | 6 |
| 0x10e06-10e07 | 2 | sram_0e06 | - | 2 |
| 0x10e08 | 1 | sram_0e08 | - | 3 |
| 0x10e09 | 1 | sram_0e09 | - | 2 |
| 0x10e0a | 1 | sram_0e0a | - | 5 |
| 0x10e0b | 1 | sram_0e0b | - | 2 |
| 0x10e0c | 1 | sram_0e0c | - | 1 |
| 0x10e0d | 1 | sram_0e0d | - | 3 |
| 0x10e0e | 1 | sram_0e0e | - | 5 |
| 0x10e0f-10e10 | 2 | sram_0e0f | - | 6 |
| 0x10e11-10e12 | 2 | sram_0e11 | - | 7 |
| 0x10e13-10e14 | 2 | sram_0e13 | - | 9 |
| 0x10e15-10e16 | 2 | sram_0e15 | - | 12 |
| 0x10e17 | 1 | sram_0e17 | - | 10 |
| 0x10e18 | 1 | sram_0e18 | - | 1 |
| 0x10e19 | 1 | sram_0e19 | - | 3 |
| 0x10e1a-10e1c | 3 | sram_0e1a | - | 2 |
| 0x10e1d-10e1e | 2 | sram_0e1d | - | 4 |
| 0x10e1f | 1 | sram_0e1f | - | 1 |
| 0x10e20-10e21 | 2 | sram_0e20 | - | 5 |
| 0x10e22 | 1 | sram_0e22 | - | 4 |
| 0x10e23 | 1 | sram_0e23 | - | 7 |
| 0x10e24 | 1 | sram_0e24 | - | 3 |
| 0x10e25 | 1 | sram_0e25 | - | 3 |
| 0x10e26 | 1 | sram_0e26 | - | 1 |
| 0x10e27 | 1 | sram_0e27 | - | 3 |
| 0x10e28 | 1 | sram_0e28 | - | 3 |
| 0x10e29 | 1 | sram_0e29 | - | 3 |
| 0x10e2a | 1 | sram_0e2a | - | 2 |
| 0x10e2b-10e2e | 4 | sram_0e2b | - | 5 |
| 0x10e2f | 1 | sram_0e2f | - | 3 |
| 0x10e30-10e31 | 2 | sram_0e30 | - | 15 |
| 0x10e32-10e33 | 2 | sram_0e32 | - | 4 |
| 0x10e34-10e41 | 14 | sram_0e34 | - | 33 |
| 0x10e42 | 1 | sram_0e42 | - | 2 |
| 0x10e43 | 1 | sram_0e43 | - | 3 |
| 0x10e44-10e46 | 3 | sram_0e44 | - | 5 |
| 0x10e47-10e48 | 2 | sram_0e47 | - | 5 |
| 0x10e49-10e61 | 25 | sram_0e49 | - | 45 |
| 0x10e66-10e85 | 32 | sram_0e66 | - | 38 |
| 0x10f00-10f3b | 60 | sram_0f00 | - | 113 |
| 0x11000-11001 | 2 | sram_1000 | - | 3 |
| 0x11002-11003 | 2 | sram_1002 | - | 3 |
| 0x11004-11005 | 2 | sram_1004 | - | 4 |
| 0x11006-11011 | 12 | sram_1006 | - | 10 |
| 0x11012-11013 | 2 | sram_1012 | - | 3 |
| 0x11014-11015 | 2 | sram_1014 | - | 3 |
| 0x11016-11017 | 2 | sram_1016 | - | 4 |
| 0x11018-1101d | 6 | sram_1018 | - | 3 |
| 0x1147f-11480 | 2 | sram_147f | - | 3 |
| 0x11481-11488 | 8 | sram_1481 | - | 6 |
| 0x11489-1148a | 2 | sram_1489 | - | 1 |
| 0x1148b-1148c | 2 | sram_148b | - | 9 |
| 0x1148d-1148e | 2 | sram_148d | - | 8 |
| 0x1148f-11490 | 2 | sram_148f | - | 9 |
| 0x11491-11492 | 2 | sram_1491 | - | 12 |
| 0x11493-11494 | 2 | sram_1493 | - | 2 |
| 0x11495-11496 | 2 | sram_1495 | - | 0 |
| 0x11497-1149e | 8 | sram_1497 | - | 11 |
| 0x1149f-114a0 | 2 | sram_149f | - | 7 |
| 0x114a1-114a2 | 2 | sram_14a1 | - | 7 |
| 0x114a7-114a8 | 2 | sram_14a7 | - | 12 |
| 0x114a9-114aa | 2 | sram_14a9 | - | 2 |
| 0x114ab-114ac | 2 | sram_14ab | - | 3 |
| 0x114ad-114ae | 2 | sram_14ad | - | 3 |
| 0x114af-114b0 | 2 | sram_14af | - | 1 |
| 0x114b1-114b2 | 2 | sram_14b1 | - | 1 |
| 0x114b3-114b4 | 2 | sram_14b3 | - | 1 |
| 0x114b5-114b6 | 2 | sram_14b5 | - | 1 |
| 0x114b7-114b8 | 2 | sram_14b7 | - | 1 |
| 0x114b9-114ba | 2 | sram_14b9 | - | 1 |
| 0x114bb-114bc | 2 | sram_14bb | - | 3 |
| 0x114bd-114be | 2 | sram_14bd | - | 3 |
| 0x114bf-114c0 | 2 | sram_14bf | - | 1 |
| 0x114c1-114c2 | 2 | sram_14c1 | - | 7 |
| 0x114c3-114c4 | 2 | sram_14c3 | - | 2 |
| 0x114c5-114c6 | 2 | sram_14c5 | - | 2 |
| 0x114c7-114c8 | 2 | sram_14c7 | - | 2 |
| 0x114d1-114d2 | 2 | sram_14d1 | - | 2 |
| 0x114d3-114d4 | 2 | sram_14d3 | - | 2 |
| 0x114d5-114d6 | 2 | sram_14d5 | - | 6 |
| 0x114d7-114d8 | 2 | sram_14d7 | - | 8 |
| 0x114d9-114da | 2 | sram_14d9 | - | 3 |
| 0x114db-114dc | 2 | sram_14db | - | 3 |
| 0x114dd-114de | 2 | sram_14dd | - | 2 |
| 0x114df-114e0 | 2 | sram_14df | - | 2 |
| 0x114e1-114e2 | 2 | sram_14e1 | - | 2 |
| 0x114e3-114e4 | 2 | sram_14e3 | - | 2 |
| 0x114e5-114e6 | 2 | sram_14e5 | - | 7 |
| 0x114e7-114e8 | 2 | sram_14e7 | - | 7 |
| 0x114e9-114ea | 2 | sram_14e9 | - | 3 |
| 0x114eb-114ec | 2 | sram_14eb | - | 3 |
| 0x114ed-114ee | 2 | sram_14ed | - | 3 |
| 0x114ef-114f0 | 2 | sram_14ef | - | 3 |
| 0x114f1-114f2 | 2 | sram_14f1 | - | 2 |
| 0x114f3-114f4 | 2 | sram_14f3 | - | 2 |
| 0x114f5-114f6 | 2 | sram_14f5 | - | 1 |
| 0x114f7-114f8 | 2 | sram_14f7 | - | 1 |
| 0x114f9-114fa | 2 | sram_14f9 | - | 1 |
| 0x114fb-114fc | 2 | sram_14fb | - | 1 |
| 0x11637-11638 | 2 | sram_1637 | - | 2 |
| 0x11639 | 1 | sram_1639 | - | 2 |
| 0x1163a | 1 | sram_163a | - | 1 |
| 0x1163b-1163c | 2 | sram_163b | - | 2 |
| 0x1163d-1163e | 2 | sram_163d | - | 1 |
| 0x1163f-11640 | 2 | sram_163f | - | 2 |
| 0x11641-11642 | 2 | sram_1641 | - | 1 |
| 0x11643-11644 | 2 | sram_1643 | - | 2 |
| 0x11645-11646 | 2 | sram_1645 | - | 1 |
| 0x11647-11648 | 2 | sram_1647 | - | 2 |
| 0x11649-1164a | 2 | sram_1649 | - | 1 |
| 0x1164b-1164c | 2 | sram_164b | - | 2 |
| 0x1164d-1164e | 2 | sram_164d | - | 1 |
| 0x1164f-11650 | 2 | sram_164f | - | 2 |
| 0x11651-11652 | 2 | sram_1651 | - | 1 |
| 0x11653-11654 | 2 | sram_1653 | - | 2 |
| 0x11655-11656 | 2 | sram_1655 | - | 1 |
| 0x11657-11658 | 2 | sram_1657 | - | 2 |
| 0x11659-1165a | 2 | sram_1659 | - | 1 |
| 0x1165b-1165c | 2 | sram_165b | - | 2 |
| 0x1165d-1165e | 2 | sram_165d | - | 1 |
| 0x1165f-11660 | 2 | sram_165f | - | 1 |
| 0x11695-11696 | 2 | sram_1695 | - | 29 |
| 0x11697-11698 | 2 | sram_1697 | - | 29 |
| 0x11699-1169a | 2 | sram_1699 | - | 2 |
| 0x1169b-1169c | 2 | sram_169b | - | 2 |
| 0x1169d-1169e | 2 | sram_169d | - | 2 |
| 0x1169f-116a0 | 2 | sram_169f | - | 2 |
| 0x116a1-116a2 | 2 | sram_16a1 | - | 2 |
| 0x116a3-116a4 | 2 | sram_16a3 | - | 13 |
| 0x116a5-116a6 | 2 | sram_16a5 | - | 4 |
| 0x116a7-116ac | 6 | sram_16a7 | - | 3 |
| 0x116ad-116ae | 2 | sram_16ad | - | 2 |
| 0x116af-116b0 | 2 | sram_16af | - | 4 |
| 0x116b1-116b8 | 8 | sram_16b1 | - | 4 |
| 0x116b9-116ba | 2 | sram_16b9 | - | 2 |
| 0x116bb-116bc | 2 | sram_16bb | - | 3 |
| 0x116bd-116be | 2 | sram_16bd | - | 2 |
| 0x116bf-116c0 | 2 | sram_16bf | - | 2 |
| 0x116c1-116c2 | 2 | sram_16c1 | - | 4 |
| 0x116c3-116c4 | 2 | sram_16c3 | - | 4 |
| 0x116c5-116c6 | 2 | sram_16c5 | - | 1 |
| 0x116cb-116d0 | 6 | sram_16cb | - | 3 |
| 0x116d5-116da | 6 | sram_16d5 | - | 3 |
| 0x116df-116e4 | 6 | sram_16df | - | 3 |
| 0x116e9-116ee | 6 | sram_16e9 | - | 3 |
| 0x116f3-116f8 | 6 | sram_16f3 | - | 3 |
| 0x116fd-11702 | 6 | sram_16fd | - | 4 |
| 0x11707-1170a | 4 | sram_1707 | - | 4 |
| 0x1175b-1175c | 2 | sram_175b | - | 3 |
| 0x1175d-1175e | 2 | sram_175d | - | 2 |
| 0x1175f-11760 | 2 | sram_175f | - | 1 |
| 0x11761-11762 | 2 | sram_1761 | - | 1 |
| 0x11763-118b0 | 334 | sram_1763 | - | 1 |
| 0x118b1-118b2 | 2 | sram_18b1 | - | 1 |
| 0x118b3-11930 | 126 | sram_18b3 | - | 1 |
| 0x11931-11932 | 2 | sram_1931 | - | 2 |
| 0x11933-11934 | 2 | sram_1933 | - | 2 |
| 0x11935-11936 | 2 | sram_1935 | - | 1 |
| 0x16000-16001 | 2 | save_kind | code 4000:2900/28f1/2909 store 1/4/5 before the shared copy; diff: 1 in every natural save (test saves) | 4000:2934 |
| 0x16002-16003 | 2 | resume_scene | code 4000:28f7 (copy of live 14a7); diff: 0 in all saves | 4000:2934 |
| 0x16004-16005 | 2 | clock_flags | code 4000:33cf-344a, 4000:3916-396e; diff: 0 in all saves | 4000:2934 |
| 0x16006-16007 | 2 | clock_speed | code 4000:2951 (default), 4000:da7d (from table by menu index 1661), 4000:33db (use); diff: 0x38 in all saves | 4000:2934 |
| 0x16008-16009 | 2 | clock_subtick | code 4000:33d8-33e7; diff: varies (0x49, 0x10, 0x17, 0x0b, 0x36, 0x20) | 4000:2934 |
| 0x1600a-1600b | 2 | clock_ticks | code 4000:33ec, 4000:3468; diff: 5, 8, 0x993, 0x9b7, 0xa86, 0xc18 | 4000:2934 |
| 0x1600c-1600d | 2 | clock_seconds | code 4000:33f0-33fc; diff | 4000:2934 |
| 0x1600e-1600f | 2 | clock_minutes | code 4000:3407-3413, display 4000:3453; diff: 0x2c=44 in the a test save save made at 09:44 , 0x33=51 in the a test save save made at 09:51 | 4000:2934 |
| 0x16010-16011 | 2 | clock_hours | code 4000:341e-342a, display 4000:345c, range check 4000:38f7; diff: 9 in all saves (09:xx on screen) | 4000:2934 |
| 0x16012-16013 | 2 | clock_day | code 4000:3430 (increment), 4000:3972 (event table index); diff: 1 in all saves | 4000:2934 |
| 0x16014-16015 | 2 | unknown_14 | code 4000:296c; diff: constant | 4000:2934 |
| 0x16016-16017 | 2 | unknown_16 | code 4000:2971; diff: constant | 4000:2934 |
| 0x16018-1601f | 8 | unknown_18 | code 4000:2976-2985; diff: constant | 4000:2934 |
| 0x16020-16021 | 2 | unknown_20 | code 4000:47c4 4000:484f 4000:ee55; diff: 0 in all saves | 4000:2934 |
| 0x16022-16023 | 2 | growth_stage | code reads at 4000:35f0/36a1/36db/3b5a/47f0 used as table index; diff: 0 in all saves | 4000:2934 |
| 0x16024-16025 | 2 | condition_flags | code 4000:3723 3771 359d 36cf 3871 4297; diff: 0 in all saves | 4000:2934 |
| 0x16026-16027 | 2 | selected_item | code 4000:4748 then 10ae(si) at 4000:4781/478b; diff: 0 | 4000:2934 |
| 0x16028-16029 | 2 | modifier_flags | code 4000:34a5-3514, 4000:36e6; written 4000:3332 33c6; diff: 0 | 4000:2934 |
| 0x1602a-1602b | 2 | meter_d | code 4000:3705 (hourly), 4000:384c (+0x200); diff: 0, 0x200, 0x400, 0x18, 0 across saves | 4000:2934 |
| 0x1602c-1602d | 2 | counter_2c | code 4000:373f 4000:38f3 4000:3878; diff: 0 | 4000:2934 |
| 0x1602e-1602f | 2 | random_2e | code 4000:378f 4000:387b; diff: 0 | 4000:2934 |
| 0x16030-16031 | 2 | action_count | code; diff: 0, 1, 2, 2, 2, 2 | 4000:2934 |
| 0x16032-16033 | 2 | minute_count_180 | code 4000:3719-372b; diff: 0x28, 0x29, 0x2c, 0x33 (followed the clock minutes in these saves) | 4000:2934 |
| 0x16034-16035 | 2 | minutes_meter_d_empty | code 4000:368b-368f, 4000:36d5; diff: 0, 0, 0, 0, 0, 3, 0xa | 4000:2934 |
| 0x16036-16037 | 2 | stat_1 | code 4000:387f-38a3; diff: 0 | 4000:2934 |
| 0x16038-16039 | 2 | stat_2 | code 4000:38a6-38c6; diff: 0 | 4000:2934 |
| 0x1603a-1603b | 2 | stat_3 | code 4000:38c9-38e9; diff: 0 | 4000:2934 |
| 0x1603c-1603d | 2 | meter_a | code 4000:34c6-34ff; diff: 0x3200 x3, 0x2eb8, 0x2ea3, 0x2e64, 0x2dd1 | 4000:2934 |
| 0x1603e-1603f | 2 | meter_b | code 4000:3502-353d; diff: same values as meter_a | 4000:2934 |
| 0x16040-16041 | 2 | meter_c | code 4000:34a2-34c3, 3816, 3854; diff: 0, 0, 0, 0x690, 0x6ba, 0x738, 0x85e | 4000:2934 |
| 0x16042-16043 | 2 | mode_a | code 4000:29c7, 4000:34c6; diff: 2 | 4000:2934 |
| 0x16044-16045 | 2 | mode_b | code 4000:29cc, 4000:3502; diff: 2 | 4000:2934 |
| 0x16046-1604b | 6 | hourly_totals | code 4000:3549-355e; diff: 0 (no full hour passed after 9:00 in these saves) | 4000:2934 |
| 0x1604c-1604f | 4 | unknown_4c | code 4000:29da/29df; diff: 0 | 4000:2934 |
| 0x16050-16057 | 8 | flags_50 | code 4000:7cc1 7cd5 7d10; diff: 0 | 4000:2934 |
| 0x16058-1608f | 56 | entry_states | code 4000:3301-3342, 7f98-8020; diff: 0 | 4000:2934 |
| 0x16090-160bf | 48 | item_table | code 4000:2a4c, 4000:4781-478b, 7da5-7e3f; diff: byte0 0x84, rest 0 | 4000:2934 |
| 0x160c0-160cb | 12 | list_c0 | code; diff: 0 | 4000:2934 |
| 0x160cc-160cd | 2 | event_flags_cc | code 4000:7c37 7c4e 7c65, 331e/3358; diff: 0 | 4000:2934 |
| 0x160ce-160cf | 2 | growth_type | code 4000:2a61, 4000:387f, 7d2d/7d4a; diff: 3 | 4000:2934 |
| 0x160d0-160d3 | 4 | pair_d0 | code 4000:3310/3316, 4000:7f86; diff: 0xFF, 0 | 4000:2934 |
| 0x160d4-160d7 | 4 | seen_flags | code; diff: 0 | 4000:2934 |
| 0x160d8-160d9 | 2 | unknown_d8 | code; diff: 0 | 4000:2934 |
| 0x160da-160db | 2 | ending_counter | code 4000:ee37-ee60, 8117; diff: 0 | 4000:2934 |
| 0x160dc-160dd | 2 | run_count | code 4000:2d93 2dae 2c26; diff: 1 | 4000:2934 |
| 0x160de-1645d | 896 | records | code 4000:2871-288a, 4000:29e8-2a28 (clear); diff: all zero in every save | 4000:2934 |
| 0x1645e-1645f | 2 | save_counter | code 4000:2918-291c; source incremented at 4000:0276; diff: 0x21b6 < 0x23d8 < ... < 0x4166 | 4000:2934 |
| 0x16460 | 1 | check | recomputed on both copies of 6 natural saves (test saves) and test saves; code 4000:2a8c, compared at 4000:2855/2861 and 4000:28ca/28d6 | 4000:2934 |

## Game code that changes saved values (167)

| Address | Name | Updates |
|---|---|---|
| - | writes_57_vars_sram_0a00_etc *(guessed)* | -, sram_0a00, sram_0a20, sram_0a34, sram_0b00, sram_0b20, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0e34, sram_0e47, sram_0e49, sram_0e66, sram_0f00, sram_101e, sram_1022, sram_1032, sram_1034, sram_1036, sram_103 |
| 4000:0880 | writes_19_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e00, sram_0e01, sram_0e02, sram_0e03, sram_0e04, sram_0e05, sram_0f00, sram_1000, sram_1002, sram_1004, sram_1006, sram_1012, sram_1014, sram_1016 |
| 4000:08db | writes_14_vars_sram_0b00_etc *(guessed)* | sram_0b00, sram_0c00, sram_0e02, sram_0e03, sram_0e04, sram_0e05, sram_0f00, sram_1000, sram_1002, sram_1004, sram_1006, sram_1012, sram_1014, sram_1016 |
| 4000:0906 | writes_19_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e06, sram_0e08, sram_0e09, sram_0e0a, sram_0e0b, sram_0f00, sram_1000, sram_1002, sram_1004, sram_1006, sram_1012, sram_1014, sram_1016, sram_1018 |
| 4000:0915 | writes_16_vars_sram_0014_etc *(guessed)* | sram_0014, sram_0114, sram_0214, sram_0314, sram_0414, sram_0514, sram_0614, sram_0714, sram_0814, sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e13, sram_0f00 |
| 4000:0970 | writes_12_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e0c, sram_0e0d, sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0f00 |
| 4000:0a42 | writes_8_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e11, sram_0e13, sram_0f00 |
| 4000:0a8a | writes_8_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e11, sram_0e13, sram_0f00 |
| 4000:0ad8 | writes_8_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e0e, sram_0e0f, sram_0f00 |
| 4000:0ae4 | writes_7_vars_sram_0a00_etc *(guessed)* | sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e15, sram_0e17, sram_0f00 |
| 4000:0aed | writes_6_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0f00 |
| 4000:0b08 | write_sram_0c00_etc *(guessed)* | sram_0c00, sram_0d00 |
| 4000:0c40 | writes_10_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e20, sram_0e22, sram_0e23, sram_0f00, sram_1931, sram_1933 |
| 4000:0c7c | writes_13_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e20, sram_0e22, sram_0e23, sram_0e24, sram_0e25, sram_0f00, sram_1931, sram_1933, sram_1935 |
| 4000:0e7f | writes_8_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e24, sram_0e25, sram_0e30, sram_0f00 |
| 4000:1217 | write_sram_1761_etc *(guessed)* | sram_1761, sram_1763 |
| 4000:1254 | write_sram_18b1_etc *(guessed)* | sram_18b1, sram_18b3 |
| 4000:159b | write_sram_0d00 *(guessed)* | sram_0d00 |
| 4000:15b9 | write_sram_0f00 *(guessed)* | sram_0f00 |
| 4000:18d0 | writes_22_vars_sram_0a20_etc *(guessed)* | -, sram_0a20, sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e26, sram_0e27, sram_0e28, sram_0e29, sram_0e2a, sram_0e2b, sram_0e2f, sram_0e30, sram_0e32, sram_0e34, sram_0e42, sram_0e43, sram_0e44, sram_0e47, sram_0e4 |
| 4000:1953 | write_sram_0e28_etc *(guessed)* | sram_0e28, sram_0e29 |
| 4000:1967 | writes_10_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e2b, sram_0e30, sram_0e32, sram_0e34, sram_0f00 |
| 4000:19a9 | writes_8_vars_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e30, sram_0e34, sram_0e44, sram_0e49 |
| 4000:19c8 | writes_8_vars_sram_0a34_etc *(guessed)* | -, sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e34, sram_0e49, sram_0f00 |
| 4000:1b87 | writes_6_vars_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e30, sram_0e34 |
| 4000:1bac | writes_6_vars_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e30, sram_0e34 |
| 4000:1bcd | write_sram_0c00_etc *(guessed)* | sram_0c00, sram_0d00, sram_0e30, sram_0e34, sram_0e44 |
| 4000:1e80 | writes_32_vars_sram_14a9_etc *(guessed)* | sram_14a9, sram_14ab, sram_14ad, sram_14bb, sram_14bd, sram_14bf, sram_14c1, sram_14c3, sram_14c5, sram_14c7, sram_14d1, sram_14d3, sram_14d5, sram_14d7, sram_14d9, sram_14db, sram_14dd, sram_14df, sram_14e1, sram_14e3,  |
| 4000:1ee3 | writes_20_vars_sram_14c1_etc *(guessed)* | sram_14c1, sram_14c3, sram_14c5, sram_14c7, sram_14d1, sram_14d3, sram_14d5, sram_14d7, sram_14d9, sram_14db, sram_14dd, sram_14df, sram_14e1, sram_14e3, sram_14e5, sram_14e7, sram_14e9, sram_14eb, sram_14ed, sram_14ef |
| 4000:2118 | writes_8_vars_sram_14d5_etc *(guessed)* | sram_14d5, sram_14d7, sram_14d9, sram_14db, sram_14e5, sram_14e7, sram_14e9, sram_14eb |
| 4000:21f1 | writes_6_vars_sram_14d5_etc *(guessed)* | sram_14d5, sram_14d7, sram_14e5, sram_14e7, sram_14f1, sram_14f3 |
| 4000:22a1 | writes_11_vars_sram_16bb_etc *(guessed)* | sram_16bb, sram_16c1, sram_16c3, sram_16c5, sram_16cb, sram_16d5, sram_16df, sram_16e9, sram_16f3, sram_16fd, sram_1707 |
| 4000:230a | load_sram_14ab_etc_from_rom *(guessed)* | sram_14ab, sram_14ad, sram_14bb, sram_14bd |
| 4000:2333 | writes_13_vars_sram_14ab_etc *(guessed)* | sram_14ab, sram_14ad, sram_14af, sram_14b1, sram_14b3, sram_14b5, sram_14b7, sram_14b9, sram_14bb, sram_14bd, sram_169d, sram_169f, sram_16a1 |
| 4000:2840 | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:284f | set_sram_147f_const *(guessed)* | sram_147f |
| 4000:2891 | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:28ac | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:28b8 | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:28c4 | writes_64_vars_sram_101e_etc *(guessed)* | sram_101e, sram_1020, sram_1022, sram_1024, sram_1026, sram_1028, sram_102a, sram_102c, sram_102e, sram_1030, sram_1032, sram_1034, sram_1036, sram_1038, sram_103a, sram_103c, sram_103e, sram_1040, sram_1042, sram_1044,  |
| 4000:28f1 | update_sram_101e_etc *(guessed)* | sram_101e, sram_1020 |
| 4000:2909 | writes_70_vars_sram_101e_etc *(guessed)* | sram_101e, sram_147c, sram_147e, sram_6000, sram_6001, sram_6004, sram_6006, sram_6008, sram_600a, sram_600c, sram_600e, sram_6010, sram_6012, sram_6014, sram_6016, sram_6018, sram_601a, sram_601c, sram_601e, sram_6020,  |
| 4000:294c | writes_94_vars_sram_1022_etc *(guessed)* | -, sram_1022, sram_1024, sram_1026, sram_1028, sram_102a, sram_102c, sram_102e, sram_1030, sram_1032, sram_1034, sram_1036, sram_1038, sram_103a, sram_103c, sram_103e, sram_1040, sram_1042, sram_1044, sram_1046, sram_104 |
| 4000:29e5 | writes_28_vars_sram_106e_etc *(guessed)* | sram_106e, sram_106f, sram_1076, sram_1077, sram_1085, sram_1086, sram_1087, sram_1088, sram_1089, sram_1092, sram_1093, sram_1094, sram_1095, sram_1096, sram_10de, sram_10df, sram_10ea, sram_10ec, sram_10ee, sram_10f0,  |
| 4000:2b72 | add_to_sram_10fa_etc *(guessed)* | sram_10fa, sram_14a7, sram_1695, sram_1697 |
| 4000:2c37 | add_to_sram_14d5_etc *(guessed)* | sram_14d5, sram_14d7 |
| 4000:2dae | add_to_sram_10fa_etc *(guessed)* | sram_10fa, sram_14a7, sram_1695, sram_1697 |
| 4000:2dcc | update_sram_14a7_etc *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:2de6 | set_clear_bits_sram_1022_etc *(guessed)* | sram_1022, sram_14a7, sram_1695, sram_1697 |
| 4000:2ea2 | set_clear_bits_sram_1022 *(guessed)* | sram_1022 |
| 4000:2f26 | writes_6_vars_sram_1699_etc *(guessed)* | sram_1699, sram_169b, sram_169d, sram_169f, sram_16a1, sram_16a3 |
| 4000:2f66 | update_sram_1695_etc *(guessed)* | sram_1695, sram_1697 |
| 4000:2f87 | set_clear_bits_sram_1022_etc *(guessed)* | sram_1022, sram_1042, sram_1695, sram_1697 |
| 4000:3201 | writes_23_vars_sram_0f00_etc *(guessed)* | sram_0f00, sram_1637, sram_1639, sram_163a, sram_163b, sram_163d, sram_163f, sram_1641, sram_1643, sram_1645, sram_1647, sram_1649, sram_164b, sram_164d, sram_164f, sram_1651, sram_1653, sram_1655, sram_1657, sram_1659,  |
| 4000:32fc | writes_6_vars_sram_1046_etc *(guessed)* | sram_1046, sram_1076, sram_10de, sram_10ea, sram_10ee, sram_10f0 |
| 4000:3336 | writes_14_vars_sram_1046_etc *(guessed)* | sram_1046, sram_1076, sram_1085, sram_1086, sram_1087, sram_1088, sram_1092, sram_1093, sram_1094, sram_1095, sram_10de, sram_10ea, sram_10ee, sram_10f0 |
| 4000:33d0 | writes_7_vars_sram_1022_etc *(guessed)* | sram_1022, sram_1026, sram_1028, sram_102a, sram_102c, sram_102e, sram_1030 |
| 4000:4006 | write_sram_0b20_etc *(guessed)* | sram_0b20, sram_0d00 |
| 4000:41fe | set_sram_1040_const *(guessed)* | sram_1040 |
| 4000:4f90 | copy_into_v10068 *(guessed)* | - |
| 4000:50db | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:50fe | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:5182 | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:51a5 | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:51e5 | add_to_sram_14d7 *(guessed)* | sram_14d7 |
| 4000:51f7 | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:5963 | set_sram_14a7_const *(guessed)* | sram_14a7 |
| 4000:5a6b | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:5a91 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:5ba8 | set_sram_1697_work_const *(guessed)* | sram_1697_work |
| 4000:5bdc | copy_into_sram_1697_work *(guessed)* | sram_1697_work |
| 4000:5c0c | copy_into_v10066 *(guessed)* | - |
| 4000:5c85 | set_v10066_const *(guessed)* | - |
| 4000:5ca8 | load_v10066_from_rom *(guessed)* | - |
| 4000:5ea3 | set_sram_14a7_const *(guessed)* | sram_14a7 |
| 4000:6241 | set_v1303e_const *(guessed)* | - |
| 4000:632e | set_v1302c_const *(guessed)* | - |
| 4000:6374 | set_v1302c_const *(guessed)* | - |
| 4000:638d | copy_into_v1302a *(guessed)* | - |
| 4000:6423 | copy_into_v1302a *(guessed)* | - |
| 4000:6a66 | copy_into_v10066 *(guessed)* | - |
| 4000:6ef5 | set_v13042_const *(guessed)* | - |
| 4000:72b0 | set_bits_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0d00, sram_0f00, sram_16a3 |
| 4000:72d6 | clear_bits_sram_16a3 *(guessed)* | sram_16a3 |
| 4000:7452 | writes_19_vars_sram_0b00_etc *(guessed)* | -, sram_0b00, sram_0b20, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0f00, sram_106e, sram_106f, sram_1697_work, sram_16a3, sram_16bb, sram_16bd, sram_16bf, sram_16c1, sram_16c3, sram_16fd, sram_1707 |
| 4000:7c2c | set_bits_sram_10ea *(guessed)* | sram_10ea |
| 4000:828f | add_to_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0d00 |
| 4000:832d | add_to_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0d00 |
| 4000:83e6 | write_sram_0b20_etc *(guessed)* | sram_0b20, sram_0d00 |
| 4000:83f3 | write_sram_0b20_etc *(guessed)* | sram_0b20, sram_0d00 |
| 4000:8401 | write_sram_0b20 *(guessed)* | sram_0b20 |
| 4000:842d | write_sram_0b20 *(guessed)* | sram_0b20 |
| 4000:8700 | writes_9_vars_sram_16a5_etc *(guessed)* | sram_16a5, sram_16a7, sram_16ad, sram_16af, sram_16b1, sram_16b9, sram_175b, sram_175d, sram_175f |
| 4000:874d | set_sram_16a5_etc_const *(guessed)* | sram_16a5, sram_16a7, sram_16af, sram_16b1 |
| 4000:8766 | writes_8_vars_sram_0c66_etc *(guessed)* | -, sram_0c66, sram_0d66, sram_1697_work, sram_16a5, sram_16a7, sram_16af, sram_16b1 |
| 4000:87bb | writes_8_vars_sram_0e66_etc *(guessed)* | -, sram_0e66, sram_1697_work, sram_16a5, sram_16ad, sram_16af, sram_16b1, sram_16b9 |
| 4000:8814 | write_sram_0c00_etc *(guessed)* | sram_0c00, sram_0d00, sram_0e30 |
| 4000:8841 | writes_9_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e2b, sram_0e2f, sram_0e30, sram_0e47, sram_0e49 |
| 4000:88ca | write_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e34 |
| 4000:88e5 | writes_7_vars_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0e49, sram_0e66 |
| 4000:892c | write_sram_0e34_etc *(guessed)* | -, sram_0e34, sram_0e66 |
| 4000:897a | writes_7_vars_sram_0c00_etc *(guessed)* | -, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0e34, sram_0e66 |
| 4000:89b1 | write_v10076 *(guessed)* | - |
| 4000:89e8 | modify_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e34 |
| 4000:8a40 | set_clear_bits_sram_0c66_etc *(guessed)* | -, sram_0c66, sram_0d66 |
| 4000:8a6f | set_clear_bits_sram_0e66 *(guessed)* | -, sram_0e66 |
| 4000:8ab7 | set_sram_0c66_etc_const *(guessed)* | sram_0c66, sram_0e66 |
| 4000:8af4 | set_sram_0c66_etc_const *(guessed)* | sram_0c66, sram_0d66, sram_0e66 |
| 4000:8ba5 | load_sram_0c66_etc_from_rom *(guessed)* | sram_0c66, sram_0d66, sram_0e66 |
| 4000:8bfb | update_sram_1695_etc *(guessed)* | sram_1695, sram_1697 |
| 4000:8cd6 | update_sram_1695_etc *(guessed)* | sram_1695, sram_1697 |
| 4000:8d23 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:8d6e | set_bits_sram_0e66_etc *(guessed)* | sram_0e66, sram_16a3 |
| 4000:8e35 | write_sram_175b_etc *(guessed)* | -, sram_1697_work, sram_175b |
| 4000:8e81 | set_sram_175b_const *(guessed)* | sram_175b |
| 4000:8e93 | write_sram_175d_etc *(guessed)* | -, sram_1697_work, sram_175d |
| 4000:9e08 | load_sram_0c00_etc_from_rom *(guessed)* | sram_0c00, sram_0f00 |
| 4000:9e43 | add_to_sram_0c00_etc *(guessed)* | sram_0c00, sram_0f00 |
| 4000:9ee0 | add_to_sram_0c00_etc *(guessed)* | sram_0c00, sram_0f00 |
| 4000:a0a3 | load_sram_148b_etc_from_rom *(guessed)* | sram_148b, sram_148d |
| 4000:a6b3 | write_sram_0f00_etc *(guessed)* | sram_0f00, sram_1491 |
| 4000:a6fa | set_sram_0f00_etc_const *(guessed)* | sram_0f00, sram_148b, sram_148d, sram_148f, sram_1491 |
| 4000:a727 | write_sram_0f00_etc *(guessed)* | sram_0f00, sram_148b, sram_148d, sram_148f, sram_1491 |
| 4000:a86f | set_sram_0e15_etc_const *(guessed)* | sram_0e15, sram_0e17 |
| 4000:a8cd | set_sram_0f00_etc_const *(guessed)* | sram_0f00, sram_148b, sram_148d, sram_148f, sram_1491 |
| 4000:a95d | writes_7_vars_sram_0d00_etc *(guessed)* | sram_0d00, sram_0e18, sram_0e19, sram_0e1a, sram_0e1d, sram_0f00, sram_1489 |
| 4000:a97d | update_sram_0d00_etc *(guessed)* | sram_0d00, sram_0e30, sram_0e34, sram_0f00 |
| 4000:a9b8 | modify_sram_0d00_etc *(guessed)* | sram_0d00, sram_0e34, sram_0e49 |
| 4000:ab00 | update_sram_14a7_etc *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:b983 | add_to_sram_1639 *(guessed)* | sram_1639 |
| 4000:e683 | set_sram_148f_const *(guessed)* | sram_148f |
| 4000:e8bc | set_sram_148f_etc_const *(guessed)* | sram_148f, sram_1491 |
| 4000:edb7 | update_sram_10fc_etc *(guessed)* | sram_10fc, sram_1118 |
| 4000:ee04 | add_to_sram_103e_etc *(guessed)* | sram_103e, sram_10f2, sram_10f8 |
| 4000:eeba | set_sram_14a7_const *(guessed)* | sram_14a7 |
| 4000:eff9 | set_sram_14a7_etc_const *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:f563 | set_sram_14a7_etc_const *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:f5ac | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:f646 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:f68f | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:f6b8 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| f000:0014 | set_sram_0e08_etc_const *(guessed)* | sram_0e08, sram_0e09, sram_0e0a |
| f000:0022 | set_sram_0e01_etc_const *(guessed)* | sram_0e01, sram_0e0b, sram_0e0d, sram_0e1d, sram_0e47 |
| f000:00a8 | writes_7_vars_sram_0e01_etc *(guessed)* | sram_0e01, sram_0e06, sram_0e1d, sram_0e1f, sram_0e20, sram_0e27, sram_0e32 |
| f000:01eb | writes_20_vars_sram_0e00_etc *(guessed)* | sram_0e00, sram_0e02, sram_0e03, sram_0e04, sram_0e05, sram_0e08, sram_0e0a, sram_0e0d, sram_0e19, sram_0e1d, sram_0e23, sram_0e24, sram_0e25, sram_0e27, sram_0e28, sram_0e29, sram_0e2a, sram_0e2f, sram_0e42, sram_0e43 |
| f000:0570 | set_clear_bits_sram_0e01_etc *(guessed)* | sram_0e01, sram_0e19 |
| f000:0771 | clear_bits_sram_0e01 *(guessed)* | sram_0e01 |
| f000:0a15 | set_sram_0e0e_etc_const *(guessed)* | sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0e15 |
| f000:0a33 | writes_6_vars_sram_0e0e_etc *(guessed)* | sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0e15, sram_0e17 |
| f000:0a84 | load_sram_0e0f_etc_from_rom *(guessed)* | sram_0e0f, sram_0e11, sram_0e13, sram_0e15, sram_0e17 |
| f000:0ab0 | set_sram_0e0e_etc_const *(guessed)* | sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0e15 |
| 4000:2900 | save_normal | save_kind=1 then shared copy 4000:2918 |
| 4000:28f1 | save_scene | save_kind=4,  resume_scene=SRAM 14a7,  then 4000:2918 |
| 4000:2909 | save_reset | save_kind=5,  re-init header fields (4000:294c),  then 4000:2918 |
| 4000:2918 | save_commit | SRAM 147c(+0x45e)=SS:042a; check byte (4000:2a8c) to +0x460; copy SRAM 101e..147e (0x461 bytes) to 6000 and 6800 |
| 4000:2a8c | save_check | returns XOR of 0x460 bytes at SI,  XOR 0x04 |
| 4000:284f | save_probe_title | check copy A then B; if valid copy to live (4000:28c4) and set SRAM 147f=1/2 (Continue offered); else 147f=0 |
| 4000:28c4 | save_load | copy first valid block (A,  else B) 0x460 bytes to SRAM 101e; if none valid re-init live block (4000:29e5) |
| 4000:2891 | save_new_game | re-init live block and both saved copies (check byte left invalid,  so the old save is gone) |
| 4000:294c | block_init_header | new-game defaults for header +0x04..+0x4e |
| 4000:29e5 | block_init_full | 4000:294c plus clear records/tables,  +0x90=0x84,  growth_type=3,  pair_d0=ff/0 |
| 4000:33cf | clock_tick | clock_subtick/ticks/seconds/minutes/hours/day,  clock_flags |
| 4000:34a2 | meters_minute | meter_c,  meter_a,  meter_b; hourly_totals |
| 4000:3683 | sim_minute | minutes_meter_d_empty,  meter_d,  minute_count_180,  condition_flags,  counter_2c,  random_2e |
| 4000:387f | stats_gain | stat_1..3 (cap 400),  counter_2c |
| 4000:44f1 | event_end_autosave | after a scheduled event: 4000:2900 |
| 4000:459c | save_and_title | save prompt; on YES 4000:2900 then back to title |

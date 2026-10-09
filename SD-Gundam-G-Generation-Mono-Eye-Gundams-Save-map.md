# SD Gundam G Generation: Mono-Eye Gundams: save map

Part of [SD Gundam G Generation: Mono-Eye Gundams](SD-Gundam-G-Generation-Mono-Eye-Gundams#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (62 fields, 15 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x3000 | working area | Live game state kept in battery RAM while playing (unit tables, map data, counters). It is not a save slot: at power-on it is not read back, and saving copies parts of it into a slot | mixed | confirmed |
| cartridge SRAM | 0x3000 | 0x4fec | slots | Three save slots of 0x1AA4 bytes, slot n (n=1..3) at 0x3000 + (n-1)*0x1AA4 (0x3000, 0x4AA4, 0x6548). Rows below use slot 1 offsets; every slot has the same layout | struct[3] | confirmed |
| cartridge SRAM | 0x3000 | 0x2 | magic | Text "WV"; a slot without it shows as NO DATA | ascii | confirmed |
| cartridge SRAM | 0x3002 | 0x1 | valid flag | Always 0 in a good slot; the slot is only accepted when this byte is 0 | u8 | confirmed |
| cartridge SRAM | 0x3003 | 0x1 | turn | Turn number shown in the save list ("1ターン"); 0 shows a different label instead of a turn | u8 | confirmed |
| cartridge SRAM | 0x3004 | 0x1 | area | Current map/area number; picks the area name shown in the save list (1 = 宇宙 警戒エリア); value 0x35 shows a special label | u8 | confirmed |
| cartridge SRAM | 0x3005 | 0x1 | option flags | Bit flags (bits 0 and 1 are switched on/off by one menu routine); likely game settings | bitflags | guessed |
| cartridge SRAM | 0x3006 | 0x4 | map view | Four map position bytes (map cursor and view position on the battle map) | u8[4] | likely |
| cartridge SRAM | 0x300A | 0x4 | play time | Total play time in frames (75 per second; 4500 per minute), stops at 100 hours; the list shows hours and minutes | u32le | confirmed |
| cartridge SRAM | 0x300E | 0x4 | supply points | Supply points (補給ポイント) shown in the save list | u32le | confirmed |
| cartridge SRAM | 0x3012 | 0x4 | stage counter a | Counter cleared when a stage starts | u32le | guessed |
| cartridge SRAM | 0x3016 | 0x4 | stage counter b | Counter cleared when a stage starts | u32le | guessed |
| cartridge SRAM | 0x301A | 0x4 | stage counter c | Counter cleared when a stage starts and added to during play | u32le | guessed |
| cartridge SRAM | 0x301E | 0xd48 | units | 100 unit records of 0x22 bytes (unit n at 0x301E + n*0x22). Records 0-9 hold the player and map units in the saves seen; empty records are zero except byte 0x1E | struct[100] | confirmed |
| cartridge SRAM | unit+0x00 | 0x1 | unit team pos | Position of the unit inside its team (0-3); 0xFF = not in a team. Used on load to rebuild the team lists | u8 | likely |
| cartridge SRAM | unit+0x01 | 0x2 | unit team key | Team the unit belongs to (key into the team table); 0xFFFF = none | u16le | likely |
| cartridge SRAM | unit+0x03 | 0x2 | unit flags | State flags. Bit 8 = unit in use; bits 12-14 = state (1 before the first move, 2 on the map, 3 destroyed) | u16le | likely |
| cartridge SRAM | unit+0x05 | 0x2 | unit type | Unit (mobile suit) type number; the same number appears in the matching 0x3D66 record | u16le | likely |
| cartridge SRAM | unit+0x07 | 0x4 | unit ammo | Ammunition left per weapon slot (99 = unlimited) | u8[4] | likely |
| cartridge SRAM | unit+0x0B | 0x5 | unit unknown 0b | Five bytes copied from the live record (0xFF filled for all units seen) | bytes | guessed |
| cartridge SRAM | unit+0x10 | 0x1 | unit index | Record number of the unit (0, 1, 2 ...) | u8 | likely |
| cartridge SRAM | unit+0x11 | 0x2 | unit hp | Current hit points | u16le | likely |
| cartridge SRAM | unit+0x13 | 0x2 | unit unknown 13 | Word that grows in battle (0 -> 0x174 and 0x17A on units that fought) | u16le | guessed |
| cartridge SRAM | unit+0x15 | 0x1 | unit unknown 15 | Byte that changed in battle (0x11 <-> 0x00) | u8 | guessed |
| cartridge SRAM | unit+0x16 | 0x1 | unit unknown 16 | Byte copied from the live record | u8 | guessed |
| cartridge SRAM | unit+0x17 | 0x6 | unit counts | Six bytes; the first rose by 1 for units that destroyed an enemy (likely kill count) | u8[6] | guessed |
| cartridge SRAM | unit+0x1D | 0x1 | unit unknown 1d | Byte copied from the live record (3 or 5 on used units) | u8 | guessed |
| cartridge SRAM | unit+0x1E | 0x1 | unit turn mark | Per-turn mark; 0 in the turn 1 save and 0xFF in all 100 records in the turn 2 save | u8 | guessed |
| cartridge SRAM | unit+0x1F | 0x3 | unit unknown 1f | One byte and one word copied from the live record | u8,u16le | guessed |
| cartridge SRAM | 0x3D66 | 0x690 | table 140 | 140 records of 12 bytes, copied from the live area with the two middle fields swapped. Records 0-9 match the 10 used units: byte 4 = record number, word 6 = the same type number as the unit | struct[140] | confirmed |
| cartridge SRAM | rec140+0x08 | 0x4 | rec140 points | Value that grows in battle (likely experience) | u32le | guessed |
| cartridge SRAM | 0x43F6 | 0x12 | block 43f6 | 0x12 bytes copied from the working area | bytes | guessed |
| cartridge SRAM | 0x4408 | 0x1 | byte 4408 | Byte copied from the working area | u8 | guessed |
| cartridge SRAM | 0x4409 | 0x1 | byte 4409 | Byte copied from the working area | u8 | guessed |
| cartridge SRAM | 0x440A | 0x1af | block 440a | 0x1AF bytes copied from the working area | bytes | guessed |
| cartridge SRAM | 0x45B9 | 0x14 | block 45b9 | 0x14 bytes copied from the working area (word copy) | bytes | guessed |
| cartridge SRAM | 0x45CD | 0x14 | unused 45cd | Not written by the save routine; stays zero | zero | confirmed |
| cartridge SRAM | 0x45E1 | 0x28 | block 45e1 | 0x28 bytes copied from the working area | bytes | guessed |
| cartridge SRAM | 0x4609 | 0x20 | block 4609 | 0x20 bytes copied from main RAM (all 0xFF in the saves seen) | bytes | guessed |
| cartridge SRAM | 0x4629 | 0xc | unused 4629 | Not written by the save routine; stays zero | zero | confirmed |
| cartridge SRAM | 0x4635 | 0x80 | block 4635 | 0x80 bytes copied from the working area | bytes | guessed |
| cartridge SRAM | 0x46B5 | 0x1 | byte 46b5 | Byte from main RAM | u8 | guessed |
| cartridge SRAM | 0x46B6 | 0x1 | byte 46b6 | Byte from main RAM | u8 | guessed |
| cartridge SRAM | 0x46B7 | 0x2 | word 46b7 | Word of bit flags from main RAM (0x0420 in both saves) | u16le | guessed |
| cartridge SRAM | 0x46B9 | 0x1 | byte 46b9 | Byte from main RAM (1) | u8 | guessed |
| cartridge SRAM | 0x46BA | 0x1 | byte 46ba | Byte from main RAM (1 after a new game) | u8 | guessed |
| cartridge SRAM | 0x46BB | 0x64 | block 46bb | 0x64 bytes from main RAM; byte 0x44 of this block (slot offset 0x16FF) is the difficulty shown in the save list (0 = ノーマル) | bytes | likely |
| cartridge SRAM | 0x471F | 0x40 | flags 471f | 0x40 bytes of on/off flags (several went 0->1 during the enemy turn) | u8[64] | guessed |
| cartridge SRAM | 0x475F | 0x2d | table 475f | 5 x 3 entries of 3 bytes (0xFF,0,0 when empty) | struct[15] | likely |
| cartridge SRAM | 0x478C | 0x9 | block 478c | 9 bytes from main RAM | bytes | guessed |
| cartridge SRAM | 0x4795 | 0x1 | selected unit | A unit number from main RAM (0x22 -> 0x21 between saves; set to 0xFF on reset) | u8 | guessed |
| cartridge SRAM | 0x4796 | 0x2 | word 4796 | Word of flags from main RAM | u16le | guessed |
| cartridge SRAM | 0x4798 | 0x40 | block 4798 | 0x40 bytes from main RAM | bytes | guessed |
| cartridge SRAM | 0x47D8 | 0x1 | clear flag | Game-clear mark: when set, the save list shows an extra label on this slot and the title menu checks it on every slot | u8 | likely |
| cartridge SRAM | 0x47D9 | 0x1 | byte 47d9 | Byte from main RAM (a counter increased by one routine) | u8 | guessed |
| cartridge SRAM | 0x47DA | 0x5 | block 47da | 5 bytes from main RAM | bytes | guessed |
| cartridge SRAM | 0x47DF | 0x1 | byte 47df | Byte from main RAM | u8 | guessed |
| cartridge SRAM | 0x47E0 | 0x1 | byte 47e0 | Byte from main RAM | u8 | guessed |
| cartridge SRAM | 0x47E1 | 0x4 | stage counter d | Counter cleared when a stage starts and added to during play | u32le | guessed |
| cartridge SRAM | 0x47E5 | 0x2bd | unused 47e5 | Not written by the save routine; stays zero | zero | confirmed |
| cartridge SRAM | 0x4AA2 | 0x2 | checksum | CRC-16 (reflected polynomial 0x8408, start 0xFFFF, result inverted; CRC-16/X-25) over the 0x1AA2 bytes before it; a slot with a wrong value is treated as empty | u16le | confirmed |
| cartridge SRAM | 0x7FEC | 0x14 | unused tail | After the third slot; never written | zero | confirmed |

## Saved fields (9)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x13000 | 0x2 | sram_slot_magic | code 4c6c:18ec/4c6c:17d1 | 4c6c:18ec |
| 0x13002 | 0x1 | sram_slot_valid | code 4c6c:1904/4c6c:17f2 | 4c6c:1904 |
| 0x13003 | 0x1 | sram_slot_turn | code 4c6c:1998, list c000:0389; diff test saves | 4c6c:1998 |
| 0x13004 | 0x1 | sram_slot_area | code 4c6c:1998, list c000:02b7 | 4c6c:1998 |
| 0x1300a | 0x4 | sram_slot_play_time | code 4c6c:191c, c000:0045 | 4c6c:191c |
| 0x1300e | 0x4 | sram_slot_supply_points | code 4c6c:1998, c000:0402 | 4c6c:1998 |
| 0x1301e | 0xd48 | sram_slot_units | code 4c6c:1b5e/4c6c:21b8 | 4c6c:1b5e |
| 0x13d66 | 0x690 | sram_slot_table140 | code 4c6c:1cb8 | 4c6c:1cb8 |
| 0x14aa2 | 0x2 | sram_slot_crc | code 4c6c:18d6/4c6c:1826; recomputed | 4c6c:18d6 |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| c000:08fe | save_to_slot | sram_slots |
| 4c6c:1844 | write_slot | sram_slot (all fields),  sram_slot_crc |
| 4c6c:1998 | write_slot_header_misc | slot+3..0x1d,  +0x16b5..0x16ba,  +0x16bb(0x64),  +0x171f(0x40),  +0x178c..0x17e4,  +0x1609(0x20) |
| 4c6c:1b5e | write_slot_units | slot+0x1e (100 x 0x22) |
| 4c6c:1cb8 | write_slot_table140 | slot+0xd66 (140 x 0xc) |
| 4c6c:1d60 | write_slot_sram_blocks | slot+0x13f6..0x16b4 |
| 4c6c:1e1d | write_slot_table5x3 | slot+0x175f (45) |
| 8000:79b4 | crc16_x25 | returns crc |
| 4c6c:1ec7 | load_slot | RAM vars and SRAM work area |
| 4c6c:21b8 | load_units | 1000:1a52,  1000:0f24,  1000:1328 |
| c000:0240 | draw_slot_entry | screen |
| c000:002a | tick_play_time | ds:0842 |
| a000:0c9a | stage_start_init | ds:1af0=1,  1000:0406/0402/1324/19e4=0,  ds:021b=1,  ds:020e=0 |
| 8000:0671 | new_game_init | ds:020a/020b/021c/0211/0212/0100/1a6c=1/01e6,  1000:19e8/19ea |

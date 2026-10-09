# SD Gundam Eiyuuden: Musha Densetsu: save map

Part of [SD Gundam Eiyuuden: Musha Densetsu](SD-Gundam-Eiyuuden-Musha-Densetsu#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (47 fields, 16 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x06a0 | work memory low | Game working memory (the game uses the whole battery RAM as work memory); not part of the saved record and changes during normal play | - | confirmed |
| cartridge SRAM | 0x06a0 | 0x0658 | live party block | Live copy of the party/unit data that the game plays with; it is copied into the save record on saving and copied back on loading (rows at 0x111E describe its layout) | struct | confirmed |
| cartridge SRAM | 0x0cf8 | 0x0001 | slot0 marker B | Start marker 'B' (0x42); cleared to 0 before writing and set last, so a cut-off save is detected | u8 const 0x42 | confirmed |
| cartridge SRAM | 0x0cf9 | 0x0424 | slot0 world block | Saved map and event state: a copy of work memory 0x3980-0x3DA3 (rows below break it down) | struct | confirmed |
| cartridge SRAM | 0x0cf9 | 0x0020 | obj x | Pixel X position of each of 16 map characters (entry 0 = the player's unit) | u16le[16] | likely |
| cartridge SRAM | 0x0d19 | 0x0020 | obj y | Pixel Y position of each of 16 map characters | u16le[16] | likely |
| cartridge SRAM | 0x0d39 | 0x0020 | obj x 2 | Second X position per map character (entry 0 is the one passed with the facing to the map drawing routine) | u16le[16] | likely |
| cartridge SRAM | 0x0d59 | 0x0020 | obj y 2 | Second Y position per map character | u16le[16] | likely |
| cartridge SRAM | 0x0d79 | 0x0020 | obj flags | Per-character flag word; bit 1 is set and cleared by event commands | u16le[16] bitflags | likely |
| cartridge SRAM | 0x0d99 | 0x0020 | obj unknown a | Per-character value (purpose not identified) | u16le[16] | unknown |
| cartridge SRAM | 0x0db9 | 0x0020 | obj tile x | Tile column of each map character | u16le[16] | likely |
| cartridge SRAM | 0x0dd9 | 0x0020 | obj tile y | Tile row of each map character | u16le[16] | likely |
| cartridge SRAM | 0x0df9 | 0x0040 | obj unknown b | Per-character table, 0xFF where unused | u8/u16 table | unknown |
| cartridge SRAM | 0x0e39 | 0x0040 | unknown c | Unknown values (word table) | - | unknown |
| cartridge SRAM | 0x0e79 | 0x0080 | unknown zero | All zero in every save seen | - | unknown |
| cartridge SRAM | 0x0ef9 | 0x0020 | obj facing | Facing direction of each map character (0-3; entry 0 = player) | u16le[16] | confirmed |
| cartridge SRAM | 0x0f19 | 0x0020 | obj attr | Per-character attribute set by event commands (meaning not identified) | u16le[16] | guessed |
| cartridge SRAM | 0x0f39 | 0x0007 | unknown d | Unknown bytes | - | unknown |
| cartridge SRAM | 0x0f40 | 0x0001 | leader unit | Unit number of the party leader shown on the map (index into the unit records; 6 = Musha Gundam) | u8 | likely |
| cartridge SRAM | 0x0f41 | 0x0140 | event state | Event/script progress state; holds several 4-byte addresses into the game's script data and status bytes | mixed (u32le addresses) | guessed |
| cartridge SRAM | 0x104f | 0x0001 | event byte 3cd6 | Event-state byte (changed 1->8 between the two saves) | u8 | unknown |
| cartridge SRAM | 0x1081 | 0x0091 | battle party work | Party/battle bookkeeping (counter word at start+8 incremented by battle code; a copy of the party list at start+0x11) | mixed | guessed |
| cartridge SRAM | 0x1112 | 0x000b | cmd state | Byte and two words used by an event command (0x3D91, 0x3D92, 0x3D94) | u8,u16le,u16le | guessed |
| cartridge SRAM | 0x111d | 0x0001 | slot0 marker E | Middle marker 'E' (0x45) | u8 const 0x45 | confirmed |
| cartridge SRAM | 0x111e | 0x0658 | slot0 party block | Saved party and unit data: a copy of work memory 0x06A0-0x0CF7 (rows below) | struct | confirmed |
| cartridge SRAM | 0x111e | 0x0001 | party count | Number of units in the party (2 in the verified save) | u8 | likely |
| cartridge SRAM | 0x111f | 0x000b | party members | Unit numbers of the party members in order, 0xFF = empty (verified save: 6, 7) | u8[11] | confirmed |
| cartridge SRAM | 0x112a | 0x001c | unknown e | Unknown (one byte = 1 at +0x16) | - | unknown |
| cartridge SRAM | 0x1146 | 0x02d6 | unit records | 11 unit records of 0x42 bytes; unit n (1-11) starts at 0x1146 + (n-1)*0x42. Field rows below give offsets inside a record | struct[11] | confirmed |
| cartridge SRAM | rec+0x00 | 0x0002 | unit type | Value set when the unit joins (likely its type/picture number) | u16le | guessed |
| cartridge SRAM | rec+0x02 | 0x0002 | unit hp | HP (current) | u16le | likely |
| cartridge SRAM | rec+0x04 | 0x0002 | unit hp max | HP maximum | u16le | likely |
| cartridge SRAM | rec+0x06 | 0x0002 | unit en | EN (current) | u16le | likely |
| cartridge SRAM | rec+0x08 | 0x0002 | unit en max | EN maximum | u16le | likely |
| cartridge SRAM | rec+0x0a | 0x0002 | unit level | Level (LV) | u16le | confirmed |
| cartridge SRAM | rec+0x0c | 0x0008 | unit stats | Four battle stats (swapped with an equipment-adjusted table by d000:1793..17cf) | u16le[4] | likely |
| cartridge SRAM | rec+0x14 | 0x0002 | unit zero | Set to 0 when the unit joins | u16le | guessed |
| cartridge SRAM | rec+0x16 | 0x0002 | unit exp | Experience points (EX); on joining set to level squared | u16le | confirmed |
| cartridge SRAM | rec+0x18 | 0x0028 | unit unknown | Unknown per-unit data (repeating 4-byte groups, probably equipment) | - | unknown |
| cartridge SRAM | rec+0x40 | 0x0002 | unit present | Set to 1 when the unit joins (1 for all 11 records in the verified save) | u16le | likely |
| cartridge SRAM | 0x141c | 0x0004 | unknown f | Unknown bytes after the last unit record (01 01 08 00) | - | unknown |
| cartridge SRAM | 0x1420 | 0x0356 | unknown g | Rest of the party block; zero except a repeating pattern near its end | - | unknown |
| cartridge SRAM | 0x1776 | 0x0001 | slot0 marker C | End marker 'C' (0x43) | u8 const 0x43 | confirmed |
| cartridge SRAM | 0x1777 | 0x0002 | slot0 checksum | Checksum: 16-bit sum of the bytes 0x0CF9-0x111C and 0x111E-0x1775 (markers excluded) | u16le | confirmed |
| cartridge SRAM | 0x1779 | 0x0a81 | slot1 copy | Second copy of the whole record (same layout, +0xA81); written with identical content at each save | struct | confirmed |
| cartridge SRAM | 0x21fa | 0x5e06 | work memory high | Game working memory (includes the live map/event state at 0x3980-0x3DA3); not part of the saved record | - | confirmed |
| built-in EEPROM | 0x0000 | 0x0800 | system eeprom | Console owner data only; the game does not write it | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10cf8-11778 | 0xa81 | sram_save_copy0 | code d000:905b; recomputed sum16 test saves | d000:905b |
| 0x11779-121f9 | 0xa81 | sram_save_copy1 | code base x 0xa81; diff test saves | d000:905b |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| d000:905b | save_record | sram_save_copy0/1 (markers,  blocks,  sum16) |
| d000:90f5 | load_record | world_state,  party_block |
| d000:9136 | verify_record | script result |
| d000:88dc | script_fetch_byte | script pointer (ds:bp+0x358) |
| d000:8910 | script_fetch_word | script pointer |
| d000:a1c5 | unit_join | unit record level,  exp=level^2,  type,  hp,  hp max,  en,  en max,  +0x14=0,  +0x40=1 |
| d000:b3c9 | status_screen_load | 0x230f-0x2319 display copies |
| f000:87a7 | player_set_facing | obj_facing[0] |
| f000:8a45 | obj_set_facing | obj_facing[n] |
| f000:8a6c | obj_set_attr | obj_attr[n] |
| f000:8af0 | obj_clear_flags | obj_flags[n]=0 |
| f000:8b0c | obj_set_flag1 | obj_flags[n] bit1 |
| f000:8b28 | obj_clear_flag1 | obj_flags[n] bit1 |
| d000:1780 | unit_stats_swap | unit_stats |

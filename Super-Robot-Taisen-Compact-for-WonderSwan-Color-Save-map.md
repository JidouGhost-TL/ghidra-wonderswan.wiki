# Super Robot Taisen Compact for WonderSwan Color: save map

Part of [Super Robot Taisen Compact for WonderSwan Color](Super-Robot-Taisen-Compact-for-WonderSwan-Color#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (42 fields, 18 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x33E7 | live work area | The game's live working memory kept in the cartridge RAM (map units, pilot and robot tables while playing); it is not protected by any check. Saving copies parts of it into the save blocks below and loading copies them back | mixed | confirmed |
| cartridge SRAM | 0x33E7 | 2 | magic | Format mark 0x007B; written at first power-on, checked at every power-on together with its mirror at 0x742A. If either is wrong the whole save area is re-formatted and all saves are lost | u16le | confirmed |
| cartridge SRAM | 0x33E9 | 2 | global checksum | 16-bit sum of all little-endian words from 0x33EB to 0x741A (covers every save slot); copy at 0x742C must match too | u16le | confirmed |
| cartridge SRAM | 0x33EB | 4 | slot 0: funds | Money (資金), capped at 9,999,999. Slot 0 is the map (mid-battle) save | u32le | confirmed |
| cartridge SRAM | 0x33EF | 4 | slot 0: funds total | Running total of money earned over the game (funds gained on each map are added in when the map ends) | u32le | likely |
| cartridge SRAM | 0x33F3 | 4 | slot 0: funds at map start | Money at the start of the current map (used to work out what was earned on the map) | u32le | likely |
| cartridge SRAM | 0x33F7 | 2 | slot 0: turn | Turn counter of the current map (0 in the verified save, shown on screen as turn 1) | u16le | likely |
| cartridge SRAM | 0x33F9 | 2 | slot 0: map state | Map state bits; on loading the game sets bit 0x0400 in addition | u16le | guessed |
| cartridge SRAM | 0x33FB | 2 | slot 0: var 242 | Map variable, meaning unknown (0 in the verified save) | u16le | guessed |
| cartridge SRAM | 0x33FD | 0x20 | slot 0: map event flags | Event flags for the current map; cleared when a map ends | bytes | likely |
| cartridge SRAM | 0x341D | 1 | slot 0: cursor y | Map cursor row | u8 | likely |
| cartridge SRAM | 0x341E | 1 | slot 0: cursor x | Map cursor column (0x19 in a test save, 0x1B after moving the cursor right twice and saving again) | u8 | confirmed |
| cartridge SRAM | 0x341F | 0x0C | slot 0: map vars 17b | Six map words, meaning unknown (all 0 in the verified save; cleared at new game) | u16le[6] | guessed |
| cartridge SRAM | 0x342B | 2 | slot 0: counter 240 | Story counter that new game sets to 0 and map-end code increases only when already non-zero; exact meaning unknown | u16le | guessed |
| cartridge SRAM | 0x342D | 0x20 | slot 0: story progress | Scenario progress bytes; the first byte selects the next scenario through a route table | bytes | likely |
| cartridge SRAM | 0x344D | 0x10 | slot 0: name text | 16 bytes of text in the game's letter code (0x0B = A); reads "WONDERSWANCOLOR" in the verified save | text | guessed |
| cartridge SRAM | 0x345D | 2 | slot 0: var 94b | Story/system word, meaning unknown | u16le | guessed |
| cartridge SRAM | 0x345F | 4 | slot 0: vars 94d | Four story/system bytes, meaning unknown | u8[4] | guessed |
| cartridge SRAM | 0x3463 | 0xC3C | slot 0: map units | 54 records of 58 bytes: the units on the current map (both sides), copied from live memory at 0x1515 (map save only) | struct[54] | likely |
| cartridge SRAM | 0x409F | 0x380 | slot 0: map pilots | 64 records of 14 bytes: pilot state on the map (+2 pilot number, +4 experience, +7 starts at 100), copied from 0x2151 (map save only) | struct[64] | likely |
| cartridge SRAM | 0x441F | 0x660 | slot 0: robot roster | 96 records of 17 bytes: the robot list (+1 robot number, +2 current form, +10..+15 combine/transform partners, +16 = 1), copied from 0x24D1 | struct[96] | likely |
| cartridge SRAM | 0x4A7F | 0x1CB | slot 0: gap1 | Not written by the save routine (zero), but inside the checksum | unknown | confirmed |
| cartridge SRAM | 0x4C4A | 0x2D0 | slot 0: pilot roster | 80 records of 9 bytes: the pilot list (+0 flags, bit 0 = in the team; +1 robot the pilot is in, 0xFFFF = none; +3 pilot number; +4 experience, 24-bit; +8 group mask), copied from 0x2CFC | struct[80] | likely |
| cartridge SRAM | 0x4F1A | 0x87 | slot 0: gap2 | Not written by the save routine (zero), but inside the checksum | unknown | confirmed |
| cartridge SRAM | 0x4FA1 | 0x380 | slot 0: table 3053 | 448 words copied from 0x3053; new game fills each from a per-index lookup (high byte only). Probably per-robot weapon or upgrade data; not traced | u16le[448] | guessed |
| cartridge SRAM | 0x5321 | 0x14 | slot 0: table 33d3 | 20 bytes copied from 0x33D3, set up at new game from a ROM list; meaning unknown | bytes | guessed |
| cartridge SRAM | 0x5335 | 0x88 | slot 0: table 0ec9 | 136 bytes copied from 0x0EC9; meaning unknown (all zero in the verified save) | bytes | guessed |
| cartridge SRAM | 0x53BD | 1 | slot 0: team mask | Which pilot group is active; pilots whose +8 byte shares a bit with this count as in the team | u8 | likely |
| cartridge SRAM | 0x53BE | 2 | slot 0: var 1e1 | Much-used work word, meaning unknown | u16le | guessed |
| cartridge SRAM | 0x53C0 | 2 | slot 0: valid | Slot mark: 0x007B = slot holds a save, 0xFFFF = empty | u16le | confirmed |
| cartridge SRAM | 0x53C2 | 2 | slot 0: checksum | 16-bit sum of the little-endian words 0x33EB-0x53BA | u16le | confirmed |
| cartridge SRAM | 0x53C4 | 0xFE1 | slot 1: data | Save slot 1 (between-map save). Same order as slot 0 without the map-only parts: funds +0x00, total +0x04, counter +0x08, story +0x0A, text +0x2A, words +0x3A..+0x3F, robots +0x40, pilots +0x86B, table_3053 +0xBC2, table_33d3 +0xF42, table_0ec9 +0xF56, team mask +0xFDE, word +0xFDF. Empty in the verified save | struct | confirmed |
| cartridge SRAM | 0x63A5 | 2 | slot 1: valid | Slot 1 mark (0x007B used, 0xFFFF empty) | u16le | confirmed |
| cartridge SRAM | 0x63A7 | 2 | slot 1: checksum | Sum of words 0x53C4-0x63A3 | u16le | confirmed |
| cartridge SRAM | 0x63A9 | 0xFE1 | slot 2: data | Save slot 2, same layout as slot 1 | struct | confirmed |
| cartridge SRAM | 0x738A | 2 | slot 2: valid | Slot 2 mark | u16le | confirmed |
| cartridge SRAM | 0x738C | 2 | slot 2: checksum | Sum of words 0x63A9-0x7388 | u16le | confirmed |
| cartridge SRAM | 0x738E | 0x9C | reserved records | Four 35-byte areas each followed by a mark/checksum pair (0x73B1, 0x73D8, 0x73FF, 0x7426); only set to 0xFFFF when the save area is formatted, no other use found | unknown | guessed |
| cartridge SRAM | 0x742A | 2 | magic copy | Copy of the format mark 0x007B | u16le | confirmed |
| cartridge SRAM | 0x742C | 2 | global checksum copy | Copy of the global checksum | u16le | confirmed |
| cartridge SRAM | 0x742E | 0x8BD2 | unused | Never written (zero) | unknown | likely |
| built-in EEPROM | 0x0000 | 0x800 | not used | The console's internal memory is not used for saving | - | confirmed |

## Saved fields (11)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x1000:33e7 | 2 | sav_magic | code d000:b258/b2fa | 1 |
| 0x1000:33e9 | 2 | sav_global_checksum | code d000:ad06,d000:b314; recomputed 111 images | 2 |
| 0x1000:33eb-53bf | 8149 | sav_slot0 | code d000:a7aa,d000:aa24 write; d000:ad15,d000:afa0 read | 2 |
| 0x1000:53c0 | 2 | sav_slot0_valid | code d000:acf1,d000:b2d7; d000:b362 | 2 |
| 0x1000:53c2 | 2 | sav_slot0_checksum | code d000:ace2 | 1 |
| 0x1000:53c4-63a4 | 4065 | sav_slot1 | code d000:aa24 (ax=1) | 1 |
| 0x1000:63a5 | 4 | sav_slot1_valid_checksum | code tables d000:a710/a71e | 1 |
| 0x1000:63a9-7389 | 4065 | sav_slot2 | code d000:aa24 (ax=2) | 1 |
| 0x1000:738a | 4 | sav_slot2_valid_checksum | code tables d000:a710/a71e | 1 |
| 0x1000:738e-7429 | 156 | sav_reserved | code d000:b2c4 | 1 |
| 0x1000:742a | 4 | sav_magic_checksum_copy | code d000:b258,d000:ad08 | 2 |

## Game code that changes saved values (10)

| Address | Name | Updates |
|---|---|---|
| d000:a7aa | save_map_slot0 | sav_slot0 map part (0x33f3-0x342a,  0x3463-0x441e),  then calls d000:aa24(0) |
| d000:aa24 | save_campaign_slot | slot n campaign part,  slot n mark (0x7B) and checksum,  global checksum + mirror |
| d000:ad15 | load_map_slot0 | work vars and SRAM 0x1515/0x2151 from slot 0 |
| d000:afa0 | load_campaign_slot | work vars and SRAM tables from slot n |
| d000:b258 | save_area_check_or_format | on bad mark/checksum: empties all slots (0xFFFF),  rewrites mark 0x7B and global checksum |
| d000:b362 | slot_is_valid | - |
| d000:b3c2 | save_checksum_compute | - |
| f000:9818 | funds_add | funds |
| f000:ce35 | map_end_funds_total | funds_total,  map_turn,  map_event_flags |
| d000:9912 | new_game_init | robot/pilot rosters,  tables,  story vars,  funds = 0 |

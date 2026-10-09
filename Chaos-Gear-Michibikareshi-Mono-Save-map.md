# Chaos Gear: Michibikareshi Mono: save map

Part of [Chaos Gear: Michibikareshi Mono](Chaos-Gear-Michibikareshi-Mono#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (41 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | magic | Save signature text "CHAOS GEAR V1.00"; if it does not match at power-on the save area is wiped and rewritten empty | ascii | confirmed |
| cartridge SRAM | 0x0010 | 1 | save present | 1 once the game has been saved, 0 in a fresh/wiped save area (the Continue option depends on a real save) | u8 | confirmed |
| cartridge SRAM | 0x0011 | 2 | army count | Number of army/unit-group records in use (4 in the verified save) | u16le | confirmed |
| cartridge SRAM | 0x0013 | 0x954 | army records | 12 records of 199 bytes (0xC7) each, one per army/unit group on the campaign map; record n at 0x0013+n*0xC7 | struct[12] | confirmed |
| cartridge SRAM | 0x0013+n*0xC7 | 1 | army flags | Record flags; bit 3 = skip this record in turn order; bits 0-1 = side/kind (compared with 1 and <3) | bitflags | likely |
| cartridge SRAM | 0x0014+n*0xC7 | 2 | army x | Map X position of the army, 0x180 units per map tile | u16le | confirmed |
| cartridge SRAM | 0x0016+n*0xC7 | 2 | army y | Map Y position of the army, 0x180 units per map tile | u16le | confirmed |
| cartridge SRAM | 0x0018+n*0xC7 | 0xC2 | army members | Rest of the army record: member/unit entries (13-byte repeating sub-entries with their own position and stat-like pairs such as 0x32/0x32, 0x46/0x46) | unknown | guessed |
| cartridge SRAM | 0x0967 | 0xAC0 | table a | 32 records of 86 bytes (0x56); entity ids 0x01-0x3F refer to these (all empty in the verified save) | struct[32] | confirmed |
| cartridge SRAM | 0x1427 | 0xAC0 | table b | 32 records of 86 bytes; entity ids 0x81-0xBF refer to these; record starts with kind byte then X,Y like the army records (one used in a test save, at the same map spot as army 3) | struct[32] | likely |
| cartridge SRAM | 0x1EE7 | 8 | flags 4ed7 | Eight bytes set to 1 when a new game starts; meaning unknown | u8[8] | guessed |
| cartridge SRAM | 0x1EEF | 2 | player money | Player funds (G); capped at 9999 | u16le | confirmed |
| cartridge SRAM | 0x1EF1 | 0x27D | player side rest | Rest of the player side block (0x27F bytes per side, starts at the funds word): counters at +2 and +3 (decremented by game code; +3 = 2 in a test save, possibly the 2 of the "2/50" counter shown in town), 3-byte entries from +5 | unknown | guessed |
| cartridge SRAM | 0x213C | 2 | player block 0x512c | Word inside the player side block; written during the opening (de d7 in a test save) | u16le | guessed |
| cartridge SRAM | 0x216E | 2 | opponent money | Opponent side funds; set to 100 at chapter start, capped at 9999 | u16le | confirmed |
| cartridge SRAM | 0x2170 | 0x27D | opponent side rest | Rest of the opponent side block, same layout as the player block | unknown | guessed |
| cartridge SRAM | 0x23ED | 5 | chapter state 53dd | Bytes cleared at chapter start (three flags at +0,+2,+4; +0 is 1 in a test save) | u8 | likely |
| cartridge SRAM | 0x23F2 | 2 | map size | Field map size minus one: width-1, height-1 (0x11, 0x0B = 18 x 12 tiles in chapter 1) | u8,u8 | likely |
| cartridge SRAM | 0x23F4 | 0xD8+ | map tiles | Field map terrain, one byte per tile, row by row (18 x 12 = 216 bytes in chapter 1); towns built during play are written here | u8 grid | confirmed |
| cartridge SRAM | 0x24CC | 0x2D9 | unknown 54bc | Rest of the saved work area (all zero except 0x26D7) | unknown | guessed |
| cartridge SRAM | 0x26D7 | 1 | byte 56c7 | Unknown byte (0x10 in a test save), written during the opening | u8 | guessed |
| cartridge SRAM | 0x27A5 | 1 | chapter | Current chapter number 0-4 (game has 5 chapters; 0xFF = none in progress) | u8 | confirmed |
| cartridge SRAM | 0x27A6 | 1 | resume flag 445 | Byte next to the chapter number, checked against 1 when deciding to resume | u8 | likely |
| cartridge SRAM | 0x27A7 | 1 | phase | Phase within the chapter (0-5); on Continue the game jumps to this phase | u8 | confirmed |
| cartridge SRAM | 0x27A8 | 1 | unknown 447 | Unknown | u8 | guessed |
| cartridge SRAM | 0x27A9 | 1 | income modifier | Effect id that changes income (0xB9 halves, 0xBE doubles, 0xB7 none special) | u8 | likely |
| cartridge SRAM | 0x27AA | 1 | unknown 449 | Unknown | u8 | guessed |
| cartridge SRAM | 0x27AB | 2 | word 44a | Copied from another state word; nonzero sets a mode flag | u16le | guessed |
| cartridge SRAM | 0x27AD | 2 | map width | Field map width in tiles (18 in chapter 1) | u16le | confirmed |
| cartridge SRAM | 0x27AF | 2 | map height | Field map height in tiles (12 in chapter 1) | u16le | confirmed |
| cartridge SRAM | 0x27B1 | 4 | scroll xy | Map camera scroll X and Y (0x180 units per tile) | u16le x2 | confirmed |
| cartridge SRAM | 0x27B5 | 8 | scroll aux | Further scroll working values (internal RAM 0x0454-0x045B) | u16le x4 | guessed |
| cartridge SRAM | 0x27BD | 4 | view cells | Visible-area cell origin derived from scroll (scroll>>7) | u16le x2 | likely |
| cartridge SRAM | 0x27C1 | 4 | scroll step offset | In-progress scroll offset X/Y (0 or 0x180) | u16le x2 | likely |
| cartridge SRAM | 0x27C5 | 2 | cursor x | Field map cursor X (0x180 units per tile) | u16le | confirmed |
| cartridge SRAM | 0x27C7 | 2 | cursor y | Field map cursor Y (0x180 units per tile) | u16le | confirmed |
| cartridge SRAM | 0x27C9 | 4 | scroll speed | Scroll step per frame X/Y (0, 0x20 or -0x20) | u16le x2 | likely |
| cartridge SRAM | 0x27CD | 0x82F | unused tail | Unused, always zero, but included in the checksum | zero | confirmed |
| cartridge SRAM | 0x2FFC | 2 | unused gap | Unused, outside the checksum | zero | confirmed |
| cartridge SRAM | 0x2FFE | 2 | checksum | Checksum: 16-bit sum of all little-endian words at 0x0000-0x2FFB, then rotated right by (low byte of the sum) bits | u16le | confirmed |
| cartridge SRAM | 0x3000 | 0x5000 | work area | Not part of the save: the game's live working copy of the campaign (0x3001-0x5794 is what gets saved) plus other scratch data | - | confirmed |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x1000:0000-000f | 16 | sav_magic | code 5000:3180 writes, 5000:311a compares | 1 |
| 0x1000:0010 | 1 | sav_present | code 5000:3326 | 1 |
| 0x1000:0011-27a4 | 10132 | sav_campaign | code 5000:32fb copies in, 5000:3373 copies out | 1 |
| 0x1000:27a5-27cc | 40 | sav_iram_state | code 5000:32fb/5000:3373 | 1 |
| 0x1000:2ffe | 2 | sav_checksum | code 5000:316e writes, 5000:3136 compares; recomputed | 1 |

## Game code that changes saved values (18)

| Address | Name | Updates |
|---|---|---|
| 5000:32fb | save_write | sav_campaign, sav_iram_state, sav_present, sav_checksum |
| 5000:3373 | save_load | work 1000:3001-5794,  0000:0444-046b |
| 5000:316e | save_checksum_store | sav_checksum |
| 5000:314e | save_checksum_compute | - |
| 5000:3136 | save_checksum_check | - |
| 5000:311a | save_magic_check | - |
| 5000:310c | save_boot_validate | sav_* via 5000:3180 on failure |
| 5000:3180 | save_init_blank | 1000:0000-2ffd zeroed,  magic,  checksum |
| 5000:31a9 | work_clear | 1000:3001-4400 zeroed |
| 5000:3274 | save_menu_prompt | via 5000:32fb |
| 5000:32b2 | save_menu_from_map | 1000:3000 bit 3,  via 5000:32fb |
| 4000:df29 | save_link_mode | 1000:3000 bit 1,  via 5000:32fb |
| 4000:2be4 | funds_add | player_money/opponent_money (cap 9999) |
| 4000:2bd2 | funds_sub | side money |
| 5000:9bd0 | chapter_start_funds | player_money,  opponent_money=100,  chapter_flags |
| 5000:3e44 | map_setup | map_width, map_height, scroll |
| 4000:2f22 | cursor_to_army | cursor_xy, scroll_xy |
| 4000:4d50 | main_campaign_loop | chapter, phase |

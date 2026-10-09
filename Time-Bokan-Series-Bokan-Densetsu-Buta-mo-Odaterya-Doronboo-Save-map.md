# Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo: save map

Part of [Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo](Time-Bokan-Series-Bokan-Densetsu-Buta-mo-Odaterya-Doronboo#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (47 fields, 14 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 29696 | work memory | Game working memory (maps, battle and screen state). Rebuilt at power-on; not part of the save | - | confirmed |
| cartridge SRAM | 7400 | 1 | current episode | Episode the saved game is in, counted from 0 (0 = episode 1, shown as 1話 next to Continue on the title menu). 0..12 (13 episodes) | u8 | likely |
| cartridge SRAM | 7401 | 1 | state flags | Bit flags. Bit 1 set blocks Continue when also set in memory; bit 0 tested at 2000:eba9. Start point copy had 03, the player save 02 | bitflags | likely |
| cartridge SRAM | 7402 | 2 | map number | Map/area the start point is on (0x10 here). Continue is offered only when this is above 12; map numbers 0xFB and up are special areas | u16le | likely |
| cartridge SRAM | 7404 | 2 | player X | Leader X position in pixels at the start point (160) | u16le | likely |
| cartridge SRAM | 7406 | 2 | player Y | Leader Y position in pixels at the start point (64) | u16le | likely |
| cartridge SRAM | 7408 | 1 | movement flags | Movement/direction bit flags used while walking | bitflags | guessed |
| cartridge SRAM | 7409 | 2 | unknown | Always 0 in all saves seen | - | guessed |
| cartridge SRAM | 740b | 1 | leader facing | Direction the leader faces (1 after a warp) | u8 | likely |
| cartridge SRAM | 740c | 2 | unknown | 00 03 in all saves seen | - | guessed |
| cartridge SRAM | 740e | 10 | unknown text-like bytes | Ten spaces (0x20) in all saves seen; maybe a name buffer | - | guessed |
| cartridge SRAM | 7418 | 10 | unknown flags | Ten bytes of 01 in all saves seen | - | guessed |
| cartridge SRAM | 7422 | 4 | party facing | Facing direction of each of the 4 walking party members | u8 x4 | likely |
| cartridge SRAM | 7426 | 16 | party positions | X,Y position of each of the 4 walking party members (4 pairs of 16-bit X then Y) | u16le x8 | likely |
| cartridge SRAM | 7436 | 1 | unknown | 0 | - | guessed |
| cartridge SRAM | 7437 | 4 | camera position | Two 16-bit values copied to the screen scroll position on load | u16le x2 | likely |
| cartridge SRAM | 743b | 1 | warp pending flag | Bit 0 set when the game has just placed the party by a map warp; cleared in the player save | bitflags | likely |
| cartridge SRAM | 743c | 5 | unknown | 0 in all saves seen | - | guessed |
| cartridge SRAM | 7441 | 1 | episodes cleared | Number of episodes cleared, counts up to 13; picks an entry of a 13-entry table | u8 | likely |
| cartridge SRAM | 7442 | 1 | unknown | 01 in all saves seen | - | guessed |
| cartridge SRAM | 7443 | 8 | section signature | Fixed text 99/12/21 closing the header section; the game checks it on load | ascii | confirmed |
| cartridge SRAM | 744b | 2 | header checksum | 16-bit sum of the 75 bytes 7400-744a | u16le | confirmed |
| cartridge SRAM | 744d | 4 | mecha stat bonuses | Four bonus levels added into the mecha stat formulas (attack, defense, speed, special); 01 01 01 03 | u8 x4 | likely |
| cartridge SRAM | 7451 | 2 | unknown 16-bit value | 0x0050 (80); maybe money | u16le | guessed |
| cartridge SRAM | 7453 | 2 | unknown 16-bit value | 0x03E8 (1000); maybe money | u16le | guessed |
| cartridge SRAM | 7455 | 1 | item count | Number of entries in the list that follows | u8 | likely |
| cartridge SRAM | 7456 | 32 | item list | Item entries (all 0 here) | - | guessed |
| cartridge SRAM | 7476 | 1 | win counter A | Counter capped at 99, raised by a script command (one of two outcomes) | u8 | likely |
| cartridge SRAM | 7477 | 1 | win counter B | Counter capped at 99, raised by the same command for the other outcome | u8 | likely |
| cartridge SRAM | 7478 | 3 | unknown | 00 01 00 in all saves seen | - | guessed |
| cartridge SRAM | 747b | 8 | section signature | Fixed text 99/12/21 | ascii | confirmed |
| cartridge SRAM | 7483 | 2 | section 2 checksum | 16-bit sum of the 54 bytes 744d-7482 | u16le | confirmed |
| cartridge SRAM | 7485 | 1 | parts count | Number of mecha parts owned (1 here); up to 128 | u8 | confirmed |
| cartridge SRAM | 7486 | 1024 | parts list | 128 entries of 8 bytes: bytes 0-1 part number (bit 7 of byte 0 = fitted), byte 2 = slot (bits 0-2), fitted-to mecha (bits 6-7), byte 3-7 = five stat values | 8-byte records | likely |
| cartridge SRAM | 7886 | 1 | selected mecha | Which of the three mechas is in use (0-2) | u8 | confirmed |
| cartridge SRAM | 7887 | 1 | unknown | 08 in all saves seen; written next to the selection | u8 | guessed |
| cartridge SRAM | 7888 | 2 | selected mecha record pointer | Memory address of the record of the mecha in use (1F8A, 1FE3 or 203C) | u16le | confirmed |
| cartridge SRAM | 788a | 89 | mecha 1 record | First mecha: stats (small 16-bit values: 04 per stat, HP 50 at +0x10, max HP 50 at +0x14) and its name in game text codes at +0x54 (ダイドコロン) | record | likely |
| cartridge SRAM | 78e3 | 89 | mecha 2 record | Second mecha, same layout | record | likely |
| cartridge SRAM | 793c | 89 | mecha 3 record | Third mecha, same layout | record | likely |
| cartridge SRAM | 7995 | 15 | unknown | 00 .. 01 at 799b; 0 otherwise | - | guessed |
| cartridge SRAM | 79a4 | 8 | section signature | Fixed text 99/12/21 | ascii | confirmed |
| cartridge SRAM | 79ac | 2 | section 3 checksum | 16-bit sum of the 1319 bytes 7485-79ab | u16le | confirmed |
| cartridge SRAM | 79ae | 82 | unused | Always 0 | - | confirmed |
| cartridge SRAM | 7a00 | 1454 | start point copy | Second copy with the same layout as 7400-79AD. Written in full when an episode starts (the start point); the player save writes its header from this copy, so Continue always returns to the start point | same as 7400 | confirmed |
| cartridge SRAM | 7fae | 82 | unused | Always 0 | - | confirmed |
| built-in EEPROM | 0000 | 128 | not used | The game does not store anything in the console memory (only the console owner data is there) | - | confirmed |

## Saved fields (24)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x01c00 | 1 | cur_episode | code 2000:4937,2000:ca71; diff a test save | 2000:4937,2000:ca85,2000:caa3,2000:dfd9 (load) |
| 0x01c01 | 1 | save_state_flags | code 2000:dee8,2000:eba9,2000:de7f; diff test saves | script (generic set) |
| 0x01c02 | 2 | cur_map | code 2000:3495,2000:deff,2000:4a97 | 2000:3495 (warp, from script operand) |
| 0x01c04 | 2 | player_x | code 2000:34a2,2000:43b2 | 2000:34a2 (warp tile X<<cl),2000:43b2 (from 01c26) |
| 0x01c06 | 2 | player_y | code 2000:34ac,2000:43ac | 2000:34ac,2000:43ac (from 01c28) |
| 0x01c08 | 1 | move_flags | code 2000:2e6a | 2000:2e6a |
| 0x01c0b | 1 | leader_facing | code 2000:34b0 | 2000:34b0,2000:34e6 |
| 0x01c22 | 4 | party_facing | code 2000:4b9f | 2000:4b9f-4ba8,2000:34b5 |
| 0x01c26 | 16 | party_xy | code 2000:4b81 | 2000:4b81-4b99 (from player_x/y) |
| 0x01c37 | 4 | camera_xy | code 2000:4bac | - |
| 0x01c3b | 1 | warp_flag | code 2000:34bf | 2000:34bf,2000:34ee |
| 0x01c41 | 1 | episodes_cleared | code 2000:4947 | 2000:494e |
| 0x01c43 | 8 | sig_a | code 2000:df83 | 2000:df83 (ROM 2000:de28) |
| 0x01c4b | 2 | sum_a | code 2000:de46 | 2000:de57,2000:dede |
| 0x01c4d | 4 | mecha_bonus | code 2000:c20d,c301,c320,c33f | - |
| 0x01c55 | 1 | item_count | code 2000:d153 | 2000:d2ae,2000:d2fb |
| 0x01c76 | 2 | outcome_counters | code 2000:4ac4 | 2000:4ad6,2000:4aec |
| 0x01c83 | 2 | sum_b | code 2000:df24 | 2000:df35 |
| 0x01c85 | 1 | parts_count | code 2000:cea6 | 2000:cea6,2000:cfc1 |
| 0x01c86 | 1024 | parts_list | code 2000:ce98 | 2000:ce98 (from 0010:0605 new-parts buffer),2000:aca5,2000:b3fe |
| 0x01f86 | 1 | sel_mecha | diff test saves; code 2000:c6ae | 2000:c6ae |
| 0x01f88 | 2 | sel_mecha_ptr | diff test saves; code 2000:c6b4 | 2000:c6b4,2000:cf52,2000:e072 |
| 0x01f8a | 267 | mecha_records | code 2000:e072-e08a | 2000:c1fb (stat rebuild),2000:ad06 |
| 0x021ac | 2 | sum_c | code 2000:df59 | 2000:df6a |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 2000:de30 | save_header_section | SRAM 7400/7a00+0..4c |
| 2000:df19 | save_section2 | SRAM +4d..84 |
| 2000:df4e | save_section3 | SRAM +85..5ad |
| 2000:df83 | put_signature | RAM sig_a/sig_b/sig_c |
| 2000:dee3 | continue_check | script jump |
| 2000:dfac | load_header_section | RAM 01c00-01c4c |
| 2000:dfed | load_section2 | RAM 01c4d-01c84 |
| 2000:e02e | load_section3 | RAM 01c85-021ad,  rebuilds 3 mecha stats |
| 2000:e092 | restore_start_point_header | RAM 01c00, 01c02-01c3a |
| 2000:e0be | invalidate_saves | SRAM 744c, 7484, 79ad, 7a4c, 7a84, 7fad (+1 to checksum high bytes) |
| 2000:e0de | check_section | flags |
| 2000:3495 | map_warp | cur_map, player_x, player_y, leader_facing, party_facing, warp_flag |
| 2000:4b7e | party_to_leader | party_xy, party_facing |
| 2000:4937 | episode_clear | cur_episode, episodes_cleared |
| 2000:ca6d | episode_select | cur_episode |
| 2000:ce81 | add_parts | parts_list, parts_count |
| 2000:c6ae | select_mecha | sel_mecha, sel_mecha_ptr |

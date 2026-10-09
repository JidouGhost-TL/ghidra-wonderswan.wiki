# Fishing Freaks: Bass Rise for WonderSwan: save map

Part of [Fishing Freaks: Bass Rise for WonderSwan](Fishing-Freaks-Bass-Rise-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (33 fields, 12 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| SRAM | 0000 | 0x4e5c | work memory | Game working memory kept in the cartridge RAM (screen, sprite, menu and play state). Not part of the save record. Wiped to zero at power-on when no valid save is found. | - | confirmed |
| SRAM | 4e5c | 0x8 | magic | Save signature text BASSSAVE. Checked at power-on. | ascii | confirmed |
| SRAM | 4e64 | 0x1 | copy A status | 1 = valid save. 0 = erased. 2 = written in a special case; a copy with 2 is never loaded and fails its own check value. | u8 | confirmed |
| SRAM | 4e65 | 0xa | player name | Name typed at New Game, up to 5 full-width characters, 2 bytes each. Unused positions hold the blank mark (81 51). | sjis | confirmed |
| SRAM | 4e6f | 0x1 | name end marker | 11th byte of the name area: room for the end mark 0E, which is written right after the last character (for a shorter name it lands inside the 10 bytes above; a test save has it at 4e69). | u8 | confirmed |
| SRAM | 4e70 | 0x1 | unknown (box setting) | Set to 3 at New Game. | u8 | guessed |
| SRAM | 4e71 | 0x30 | tackle box slots, item | One byte per tackle box slot: which item (lure) is in it; FF = empty slot. | u8[48] | likely |
| SRAM | 4ea1 | 0x30 | tackle box slots, second byte | Parallel per-slot byte for the same 48 slots (probably colour/variant); FF = empty. | u8[48] | likely |
| SRAM | 4ed1 | 0x10 | 16-entry table | 16 small values, 0F means none. New Game values: 0B 09 08 08 09 0D 0B 09 0D 09 0D 0F 0F 0F 0F 0F. Meaning not identified. | u8[16] | guessed |
| SRAM | 4ee1 | 0x4 | unknown | Set to 1 each at New Game. | u8[4] | guessed |
| SRAM | 4ee5 | 0x5 | unknown play values | Read by fishing play code; zero in the natural save. | u8[5] | guessed |
| SRAM | 4eea | 0x2 | tackle box cursor | Box screen mode and selected slot (left over from the last box screen). | u8,u8 | likely |
| SRAM | 4eec | 0x1 | tackle box count | Number of filled slots plus one (1 at New Game, 2 after one lure was placed). | u8 | likely |
| SRAM | 4eed | 0x4 | unknown | Zero in the natural save. | - | guessed |
| SRAM | 4ef1 | 0x1 | mode flags | Game mode/rule bits; decides whether catch records are ranked by the first or second size value. | bitflags | likely |
| SRAM | 4ef2 | 0x2 | unknown progress values | Zero at New Game. | u8,u8 | guessed |
| SRAM | 4ef4 | 0x1 | tournament in progress | 1 when saved between days of a multi-day contest (save after each of the first 2 days), 0 after the final results. | u8 | likely |
| SRAM | 4ef5 | 0x1 | unknown | Set to 1 at New Game. | u8 | guessed |
| SRAM | 4ef6 | 0x8 | play counters | Assorted play values cleared at New Game (4ef7 = 06 and 4ef9 = 01 in the natural save). | u8[8] | guessed |
| SRAM | 4efe | 0x3 | unknown |  | - | guessed |
| SRAM | 4f01 | 0x1 | record counter | Incremented when a catch qualifies for a record list. | u8 | likely |
| SRAM | 4f02 | 0xd | unknown | Includes value 0E at 4f04 (New Game value). | - | guessed |
| SRAM | 4f0f | 0x2 | starting value 700 | Word set to 700 at New Game; meaning not identified (money/points?). | u16le | guessed |
| SRAM | 4f11 | 0x47 | unknown | Mostly zero in the natural save. | - | guessed |
| SRAM | 4f58 | 0x4 | animation state | Sprite animation timer left over from the screen shown when saving. No game meaning. | u8[4] | confirmed |
| SRAM | 4f5c | 0xf0 | catch records list | 20 records of 12 bytes, kept sorted best first. Record: +0 kind, +1 byte, +2 size value 1 (u16), +4 size value 2 (u16), +6..+11 more data including a packed date/time. Empty (all zero) in the natural save. | 12-byte records | likely |
| SRAM | 504c | 0x3c | best catches list | 5 records of the same 12-byte form, sorted best first. Empty in the natural save. | 12-byte records | likely |
| SRAM | 5088 | 0x1 | copy A check value | XOR of the status byte and all 587 data bytes of copy A (4e64..5087). | xor8 | confirmed |
| SRAM | 5089 | 0x1 | copy B status | Same as copy A status. | u8 | confirmed |
| SRAM | 508a | 0x223 | copy B data | Exact copy of copy A data (4e65..5087), same layout shifted by 0x225. | as copy A | confirmed |
| SRAM | 52ad | 0x1 | copy B check value | XOR over copy B, same rule as copy A. | xor8 | confirmed |
| SRAM | 52ae | 0x2d52 | work memory | More working memory; not part of the save record. | - | confirmed |
| built-in EEPROM | 0000 | 0x80 | not used | Console owner data only; the game does not write it. | - | confirmed |

## Saved fields (7)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x14e5c | 8 | save_magic | code 4000:edb5 writes, 4000:ed67 compares (boot read pc 4000:ed88) | 4000:edb5 |
| 0x14e64 | 1 | save_status_A | code 4000:edb5/4000:ed50; boot read 4000:ed92 | 4000:edb5,4000:ed50 |
| 0x14e65 | 0x223 | save_copy_A | code 4000:efcf; diff test saves | 4000:efcf |
| 0x15088 | 1 | save_xor_A | code 4000:efcf; recomputed test save: A8 | 4000:efcf |
| 0x15089 | 1 | save_status_B | code 4000:edb5; boot read 4000:ed99 | 4000:edb5,4000:ed50 |
| 0x1508a | 0x223 | save_copy_B | code 4000:efcf; a test save identical to A | 4000:efcf |
| 0x152ad | 1 | save_xor_B | code 4000:efcf; recomputed test save: A8 | 4000:efcf |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| 4000:edb5 | save_game | save_magic, save_status_A, save_status_B (+ all via efcf) |
| 4000:efcf | write_save_copies | save_copy_A, save_copy_B, save_xor_A, save_xor_B |
| 4000:ed67 | save_present | - |
| 4000:eeb8 | check_save_copies | - |
| 4000:ee08 | load_game | player_name..best_catches via ef43 |
| 4000:ef43 | unpack_save_copy | player_name, tackle_box_block, play_state_block, catch_records, best_catches |
| 4000:ed50 | erase_save_and_new_game | save_status_A, save_status_B=0 |
| 4000:d458 | new_game_init | play_state_block, player_name(0E) |
| 4000:93da | init_tackle_box | tackle_box_block |
| 4000:cd86 | name_entry | player_name |
| 4000:939b | box_remove_item | box_slot_item, box_slot_second, box_count |
| f000:e145 | insert_catch_record | catch_records, best_catches |
| 4000:b08e | judge_catch | record_counter |
| 4000:0000 reset | power_on | whole SRAM 0000-7ffd wiped |

# Alchemist Marie & Elie: Futari no Atelier: save map

Part of [Alchemist Marie & Elie: Futari no Atelier](Alchemist-Marie-and-Elie-Futari-no-Atelier#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (49 fields, 26 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x100 | unused head | Not used by the game; stays zero | - | confirmed |
| cartridge SRAM | 0x0100 | 0x1cf8 | slots copy A | Three game slots, 0x9A8 bytes each: slot n (n=0..2, shown as Data 1-3) at 0x0100 + n*0x9A8. The rows below give the record layout using slot 1 copy A (0x0100); the same layout applies at every slot and copy | struct[3] | confirmed |
| cartridge SRAM | 0x1df8 | 0x1cf8 | slots copy B | Second identical copy of the three slots (slot n at 0x1DF8 + n*0x9A8); used to repair copy A if its check fails | struct[3] | confirmed |
| cartridge SRAM | 0x3af0 | 0x1cf8 | slots copy C | Third identical copy of the three slots (slot n at 0x3AF0 + n*0x9A8) | struct[3] | confirmed |
| cartridge SRAM | 0x0100 | 0x2 | slot magic | "ME" marks a used slot; anything else = empty slot | ascii | confirmed |
| cartridge SRAM | 0x0102 | 0x8c | slot table 648 | Table set up from a ROM template at new game (copy of work RAM 0x0648-0x06D3); identical to the template in both saves, meaning not identified | bytes | guessed |
| cartridge SRAM | 0x018e | 0x258 | slot characters | 20 character records of 30 bytes (copy of work RAM 0x03F0). Record 0 = Marie, 1 = Elie, the rest the other characters | struct[20] | likely |
| cartridge SRAM | 0x018e | 0x4 | char hp | Current and maximum HP (u16 each); Marie 119/119 | u16le x2 | likely |
| cartridge SRAM | 0x0192 | 0x4 | char mp | Current and maximum MP (u16 each); Marie 179/179 (the synthesis screen shows "/179 MP") | u16le x2 | confirmed |
| cartridge SRAM | 0x0196 | 0x10 | char stats | Other character values (experience-like word at +8, level/attribute bytes); not split | bytes | guessed |
| cartridge SRAM | 0x01a6 | 0x2 | char equipment | Two equipment ids (weapon/armour, guessed) | u8 x2 | guessed |
| cartridge SRAM | 0x01a8 | 0x4 | char carried items | Up to 4 carried item ids (index into the item table), sorted, 0xFF = empty slot. Marie: before = 6B,18 (spinach, Flam); after equipping Kanone rock = 6B,00,18 | u8[4] | confirmed |
| cartridge SRAM | 0x03e6 | 0x5c | slot block 394 | Copy of work RAM 0x0394-0x03EF; all zero in this save | bytes | guessed |
| cartridge SRAM | 0x0442 | 0x24 | slot block 6d4 | Copy of work RAM 0x06D4-0x06F7, cleared at new game; all zero in this save | bytes | guessed |
| cartridge SRAM | 0x0466 | 0x4 | slot money | Money (silver coins). Shown on the slot screen; changed only through a routine that clamps it to 0..99999. 5000 at new game | u32le | confirmed |
| cartridge SRAM | 0x046a | 0x4 | slot block 70c | Rest of the money block; zero | bytes | guessed |
| cartridge SRAM | 0x046e | 0x2 | slot value 710 | Word set to 8128 (0x1FC0) at new game; meaning not identified | u16le | guessed |
| cartridge SRAM | 0x0470 | 0xc | slot block 712 | Rest of the block up to the accepted-request list; zero | bytes | guessed |
| cartridge SRAM | 0x047c | 0x20 | slot accepted requests | Accepted requests: 4 entries of 8 bytes (work RAM 0x071E); an entry with byte +2 = 0 is empty. Their number is the request count on the slot screen | struct[4] | confirmed |
| cartridge SRAM | 0x049c | 0x54 | slot block 73e | Copy of work RAM 0x073E-0x0791, set from a ROM template at new game; 15 bytes differ from the template after the intro (progress counters, guessed) | bytes | guessed |
| cartridge SRAM | 0x04f0 | 0x4b0 | slot items | Item table: 200 items x 6 bytes (work RAM 0x0792), indexed by item id. +0 knowledge flags (1/2/3), +1 count held, +2..+5 four property codes (0xFF = none) | struct[200] | likely |
| cartridge SRAM | 0x09a0 | 0x28 | slot list c42 | List of 5 eight-byte records built by the game (work RAM 0x0C42); byte +2 is a place/type code (0x34 here); job/request offers guessed | struct[5] | guessed |
| cartridge SRAM | 0x09c8 | 0x20 | slot list c6a | List of 4 eight-byte records built by the game (work RAM 0x0C6A); byte +2 = 0x15 here | struct[4] | guessed |
| cartridge SRAM | 0x09e8 | 0x2 | slot mode flags | Game mode bit flags (work RAM 0x031A); bit 3 = slot screen is in save mode (set when saving, so saved as 0x0008), bit 10 set/cleared from a setting | bitflags16 | likely |
| cartridge SRAM | 0x09ea | 0x64 | slot event flags | 800 story/event flags: flag n = bit (n mod 8) of byte n/8. New game sets flags 16, 62, 66; flag 100 set during the opening | bitflags[800] | confirmed |
| cartridge SRAM | 0x0a4e | 0x40 | slot nibble table | 64-byte table of packed 4-bit values (work RAM 0x026A); meaning not identified | nibbles | guessed |
| cartridge SRAM | 0x0a8e | 0x10 | slot block 2aa | Work RAM 0x02AA-0x02B9; first dword is updated from money minus its old value (a money-change tally, guessed) | u32le+bytes | guessed |
| cartridge SRAM | 0x0a9e | 0x2 | slot days left | Days left in the game; counts down by 1 per day from 1079 at new game. The date (year, month, day) is not stored: it is recomputed from 1079 minus this value | u16le | confirmed |
| cartridge SRAM | 0x0aa0 | 0x2 | slot bitmask 35e | Bit mask (work RAM 0x035E), 0x002F at new game; bits added by the game from a ROM table (unlocked places, guessed) | bitflags16 | guessed |
| cartridge SRAM | 0x0aa2 | 0x2 | slot request count | Number of accepted requests, computed while saving; shown on the slot screen as the request count | u16le | confirmed |
| cartridge SRAM | 0x0aa4 | 0x2 | slot flag 32e | Word set to 0 or 1 by several game routines (work RAM 0x032E); meaning not identified | u16le | guessed |
| cartridge SRAM | 0x0aa6 | 0x1 | slot checksum | 8-bit sum of record bytes 0x000-0x9A5 | u8 | confirmed |
| cartridge SRAM | 0x0aa7 | 0x1 | slot end marker | Constant 0x63 written after the checksum; not checked | u8 | confirmed |
| cartridge SRAM | 0x0aa8 | 0x9a8 | slot2 copy A | Slot 2 (Data 2), same layout; empty in the verified save, filled by the extra save a test save | struct | confirmed |
| cartridge SRAM | 0x1450 | 0x9a8 | slot3 copy A | Slot 3 (Data 3), same layout; empty | struct | confirmed |
| cartridge SRAM | 0x57e8 | 0x2 | last slot | Number of the slot last saved or loaded (0-2); the slot cursor starts there | u16le | confirmed |
| cartridge SRAM | 0x57ea | 0x316 | unused gap | Not used; zero | - | likely |
| cartridge SRAM | 0x5b00 | 0x406 | global copy A | Shared record not tied to a slot (copy of work RAM 0xCA00, 0x406 bytes): unlocked extras and the item album collected across all games. Written at events, not by the slot save | struct | confirmed |
| cartridge SRAM | 0x5b00 | 0x2 | global magic | "ME" | ascii | confirmed |
| cartridge SRAM | 0x5b02 | 0xa | global extras flags | 10 unlock bytes (1 = unlocked); the title menu shows the extras item when any of bytes 0x02-0x08 is set | u8[10] | likely |
| cartridge SRAM | 0x5b0c | 0x10 | global event seen | Second set of unlock bytes (1 = seen); byte 0x0C is set during the opening | u8[16] | likely |
| cartridge SRAM | 0x5b1c | 0xc8 | global album knowledge | Per item (200): highest knowledge value ever reached (max of item table +0) | u8[200] | confirmed |
| cartridge SRAM | 0x5be4 | 0x320 | global album properties | Per item (200) four property codes ever seen (from item table +2..+5); 0xFF = none | u8[200][4] | confirmed |
| cartridge SRAM | 0x5f04 | 0x1 | global checksum | 8-bit sum of global bytes 0x000-0x403 | u8 | confirmed |
| cartridge SRAM | 0x5f05 | 0x1 | global end marker | Constant 0x63 | u8 | confirmed |
| cartridge SRAM | 0x5f06 | 0x406 | global copy B | Second identical copy of the global record | struct | confirmed |
| cartridge SRAM | 0x630c | 0x406 | global copy C | Third identical copy of the global record | struct | confirmed |
| cartridge SRAM | 0x6712 | 0x18ee | unused tail | Not used; zero | - | likely |
| built-in EEPROM | 0x0000 | 0x800 | internal eeprom | Console internal EEPROM: not touched by the game (owner name/settings of the console only) | - | confirmed |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x15b00-16711 | 3090 | sram_5b00 | code c000:a069 writes (via e000:1467), c000:a0b0 reads; recomputed sum8 0x404; earlier row kept, refined | c000:a069 |
| 0x10100-11cf7 | 0x1cf8 | sram_slots_A | code c000:9ffc; diff test saves; recomputed sum8 | c000:9ffc |
| 0x11df8-139ef | 0x1cf8 | sram_slots_B | code c000:9ffc | c000:9ffc |
| 0x13af0-156e7 | 0x1cf8 | sram_slots_C | code c000:9ffc | c000:9ffc |
| 0x157e8 | 2 | sram_last_slot | code c000:9be3; diff test save: 0 test save: 1 | c000:9b22,c000:9bb0 |

## Game code that changes saved values (20)

| Address | Name | Updates |
|---|---|---|
| e000:1467 | far_copy_words | sram_5b00, sram_slots_A, sram_slots_B, sram_slots_C, sram_last_slot |
| e000:1449 - | copy_words_ds_to_es | save_buffer,  game RAM blocks |
| e000:14b8 - | sum8 | - |
| e000:14a0 - | read_byte_far | - |
| c000:97ba - | pack_slot_record | save_buffer |
| c000:992d - | write_sum8_and_marker | save_buffer[len], [len+1]=0x63 |
| c000:9960 - | check_record | - |
| c000:9ffc - | write_slot_3_copies | sram_slots_A, sram_slots_B, sram_slots_C |
| c000:9b22 - | save_slot | sram slots,  sram_last_slot |
| c000:99d9 - | scan_slots | slot summary table c9a8,  [0x348] valid mask |
| c000:9bb0 - | load_slot | game RAM blocks,  sram_last_slot,  all 3 copies |
| c000:9677 - | draw_slot_entry | - |
| c000:52e3 - | list_entries | f534 list,  returns count |
| c000:31a6 - | add_money | money |
| b000:e835 - | advance_day | days_left,  date_dmy |
| c000:311c - | set_event_flag | event_flags |
| c000:317c - | clear_event_flag | event_flags |
| c000:01d6 - | new_game_init | table_648, characters, item_table, block_73e, money, days_left, event_flags, ... |
| c000:a069 - | write_global_3_copies | sram_5b00 |
| c000:9d61 - | update_global_record | global_record |

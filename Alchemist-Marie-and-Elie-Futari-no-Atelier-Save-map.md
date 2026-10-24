# Alchemist Marie & Elie: Futari no Atelier: save map

Part of [Alchemist Marie & Elie: Futari no Atelier](Alchemist-Marie-and-Elie-Futari-no-Atelier#save-data); all games: [Home](Home), [Save data](Save-Data).

Mapped saved fields, with their CPU addresses or save-memory offsets where recorded, their sizes in bytes, names and meanings. A working address can be in internal RAM or in the cartridge's SRAM window; it is separate from the save-file offset. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/alchemist-marie-and-elie-futari-no-atelier/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/alchemist-marie-and-elie-futari-no-atelier/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.
**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/alchemist-marie-and-elie-futari-no-atelier/alchemist-marie-and-elie-futari-no-atelier.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.


**Prepared calendar setting:** On a prepared copy of the first save slot, setting the days-left value to 720 in all three saved copies and updating their checksums made the slot list show year 1, month 1, day 30. Leaving the checksums unchanged made the save unavailable.
This checks one prepared value on the slot-list screen. It does not test ordinary day-by-day progression, the ends of the date range, or every slot. The edited save is not included.

## Save layout (50 fields, 25 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x100 | unused head | Not used by the game; stays zero | - | confirmed |
| cartridge SRAM | 0x0100 | 0x1cf8 | slots copy A | Three game slots, 0x9A8 bytes each: slot n (0-2, shown as Data 1-3) at 0x0100 + n*0x9A8. Sub-rows give the record layout at copy A of slot 1; it repeats for every slot and copy | struct[3] | confirmed |
| cartridge SRAM | 0x1df8 | 0x1cf8 | slots copy B | Second identical copy of the three slots (slot n at 0x1DF8 + n*0x9A8); first fallback when copy A fails its check | struct[3] | confirmed |
| cartridge SRAM | 0x3af0 | 0x1cf8 | slots copy C | Third identical copy of the three slots (slot n at 0x3AF0 + n*0x9A8); second fallback | struct[3] | confirmed |
| cartridge SRAM | 0x0100 | 0x2 | slot magic | "ME" marks a used slot; anything else = empty slot | ascii | confirmed |
| cartridge SRAM | 0x0102 | 0x8c | slot table 648 | Table copied from a ROM template at new game (work RAM 0x0648-0x06D3); identical in every save, purpose unknown | bytes | guessed |
| cartridge SRAM | 0x018e | 0x258 | slot characters | 20 character records of 30 bytes (work RAM 0x03F0). Record 0 = Marie, 1 = Elie | struct[20] | likely |
| cartridge SRAM | 0x018e | 0x4 | char hp max | Current HP then maximum HP (Marie 119/119) | u16le x2 | likely |
| cartridge SRAM | 0x0192 | 0x4 | char mp max | Current MP then maximum MP (Marie 179/179, matches the synthesis screen MP value) | u16le x2 | confirmed |
| cartridge SRAM | 0x0196 | 0x2 | char exp | Experience-like counter (Marie 1368) | u16le | likely |
| cartridge SRAM | 0x0198 | 0x18 | char stats | Attributes and unknown character values (18 bytes after exp); not split | bytes | guessed |
| cartridge SRAM | 0x01a8 | 0x4 | char carried items | Up to 4 carried item ids (index into the item table), 0xFF = empty slot. Giving Marie item 0x00 changed bytes +0x1B/+0x1C from 18,FF to 00,18 | u8[4] | confirmed |
| cartridge SRAM | 0x03e6 | 0x5c | slot block 394 | Copy of work RAM 0x0394-0x03EF; all zero | bytes | guessed |
| cartridge SRAM | 0x0442 | 0x24 | slot block 6d4 | Copy of work RAM 0x06D4-0x06F7, cleared at new game; all zero | bytes | guessed |
| cartridge SRAM | 0x0466 | 0x4 | slot money | Money (silver coins), 0..99999; 5000 at new game. Only changed through a routine that clamps it | u32le | confirmed |
| cartridge SRAM | 0x046a | 0x4 | slot block 70c | Rest of the money block; zero | bytes | guessed |
| cartridge SRAM | 0x046e | 0x2 | slot value 710 | Word set to 8128 (0x1FC0) at new game; purpose unknown | u16le | guessed |
| cartridge SRAM | 0x0470 | 0xc | slot block 712 | Zero padding up to the accepted-request list | bytes | guessed |
| cartridge SRAM | 0x047c | 0x20 | slot accepted requests | Accepted requests: 4 entries of 8 bytes (work RAM 0x071E); an entry with type byte +2 = 0 is empty. Entry: +0 id, +2 type (0x34/0x15 by origin), +4 day counter counted down per day while in (-30, 200), +6 unknown | struct[4] | confirmed |
| cartridge SRAM | 0x049c | 0x54 | slot block 73e | Copy of work RAM 0x073E-0x0791, set from a ROM template at new game; 15 bytes differ after the intro (progress counters, guessed) | bytes | guessed |
| cartridge SRAM | 0x04f0 | 0x4b0 | slot items | Item table: 200 items x 6 bytes (work RAM 0x0792), indexed by item id. +0 knowledge flags 0-3, +1 count held, +2..+5 four property codes (0xFF = none) | struct[200] | likely |
| cartridge SRAM | 0x09a0 | 0x28 | slot offers a | Offer list A: 5 entries of 8 bytes built by the game with random values (work RAM 0x0C42); +2 type tag 0x34, +4 day counter, +6 unknown | struct[5] | likely |
| cartridge SRAM | 0x09c8 | 0x20 | slot offers b | Offer list B: 4 entries of 8 bytes (work RAM 0x0C6A); +2 type tag 0x15 | struct[4] | likely |
| cartridge SRAM | 0x09e8 | 0x2 | slot mode flags | Game mode bit flags (work RAM 0x031A): bit 3 = slot screen in save mode (set while saving), bit 10 = extras menu available (recomputed from unlocks at boot) | bitflags16 | likely |
| cartridge SRAM | 0x09ea | 0x64 | slot event flags | 800 story/event flags: flag n = bit (n mod 8) of byte n/8. New game sets flags 16, 62, 66; flag 100 set during the opening | bitflags[800] | confirmed |
| cartridge SRAM | 0x0a4e | 0x40 | slot table 26a | 64-byte table at work RAM 0x026A (packed values; bytes 16-17 are 03 01, rest 0). Its tail overlaps daily byte counters used around RAM 0x28B | bytes | likely |
| cartridge SRAM | 0x0a8e | 0x4 | slot money snapshot | Money minus its previous snapshot (period earnings); zero here | u32le | likely |
| cartridge SRAM | 0x0a92 | 0xc | slot block 2ae | Rest of the 0x02AA block; zero | bytes | guessed |
| cartridge SRAM | 0x0a9e | 0x2 | slot days left | Days left; counts down 1 per day from 1079 at new game. The calendar date is NOT stored: it is recomputed from 1079 minus this value (year = elapsed/360, month = (elapsed/30+1)%12, day = elapsed%30, all +1 shown) | u16le | confirmed |
| cartridge SRAM | 0x0aa0 | 0x2 | slot bitmask 35e | Bit flags (work RAM 0x035E), 0x002F at new game; further bits ORed from a ROM table | bitflags16 | guessed |
| cartridge SRAM | 0x0aa2 | 0x2 | slot request count | Number of accepted (non-empty) requests, computed while saving; shown on the slot screen | u16le | confirmed |
| cartridge SRAM | 0x0aa4 | 0x2 | slot flag 32e | Word set to 0 or 1 by several routines (work RAM 0x032E); purpose unknown | u16le | guessed |
| cartridge SRAM | 0x0aa6 | 0x1 | slot checksum | 8-bit wrapping sum of record bytes 0x000-0x9A5 | u8 | confirmed |
| cartridge SRAM | 0x0aa7 | 0x1 | slot end marker | Constant 0x63 written after the checksum; never checked | u8 | confirmed |
| cartridge SRAM | 0x0aa8 | 0x9a8 | slot2 copy A | Slot 2 (Data 2), same layout; empty in the verified save, used by the second save | struct | confirmed |
| cartridge SRAM | 0x1450 | 0x9a8 | slot3 copy A | Slot 3 (Data 3), same layout; empty | struct | confirmed |
| cartridge SRAM | 0x57e8 | 0x2 | last slot | Number of the slot last saved or loaded (0-2); the slot cursor starts there | u16le | confirmed |
| cartridge SRAM | 0x57ea | 0x316 | unused gap | Not used; zero | - | likely |
| cartridge SRAM | 0x5b00 | 0x406 | global copy A | Shared record not tied to a slot (live copy at work RAM 0xCA00): extras unlocks and the item album collected across all games. Written at events, not by the slot save | struct | confirmed |
| cartridge SRAM | 0x5b00 | 0x2 | global magic | "ME" | ascii | confirmed |
| cartridge SRAM | 0x5b02 | 0xa | global extras flags | 10 unlock bytes (1 = unlocked); the title menu gains its extras item when any of bytes +0x02-+0x08 is set | u8[10] | likely |
| cartridge SRAM | 0x5b0c | 0x10 | global event seen | "Seen" bytes (1 = seen); byte +0x0C is set during the opening | u8[16] | likely |
| cartridge SRAM | 0x5b1c | 0xc8 | global album knowledge | Per item (200): highest knowledge value ever reached | u8[200] | confirmed |
| cartridge SRAM | 0x5be4 | 0x320 | global album properties | Per item (200): four ever-seen property codes; 0xFF = none | u8[200][4] | confirmed |
| cartridge SRAM | 0x5f04 | 0x1 | global checksum | 8-bit wrapping sum of global bytes 0x000-0x403 | u8 | confirmed |
| cartridge SRAM | 0x5f05 | 0x1 | global end marker | Constant 0x63 | never checked | c000:9959 |
| cartridge SRAM | 0x5f06 | 0x406 | global copy B | Second identical copy of the global record | struct | confirmed |
| cartridge SRAM | 0x630c | 0x406 | global copy C | Third identical copy of the global record | struct | confirmed |
| cartridge SRAM | 0x6712 | 0x18ee | unused tail | Not used; zero | - | likely |
| built-in EEPROM | 0x0000 | 0x800 | internal eeprom | Console internal EEPROM: untouched by the game | - | confirmed |

## Saved fields (5)

This count is the number of mapped field rows, not the number of bytes. Writers are shown as code addresses where known; otherwise a number gives the count of recorded writer routines, with zero meaning none was recorded. EEPROM offsets refer to the named save memory, not CPU addresses. CPU addresses 0x10000–0x1ffff are the cartridge SRAM window, not internal RAM.

| Location | Size | Name | Meaning | Writer routines or count |
|---|---|---|---|---|
| SRAM window 0x10100-11cf7 | 0x1cf8 | sram_slots_A | code c000:9ffc; recomputed sum8 on real saves | c000:9ffc |
| SRAM window 0x11df8-139ef | 0x1cf8 | sram_slots_B | code c000:9ffc,c000:9e3e | c000:9ffc |
| SRAM window 0x13af0-156e7 | 0x1cf8 | sram_slots_C | code c000:9ffc,c000:9e3e | c000:9ffc |
| SRAM window 0x15b00-16711 | 0x1212 | sram_globals | code c000:a069 writes, c000:a0b0 reads; recomputed sum8; kept from first pass, range extended to all copies | c000:a069 |
| SRAM window 0x157e8 | 2 | sram_last_slot | code c000:9b3c,c000:9be3; 0 then 1 across two saves; boot read | c000:9b22,c000:9bb0 |

## Game code that changes saved values (39)

| Address | Name | Updates |
|---|---|---|
| e000:1467 | far_copy_words | sram slots/globals/last_slot |
| e000:1449 | copy_words | save_buffer,  game RAM blocks |
| e000:1430 | far_memset | RAM buffers |
| e000:14b8 | sum8 | AL = byte sum |
| e000:14a0 | read_byte_far | AL = byte |
| e000:148a | read_word_far | AX = word |
| e000:0f0c | rng | AX = random |
| c000:97ba | pack_slot_record | save_buffer (0xc000) |
| c000:992d | write_sum8_and_marker | buf[len]=sum,  buf[len+1]=0x63 |
| c000:9960 | check_record | AX 0/1/2 |
| c000:9ffc | write_slot_3_copies | 3 SRAM copies of slot n |
| c000:9b22 | save_slot | SRAM slots,  last_slot |
| c000:99d9 | scan_slots | slot mask 0x348,  summary 0xc9a8 |
| c000:9bb0 | load_slot | game RAM,  last_slot,  all 3 copies |
| c000:9e3e | repair_slot | staging buffer + 3 copies |
| c000:9677 | draw_slot_entry | slot screen text |
| c000:952b | slot_menu_dispatch | save vs load submenu |
| c000:0819 | title_menu_init | title menu,  mode bit 10 |
| c000:52e3 | list_entries | list buffer 0xf534 + count |
| c000:31a6 | add_money | money 0x708 |
| b000:e835 | advance_day | days_left,  date,  request counters |
| c000:4e7a | calc_date | date 0x352-0x356,  season 0x35a |
| c000:311c | set_event_flag | event_flags 0x204 |
| c000:3144 | test_event_flag | AX 0/1 |
| c000:317c | clear_event_flag | event_flags 0x204 |
| c000:01d6 | new_game_init | all saved RAM blocks |
| c000:a069 | write_global_3_copies | 3 SRAM global copies |
| c000:a0b0 | load_global_record | RAM 0xca00 |
| c000:9d61 | update_global_record | global RAM + SRAM copies |
| c000:a248 | erase_all_saves | slot area + global area (not last_slot) |
| c000:0000 | reset_transient_state | 0x318, 0x2e6, 0x31a, ... |
| c000:408e | or_bitmask_35e | bitmask 0x35e |
| c000:bb89 | update_money_snapshot | money_snapshot 0x2aa |
| c000:47aa | write_table_26a | table_26a |
| c000:37df | fill_offer_list_A | offer_list_A 0xc42 |
| c000:3ac3 | fill_offer_list_B | offer_list_B 0xc6a |
| c000:36fe | regenerate_offers | offer lists |
| c000:b82c | post_battle_hook | global record |
| c000:30c2 | unlock_hook | global record |

# Final Fantasy: save map

Part of [Final Fantasy](Final-Fantasy#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (53 fields, 23 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x10 | signature | Text FF1_SAVE_VER_008; checked at power-on, the whole save area is wiped and re-formatted if it does not match | ascii | confirmed |
| cartridge SRAM | 0x0020 | 0x10 | cart id | Text FF1DG-SRAM_ID/01; second power-on check, same handling as the signature | ascii | confirmed |
| cartridge SRAM | 0x0030 | 0x1800 | slots | Eight save slots of 0x300 bytes, slot n (n=1..8) at 0x0030 + (n-1)*0x300. Rows below give the layout using slot 1; the same layout applies to every slot | struct[8] | confirmed |
| cartridge SRAM | 0x0030 | 2 | slot magic | Text F1 marks a used slot; 00 00 = EMPTY in the load list | ascii | confirmed |
| cartridge SRAM | 0x0032 | 2 | map pos a | Two position-like bytes (0x92,0x99 at new game; 0x91,0x9C in the natural save). Probably the world-map position of the party | u8 x2 | guessed |
| cartridge SRAM | 0x0034 | 1 | map id | 0 at new game, 0x3B in the natural save made in Cornelia town; probably the current town/dungeon map number | u8 | guessed |
| cartridge SRAM | 0x0035 | 1 | unknown 603 | Unknown (0) | u8 | guessed |
| cartridge SRAM | 0x0036 | 2 | map pos b | Two position-like bytes (0x91,0x9E at new game; 0x0C,0x09 in the natural save); probably the position inside the current map | u8 x2 | guessed |
| cartridge SRAM | 0x0038 | 1 | unknown 606 | Unknown (0) | u8 | guessed |
| cartridge SRAM | 0x0039 | 4 | vehicle pos | Two more coordinate pairs (0xCB,0x92 and 0xD6,0xE6), unchanged since new game; probably ship and airship positions | u8 x4 | guessed |
| cartridge SRAM | 0x003d | 1 | unknown 60b | Unknown (0) | u8 | guessed |
| cartridge SRAM | 0x003e | 0x20 | chest flags | 256 on/off flags, one bit per flag (flag k = byte k/8, bit k%8); a flag is set right before an item is handed out, so probably opened treasure chests | bitflags | likely |
| cartridge SRAM | 0x005e | 0x20 | event flags | 256 story/event flags, one bit each (flag k = byte k/8, bit k%8); flag 199 (byte 0x18 bit 7) is set in the natural save | bitflags | likely |
| cartridge SRAM | 0x007e | 0x10 | settings | Settings bytes: first byte bit flags (0xA7 at new game; bit 0 is set by the debug party setup, bit 3 is tested by many menu/battle routines), then 03 02 00 07 01, rest 0 | u8/bitflags | likely |
| cartridge SRAM | 0x008e | 2 | unknown 65c | Unknown (0) | u8 x2 | guessed |
| cartridge SRAM | 0x0090 | 2 | text colour | Colour word 0x0FFF (white, 4 bits per R/G/B) | u16le | likely |
| cartridge SRAM | 0x0092 | 1 | unknown 660 | A setting byte set to 0 at new game and read by the screen code | u8 | guessed |
| cartridge SRAM | 0x0093 | 0x10 | window palette | Eight colours of the window palette, 4 bits per R/G/B, copied from the ROM default at new game (0000 0332 0666 0888 0AAA 0EEE 0349 0339) | u16le x8 | likely |
| cartridge SRAM | 0x00a3 | 0x20 | key items | Key items list: 32 bytes, each holds the id of a key item (ids below 0x20) the party owns, 0 = free | u8 x32 | confirmed |
| cartridge SRAM | 0x00c3 | 0xac | inventory | Item bag: 86 pairs of (item id, count); ids 0x20 and up; count capped at 99; id 0 = free | (u8,u8) x86 | confirmed |
| cartridge SRAM | 0x016f | 4 | gil | Gil (money). 370 in the natural save (400 at new game minus the 30 gil inn fee) | u32le | confirmed |
| cartridge SRAM | 0x0173 | 4 | counter 741 | Counter shown on the save and menu screens as a number with the suffix ポ (53 in the natural save); what it counts is not proven (cleared at new game) | u32le | likely |
| cartridge SRAM | 0x0177 | 1 | time hours | Play time hours (0-99) | u8 | confirmed |
| cartridge SRAM | 0x0178 | 1 | time minutes | Play time minutes (0-59); 2 in the natural save, shown as 00:02 | u8 | confirmed |
| cartridge SRAM | 0x0179 | 1 | time seconds | Play time seconds (0-59) | u8 | confirmed |
| cartridge SRAM | 0x017a | 1 | time frames | Play time fraction of a second, in 1/75 s steps (0-74) | u8 | confirmed |
| cartridge SRAM | 0x017b | 2 | unknown 749 | Unknown (0; a debug party setup routine sets the first byte to 5) | u8 x2 | guessed |
| cartridge SRAM | 0x017d | 0x10 | table 74b | 16-byte table copied as a whole to and from another work area; at new game bytes 2, 5 and 8 are set to 2, 4, 6 (party order or formation?) | u8 x16 | guessed |
| cartridge SRAM | 0x018d | 0x160 | characters | Four party members, 0x58 bytes each, member k (k=1..4) at slot+0x15D + (k-1)*0x58 (0x018D, 0x01E5, 0x023D, 0x0295 in slot 1). Rows below use member 1 | struct[4] | confirmed |
| cartridge SRAM | 0x018d | 1 | char class | Job: 0 = fighter, 1 = thief in the natural save (two green thieves and two red fighters on screen) | u8 | likely |
| cartridge SRAM | 0x018e | 2 | char status | Status condition bits (0 = healthy) | bitflags | likely |
| cartridge SRAM | 0x0190 | 1 | char level | Level (1 for all four) | u8 | likely |
| cartridge SRAM | 0x0191 | 4 | char exp | Probably experience points (0 at the start) | u32le? | guessed |
| cartridge SRAM | 0x0195 | 2 | char hp | Current HP (30 / 30 / 35 / 35) | u16le | confirmed |
| cartridge SRAM | 0x0197 | 2 | char max hp | Maximum HP | u16le | likely |
| cartridge SRAM | 0x0199 | 5 | char stats | Strength, agility, intelligence, vitality, luck (thief 5,10,5,5,15; fighter 20,5,1,10,5 = the classic job start values) | u8 x5 | likely |
| cartridge SRAM | 0x019e | 6 | char combat | Attack, hit rate, defence, evasion, magic defence and one more byte (thief 2,5,0,58,15,0; fighter 10,10,0,53,15,0 = values derived from the stats) | u8 x6 | likely |
| cartridge SRAM | 0x01a3 | 4 | char name | Name, 4 characters in the game text code (0x00 = あ, 0xFB = blank): member 1 is ああああ (00 00 00 00), members 2-4 are あ (00 FB FB FB) | text4 | likely |
| cartridge SRAM | 0x01a7 | 1 | char name end | 0xFF end mark after the name | u8 | likely |
| cartridge SRAM | 0x01a8 | 0x2d | char unknown | Not observed (all 0 at LV1 with no equipment or magic; probably equipment, magic and MP) | - | guessed |
| cartridge SRAM | 0x01d5 | 0x10 | char ff block | 16 bytes all 0xFF for every member (probably empty-entry marks for a list such as magic) | u8 x16 | guessed |
| cartridge SRAM | 0x02ec | 1 | char4 last byte | Would hold the last byte of member 4 (the last of its 0xFF bytes) but is never saved: the copy length is rounded down to whole words, so it stays 0 here while members 1-3 have 0xFF at the same place | - | confirmed |
| cartridge SRAM | 0x02ed | 0x43 | slot padding | Rest of the slot; zero-filled before every save | - | confirmed |
| cartridge SRAM | 0x0330 | 0x1500 | slots 2 8 | Slots 2 to 8, same layout as slot 1, slot n at 0x0030 + (n-1)*0x300 | struct[7] | confirmed |
| cartridge SRAM | 0x1830 | 0x380 | suspend record | Separate one-shot record: F1 + 0x368 bytes of game state (a longer copy than a slot), erased after it is loaded. Empty in all natural saves seen | struct | likely |
| cartridge SRAM | 0x1bb0 | 2 | header check | 16-bit word sum of 0x0020-0x1BAF, written only when the save area is formatted (all slots empty), so it always equals the sum of the id text (0x0125); no routine that checks it is called | u16le | confirmed |
| cartridge SRAM | 0x1bb2 | 0x10 | slot checks | Slot checksums, one 16-bit word per slot (slot n at 0x1BB2 + (n-1)*2): word sum of the slot's 0x300 bytes including the F1 mark | u16le x8 | confirmed |
| cartridge SRAM | 0x1bc2 | 2 | suspend check | Checksum of the suspend record: word sum of 0x1830-0x1BAF | u16le | confirmed |
| cartridge SRAM | 0x1bc4 | 6 | unknown 1bc4 | Unknown (0) | - | guessed |
| cartridge SRAM | 0x1bca | 1 | last slot | Slot number (0-7) of the last save; the save and load lists open with the cursor on it | u8 | confirmed |
| cartridge SRAM | 0x1bcb | 0x6435 | unused tail | Not used; stays zero | - | confirmed |
| built-in EEPROM | 0x0000 | 0x800 | not used | The internal EEPROM is not used for saves | - | confirmed |

## Saved fields (8)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010 | 0x10 | sram_signature | code f000:13c2/f000:126e; diff boot->a test save | f000:13c2 |
| 0x10020 | 0x10 | sram_cart_id | code f000:13c2/f000:129d | f000:13c2 |
| 0x10030 | 0x1800 | sram_slots | code f000:15b3; diff test saves; recomputed sum16 | f000:15b3,f000:161d,f000:1422 |
| 0x11830 | 0x380 | sram_suspend | code f000:16fb/f000:1742/f000:14cd | f000:16fb,f000:147f,f000:14cd |
| 0x11bb0 | 2 | sram_header_sum | code f000:13c2; recomputed 0x0125 | f000:13c2 |
| 0x11bb2 | 0x10 | sram_slot_sums | code f000:15b3; recomputed test saves | f000:15b3,f000:1422,f000:161d |
| 0x11bc2 | 2 | sram_suspend_sum | code f000:16fb | f000:16fb,f000:147f,f000:14cd |
| 0x11bca | 1 | sram_last_slot | code f000:11d6; diff a test save 0 / a test save 1 | f000:11d6 |

## Game code that changes saved values (23)

| Address | Name | Updates |
|---|---|---|
| f000:15b3 | save_slot | sram_slots, sram_slot_sums |
| f000:161d | save_slot_from_si | sram_slots, sram_slot_sums |
| f000:1422 | clear_slot | sram_slots, sram_slot_sums |
| f000:1211 | slot_sum16 | - |
| f000:12f2 | slot_magic_ok | - |
| f000:132c | slot_sum_ok | - |
| f000:1529 | slot_state | - |
| f000:1680 | load_slot | ram_save_block |
| f000:16c1 | read_slot_for_list | (caller buffer) |
| f000:11d6 | set_last_slot | sram_last_slot |
| f000:11c2 | get_last_slot | - |
| f000:150b | check_or_format | sram_signature, sram_cart_id, sram_header_sum |
| f000:13c2 | format_sram | sram_signature, sram_cart_id, all slots, sram_header_sum |
| f000:16fb | save_suspend | sram_suspend, sram_suspend_sum |
| f000:1742 | load_suspend | RAM 0600-0967 |
| f000:102c | play_time_tick | ram_play_time |
| 8000:a660 | new_game_init | ram positions,  flags,  settings,  palette,  gil=400,  counter=0,  time=0,  table_74b |
| 7000:0be0 | add_item | ram_key_items, ram_item_bag |
| 7000:0c47 | remove_item | ram_key_items, ram_item_bag |
| 8000:6a02 | set_event_flag | ram_event_flags |
| 8000:69dc | test_event_flag | - |
| f000:4e5c | open_chest_flag | ram_chest_flags |
| d000:23ec | draw_gil_counter | - |

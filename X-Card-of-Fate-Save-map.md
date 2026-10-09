# X: Card of Fate: save map

Part of [X: Card of Fate](X-Card-of-Fate#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (36 fields, 27 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0000 | 1 | current scene | Number of the game screen that was running when the save was written (10 = the save screen). Not used after loading; the loader overwrites it | u8 enum | confirmed |
| cartridge EEPROM | 0001 | 1 | return scene | Screen to go back to: after loading the game continues on this screen (4 = Tokyo ward map) | u8 enum | confirmed |
| cartridge EEPROM | 0002 | 1 | map page | Which half of the Tokyo map is shown: 0 = East Tokyo, 1 = West Tokyo (follows the selected ward) | u8 bool | confirmed |
| cartridge EEPROM | 0003 | 1 | ward list row | Cursor row (0-7) in the ward name list on the map screen | u8 | confirmed |
| cartridge EEPROM | 0004 | 1 | round finished | 0 while playing; 255 once every ward is finished. When a save with 255 is loaded the game clears it and starts the next round from the story screen | u8 (0/255) | likely |
| cartridge EEPROM | 0005 | 1 | selected ward | Ward under the map cursor, 0-22 (0-11 East Tokyo, 12-22 West Tokyo: 0 Edogawa, 1 Katsushika, 2 Adachi, 3 Arakawa, ...); 255 after the round is finished | u8 | confirmed |
| cartridge EEPROM | 0006 | 23 | ward occupants | One byte per ward (same order as 0005). At a new game each ward gets a random value: 0-13 = one of the 14 characters (each appears once), 14 or 15 = other ward kinds (6 and 3 wards). 255 = ward finished (its event or battle done) | u8 x23 | confirmed (meaning of 14/15 guessed) |
| cartridge EEPROM | 001d | 1 | player character | Character being played, 0-13 (0-6 one side, 7-13 the other). Picks which deck below is used. test save: 1 (Sumeragi Subaru) | u8 | confirmed |
| cartridge EEPROM | 001e | 2 | life points | Player life points: set from the character's base value when the character is chosen (350 here) and raised by 10 after a won battle | u16le | likely |
| cartridge EEPROM | 0020 | 2 | life points (second copy) | Second life value; always written together with 001e (same value in every path seen). Loaded into battle as the maximum | u16le | likely |
| cartridge EEPROM | 0022 | 2 | characters completed | Bit n set = the game has been completed with character n (bits 0-13). Kept across new games | bitflags u16le | likely |
| cartridge EEPROM | 0024 | 6 | unknown | Not seen changing; cleared together with 0022 when no valid save exists | - | unknown |
| cartridge EEPROM | 002a | 2 | events seen | 16 flags for story events: the game picks a random event whose bit is clear and sets its bit | bitflags u16le | likely |
| cartridge EEPROM | 002c | 32 | card list of current character | 256 flags, bit n (byte n/8, bit n%8) set = card number n is in the current character's deck. Rebuilt from the deck whenever a card is added or a character starts | bitflags | confirmed |
| cartridge EEPROM | 004c | 140 | deck 0 | Card deck of character 0: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 00d8 | 140 | deck 1 | Card deck of character 1: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) ; test save: 54 cards, this is the played character's deck (Card 54) | u16le x70 | confirmed |
| cartridge EEPROM | 0164 | 140 | deck 2 | Card deck of character 2: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 01f0 | 140 | deck 3 | Card deck of character 3: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 027c | 140 | deck 4 | Card deck of character 4: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 0308 | 140 | deck 5 | Card deck of character 5: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 0394 | 140 | deck 6 | Card deck of character 6: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 0420 | 140 | deck 7 | Card deck of character 7: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 04ac | 140 | deck 8 | Card deck of character 8: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 0538 | 140 | deck 9 | Card deck of character 9: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 05c4 | 140 | deck 10 | Card deck of character 10: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 0650 | 140 | deck 11 | Card deck of character 11: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 06dc | 140 | deck 12 | Card deck of character 12: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 0768 | 140 | deck 13 | Card deck of character 13: 70 card slots of 2 bytes, kept sorted by card number, empty slots (0) at the end. Every character gets 54 cards at a new game (48 dealt + 6 from the console owner profile) | u16le x70 | confirmed |
| cartridge EEPROM | 004c+2k | 2 | card slot: card number | Low byte of each slot: card number (0-255) | u8 | confirmed |
| cartridge EEPROM | 004d+2k | 1 | card slot: in-use bit | Top bit (0x80) of the high byte: slot holds a card. Slots without it count as empty | bit 7 | confirmed |
| cartridge EEPROM | 004d+2k | 1 | card slot: kind 0-5 | Bits 4-6 of the high byte: a value 0-5 drawn at random when the card is given (each value about equally often). Meaning not identified (card colour/type?) | bits 4-6 | guessed |
| cartridge EEPROM | 004d+2k | 1 | card slot: level | Low 4 bits of the high byte: 10 for normal cards, 7 for the 6 profile cards; computer opponents' cards get 1-10. Probably the card's level/strength | bits 0-3 | likely |
| cartridge EEPROM | 07f4 | 2 | unused | Always 0 | - | confirmed |
| cartridge EEPROM | 07f6 | 8 | signature | The text 'C of F X'. Checked at power-on; if it does not match, the save is treated as empty | ascii | confirmed |
| cartridge EEPROM | 07fe | 2 | valid marker | Value 0x55AA (bytes AA 55). Written last part of the save; checked at power-on | u16le | confirmed |
| built-in EEPROM | 0060 | 22 | console owner profile (not save data) | Owner name, birthday, sex and blood type from the console settings. The game only reads it, at a new game, to choose the 6 profile cards of each deck. The game never writes the internal memory | WonderSwan owner data | confirmed |

## Saved fields (17)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x2000 | 1 | scene | code reset 4000:0000 scene loop; 5000:7d31; diff test saves (prior name key_held disproven) | 5000:7d31,5000:7ebc,scene routines |
| 0x2001 | 1 | return_scene | code 5000:3e4e,5000:7137,5000:7d31,5000:7ebc (prior name key_held disproven) | 5000:3e4e,5000:7137,5000:7d31,5000:7ebc |
| 0x2002 | 1 | map_page_west | code 5000:3e8e,5000:4da8 | 5000:3e8e,5000:4da8,5000:4ee2,5000:c0fe |
| 0x2003 | 1 | ward_list_row | diff test saves; code 5000:43a2,5000:4c14 | 5000:43a2,5000:4c14,5000:c0fe |
| 0x2004 | 1 | round_finished | code 5000:3e8e,5000:7d31 | 5000:3e8e,5000:7d31,5000:c0fe |
| 0x2005 | 1 | selected_ward | diff test saves; code 5000:3e8e,5000:43a2,5000:4c14 | 5000:3e8e,5000:43a2,5000:4c14,5000:c0fe |
| 0x2006-201c | 23 | ward_occupant[23] | code 5000:3d8a,5000:56f3,5000:56dd,5000:5702 | 5000:3d8a,5000:56f3,5000:c0fe |
| 0x201d | 1 | player_character | code 5000:a440,b000:23bd; LOAD screen | 5000:7137 (from 0528),5000:21c4 (from 0507),5000:c0fe |
| 0x201e-201f | 2 | life_points | code b000:23bd (from 05ea),b000:0410 | b000:23bd,b000:0410 |
| 0x2020-2021 | 2 | life_points_2 | code b000:23bd,b000:0416 | b000:23bd,b000:0416 |
| 0x2022-2023 | 2 | characters_completed_bits | code 5000:3e1d/3df9 via 4000:0705, 5000:3e3a | 5000:3e1d,5000:1e9c |
| 0x2024-2029 | 6 | unknown_2024 | zero-filled by 5000:1e9c | 5000:1e9c |
| 0x202a-202b | 2 | events_seen_bits | code b000:00dd-00e4 | b000:0000 |
| 0x202c-204b | 32 | card_flags | code 4000:dd78; recomputed a test save | 4000:dd78 |
| 0x204c-27f3 | 1960 | decks[14][70] | code b000:2160,5000:a440,b000:4e4f | b000:2160,5000:a440,b000:4e4f |
| 0x27f6-27fd | 8 | signature | code 5000:8cc5,5000:1e9c | 5000:8cc5,5000:8e4d |
| 0x27fe-27ff | 2 | valid_marker | code 5000:8cc5,5000:8c84 | 5000:8cc5,5000:8e4d |

## Game code that changes saved values (38)

| Address | Name | Updates |
|---|---|---|
| 4000:0000 reset | reset | key_held |
| 4000:01ab | ram_clear (clears work RAM 0410+ at reset; not save-specific) | -, eep_002, eep_004, eep_006, eep_008, eep_00a, eep_00c, eep_00e, eep_010, eep_012, eep_014, eep_016, eep_018, eep_01a, eep_01c, eep_01d_work, eep_01e, eep_020, eep_022, eep_024, eep_02a, key_held, key_held_work |
| 4000:09f7 | set_key_held_work_const *(guessed)* | key_held_work |
| 4000:327e | eeprom_write_words | - |
| 4000:3340 | eeprom_read_words | -, key_held_work |
| 5000:0314 | read_input_into_key_held *(guessed)* | key_held |
| 5000:13ad | read_input_into_key_held *(guessed)* | key_held |
| 5000:1e9c | boot_save_check_and_restore | eep_022, eep_024, eep_02a |
| 5000:21c4 | read_input_into_key_held_etc *(guessed)* | eep_004, eep_005, eep_01d, eep_01d_work, key_held |
| 5000:25dc | load_eep_01d_work_from_rom *(guessed)* | eep_01d_work |
| 5000:2eaf | add_to_eep_01d *(guessed)* | eep_01d |
| 5000:3d8a | deal_ward_occupants | eep_006, eep_007 |
| 5000:3e4e | read_input_into_key_held *(guessed)* | key_held |
| 5000:3e8e | read_input_into_key_held_etc *(guessed)* | eep_002, eep_004, eep_005, key_held |
| 5000:43a2 | add_sub_eep_003_etc *(guessed)* | eep_003, eep_005 |
| 5000:4c14 | add_sub_eep_003_etc *(guessed)* | eep_003, eep_005 |
| 5000:4da8 | modify_eep_002 *(guessed)* | eep_002 |
| 5000:4ee2 | modify_eep_002 *(guessed)* | eep_002 |
| 5000:56f3 | set_eep_006_const *(guessed)* | eep_006 |
| 5000:58ab | read_input_into_key_held_etc *(guessed)* | eep_004, key_held |
| 5000:5900 | set_key_held_etc_const *(guessed)* | eep_004, key_held |
| 5000:6bd3 | read_input_into_key_held *(guessed)* | key_held |
| 5000:7137 | read_input_into_key_held_etc *(guessed)* | eep_01d, key_held |
| 5000:7792 | read_input_into_eep_01d_work *(guessed)* | eep_01d_work |
| 5000:7d31 | load_screen | eep_004, key_held |
| 5000:7ebc | read_input_into_key_held *(guessed)* | key_held |
| 5000:8ecb | read_input_into_key_held *(guessed)* | key_held |
| 5000:c0fe | new_game_clear_header | eep_002, eep_003, eep_004, eep_005, eep_006, eep_007, eep_008, eep_009, eep_00a, eep_00b, eep_00c, eep_00d, eep_00e, eep_00f, eep_010, eep_011, eep_012, eep_013, eep_014, eep_015, eep_016, eep_017, eep_018, eep_019, eep_01a,  |
| b000:0000 | set_bits_eep_02a *(guessed)* | eep_02a |
| b000:0296 | add_to_eep_01e_etc *(guessed)* | eep_01e, eep_020 |
| b000:23bd | start_character (life, decks, card flags) | eep_01e, eep_020, eep_022 |
| 5000:8cc5 | save_write | 2000-27ff (EEPROM 000-7ff), 27f6-27ff |
| 5000:8c84 | eeprom_read_all | 3000-37ff, 0519 |
| 5000:8e4d | save_erase | 27f6-27ff (EEPROM 7f6-7ff) |
| 4000:3c3c | eeprom_write_word | EEPROM |
| b000:2160 | deal_all_decks | 204c-27f3 |
| 4000:dd78 | rebuild_card_flags | 202c-204b |
| b000:4e4f | sort_count_deck | deck |

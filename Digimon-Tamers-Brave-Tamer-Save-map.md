# Digimon Tamers: Brave Tamer: save map

Part of [Digimon Tamers: Brave Tamer](Digimon-Tamers-Brave-Tamer#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (44 fields, 12 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 1 | start marker | Block start marker, always 2; loading rejects the save if it is not 2 | u8 | confirmed |
| cartridge EEPROM | 0x001 | 2 | body length | Length of the save body: 0x06AC (1708). The end marker sits at 0x003+length and the checksum right after it | u16le | confirmed |
| cartridge EEPROM | 0x003 | 16 | magic | Game ID text 'BRAVETAMER_V001' plus a zero byte, copied from the cartridge; loading compares the first 15 bytes and treats a mismatch as no save | ASCII | confirmed |
| cartridge EEPROM | 0x013 | 2 | unknown a86 | Unknown game value (zeroed at new game; no direct code users found) | u16le? | guessed |
| cartridge EEPROM | 0x015 | 2 | unknown a88 | Unknown game value (zeroed at new game; used as the slot before the list when entries are removed) | u16le? | guessed |
| cartridge EEPROM | 0x017 | 102 | id list | List of up to 50 two-byte entry numbers (51 slots kept), 0xFFFF = empty; entry numbers fall in four ranges (0-32, 33-56, 57-157, 158-288), most likely the owned items/cards by kind | u16le x51 | likely |
| cartridge EEPROM | 0x07d | 1 | id list count | Number of used entries in the list above (maximum 50) | u8 | confirmed |
| cartridge EEPROM | 0x07e | 4 | unknown af1 | Two unknown values zeroed at new game | u16le x2? | guessed |
| cartridge EEPROM | 0x082 | 24 | unknown af5 | Unknown, part of the same RAM block | bytes | guessed |
| cartridge EEPROM | 0x09a | 1 | unknown b0d | Unknown value zeroed at new game | u8 | guessed |
| cartridge EEPROM | 0x09b | 19 | unknown b0e | Unknown, part of the same RAM block | bytes | guessed |
| cartridge EEPROM | 0x0ae | 6 | player name | Player (tamer) name in the game's own text code, ended by 0xFF; dialogue inserts it where the script has the name marker. a test save holds the default name set at new game | game text code, 0xFF-terminated | likely |
| cartridge EEPROM | 0x0b4 | 147 | unknown b27 | Unknown remainder of the RAM block 0xCA86-0xCBB9 (one read seen at 0xCB29 in the field routine, 0xCB79 compared with 8) | bytes | guessed |
| cartridge EEPROM | 0x147 | 327 | records 3x109 | Three records of 109 bytes each (RAM 0xC932, 0xC99F, 0xCA0C); each has a byte at +0 cleared at new game and a word at +12 the field code tests for zero; likely one record per partner | 3 x 109-byte record | guessed |
| cartridge EEPROM | 0x28e | 1 | unknown a7a | Unknown byte compared by battle/menu code (c000:0bf0, d000:6aa8, d000:6c7f) | u8 | guessed |
| cartridge EEPROM | 0x28f | 975 | records 15x65 | Fifteen records of 65 bytes each (RAM 0xF2D8); the first byte of each is cleared at new game | 15 x 65-byte record | guessed |
| cartridge EEPROM | 0x65e | 16 | block 39fc head | 16 bytes set from the cartridge at new game ; the last part of the same block holds an 8-byte value that a lookup compares against 8 records | bytes | guessed |
| cartridge EEPROM | 0x66e | 1 | block 39fc mode | Switch that picks a 2-entry or 7-entry menu | u8 | likely |
| cartridge EEPROM | 0x66f | 9 | block 39fc slots | Nine slots, 0xFF = empty | bytes | likely |
| cartridge EEPROM | 0x678 | 9 | block 39fc tail | Rest of the block (includes the 8-byte value at 0x679) | bytes | guessed |
| cartridge EEPROM | 0x681 | 1 | map id | Current area / map number; the field code branches on it (values 0-14 seen) | u8 | likely |
| cartridge EEPROM | 0x682 | 1 | story progress | Story progress counter; story script steps increase it and much code compares it with thresholds | u8 | likely |
| cartridge EEPROM | 0x683 | 1 | event flags | Event flag bits (bits 5-7 tested; the scripted save clears bits 5-7 first) | bitflags | likely |
| cartridge EEPROM | 0x684 | 1 | view x | Map view left edge (in tiles); added to the party X positions to get map positions | u8 | likely |
| cartridge EEPROM | 0x685 | 1 | view y | Map view top edge (in tiles); new game sets 22 | u8 | likely |
| cartridge EEPROM | 0x686 | 1 | saved view x | Copy of the view X kept by an event as a return point | u8 | likely |
| cartridge EEPROM | 0x687 | 1 | saved view y | Copy of the view Y kept by an event as a return point; new game sets 22 | u8 | likely |
| cartridge EEPROM | 0x688 | 4 | party x | X positions (tiles, inside the view) of the 4 party characters on the map (leader first); new game sets 8 | u8 x4 | likely |
| cartridge EEPROM | 0x68c | 4 | party y | Y positions (tiles, inside the view) of the 4 party characters; new game sets 12 | u8 x4 | likely |
| cartridge EEPROM | 0x690 | 1 | field mode | Field state switch; when set, a countdown timer runs once per second | u8 | guessed |
| cartridge EEPROM | 0x691 | 1 | unknown 3110 | Unknown byte compared with 9 and 10 by the field code | u8 | guessed |
| cartridge EEPROM | 0x692 | 1 | unknown 310c | Unknown byte read by the field code | u8 | guessed |
| cartridge EEPROM | 0x693 | 5 | flags 5 | Five flag bytes cleared together with the story reset | bytes | guessed |
| cartridge EEPROM | 0x698 | 7 | flags 7 | Seven flag bytes (one is toggled with XOR by the field code) | bytes | guessed |
| cartridge EEPROM | 0x69f | 2 | event flag word | Event flag bits set one by one by story scripts (bit 0, 1, 2 ...) | u16le bitflags | likely |
| cartridge EEPROM | 0x6a1 | 1 | timer seconds | Seconds part of the in-game timer (0-59), counted once per second (every 75 frames) | u8 | confirmed |
| cartridge EEPROM | 0x6a2 | 2 | timer minutes | Minutes part of the in-game timer, stops at 300; story events reset the timer to 0 and some events wait for 30 minutes | u16le | confirmed |
| cartridge EEPROM | 0x6a4 | 11 | padding | Zero bytes written by the save routine | zero | confirmed |
| cartridge EEPROM | 0x6af | 1 | end marker | Block end marker, always 3 (overwrites the last padding byte); loading rejects the save if it is not 3 | u8 | confirmed |
| cartridge EEPROM | 0x6b0 | 2 | checksum | CRC-16/KERMIT (reflected 0x1021, start 0, no final XOR) over bytes 0x001-0x6AF, stored low byte first | u16le CRC | confirmed |
| cartridge EEPROM | 0x6b2 | 78 | unused gap | Not written by the save | - | confirmed |
| cartridge EEPROM | 0x700 | 16 | cleared area | Cleared to zero after every save | zero | confirmed |
| cartridge EEPROM | 0x710 | 240 | unused tail | Not touched by the game | - | likely |
| built-in EEPROM | 0x000 | 2048 | console owner data | Console owner profile; not written by the game save | - | confirmed |

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x03000 | 1714 | save_buffer | code b000:df4c/b000:ddc3/b000:dd2a; recomputed CRC | b000:df4c,b000:ddc3,b000:dd86 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| b000:df4c | save_game | save_buffer, EEPROM 0x000-0x6b1, 0x700-0x70f |
| b000:ddc3 | save_frame_and_write | save_buffer[0..2], end marker, crc |
| b000:1f28 | crc16_kermit_bytes | - |
| b000:dd2a | eeprom_write_block_if_changed | cart EEPROM words |
| b000:dd86 | eeprom_read_block | save_buffer |
| b000:de73 | eeprom_read_and_check | save_buffer |
| b000:dead | save_check_markers_crc | - |
| b000:e159 | load_game | all saved RAM fields |
| b000:e3f5 | eeprom_clear_700 | EEPROM words 0x380-0x387 |
| b000:0293 | cart_eeprom_read_word | - |
| b000:02b5 | cart_eeprom_write_word | EEPROM |
| b000:40b3 | cart_eeprom_read_word_hw | - |
| b000:4159 | cart_eeprom_write_word_hw | ports C4-C8 |
| b000:c2ac | new_game_init | all saved RAM fields |
| b000:4e98 | clock_tick | frame_counter, timer_seconds, timer_minutes |
| c000:1504 | id_list_add | id_list, id_list_count |
| c000:1548 | id_list_remove | id_list, id_list_count |
| c000:14fa | id_list_clear | id_list, id_list_count |
| e000:0ad2 | field_main | party_x/y, saved_view_x/y, timer reset; calls save_game at e000:1989 (menu save) |
| f000:c880 | story_script | story_progress, event_flags, event_flag_word, timer reset; calls save_game at f000:da54 (scripted save) |
| e000:4a8a | dialogue_insert_name | text buffer 0f152 |

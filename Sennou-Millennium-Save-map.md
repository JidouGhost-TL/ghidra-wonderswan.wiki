# Sennou Millennium: save map

Part of [Sennou Millennium](Sennou-Millennium#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (24 fields, 7 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x00-0x7f | 128 | word scrambling | Every 16-bit word n (n=0..63) is stored scrambled: value XOR 0x55AA, then n rounds of: rotate left 1 bit, and flip bit 0 when bit 6 was clear before the rotate. Reading reverses this. All rows below give the unscrambled value. | u16le scrambled per word | confirmed |
| cartridge EEPROM | 0x00 | 4 | ranking value A | Number received from the online ranking service (shown as an 8-digit number on the records screen when the hidden option is on; "????????" when zero). Cleared whenever a new endless-mode record is set. | u32le | likely |
| cartridge EEPROM | 0x04 | 4 | ranking value B | Second number from the online ranking service, shown next to value A. | u32le | likely |
| cartridge EEPROM | 0x08 | 4 | ranking date | Date and time of the received ranking, shown as MM/DD hh:mm (bytes in that order). | 4 x u8 | likely |
| cartridge EEPROM | 0x0c | 8 | network ID number | Up to 15 phone-keypad digits used when connecting to the ranking service. Low 4 bits of the first byte = number of digits; then one digit per 4 bits (high half of byte 0, then low/high halves of the next bytes). Digit values 0-11 mean 0-9, *, #. | packed nibbles | likely |
| cartridge EEPROM | 0x14 | 4 | endless mode best score | Score of the stored endless-mode ("はてしなくツナゲル") record. A new result replaces it when its score is greater than or equal. | u32le | confirmed |
| cartridge EEPROM | 0x18 | 2 | endless mode record time | Play time of the stored record in seconds (shown as hh:mm:ss). | u16le seconds | confirmed |
| cartridge EEPROM | 0x1a | 1 | endless mode record level | Level reached in the stored record (3 digits on screen). | u8 | confirmed |
| cartridge EEPROM | 0x1b | 1 | endless mode result portrait | Which brainwashed-character portrait the record ended on ("こんな センノーに なりました"): high 4 bits = first scale 0-9, low 4 bits = second scale 0-4; a new game starts at 4 and 1. | 2 x 4-bit | confirmed |
| cartridge EEPROM | 0x1c | 4 | second mode best score | Best score of the second scoring game mode. Replaced when a result's score is greater than or equal. | u32le | likely |
| cartridge EEPROM | 0x20 | 2 | second mode record time | Play time of that record in seconds. | u16le seconds | likely |
| cartridge EEPROM | 0x22 | 1 | second mode highest level | Highest level ever reached in the second mode; also offered as the starting level. | u8 | likely |
| cartridge EEPROM | 0x23 | 1 | second mode record level | Level reached in the stored second-mode record. | u8 | likely |
| cartridge EEPROM | 0x24 | 4 | course progress | Four bytes, one per course/set of the stage-based mode: best stage number reached; updated only when the new value is higher. | 4 x u8 | likely |
| cartridge EEPROM | 0x28 | 2 | versus matches played | Number of two-player matches played (stops at 9999). | u16le | likely |
| cartridge EEPROM | 0x2a | 2 | versus matches won | Number of two-player matches with the winning outcome (stops at 9999); the screen shows played minus this as the other count. | u16le | guessed |
| cartridge EEPROM | 0x2c | 1 | versus history slot | Next slot (0-4) of the 5-entry match history to overwrite. | u8 | likely |
| cartridge EEPROM | 0x2d | 1 | versus history results | One bit per history slot: the result of that match (set together with the won counter). | bitflags | likely |
| cartridge EEPROM | 0x2e | 60 | versus history names | 5 entries of 12 bytes: the opponent's name, 16 characters packed 6 bits each from the set " 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ[]+-?." and blanks. | 6-bit packed text | likely |
| cartridge EEPROM | 0x6a | 10 | unknown | Not read or written by any routine found; stays zero. | - | guessed |
| cartridge EEPROM | 0x74 | 1 | hidden option flag | 0 or 1. Toggled by holding Y1+Y4+A+B while the game starts. When on, menus and the records screen use the alternate layout that shows the online ranking items. | u8 | likely |
| cartridge EEPROM | 0x75 | 1 | unknown | High byte of the option word; always written as 0. | u8 | confirmed |
| cartridge EEPROM | 0x76 | 8 | unknown | Not read or written by any routine found; stays zero. | - | guessed |
| cartridge EEPROM | 0x7e | 2 | checksum | Bitwise NOT of the XOR of the 63 unscrambled words 0x00-0x7d (stored scrambled like the others). If it does not match at power-on the game clears the whole save; if the clear fails, saving is switched off. | u16le | confirmed |

## Saved fields (12)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xeeprom:14 | 4 | ee_endless_best_score | code c000:230c; diff test saves | c000:230c |
| 0xeeprom:18 | 2 | ee_endless_best_time | diff test save: 243 test save: 131 vs screens; code c000:2342 | c000:2348 |
| 0xeeprom:1a | 1 | ee_endless_best_level | code c000:2358 | c000:235e |
| 0xeeprom:1b | 1 | ee_endless_best_portrait | code c000:234d; diff 0x41 | c000:235e |
| 0xeeprom:00 | 8 | ee_ranking_values | code c000:e315 | c000:e315 c000:2368 c000:d8b2 |
| 0xeeprom:08 | 4 | ee_ranking_date | code c000:e346 | c000:e315 |
| 0xeeprom:0c | 8 | ee_net_id_digits | code c000:c512 | c000:c512 |
| 0xeeprom:1c | 8 | ee_mode2_record | code c000:32ff | c000:32dd c000:32ff |
| 0xeeprom:24 | 4 | ee_course_progress | code c000:73a6 | c000:73bf |
| 0xeeprom:28 | 66 | ee_versus_block | code c000:28e4 | c000:28e4 |
| 0xeeprom:74 | 2 | ee_option | code c000:01ff | c000:01ff |
| 0xeeprom:7e | 2 | ee_checksum | recomputed | c000:144f c000:13ae |

## Game code that changes saved values (28)

| Address | Name | Updates |
|---|---|---|
| c000:12d0 | ee_write_enable | EEPROM |
| c000:12e1 | ee_read_raw | AX |
| c000:12f6 | ee_write_raw | EEPROM word BX |
| c000:1314 | ee_erase_all | EEPROM |
| c000:137c | ee_verify | 0x1a0,  CF |
| c000:13ae | ee_format | EEPROM words 0-0x3f |
| c000:13d5 | ee_read_word | AX |
| c000:13ea | ee_read_block | ES:DI |
| c000:1408 | ee_write_word | EEPROM word BX,  0x1a0 |
| c000:1425 | ee_write_block | EEPROM words BX.. |
| c000:144f | ee_write_checksum | EEPROM word 0x3f |
| c000:1460 | ee_scramble | AX |
| c000:1475 | ee_unscramble | AX |
| c000:00b0 | boot_save_init | 0x1a2 |
| c000:01ff | option_load_toggle | 0x396,  eeprom:74 |
| c000:230c | save_endless_record | eeprom:00-03, 14-1b |
| c000:2226 | endless_game_over | SI+8,  SI+0a |
| c000:32ff | save_mode2_record | eeprom:1c-23 |
| c000:32dd | save_mode2_max_level | eeprom:22 |
| c000:28e4 | save_versus_result | eeprom:28-69 |
| c000:73a6 | save_course_progress | eeprom:24-27 |
| c000:c512 | save_net_id | eeprom:0c-13 |
| c000:e315 | save_ranking_reply | eeprom:00-0b |
| c000:d895 | clear_records | eeprom ranges by AL |
| c000:cbd6 | records_screen_endless | screen |
| c000:02a2 | play_clock_tick | 0x11e-0x121 |
| c000:031f | play_clock_seconds | AX |
| c000:f48f | portrait_update | 0x627,  0x628 |

# Flash Koibito-kun: save map

Part of [Flash Koibito-kun](Flash-Koibito-kun#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (19 fields, 5 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0000 | 15 | best per stage (boy) | Best result kept for each of the 15 stages when playing as the boy, one byte per stage (stage number = offset). A new result is written only when it is higher than the stored one | u8 x15 | likely |
| cartridge EEPROM | 000f | 1 | best per stage (boy) spare | 16th byte of the boy table; stage numbers stop at 14, so never written in play | u8 | likely |
| cartridge EEPROM | 0010 | 15 | best per stage (girl) | Same table for the girl (stage number + 0x10) | u8 x15 | likely |
| cartridge EEPROM | 001f | 1 | best per stage (girl) spare | 16th byte of the girl table, never written in play | u8 | likely |
| cartridge EEPROM | 0020 | 16 | unknown | Not written or read by any save routine | - | likely |
| cartridge EEPROM | 0030 | 2 | stages reached (boy) | Bit n set = stage n has been reached as the boy; set when the stage starts. Shown on the DATA screen as unlocked picture panels | u16le bitflags | confirmed |
| cartridge EEPROM | 0032 | 2 | stages reached (girl) | Same bit set for the girl | u16le bitflags | confirmed |
| cartridge EEPROM | 0034 | 2 | last chosen character | Which hero was picked on the title screen: 1 = boy, 2 = girl. Picks which half of the save is loaded and continued; 0 = new game (the opening story plays) | u16le | confirmed |
| cartridge EEPROM | 0036 | 2 | extra word (boy) | Loaded into the game at power-on for the boy and cleared when the boy's data is erased; no play writer found | u16le | guessed |
| cartridge EEPROM | 0038 | 2 | extra word (girl) | Same for the girl | u16le | guessed |
| cartridge EEPROM | 003a | 2 | demo number | Which of the 10 attract demos plays next; advanced (0-9, wraps) each time the title screen is left idle long enough to start a demo | u16le | likely |
| cartridge EEPROM | 003c | 4 | unknown | Not written or read by any save routine | - | likely |
| cartridge EEPROM | 0040 | 216 | stage records (boy) | 27 records of 8 bytes, one per stage (only the first 15 used): two timer/counter words then a 32-bit score; the record is replaced when the new score beats the stored one | u16le x2 + u32le, x27 | likely |
| cartridge EEPROM | 0074 | 2 | (inside boy records) also loaded as a setting | The loader also reads the word at 0074 (record 4, first word) into a separate setting variable; looks like an address mix-up in the game (the demo number lives at 003a) | u16le | guessed |
| cartridge EEPROM | 0118 | 216 | stage records (girl) | Same 27 records for the girl | u16le x2 + u32le, x27 | likely |
| cartridge EEPROM | 01f0 | 16 | unknown | Not used; part of the checksummed range | - | likely |
| cartridge EEPROM | 0200 | 2 | checksum | 16-bit sum of the 256 little-endian words at 0000-01FF. If it does not match at power-on the whole save area (0000-0201) is erased | u16le sum16 | confirmed |
| cartridge EEPROM | 0202 | 1534 | unknown | Never used by the game (zero in all states) | - | likely |
| built-in EEPROM | 0000 | 2048 | console settings | The console's own memory. The game has a routine that writes console words 0x140-0x17F, but nothing changed there in any recorded state; not part of this game's save | - | confirmed |

## Saved fields (0)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| 4000:05c3 | eeprom_read_word | DX |
| 4000:0669 | eeprom_write_word | cart EEPROM word BX |
| 4000:0567 | eeprom_write_enable | cart EEPROM control |
| 4000:cc65 | save_put_and_fix_checksum | save byte/word at arg offset,  checksum 0200 |
| 4000:ccbf | save_recompute_checksum | save 0200 |
| 4000:cceb | save_check_checksum | - |
| 4000:ca1e | save_erase_all | save 0000-0201 |
| 4000:cbc7 | save_erase_character | active half of save + 0034 |
| 4000:caef | save_load_boot | RAM 00a6-01b6,  05b0 |
| 4000:ca3d | save_load_after_pick | RAM 00a9-01b6 |
| 4000:0b67 | game_main_scene | save 0034,  0030/0032 via 4000:cc65 |
| 5000:2ce4 | save_stage_result | save 0000-001f,  0040-01ef |
| 4000:0807 | start_attract_demo | save 003a,  RAM 00a0-05cf |
| 4000:0525 | console_eeprom_write_word | internal EEPROM word 0x140+n |

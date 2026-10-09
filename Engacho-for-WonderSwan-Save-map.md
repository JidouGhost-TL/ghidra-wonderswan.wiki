# Engacho! for WonderSwan: save map

Part of [Engacho! for WonderSwan](Engacho-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (14 fields, 6 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x00 | 6 | magic | Save signature: the text NAC0YK (read as three 16-bit words 0x414E, 0x3043, 0x4B59). The game blanks the last word while writing and puts it back as the very last step, so a save cut off half-way is rejected | ascii (3 x u16le) | confirmed |
| cartridge EEPROM | 0x06 | 1 | puzzle cleared | PUZZLE mode progress: highest stage number cleared (0-100). At 100 the hidden ??????? mode on the main menu opens | u8 | likely |
| cartridge EEPROM | 0x07 | 1 | hidden mode cleared | Progress in the hidden ??????? mode (5th main-menu item): highest stage number cleared (0-100) | u8 | likely |
| cartridge EEPROM | 0x08 | 1 | vscom cleared | VS COM mode progress: highest opponent/stage number cleared (0-100) | u8 | likely |
| cartridge EEPROM | 0x09 | 1 | unknown | Unknown; always 0, cleared to 0 by the reset-to-defaults routine; no reads found | u8 | guessed |
| cartridge EEPROM | 0x0A | 100 | puzzle best moves | PUZZLE mode records: one byte per stage 1-100, the fewest moves used to clear that stage; 0xFF = stage not cleared yet | u8 x 100 | likely |
| cartridge EEPROM | 0x6E | 7 | unknown | Unknown/unused; 0 in every save seen; no reads found | bytes | guessed |
| cartridge EEPROM | 0x75 | 1 | control style | Game Option: control style (そうさほうほう). 0 = move with A (default), 1 = move with X | u8 | confirmed |
| cartridge EEPROM | 0x76 | 1 | match length | Game Option: number of rounds in a match (たいせんすう). Value n means a best-of-(2n+1) match, 0-9 (1 to 19 rounds); default 2 = 5 rounds | u8 | confirmed |
| cartridge EEPROM | 0x77 | 1 | unknown | Unknown; 0 in every save seen; no reads found | u8 | guessed |
| cartridge EEPROM | 0x78 | 1 | com level | Game Option: computer opponent strength (COMのかしこさ), 0-4; 0 = ようちえん (weakest), 4 = ちゅうがくせい (default) | u8 | confirmed |
| cartridge EEPROM | 0x79 | 1 | sound test | Game Option: last tune picked in the sound test (BGMテスト), 0-41; 0 = タイトル (default), 3 = がくもん | u8 | confirmed |
| cartridge EEPROM | 0x7A | 4 | unknown | Unknown/unused; 0 in every save seen; no reads found | bytes | guessed |
| cartridge EEPROM | 0x7E | 2 | checksum | Checksum over bytes 0x06-0x7D taken as 60 16-bit words: low byte = sum of the low bytes (mod 256), high byte = XOR of the high bytes. Save is ignored at power-on if it does not match | u16le (sum8 lo / xor8 hi) | confirmed |

## Saved fields (12)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0b80 | 1 | puzzle_cleared | code f000:2bb5 max-update; f000:1946,1b4f test >=100 | f000:2bb5,f000:1a23(button-combo shortcut),f000:1172,f000:0b11 |
| 0x0b81 | 1 | hidden_mode_cleared | code f000:3dbd max-update | f000:3dbd,f000:1b3c(button-combo shortcut),f000:1172,f000:0b11 |
| 0x0b82 | 1 | vscom_cleared | code f000:3ee0 max-update | f000:3ee0,f000:1a39(button-combo shortcut),f000:1172,f000:0b11 |
| 0x0b83 | 1 | save_unknown_0b83 | code f000:1172 only | f000:1172,f000:0b11 |
| 0x0b84-0be7 | 100 | puzzle_best_moves | code f000:2ba2-2ba8 min-update from 027e; defaults f000:1180 | f000:2ba8,f000:1180,f000:0b11 |
| 0x0be8-0bee | 7 | save_unused_0be8 | code f000:1172 only | f000:1172,f000:0b11 |
| 0x0bef | 1 | opt_control_style | diff test saves; code f000:40da | f000:40da,f000:1172,f000:0b11 |
| 0x0bf0 | 1 | opt_match_length | diff test saves; code f000:3929 | f000:40f2,f000:4250,f000:42a9,f000:1190,f000:0b11 |
| 0x0bf1 | 1 | save_unknown_0bf1 | code f000:1172 only | f000:1172,f000:0b11 |
| 0x0bf2 | 1 | opt_com_level | diff test saves; code f000:3e83 | f000:4108,f000:4261,f000:42b8,f000:118b,f000:0b11 |
| 0x0bf3 | 1 | opt_sound_test | diff blank->a test save; code f000:410d | f000:4272,f000:42c0+,f000:1172,f000:0b11 |
| 0x0bf4-0bf7 | 4 | save_unused_0bf4 | code f000:1172 only | f000:1172,f000:0b11 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| f000:0a10 | eep_write_enable | cart EEPROM |
| f000:0a1a | eep_read_word | AX |
| f000:0a30 | eep_write_word | EEPROM word BX |
| f000:0a68 | save_write | EEPROM 0x00-0x7F |
| f000:0ac8 | save_load | RAM 0b80-0bf7 |
| f000:1172 | save_defaults | RAM 0b80-0bff |
| f000:40b8 | option_exit_save | EEPROM (via f000:0a68) |
| f000:2208 | stage_end_save | EEPROM (via f000:0a68) |
| f000:246b | save_prompt | - |
| f000:2b96 | puzzle_record_update | 0b84+stage,  0b80 |
| f000:3db2 | hidden_progress_update | 0b81 |
| f000:3ed5 | vscom_progress_update | 0b82 |
| f000:40d4 | opt_toggle_control | 0bef |
| f000:40e1 | opt_cycle_match_length | 0bf0 |
| f000:40f7 | opt_cycle_com_level | 0bf2 |
| f000:410d | opt_sound_test_play | - |
| f000:4121 | opt_clear_save | RAM 0b80-0bff |

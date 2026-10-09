# Lode Runner for WonderSwan: save map

Part of [Lode Runner for WonderSwan](Lode-Runner-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (18 fields, 5 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 0x10 | options block | Game options/progress block (word 0 = valid marker 0x974C, then 7 words of game settings copied from work memory). Not written in any recorded play; layout from code only | u16le words; marker 0x974C valid / 0x96B3 being written | likely |
| cartridge EEPROM | 0x010 | 0x30 | unknown | Not touched by any routine found; zero in every state | - | guessed |
| cartridge EEPROM | 0x040 | 0x14 | stage-clear flags block | Marker word then 9 words (144 bits) of per-stage flags, set/cleared one bit at a time; not written in any recorded play | u16le marker + bitflags | likely |
| cartridge EEPROM | 0x054 | 0x0c | unknown | Not touched by any routine found; zero in every state | - | guessed |
| cartridge EEPROM | 0x060 | 0x06 | two-word record | Marker word then 2 words from the same work area as the stage flags; not written in any recorded play; meaning unknown | u16le marker + 2 x u16le | likely |
| cartridge EEPROM | 0x066 | 0x3a | unknown | Not touched by any routine found; zero in every state | - | guessed |
| cartridge EEPROM | 0x0a0 | 0x16 | name/record block | Marker word then 10 words; default when absent is the text "##" (possibly a player name or record holder); not written in any recorded play | u16le marker + 20 bytes | likely |
| cartridge EEPROM | 0x0b6 | 0x14a | unknown | Not touched by any routine found; zero in every state | - | guessed |
| cartridge EEPROM | 0x200 | 0x1f8 | MAP 1 tiles | Edited stage MAP 1: 28 columns x 18 rows, one byte per cell, row by row from the top-left. 0 = empty, 5 = solid frame block (the editor border: left/right columns and bottom row), 4 = brick block placed by the player; other values are other tile types | u8 tile codes, 28x18 row-major | confirmed (layout); likely (tile code meanings) |
| cartridge EEPROM | 0x3f8 | 0x02 | MAP 1 music | Background music choice for MAP 1 (one of 4 tunes picked in the editor), 0-3 | u16le (high byte 0) | likely |
| cartridge EEPROM | 0x3fa | 0x04 | MAP 1 checksum | CRC-32 of bytes 0x200-0x3f9 (standard reflected CRC-32: polynomial 0xEDB88320, start 0xFFFFFFFF, final inversion); low word first, then high word | u32 as two u16le words (low, high) | confirmed |
| cartridge EEPROM | 0x3fe | 0x02 | MAP 1 valid marker | 0x974C when MAP 1 holds a map (bytes 4C 97); 0x96B3 is written first while saving, so an interrupted save reads as empty | u16le magic | confirmed |
| cartridge EEPROM | 0x400 | 0x1f8 | MAP 2 tiles | Edited stage MAP 2, same layout as MAP 1 (28x18 cells, row by row). In the verified save: frame of 5s plus four brick blocks (4) in the top-left corner | u8 tile codes, 28x18 row-major | confirmed (layout); likely (tile code meanings) |
| cartridge EEPROM | 0x5f8 | 0x02 | MAP 2 music | Background music choice for MAP 2, 0-3 (0 in the verified save) | u16le (high byte 0) | likely |
| cartridge EEPROM | 0x5fa | 0x04 | MAP 2 checksum | CRC-32 of bytes 0x400-0x5f9, as for MAP 1 (verified save: 0xE9883AF6 stored as F6 3A 88 E9) | u32 as two u16le words (low, high) | confirmed |
| cartridge EEPROM | 0x5fe | 0x02 | MAP 2 valid marker | 0x974C when MAP 2 holds a map | u16le magic | confirmed |
| cartridge EEPROM | 0x600 | 0x200 | unknown | Unused in every state; the map routines address slot n at (n+1)*0x200 but the editor only offers MAP 1 and MAP 2 | - | likely |
| built-in EEPROM | 0x000 | 0x80 | console owner data | Console owner profile (name, birthday etc.), not written by this game; unchanged from power-on in every state | console format | confirmed |

## Saved fields (0)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|

## Game code that changes saved values (19)

| Address | Name | Updates |
|---|---|---|
| 8000:61da | save_edit_map | EEPROM slot (n+1)*0x200 bytes (marker,  map,  music,  CRC) |
| 8000:6229 | load_edit_map | edit_map_buffer,  map_width/height,  edit_map_music |
| 8000:61c3 | edit_map_exists | flags (ZF) |
| 8000:628b | invalidate_edit_map | EEPROM slot marker |
| 8000:632d | edit_slot_word_base | BX |
| 8000:7ab4 | crc32 | DX:AX |
| 8000:6307 | eeprom_write_word_verified | cart EEPROM word BX |
| 8000:6326 | eeprom_read_word | AX |
| 8000:0c19 | eeprom_write_word | cart EEPROM |
| 8000:0bfe | eeprom_read_word | AX |
| 8000:0be4 | eeprom_write_enable | cart EEPROM |
| 8000:6a1a | save_options | EEPROM words 0-7 |
| 8000:6a69 | load_options | 0300 fields |
| 8000:6b2a | save_stage_flags | EEPROM words 0x20-0x29 |
| 8000:6ad3 | load_stage_flags | 0591 |
| 8000:6bd7 | save_word30_block | EEPROM words 0x30-0x32 |
| 8000:6baa | load_word30_block | 0591 |
| 8000:6c2d | save_name_record | EEPROM words 0x50-0x5a |
| 8000:6bfd | load_name_record | 068c |

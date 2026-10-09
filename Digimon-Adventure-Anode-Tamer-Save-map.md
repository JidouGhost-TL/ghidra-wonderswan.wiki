# Digimon Adventure: Anode Tamer: save map

Part of [Digimon Adventure: Anode Tamer](Digimon-Adventure-Anode-Tamer#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (50 fields, 12 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 0x6000 | game work memory | Everything below 5FD7 is live game memory (the game runs out of the save chip); the save is the copy at 6000 | - | confirmed |
| cartridge SRAM | 5fd7 | 0x29 | work area below save | Not save data: written on every power-on even with blank memory and never read back before being rewritten; most likely the top of the game stack | - | likely |
| cartridge SRAM | 6000 | 0x1 | slot0 start marker | Start marker of the first save copy, always 02; a copy without it is treated as empty | u8 const 0x02 | confirmed |
| cartridge SRAM | 6001 | 0x2 | slot0 length | Length of the saved data block that follows (always 0B1F = 2847 bytes) | u16le | confirmed |
| cartridge SRAM | 6003 | 0x10 | game tag | Fixed game tag text "ﾓﾝﾓﾝﾃﾞｼﾞﾓﾝ V002" (half-width katakana + ASCII) copied from the ROM; loading rejects a copy whose tag does not match | sjis half-width/ascii | confirmed |
| cartridge SRAM | 6013 | 0x1 | resume mode | Where Continue resumes: 0 = on the field map (normal save from the menu), other values set by other save paths (2 is written by a second saving routine) | u8 | likely |
| cartridge SRAM | 6014 | 0x4 | unknown 0a4c | Unknown 4-byte value (zero in both natural saves) | u32le? | guessed |
| cartridge SRAM | 6018 | 0x4 | battle counter | Counter added to in battles (+1 or +3 per event) and capped at 10000, reset to 0 when used up; 13 in the natural save | u32le | likely |
| cartridge SRAM | 601c | 0x870 | Digimon list | 30 Digimon records of 0x48 bytes each (only the first is used in the natural save); details per byte below for record 0 | 30 x 72-byte records | confirmed |
| cartridge SRAM | 601c | 0x1 | record: in use | 1 = this record holds a Digimon, 0 = empty | u8 | confirmed |
| cartridge SRAM | 601d | 0x1 | record: species | Species number of the Digimon (2 in the natural save); used to mark that species as owned in the species table | u8 | confirmed |
| cartridge SRAM | 601e | 0x1 | record: byte 2 | Unknown; FF in every empty record, 0A in the used one | u8 | guessed |
| cartridge SRAM | 601f | 0x21 | record: bytes 03-23 | Unknown Digimon data (likely name and stats; text uses the game's own character codes) | unknown | guessed |
| cartridge SRAM | 6040 | 0x2 | record: walk counters | Two counters that rose together while walking on the map (1 -> 7 between the two natural saves) | u8 x2 | likely |
| cartridge SRAM | 6042 | 0x22 | record: bytes 26-47 | Unknown Digimon data (FF/00 pairs in the used record) | unknown | guessed |
| cartridge SRAM | 688c | 0x20 | unknown 4082 | Unknown 32-byte list (02 then FF fill in the natural save) | u8[32] | guessed |
| cartridge SRAM | 68ac | 0x1 | unknown 40aa | Unknown count-like byte (1 in the natural save) | u8 | guessed |
| cartridge SRAM | 68ad | 0x1 | Digimon count | Number of used records in the Digimon list (1) | u8 | confirmed |
| cartridge SRAM | 68ae | 0x3 | unknown 0a30 | Unknown 3 bytes (FF FF FF) | u8[3] | guessed |
| cartridge SRAM | 68b1 | 0x1 | unknown 0a34 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 68b2 | 0x1 | unknown 0a2e | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 68b3 | 0x12 | event triggers | 18 event trigger flags; a value of 1 starts the matching story event once (first is 1 in the natural save) | u8[18] | likely |
| cartridge SRAM | 68c5 | 0x1 | Digimon capacity | How many Digimon the player may hold; story events raise it by 2, 3 or 5 (8 in the natural save) | u8 | likely |
| cartridge SRAM | 68c6 | 0x71 | species table | One byte per species (113): 2 = owned (set from the Digimon list), 1 = other state (likely seen) | u8[113] | likely |
| cartridge SRAM | 6937 | 0x49 | unknown 13b2 | Unknown 73 bytes (all zero) | u8[73] | guessed |
| cartridge SRAM | 6980 | 0x71 | unknown 0a56 | Unknown 113 bytes, one per species (all zero) | u8[113] | guessed |
| cartridge SRAM | 69f1 | 0xd8 | unknown 0950 | Unknown 216 bytes (all zero); 0x48-stride uses of nearby addresses suggest records | u8[216] | guessed |
| cartridge SRAM | 6ac9 | 0xb | unknown 0a36 | Unknown 11 bytes (zero) | u8[11] | guessed |
| cartridge SRAM | 6ad4 | 0x1 | map number | Map the player is on (4 = the desk area in the natural save) | u8 | likely |
| cartridge SRAM | 6ad5 | 0x1 | player X | Player X position on the map (0x58 at the desk) | u8 | likely |
| cartridge SRAM | 6ad6 | 0x1 | player Y | Player Y position on the map (0x48 at the desk) | u8 | likely |
| cartridge SRAM | 6ad7 | 0x12 | unknown 2864 | 18 bytes counting 00..11 in the natural save (an order/permutation table) | u8[18] | guessed |
| cartridge SRAM | 6ae9 | 0x1 | unknown 2858 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6aea | 0xc | event done flags | 12 flags set to 1 when a story event has been played | u8[12] | likely |
| cartridge SRAM | 6af6 | 0x1 | unknown 2958 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6af7 | 0x14 | unknown 4388 | Unknown 20 bytes (5F E3 3A then FF and 00) | u8[20] | guessed |
| cartridge SRAM | 6b0b | 0x1 | unknown 2a10 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6b0c | 0x1 | unknown 29f4 | Unknown byte (0x1E); story events set it (to 0x1F in one) | u8 | guessed |
| cartridge SRAM | 6b0d | 0x1 | unknown 0a2c | Unknown byte (0); compared with 4 and 13 by battle and resume code (likely a chapter/area number) | u8 | guessed |
| cartridge SRAM | 6b0e | 0x1 | unknown 0a2a | Unknown byte (0); checked together with the previous byte | u8 | guessed |
| cartridge SRAM | 6b0f | 0x6 | unknown 0946-094b | Three unknown 16-bit values (zero) | u16le x3 | guessed |
| cartridge SRAM | 6b15 | 0x6 | unknown 133a-133f | Three unknown 16-bit values (zero) | u16le x3 | guessed |
| cartridge SRAM | 6b1b | 0x3 | unknown 4302 | Unknown 3 bytes (FF FF FF) | u8[3] | guessed |
| cartridge SRAM | 6b1e | 0x4 | unknown 287e-2881 | Two unknown 16-bit values (zero) | u16le x2 | guessed |
| cartridge SRAM | 6b22 | 0x1 | slot0 end marker | End marker, always 03 | u8 const 0x03 | confirmed |
| cartridge SRAM | 6b23 | 0x2 | slot0 checksum | CRC-16/KERMIT (poly 0x1021 reflected, start 0) over the length field, data and end marker (slot bytes 1..0xB22), stored low byte first | u16le | confirmed |
| cartridge SRAM | 6b25 | 0x4 | slot0 padding | Unused gap between copies (zero) | - | confirmed |
| cartridge SRAM | 6b29 | 0xb29 | slot1 (backup copy) | Second identical copy with the same layout as 6000-6B28; written right after the first on every save; read only when the first copy is missing, damaged or has the wrong tag | same as slot0 | confirmed |
| cartridge SRAM | 7652 | 0x1ae | gap after save | Unused by the save (zero) | - | likely |
| cartridge SRAM | 7800 | 0x10 | gift buffer | 16 bytes checked at power-on against the game tag; when they match and there is room, one extra Digimon record is added to the list and the game saves itself, then the buffer is cleared (likely a link/download gift mailbox) | u8[16] | likely |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x16000-16b28 | 2857 | save_copy0 | code d000:53eb; recomputed CRC | d000:53eb |
| 0x16b29-17651 | 2857 | save_copy1 | code d000:53eb param 1 | d000:53eb |

## Game code that changes saved values (13)

| Address | Name | Updates |
|---|---|---|
| d000:55d7 | save_game | save_staging, save_copy0, save_copy1 |
| d000:53eb | write_save_copy | save_copy0/1 |
| d000:5538 | check_save_copy | - |
| d000:54d4 | read_save_copy | save_staging |
| d000:5805 | load_game | all live save vars,  digimon_count,  gift_mailbox |
| d000:0580 | crc16_kermit | - |
| d000:05ac | crc16_step | - |
| f000:f216 | far_memcpy | - |
| f000:0ca9 | mark_owned_species | species_table |
| d000:7129 | menu_save_handler | resume_mode |
| d000:a465 | special_save | resume_mode |
| d000:8df4 | story_event_handler | event_done, digimon_capacity, digimon_count, battle_counter, player_x, player_y, var_29f4 |
| e000:c3d9 | battle_score | battle_counter |

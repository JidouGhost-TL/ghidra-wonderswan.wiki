# Digimon Adventure 02: Tag Tamers: save map

Part of [Digimon Adventure 02: Tag Tamers](Digimon-Adventure-02-Tag-Tamers#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (70 fields, 20 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 0x6000 | game work memory | Everything below 6000 is the live game memory (the game keeps its working variables in the save chip); not part of the save itself | - | confirmed |
| cartridge SRAM | 6000 | 0x1 | copy 0 start marker | Start marker of the first save copy; always 02. A copy without it counts as empty | u8 const 0x02 | confirmed |
| cartridge SRAM | 6001 | 0x2 | copy 0 length | Length of the data block that follows: always 0FA7 (4007 bytes) | u16le | confirmed |
| cartridge SRAM | 6003 | 0x10 | game tag | Fixed game tag text "ﾃﾞｼﾞｱﾄﾞ02_V0001" (bytes C3 DE BC DE B1 C4 DE 30 32 5F 56 30 30 30 31 00) copied from the ROM; loading rejects a copy whose tag does not match | half-width katakana/ascii | confirmed |
| cartridge SRAM | 6013 | 0x1 | unknown 0938 | Unknown byte (0 in all saves); cleared when a new game starts | u8 | guessed |
| cartridge SRAM | 6014 | 0x13b | tamer 0 (player) Digimon party | 3 Digimon records of 0x69 (105) bytes each for tamer 0; first record holds ブイモン (Veemon) in the natural save, the other two are empty | 3 x 105-byte records | confirmed |
| cartridge SRAM | 6014 | 0x1 | record: in use | 1 = this slot holds a Digimon, 0 = empty | u8 | likely |
| cartridge SRAM | 6015 | 0x1 | record: species | Species number of the Digimon (BE for Veemon, C5 for Wormmon); also copied to +23 | u8 | likely |
| cartridge SRAM | 6016 | 0x1 | record: byte 2 | Unknown (0) | u8 | guessed |
| cartridge SRAM | 6017 | 0x6 | record: name | Digimon name in the game's own character codes (kana in syllabary order from 5A=ア, 87=ン, AB=ー), FF terminated | game charset, FF end | confirmed |
| cartridge SRAM | 601d | 0x8 | record: stat pairs 1 | Four 16-bit values in current/maximum pairs (0120,0120,0020,0020); likely hit points and a second points value | u16le x4 | guessed |
| cartridge SRAM | 6025 | 0xc | record: stat block 2 | More stats in pairs (000E,000E, 14 14, 32 32 or 2D 2D, 0058,0058); likely level/attack-type values | mixed | guessed |
| cartridge SRAM | 6031 | 0x1 | record: byte 1D | Set to FF for every slot when a new game starts | u8 | likely |
| cartridge SRAM | 6032 | 0x2 | record: flags | Flag word; bit 0x2000 set when the starting partner is created | u16le bitflags | likely |
| cartridge SRAM | 6034 | 0x1 | record: byte 20 | Set to 2 for the starting partner | u8 | guessed |
| cartridge SRAM | 6035 | 0x4 | record: species words | Two 16-bit values (00BD and 00BE for Veemon; 0000 and 00C5 for Wormmon), likely previous/next or base species | u16le x2 | guessed |
| cartridge SRAM | 6039 | 0x42 | record: bytes 25-66 | Unknown Digimon data (small values 0-3 then FF fill; likely learned moves or growth flags) | u8[] | guessed |
| cartridge SRAM | 607b | 0x2 | record: step counter | Counter that rises while walking with this Digimon (2 -> 27 -> 314 over the three natural saves) | u16le | likely |
| cartridge SRAM | 614f | 0x13b | tamer 1 (second tamer) Digimon party | 3 Digimon records of 0x69 (105) bytes each for tamer 1; first record holds ワームモン (Wormmon) in the natural save, the other two are empty | 3 x 105-byte records | confirmed |
| cartridge SRAM | 614f | 0x1 | record: in use | 1 = this slot holds a Digimon, 0 = empty | u8 | likely |
| cartridge SRAM | 6150 | 0x1 | record: species | Species number of the Digimon (BE for Veemon, C5 for Wormmon); also copied to +23 | u8 | likely |
| cartridge SRAM | 6151 | 0x1 | record: byte 2 | Unknown (0) | u8 | guessed |
| cartridge SRAM | 6152 | 0x6 | record: name | Digimon name in the game's own character codes (kana in syllabary order from 5A=ア, 87=ン, AB=ー), FF terminated | game charset, FF end | confirmed |
| cartridge SRAM | 6158 | 0x8 | record: stat pairs 1 | Four 16-bit values in current/maximum pairs (0120,0120,0020,0020); likely hit points and a second points value | u16le x4 | guessed |
| cartridge SRAM | 6160 | 0xc | record: stat block 2 | More stats in pairs (000E,000E, 14 14, 32 32 or 2D 2D, 0058,0058); likely level/attack-type values | mixed | guessed |
| cartridge SRAM | 616c | 0x1 | record: byte 1D | Set to FF for every slot when a new game starts | u8 | likely |
| cartridge SRAM | 616d | 0x2 | record: flags | Flag word; bit 0x2000 set when the starting partner is created | u16le bitflags | likely |
| cartridge SRAM | 616f | 0x1 | record: byte 20 | Set to 2 for the starting partner | u8 | guessed |
| cartridge SRAM | 6170 | 0x4 | record: species words | Two 16-bit values (00BD and 00BE for Veemon; 0000 and 00C5 for Wormmon), likely previous/next or base species | u16le x2 | guessed |
| cartridge SRAM | 6174 | 0x42 | record: bytes 25-66 | Unknown Digimon data (small values 0-3 then FF fill; likely learned moves or growth flags) | u8[] | guessed |
| cartridge SRAM | 61b6 | 0x2 | record: step counter | Counter that rises while walking with this Digimon (2 -> 27 -> 314 over the three natural saves) | u16le | likely |
| cartridge SRAM | 628a | 0x1 | tamer 0 value 0d3e | Per-tamer byte computed at new game (1 in all saves) | u8 | guessed |
| cartridge SRAM | 628b | 0x1 | tamer 1 value 0d3f | Same for the second tamer (1) | u8 | guessed |
| cartridge SRAM | 628c | 0xe5 | tamer 0 species table | One byte per Digimon species (229) for the player; all 0 in the natural saves; a test switch in the code fills it with 1, so likely the seen/owned list | u8[229] | guessed |
| cartridge SRAM | 6371 | 0xe5 | tamer 1 species table | Same 229-byte species table for the second tamer | u8[229] | guessed |
| cartridge SRAM | 6456 | 0x2 | unknown 09ba | Two unknown bytes (0) | u8 x2 | guessed |
| cartridge SRAM | 6458 | 0x1 | game started flag | Set to 1 when a new game is begun (1 in all saves) | u8 | likely |
| cartridge SRAM | 6459 | 0x207 | Digimon exchange area | Area with a count byte (0), three 3-byte entries (FFFF + byte, empty) and three 105-byte Digimon records; likely the Digimon received/returned at the server-room terminal | mixed | guessed |
| cartridge SRAM | 6660 | 0x8b | tamer 0 record | 139-byte record for the player (リョウ / Ryo) | record | confirmed |
| cartridge SRAM | 6660 | 0x4 | tamer: two words | Two 16-bit values cleared at new game (0); possibly money/points | u16le x2 | guessed |
| cartridge SRAM | 6664 | 0x4 | tamer: bytes 4-7 | Unknown (0) | u8[4] | guessed |
| cartridge SRAM | 6668 | 0x63 | tamer: item bag | 33 item slots of 3 bytes: item number (16-bit, FFFF = empty) and count; player starts with items 1 and 2, Ken with items 4 and 0D | 33 x (u16le item, u8 count) | likely |
| cartridge SRAM | 66cb | 0x6 | tamer: party order | 3 pairs (0,slot): order of the 3 party slots | u8 pairs | likely |
| cartridge SRAM | 66d1 | 0x2 | tamer: bytes 71-72 | Unknown (0) | u8 x2 | guessed |
| cartridge SRAM | 66d3 | 0x6 | tamer: location | Where the tamer stands: area, map, sub-map, ?, X, Y. New game puts the player at 02 0E 02 03 06 06 and Ken at 05 0F 01 02 08 06; map byte changed 0E->04 on leaving the start room and 02->03 on entering the larger hub, X/Y changed with walking | u8[6] | likely |
| cartridge SRAM | 66d9 | 0x2 | tamer: bytes 79-7A | Byte 7A flips 0/1 during walking (likely facing or moving state); cleared at new game | u8 x2 | guessed |
| cartridge SRAM | 66db | 0xa | tamer: bytes 7B-84 | Unknown (0); 82 is read by the field code | u8[10] | guessed |
| cartridge SRAM | 66e5 | 0x6 | tamer: name | Tamer name in the game's own character codes, FF terminated (リョウ for the player, ケン for the second tamer) | game charset, FF end | confirmed |
| cartridge SRAM | 66eb | 0x8b | tamer 1 record | 139-byte record for the second tamer (ケン / Ken) | record | confirmed |
| cartridge SRAM | 66eb | 0x4 | tamer: two words | Two 16-bit values cleared at new game (0); possibly money/points | u16le x2 | guessed |
| cartridge SRAM | 66ef | 0x4 | tamer: bytes 4-7 | Unknown (0) | u8[4] | guessed |
| cartridge SRAM | 66f3 | 0x63 | tamer: item bag | 33 item slots of 3 bytes: item number (16-bit, FFFF = empty) and count; player starts with items 1 and 2, Ken with items 4 and 0D | 33 x (u16le item, u8 count) | likely |
| cartridge SRAM | 6756 | 0x6 | tamer: party order | 3 pairs (0,slot): order of the 3 party slots | u8 pairs | likely |
| cartridge SRAM | 675c | 0x2 | tamer: bytes 71-72 | Unknown (0) | u8 x2 | guessed |
| cartridge SRAM | 675e | 0x6 | tamer: location | Where the tamer stands: area, map, sub-map, ?, X, Y. New game puts the player at 02 0E 02 03 06 06 and Ken at 05 0F 01 02 08 06; map byte changed 0E->04 on leaving the start room and 02->03 on entering the larger hub, X/Y changed with walking | u8[6] | likely |
| cartridge SRAM | 6764 | 0x2 | tamer: bytes 79-7A | Byte 7A flips 0/1 during walking (likely facing or moving state); cleared at new game | u8 x2 | guessed |
| cartridge SRAM | 6766 | 0xa | tamer: bytes 7B-84 | Unknown (0); 82 is read by the field code | u8[10] | guessed |
| cartridge SRAM | 6770 | 0x6 | tamer: name | Tamer name in the game's own character codes, FF terminated (リョウ for the player, ケン for the second tamer) | game charset, FF end | confirmed |
| cartridge SRAM | 6776 | 0x3b1 | tamer 0 Digimon storage | 9 Digimon records of 105 bytes for tamer 0 (all empty in the natural saves); likely the Digimon kept in storage | 9 x 105-byte records | likely |
| cartridge SRAM | 6b90 | 0x3b1 | tamer 1 Digimon storage | 9 Digimon records of 105 bytes for tamer 1 (all empty in the natural saves); likely the Digimon kept in storage | 9 x 105-byte records | likely |
| cartridge SRAM | 6f41 | 0x69 | unused tail of data block | Last 105 bytes of the data block are not filled by the save routine (zero in every save; whatever was in the buffer) | - | confirmed |
| cartridge SRAM | 6faa | 0x1 | copy 0 end marker | End marker of the data block; always 03 | u8 const 0x03 | confirmed |
| cartridge SRAM | 6fab | 0x2 | copy 0 checksum | CRC-16 (KERMIT variant, table driven) over length + data + end marker, stored high byte of the routine result first (= KERMIT CRC low byte first) | u16 big-endian of table CRC | confirmed |
| cartridge SRAM | 6fad | 0x3a | copy 0 padding | Unused space after the copy (always zero) | - | likely |
| cartridge SRAM | 6fe7 | 0x1 | copy 1 start marker | Start marker of the second (backup) copy, identical to the first; always 02. A copy without it counts as empty | u8 const 0x02 | confirmed |
| cartridge SRAM | 6fe8 | 0x2 | copy 1 length | Length of the data block that follows: always 0FA7 (4007 bytes) | u16le | confirmed |
| cartridge SRAM | 6fea | 0xfa7 | copy 1 data | Same data block as copy 0 (fields listed for copy 0 apply at +0xFE7) | same as copy 0 | confirmed |
| cartridge SRAM | 7f91 | 0x1 | copy 1 end marker | End marker of the data block; always 03 | u8 const 0x03 | confirmed |
| cartridge SRAM | 7f92 | 0x2 | copy 1 checksum | CRC-16 (KERMIT variant, table driven) over length + data + end marker, stored high byte of the routine result first (= KERMIT CRC low byte first) | u16 big-endian of table CRC | confirmed |
| cartridge SRAM | 7f94 | 0x6c | copy 1 padding | Unused space after the copy (always zero) | - | likely |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x16000-16fe6 | 4071 | save_copy0 | code d000:7d79; recomputed CRC | d000:7d79 |
| 0x16fe7-17fcd | 4071 | save_copy1 | code d000:7d79 DL=1 | d000:7d79 |

## Game code that changes saved values (9)

| Address | Name | Updates |
|---|---|---|
| d000:7f65 | save_game | save_staging, save_copy0, save_copy1 |
| d000:7d79 | write_save_copy | save_copy0/1 |
| d000:7ec6 | check_save_copy | - |
| d000:7e62 | read_save_copy | save_staging |
| d000:80b2 | load_game | live vars (inverse of save_game) |
| d000:04d8 | crc16 | - |
| d000:7b98 | new_game_init | party_tamer0/1, species_tamer0/1, tamer0_val, tamer1_val, var_0938 |
| d000:7b88 | new_game | game_started |
| e000:74e3 | init_tamers | tamer0_record, tamer1_record, exchange_area, storage_tamer0/1, var_0938 |

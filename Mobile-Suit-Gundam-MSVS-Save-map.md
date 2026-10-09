# Mobile Suit Gundam MSVS: save map

Part of [Mobile Suit Gundam MSVS](Mobile-Suit-Gundam-MSVS#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (47 fields, 25 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x7000 | work memory | Game working memory (the game uses battery memory as extra RAM). Not the save itself: it is re-initialised or overwritten by the game; the live copy of the save image at 0x0B2E-0x0E21 and the live variables it is built from also sit here, but at power-on the game reloads them from the save slots below | - | confirmed |
| cartridge SRAM | 0x7000 | 0x1 | slotA start mark | Start marker of save copy A, always 0x02; the loader rejects the copy if it differs | u8 | confirmed |
| cartridge SRAM | 0x7001 | 0x2 | slotA length | Length of the save image that follows: 0x02F4 (756) bytes | u16le | confirmed |
| cartridge SRAM | 0x7003 | 0x2F4 | save image | Save image (756 bytes), a byte-for-byte copy of the packed image at work memory 0x0B2E. Rows below give its fields at copy A | struct | confirmed |
| cartridge SRAM | 0x7003 | 0x1 | ms deck1 type | Mobile suit in deck slot 1: index into the game's mobile-suit catalogue (0 = empty slot when the count below is smaller). Natural save holds 29 (MS-06F), 2 (RX-75), 36 (MS-06M) in slots 1-3 | u8 (catalogue index) | likely |
| cartridge SRAM | 0x7004 | 0x2E | ms deck1 data | Rest of deck slot 1 record (47 bytes in all): mobile-suit state such as durability and parts; layout not decoded | bytes | guessed |
| cartridge SRAM | 0x7032 | 0x1 | ms deck2 type | Mobile suit in deck slot 2: index into the game's mobile-suit catalogue (0 = empty slot when the count below is smaller). Natural save holds 29 (MS-06F), 2 (RX-75), 36 (MS-06M) in slots 1-3 | u8 (catalogue index) | likely |
| cartridge SRAM | 0x7033 | 0x2E | ms deck2 data | Rest of deck slot 2 record (47 bytes in all): mobile-suit state such as durability and parts; layout not decoded | bytes | guessed |
| cartridge SRAM | 0x7061 | 0x1 | ms deck3 type | Mobile suit in deck slot 3: index into the game's mobile-suit catalogue (0 = empty slot when the count below is smaller). Natural save holds 29 (MS-06F), 2 (RX-75), 36 (MS-06M) in slots 1-3 | u8 (catalogue index) | likely |
| cartridge SRAM | 0x7062 | 0x2E | ms deck3 data | Rest of deck slot 3 record (47 bytes in all): mobile-suit state such as durability and parts; layout not decoded | bytes | guessed |
| cartridge SRAM | 0x7090 | 0x1 | ms deck4 type | Mobile suit in deck slot 4: index into the game's mobile-suit catalogue (0 = empty slot when the count below is smaller). Natural save holds 29 (MS-06F), 2 (RX-75), 36 (MS-06M) in slots 1-3 | u8 (catalogue index) | likely |
| cartridge SRAM | 0x7091 | 0x2E | ms deck4 data | Rest of deck slot 4 record (47 bytes in all): mobile-suit state such as durability and parts; layout not decoded | bytes | guessed |
| cartridge SRAM | 0x70BF | 0x1 | ms deck5 type | Mobile suit in deck slot 5: index into the game's mobile-suit catalogue (0 = empty slot when the count below is smaller). Natural save holds 29 (MS-06F), 2 (RX-75), 36 (MS-06M) in slots 1-3 | u8 (catalogue index) | likely |
| cartridge SRAM | 0x70C0 | 0x2E | ms deck5 data | Rest of deck slot 5 record (47 bytes in all): mobile-suit state such as durability and parts; layout not decoded | bytes | guessed |
| cartridge SRAM | 0x70EE | 0x1 | ms deck count | Number of mobile suits in the deck (3 in the natural save) | u8 | likely |
| cartridge SRAM | 0x70EF | 0x4 | money | Money. Purchases are refused when the price (catalogue byte +0x28) is above it, purchases subtract from it, battle rewards add to it; kept between 0 and 9,999,999. Natural save: 2600 | u32le | confirmed |
| cartridge SRAM | 0x70F3 | 0x1 | unknown b1e | Unknown byte (copied from work 0x0B1E, used widely in game code); 0 in the natural save | u8 | guessed |
| cartridge SRAM | 0x70F4 | 0x1 | progress level | Progress level: the shop/list only offers catalogue mobile suits whose required level (catalogue byte +0x4F) is at or below this value; at load a value of 22 or more switches a game mode flag. 0 in the natural save | u8 | likely |
| cartridge SRAM | 0x70F5 | 0x1 | special unlock bits | Bit flags that unlock special catalogue entries (bit 0 for entry 0x47, bit 1 for entry 0x46). 0 in the natural save | bitflags | likely |
| cartridge SRAM | 0x70F6 | 0x4C | ms type flags a | One byte per catalogue mobile suit (76 entries): 1 = available. A start-up input code sets all 76 to 1 together with 100000 money. Natural save: entries 0, 2, 10, 28, 36, 59 set | u8[76] | likely |
| cartridge SRAM | 0x7142 | 0x4C | ms type flags b | Second one-byte-per-catalogue-entry table (76 entries). Natural save: entries 29, 30, 35 set; meaning not decoded | u8[76] | guessed |
| cartridge SRAM | 0x718E | 0x156 | pilots | Three pilot records of 0x72 (114) bytes: pilot n (1..3) at 0x718E + (n-1)*0x72. Rows below give pilot 1; pilots 2 and 3 use the same layout (pilot 2 confirmed by a second registration) | struct[3] | confirmed |
| cartridge SRAM | 0x718E | 0x1 | pilot1 registered | 1 = this pilot slot is registered (0 = empty; empty slots keep Status and the VS/COM modes greyed out) | u8 | confirmed |
| cartridge SRAM | 0x718F | 0x2B | pilot1 name | Pilot name, up to 43 bytes, rest filled with 0xFF. Each hiragana character is the byte 0x26 followed by the half-width katakana code of the same sound (JIS X 0201), with a separate 0xDE for the voiced mark: "あ" = 26 B1, "あぞ" = 26 B1 26 BF DE | bytes (0x26 + JIS X 0201 kana), 0xFF fill | confirmed |
| cartridge SRAM | 0x71BA | 0x1 | pilot1 portrait | Portrait chosen on the character select screen, 0-based in reading order (0 = top left, 3 = second row right) | u8 | confirmed |
| cartridge SRAM | 0x71BB | 0x1 | pilot1 age | Age | u8 | confirmed |
| cartridge SRAM | 0x71BC | 0x1 | pilot1 career | Career chosen at registration: 0 民間人 (civilian), 1 MS候補生 (MS cadet), 2 MS兵, 3 宇宙軍航空兵, 4 地球軍機甲兵, 5 地球軍水兵; decides the starting rank and stat rolls | u8 | confirmed |
| cartridge SRAM | 0x71BD | 0x1 | pilot1 rank | Rank: 0 二等兵 (private 2nd class), 1 一等兵 (private 1st class); higher values not seen | u8 | confirmed |
| cartridge SRAM | 0x71BE | 0x1 | pilot1 mission ability | 作戦遂行力 (mission ability), shown on Status | u8 | confirmed |
| cartridge SRAM | 0x71BF | 0x1 | pilot1 personality | 性格 (personality): 1 通常 (normal), 2 積極的 (aggressive) | u8 | confirmed |
| cartridge SRAM | 0x71C0 | 0x1 | pilot1 intuition | 直感 (intuition) | u8 | confirmed |
| cartridge SRAM | 0x71C1 | 0x1 | pilot1 piloting | 操縦 (piloting) | u8 | confirmed |
| cartridge SRAM | 0x71C2 | 0x1 | pilot1 short range | 近距離攻撃 (short-range attack) | u8 | confirmed |
| cartridge SRAM | 0x71C3 | 0x1 | pilot1 mid range | 中距離攻撃 (mid-range attack) | u8 | confirmed |
| cartridge SRAM | 0x71C4 | 0x1 | pilot1 long range | 遠距離攻撃 (long-range attack) | u8 | confirmed |
| cartridge SRAM | 0x71C5 | 0x4 | pilot1 aptitude | 適性 (aptitude) for space, ground, air, water, one byte each; a new pilot starts with 2 in all four, shown as C | u8[4] | likely |
| cartridge SRAM | 0x71C9 | 0x10 | pilot1 ms potential | ポテンシャル (potential) per mobile-suit type family, 16 bytes, all 0 for a new pilot (Status page 2 lists RB-79, RX-75, RX-77, RX-78, RGM-79, RAG-79, ... MS-06 at 0) | u8[16] | likely |
| cartridge SRAM | 0x71D9 | 0x15 | pilot1 unknown 4b | Unknown, 0 for a new pilot | bytes | guessed |
| cartridge SRAM | 0x71EE | 0x12 | pilot1 battle counters | Counters cleared at registration (word +0x60, four words +0x62, words +0x6A/+0x6C/+0x6E, bytes +0x70/+0x71); probably battle results; meaning not decoded | u16le/u8 | guessed |
| cartridge SRAM | 0x72E4 | 0x2 | counter b0a | Counter copied from work 0x0B0A (1 in the natural save; reset to 0 at new game, raised by one by the start-up input code); meaning not decoded | u16le | guessed |
| cartridge SRAM | 0x72E6 | 0x1 | unknown a4c | Unknown byte copied from work 0x0A4C (0 in the natural save) | u8 | guessed |
| cartridge SRAM | 0x72E7 | 0x10 | signature | Text "GUNDAM MSVS V12" plus a zero byte, copied from the cartridge; compared after loading, a mismatch makes the game start fresh | ascii | confirmed |
| cartridge SRAM | 0x72F7 | 0x1 | slotA end mark | End marker, always 0x03 | u8 | confirmed |
| cartridge SRAM | 0x72F8 | 0x2 | slotA checksum | CRC-16/KERMIT (reflected polynomial 0x1021 i.e. 0x8408, start value 0, no final xor; check value of "123456789" = 0x2189) over 0x7001..0x72F7 (length, image and end marker, 0x2F7 bytes); stored low byte first. Natural save: 0x9C51 stored as 51 9C | u16le | confirmed |
| cartridge SRAM | 0x72FA | 0x506 | unused a | Not written by the game (zero) | - | confirmed |
| cartridge SRAM | 0x7800 | 0x2FA | slotB copy | Copy B: same layout as copy A (0x7800 start mark, 0x7801 length, 0x7803 image, 0x7AF7 end mark, 0x7AF8 checksum); written right after copy A and used when copy A fails its checks | struct | confirmed |
| cartridge SRAM | 0x7AFA | 0x506 | unused b | Not written by the game (zero) | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x17000-172f9 | 0x2fa | sram_save_copy_a | code fd20:000d, fd20:0155; diff test saves; recomputed CRC | fd20:000d |
| 0x17800-17af9 | 0x2fa | sram_save_copy_b | code fd20:00bb, fd20:017c; diff A==B | fd20:000d |

## Game code that changes saved values (12)

| Address | Name | Updates |
|---|---|---|
| fd20:000d | save_write_copy | sram_save_copy_a (dl=0) / sram_save_copy_b (dl=1) |
| fd20:0155 | save_load | save_image (dest ax:bx) |
| fd20:01bf | save_check_copy | - (returns 0 ok,  1 bad start,  2 bad end,  3 bad CRC) |
| d000:0543 | crc16_kermit | - (returns CRC in ax) |
| d446:0007 | save_pack_unpack | al=0: save_image then save_write_copy x2; al=1: ms_deck,  money,  flags,  pilot_records,  counters,  loaded_signature |
| dd30:00b7 | boot_load_save | save_image,  live vars; new-game init when load fails |
| ecb0:00ce | pilot_register_stats | pilot_records[current_pilot_slot]: aptitude=2x4,  potential=0x16,  rank and stat rolls per career |
| ed10:0110 | pilot_register_finish | pilot_records counters +0x60..+0x71 cleared,  then save_pack_unpack(al=0) |
| f5a0:00c9 | money_add_clamped | money |
| d8d0:0036 | money_spend | money |
| d7f0:00e1 | shop_price_check | - |
| ff07:0004 | far_memcpy | dest ax:bx |

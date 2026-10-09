# One Piece: Treasure Wars: save map

Part of [One Piece: Treasure Wars](One-Piece-Treasure-Wars#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (46 fields, 17 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM (32 KiB) | 0x0000 | 0x10 | unused | Never written by the game; zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0010 | 0x10 | magic | Signature text "ONE-PIECE T_Wars". Checked at power-on; if it does not match, the whole save area is wiped and re-created (all three game slots marked empty) | ascii | confirmed |
| cartridge SRAM (32 KiB) | 0x0020 | 0x2 | header check | Check word for the shared header 0x0022-0x0095: bitwise NOT of the 16-bit sum of those 116 bytes | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x0022 | 0x10 | header reserved | Inside the checked header but never copied to or from memory; always zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0032 | 0x6 | header flags | Shared progress flags kept outside the game slots (loaded at power-on before the main menu). Byte 0x33 bit 0x80 was set by the time the first island started . The same 6 bytes plus the next 3 memory bytes are also mirrored into the console internal memory record (see internal EEPROM rows). Exact meaning of each bit not identified | bitflags[6] | likely |
| cartridge SRAM (32 KiB) | 0x0038 | 0x5a | header unused | Inside the checked header but never copied; always zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0092 | 0x4 | header unlocks | Four flag bytes summarising unlock/collection state: built bit by bit (0x80,0x40,...) from game flag queries numbered 0x10 and up, then saved with the header. Zero in all runs | bitflags[4] | likely |
| cartridge SRAM (32 KiB) | 0x0096 | 0x2 | slot0 check | Slot 0 = Story mode island-start copy: written when an island begins (first turn). Loaded when the player answers YES to "restart from the beginning of the saved island" (this is the verified load). Check word: bitwise NOT of the 16-bit sum of the next 0x50C bytes (whole slot after this word). An empty slot is stored as the correct value plus 1 so that it always fails the check | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x0098 | 0x1 | slot0 game mode | Game mode the slot belongs to (RAM 0x06B0). The save routine picks the slot as 0 or 1 + this value; mode 2 never saves. 0 in all runs (Story mode) | u8 | confirmed |
| cartridge SRAM (32 KiB) | 0x0099 | 0x7e | slot0 session | Game session state copied from memory 0x06B1-0x072E: dice/turn state, money-like counters and pointers. Bytes that changed between turns: +0x04, +0x06, +0x08, +0x0A, +0x21, +0x25..+0x28, +0x2C, +0x30 (+0x2C and +0x30 always equal: 0D,0A,01,19,1E over successive saves), +0x37..+0x38 (changes every save, random-like), +0x3B..+0x3C = last yes/no answer word (memory 0x06E9; FFFF none, 1 = yes) | u8[126] | guessed |
| cartridge SRAM (32 KiB) | 0x0117 | 0x2 | slot0 turn count | Turn counter of the current island (memory 0x072F): 0 during the first turn. While it is 0 in Story mode the game also writes slot 0 (island-start copy) | u16le | likely |
| cartridge SRAM (32 KiB) | 0x0119 | 0x6 | slot0 session tail | Last session bytes (memory 0x0731-0x0736): +0x85 = pointer to the acting character record (0x0733, set at 5000:2ace), +0x87 = copy of a sound/system setting byte (0x0112) taken at each save | u8[6] | guessed |
| cartridge SRAM (32 KiB) | 0x0121 | 0x230 | slot0 characters | Five records of 0x70 bytes (memory 0x0739), one per character on the board (players and opponents): positions, stats, items. Changed between turns | records u8[5][0x70] | guessed |
| cartridge SRAM (32 KiB) | 0x0351 | 0x6 | slot0 reserved | Inside the slot but skipped by both copy routines (belongs to the header flags area in memory); always zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0357 | 0x5a | slot0 area 0a97 | Memory 0x0A97-0x0AF0; zero in all runs | u8[90] | guessed |
| cartridge SRAM (32 KiB) | 0x03b1 | 0x100 | slot0 map table | Island board table (256 bytes, memory 0x0991): starts 03 00 01 01 01 01 11 11, rest per-square values; unchanged during the runs | u8[256] | guessed |
| cartridge SRAM (32 KiB) | 0x04b1 | 0x40 | slot0 board marks | Memory 0x0B00 (64 bytes): four 16-byte entries with 0xFF at +3; meaning unknown | u8[64] | guessed |
| cartridge SRAM (32 KiB) | 0x04f1 | 0x5 | slot0 order a | Five small numbers 0-4 (03 02 00 01 04): a shuffled order, probably turn order of the five characters | u8[5] | guessed |
| cartridge SRAM (32 KiB) | 0x04f6 | 0x5 | slot0 order b | Five small numbers (01 05 06 04 00); meaning unknown | u8[5] | guessed |
| cartridge SRAM (32 KiB) | 0x04fb | 0x1 | slot0 byte 0680 | Single setting byte (memory 0x0680; 0x20 in all runs) | u8 | guessed |
| cartridge SRAM (32 KiB) | 0x04fc | 0x1 | slot0 byte 0681 | Single byte (memory 0x0681; 0x0D in all runs, probably the island/stage number) | u8 | guessed |
| cartridge SRAM (32 KiB) | 0x04fd | 0xa7 | slot0 area 0bba | Memory 0x0BBA-0x0C60; zero in all runs | u8[167] | guessed |
| cartridge SRAM (32 KiB) | 0x05a4 | 0x2 | slot1 check | Slot 1 = Story mode in-progress save: rewritten at turn changes and when the player saves from the in-game menu . Loaded when the player answers NO to restarting the island. Check word: bitwise NOT of the 16-bit sum of the next 0x50C bytes (whole slot after this word). An empty slot is stored as the correct value plus 1 so that it always fails the check | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x05a6 | 0x1 | slot1 game mode | Game mode the slot belongs to (RAM 0x06B0). The save routine picks the slot as 0 or 1 + this value; mode 2 never saves. 0 in all runs (Story mode) | u8 | confirmed |
| cartridge SRAM (32 KiB) | 0x05a7 | 0x7e | slot1 session | Game session state copied from memory 0x06B1-0x072E: dice/turn state, money-like counters and pointers. Bytes that changed between turns: +0x04, +0x06, +0x08, +0x0A, +0x21, +0x25..+0x28, +0x2C, +0x30 (+0x2C and +0x30 always equal: 0D,0A,01,19,1E over successive saves), +0x37..+0x38 (changes every save, random-like), +0x3B..+0x3C = last yes/no answer word (memory 0x06E9; FFFF none, 1 = yes) | u8[126] | guessed |
| cartridge SRAM (32 KiB) | 0x0625 | 0x2 | slot1 turn count | Turn counter of the current island (memory 0x072F): 0 during the first turn. While it is 0 in Story mode the game also writes slot 0 (island-start copy) | u16le | likely |
| cartridge SRAM (32 KiB) | 0x0627 | 0x6 | slot1 session tail | Last session bytes (memory 0x0731-0x0736): +0x85 = pointer to the acting character record (0x0733, set at 5000:2ace), +0x87 = copy of a sound/system setting byte (0x0112) taken at each save | u8[6] | guessed |
| cartridge SRAM (32 KiB) | 0x062f | 0x230 | slot1 characters | Five records of 0x70 bytes (memory 0x0739), one per character on the board (players and opponents): positions, stats, items. Changed between turns | records u8[5][0x70] | guessed |
| cartridge SRAM (32 KiB) | 0x085f | 0x6 | slot1 reserved | Inside the slot but skipped by both copy routines (belongs to the header flags area in memory); always zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0865 | 0x5a | slot1 area 0a97 | Memory 0x0A97-0x0AF0; zero in all runs | u8[90] | guessed |
| cartridge SRAM (32 KiB) | 0x08bf | 0x100 | slot1 map table | Island board table (256 bytes, memory 0x0991): starts 03 00 01 01 01 01 11 11, rest per-square values; unchanged during the runs | u8[256] | guessed |
| cartridge SRAM (32 KiB) | 0x09bf | 0x40 | slot1 board marks | Memory 0x0B00 (64 bytes): four 16-byte entries with 0xFF at +3; meaning unknown | u8[64] | guessed |
| cartridge SRAM (32 KiB) | 0x09ff | 0x5 | slot1 order a | Five small numbers 0-4 (03 02 00 01 04): a shuffled order, probably turn order of the five characters | u8[5] | guessed |
| cartridge SRAM (32 KiB) | 0x0a04 | 0x5 | slot1 order b | Five small numbers (01 05 06 04 00); meaning unknown | u8[5] | guessed |
| cartridge SRAM (32 KiB) | 0x0a09 | 0x1 | slot1 byte 0680 | Single setting byte (memory 0x0680; 0x20 in all runs) | u8 | guessed |
| cartridge SRAM (32 KiB) | 0x0a0a | 0x1 | slot1 byte 0681 | Single byte (memory 0x0681; 0x0D in all runs, probably the island/stage number) | u8 | guessed |
| cartridge SRAM (32 KiB) | 0x0a0b | 0xa7 | slot1 area 0bba | Memory 0x0BBA-0x0C60; zero in all runs | u8[167] | guessed |
| cartridge SRAM (32 KiB) | 0x0ab2 | 0x50e | slot2 | Slot 2 = save of game mode 1 (another mode reached from the main menu; slot 0 + mode 1 + 1 = 2). Empty in all runs. Same layout as slots 0 and 1 (check word, then the same memory blocks). Loaded from a main-menu continue prompt of that mode (6000:4a4e) | u16le + blocks | confirmed |
| cartridge SRAM (32 KiB) | 0x0fc0 | 0x7040 | unused | Never written; zero | - | confirmed |
| built-in EEPROM (console) | 0x0000 | 0x7 | shared order | Console-wide order table of the 7 shared game records (system library kept by every game that uses it): 00 = this game is the most recent, 06 = empty entries | u8[7] | likely |
| built-in EEPROM (console) | 0x0007 | 0x5 | shared reserved | Rest of the order area; zero | - | likely |
| built-in EEPROM (console) | 0x000c | 0x2 | record id | Owner tag of this game record: publisher 0x01 and colour flag 0x01 from the cartridge footer | u16le | confirmed |
| built-in EEPROM (console) | 0x000e | 0x1 | record game | Game number 0x1E (from the cartridge footer) | u8 | confirmed |
| built-in EEPROM (console) | 0x000f | 0x9 | record flags | Copy of the shared header flags (memory 0x0A91-0x0A96 = SRAM 0x32-0x37) plus the next 3 bytes of memory (0x0A97-0x0A99), written after every save; 0x10 = 0x80 matches SRAM 0x33 in a test save on | u8[9] | confirmed |
| built-in EEPROM (console) | 0x0018 | 0x48 | unused | Other shared record space; zero | - | likely |
| built-in EEPROM (console) | 0x0060 | 0x7a0 | console settings | Console owner data and settings (owner name, birthday, last-played game, colour settings); not written by the game | - | confirmed |

## Saved fields (8)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xSRAM 0010-001f | 16 | sram_magic | code 4000:0206 test, 4000:0262 init | 4000:0262 |
| 0xSRAM 0020-0021 | 2 | sram_header_check | code 4000:030c/4000:02a4; recomputed 144 states | 4000:030c |
| 0xSRAM 0032-0037 | 6 | sram_header_flags | code 4000:1534/4000:1506 | 4000:1534 |
| 0xSRAM 0092-0095 | 4 | sram_header_unlocks | code 4000:1534/4000:1506 | 4000:1534 |
| 0xSRAM 0096-05a3 | 0x50e | sram_slot0 | code 4000:161c AX=0 (5000:2ada), 4000:1562 AX=0 (6000:4f8f); boot-time reads 4000:1594..1612 | 4000:161c,4000:033a |
| 0xSRAM 05a4-0ab1 | 0x50e | sram_slot1 | code 4000:161c AX=1 (5000:2af2, 5000:108e, 5000:6133) | 4000:161c,4000:033a |
| 0xSRAM 0ab2-0fbf | 0x50e | sram_slot2 | code 4000:161c AX=2 when 06B0=1; loader 6000:4a4e | 4000:161c,4000:033a |
| 0xIEEP 000c-0017 | 12 | ieep_shared_record | code 5000:04c9 -> ff00:0890 fn 0x0B (F000:F66E) | 5000:04c9 |

## Game code that changes saved values (19)

| Address | Name | Updates |
|---|---|---|
| 4000:0206 | save_magic_ok | CF |
| 4000:022a | save_format | SRAM 0020-0fbf zero,  magic,  header check,  slot checks (+1 = empty) |
| 4000:0262 | save_wipe | SRAM 0020-0095,  0096-0fbf zero; magic 0010-001f |
| 4000:02a4 | header_check_ok | CF |
| 4000:02ce | slot_check_ok | CF |
| 4000:030c | header_check_write | SRAM 0020 |
| 4000:033a | slot_check_write | SRAM slot+0 |
| 4000:1506 | header_load | RAM 0A91-0A96,  0D7C-0D7F; CF |
| 4000:1534 | header_save | SRAM 0032-0037,  0092-0095,  0020 |
| 4000:1562 | slot_load | RAM 06B0, 0739, 0A97, 0991, 0B00, 0AF1, 0AF6, 0680, 0681, 0BBA; CF |
| 4000:161c | slot_save | SRAM slot AX (blocks + check) |
| 5000:2a87 | save_dispatch | RAM 0735 <- 0112; slot (0 or AL+06B0),  header,  console record |
| 5000:2ac0 | turn_autosave | RAM 0733,  06B2; calls save_dispatch AX=0 when turn 0 + mode 0,  AX=1 when record +0x761 == 0 |
| 5000:6110 | script_save_cmd | slot 1+mode when RAM 06E9 != 0,  header,  console record |
| 5000:04c9 | console_record_save | internal EEPROM shared record (id 0101,  game 1E,  9 bytes) |
| 6000:014c | boot_save_check | header load,  format on failure,  console record |
| 6000:4f43 | story_continue_menu | slot load 0 (YES restart island) / 1 (NO) |
| 6000:5a39 | unlocks_save | RAM 0D7C <- 0D78; header save; console record |
| 6000:5830 | unlocks_build | RAM 0D78-0D7B |

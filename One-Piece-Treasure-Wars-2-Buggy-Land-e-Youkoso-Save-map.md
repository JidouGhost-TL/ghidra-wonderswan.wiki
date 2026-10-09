# One Piece: Treasure Wars 2: Buggy Land e Youkoso: save map

Part of [One Piece: Treasure Wars 2: Buggy Land e Youkoso](One-Piece-Treasure-Wars-2-Buggy-Land-e-Youkoso#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (47 fields, 18 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM (32 KiB) | 0x0000 | 0x10 | unused | Never written by the game; stays zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0010 | 0x10 | magic | Signature text "- OnePiece TW2 -"; if it does not match at power-on the whole save area is wiped and re-initialised | ascii | confirmed |
| cartridge SRAM (32 KiB) | 0x0020 | 0x2 | header check | Check word for the shared header 0x0022-0x00BB: bitwise NOT of the 16-bit sum of those 154 bytes | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x0022 | 0x10 | header reserved | Inside the checked header but never copied to or from memory; always zero | - | confirmed |
| cartridge SRAM (32 KiB) | 0x0032 | 0x1e | header shuffle table | Shared table loaded into memory at power-on; holds a shuffled order of the 25 numbers 0-24 (rest zero). Likely the random layout of the bingo card (25 = 5x5) | u8[30] | likely |
| cartridge SRAM (32 KiB) | 0x0050 | 0x60 | header progress | Shared progress/record area kept for every game (same memory is also stored in each game slot). After a slot is loaded, bits 0x1FFE of its first word are taken from this header copy. Changed when stage 1 events happened (bytes 0x58, 0x60) | u8[96]/bitflags | likely |
| cartridge SRAM (32 KiB) | 0x00b0 | 0xc | header system | System state words: first word holds game flags (top bit = save data checked this power-on, 0x4000/0x0080 = a game to continue exists, bits 0x0F00 kept per game slot type B); second word holds one-time flags (0x0040 set after the first start). Remaining 8 bytes zero in all runs | u16le flags + u8[8] | likely |
| cartridge SRAM (32 KiB) | 0x00bc | 0x2 | slotA0 check | Slot A0 = the stage-start copy (written once when the stage began; loaded instead of slot A1 only when a session flag asks for it, probably a stage restart). Check word: bitwise NOT of the 16-bit sum of the next 0xABD bytes (whole slot after this word) | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x00be | 0x2 | slotA0 in use | 1 = slot holds a game (offers CONTINUE), 0 = empty | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x00c0 | 0x1 | slotA0 game mode | Which game mode the slot belongs to (0 in all runs = this slot type) | u8 | confirmed |
| cartridge SRAM (32 KiB) | 0x00c1 | 0x2 | slotA0 resume setting | Copy of a sound/system setting byte taken when the in-play save is made (both bytes the same) | u8 x2 | guessed |
| cartridge SRAM (32 KiB) | 0x00c3 | 0xd | slotA0 session misc | Session state bytes (turn/event counters and flags); several change between turns | u8[13] | guessed |
| cartridge SRAM (32 KiB) | 0x00d0 | 0x2 | slotA0 session flags | Session flag word: 0x0400 = saving allowed, 0x4000 = load the stage-start slot instead of the in-play slot, 0x0080 = game was resumed | u16le bitflags | likely |
| cartridge SRAM (32 KiB) | 0x00d2 | 0xa | slotA0 session misc2 | More session bytes (values 01 01 07 07 07 07 00 00 00 00 in all saved games) | u8[12] | guessed |
| cartridge SRAM (32 KiB) | 0x00dc | 0x4 | slotA0 resume state | Game-flow step to resume at on CONTINUE (two words: current step, previous step) | u16le x2 | confirmed |
| cartridge SRAM (32 KiB) | 0x00e0 | 0x6 | slotA0 session tail | Last session bytes | u8[6] | guessed |
| cartridge SRAM (32 KiB) | 0x00e6 | 0x6a5 | slotA0 characters | 7 character records of 0xF3 bytes each (players and board characters). Per record: +0 character id, +4/+5 base HP/TP, +6 current HP, +8/+9 max HP/TP, +0x0E board position, +0x10 controller (01 = human player 1, FF = computer, 00 = unused), +0x11 record number; rest = per-character board/item data | records u8 | likely |
| cartridge SRAM (32 KiB) | 0x078b | 0x98 | slotA0 board state | Stage/board state: stage number (first byte, 03 in a test save), board marks, a 16-entry shuffled table whose entries gain bit 0x80 as they are used, ten bytes that change every save (offsets +0x48..+0x51) | u8[152] | guessed |
| cartridge SRAM (32 KiB) | 0x0823 | 0x60 | slotA0 progress copy | Copy of the shared progress area (same memory as header 0x0050, as it was when this slot was written) | u8[96] | confirmed |
| cartridge SRAM (32 KiB) | 0x0883 | 0x10 | slotA0 area a72 | Memory 0x0A72-0x0A81; zero in all runs | u8[16] | guessed |
| cartridge SRAM (32 KiB) | 0x0893 | 0x28 | slotA0 area a82 | Memory 0x0A82-0x0AA9; zero in all runs | u8[40] | guessed |
| cartridge SRAM (32 KiB) | 0x08bb | 0x100 | slotA0 map layer 1 | Board map table (256 bytes) | u8[256] | guessed |
| cartridge SRAM (32 KiB) | 0x09bb | 0x100 | slotA0 map layer 2 | Second board map table (256 bytes) | u8[256] | guessed |
| cartridge SRAM (32 KiB) | 0x0abb | 0x20 | slotA0 event flags | Event/bit flags for the stage (bits set as events happen) | bitflags[32] | guessed |
| cartridge SRAM (32 KiB) | 0x0adb | 0xa0 | slotA0 event log | Small records of 4 bytes (kind, value pairs) appended during play | u8[160] | guessed |
| cartridge SRAM (32 KiB) | 0x0b7b | 0x2 | slotA1 check | Slot A1 = the in-play save (rewritten during play and by the save command; this is what CONTINUE loads). Check word: bitwise NOT of the 16-bit sum of the next 0xABD bytes (whole slot after this word) | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x0b7d | 0x2 | slotA1 in use | 1 = slot holds a game (offers CONTINUE), 0 = empty | u16le | confirmed |
| cartridge SRAM (32 KiB) | 0x0b7f | 0x1 | slotA1 game mode | Which game mode the slot belongs to (0 in all runs = this slot type) | u8 | confirmed |
| cartridge SRAM (32 KiB) | 0x0b80 | 0x2 | slotA1 resume setting | Copy of a sound/system setting byte taken when the in-play save is made (both bytes the same) | u8 x2 | guessed |
| cartridge SRAM (32 KiB) | 0x0b82 | 0xd | slotA1 session misc | Session state bytes (turn/event counters and flags); several change between turns | u8[13] | guessed |
| cartridge SRAM (32 KiB) | 0x0b8f | 0x2 | slotA1 session flags | Session flag word: 0x0400 = saving allowed, 0x4000 = load the stage-start slot instead of the in-play slot, 0x0080 = game was resumed | u16le bitflags | likely |
| cartridge SRAM (32 KiB) | 0x0b91 | 0xa | slotA1 session misc2 | More session bytes (values 01 01 07 07 07 07 00 00 00 00 in all saved games) | u8[12] | guessed |
| cartridge SRAM (32 KiB) | 0x0b9b | 0x4 | slotA1 resume state | Game-flow step to resume at on CONTINUE (two words: current step, previous step) | u16le x2 | confirmed |
| cartridge SRAM (32 KiB) | 0x0b9f | 0x6 | slotA1 session tail | Last session bytes | u8[6] | guessed |
| cartridge SRAM (32 KiB) | 0x0ba5 | 0x6a5 | slotA1 characters | 7 character records of 0xF3 bytes each (players and board characters). Per record: +0 character id, +4/+5 base HP/TP, +6 current HP, +8/+9 max HP/TP, +0x0E board position, +0x10 controller (01 = human player 1, FF = computer, 00 = unused), +0x11 record number; rest = per-character board/item data | records u8 | likely |
| cartridge SRAM (32 KiB) | 0x124a | 0x98 | slotA1 board state | Stage/board state: stage number (first byte, 03 in a test save), board marks, a 16-entry shuffled table whose entries gain bit 0x80 as they are used, ten bytes that change every save (offsets +0x48..+0x51) | u8[152] | guessed |
| cartridge SRAM (32 KiB) | 0x12e2 | 0x60 | slotA1 progress copy | Copy of the shared progress area (same memory as header 0x0050, as it was when this slot was written) | u8[96] | confirmed |
| cartridge SRAM (32 KiB) | 0x1342 | 0x10 | slotA1 area a72 | Memory 0x0A72-0x0A81; zero in all runs | u8[16] | guessed |
| cartridge SRAM (32 KiB) | 0x1352 | 0x28 | slotA1 area a82 | Memory 0x0A82-0x0AA9; zero in all runs | u8[40] | guessed |
| cartridge SRAM (32 KiB) | 0x137a | 0x100 | slotA1 map layer 1 | Board map table (256 bytes) | u8[256] | guessed |
| cartridge SRAM (32 KiB) | 0x147a | 0x100 | slotA1 map layer 2 | Second board map table (256 bytes) | u8[256] | guessed |
| cartridge SRAM (32 KiB) | 0x157a | 0x20 | slotA1 event flags | Event/bit flags for the stage (bits set as events happen) | bitflags[32] | guessed |
| cartridge SRAM (32 KiB) | 0x159a | 0xa0 | slotA1 event log | Small records of 4 bytes (kind, value pairs) appended during play | u8[160] | guessed |
| cartridge SRAM (32 KiB) | 0x163a | 0xa89 | slotB0 | Second slot type, used when the game mode byte is 1: check word (NOT of sum of next 0xA87 bytes), in-use word, then the system word from RAM 0x2580, then the same memory as slot A minus the 0x0A72 and 0x0A82 pieces (offsets +6 0x26, +0x2C 0x6A5, +0x6D1 0x98, +0x769 0x60, +0x7C9 0x100, +0x8C9 0x100, +0x9C9 0x20, +0x9E9 0xA0). Empty in all runs (FFFF 0000) | u16le + blocks | confirmed |
| cartridge SRAM (32 KiB) | 0x20c3 | 0xa89 | slotB1 | Second slot of type B, same layout as slot B0. Empty in all runs | u16le + blocks | confirmed |
| cartridge SRAM (32 KiB) | 0x2b4c | 0x54b4 | unused | Never written; zero | - | confirmed |
| built-in EEPROM | 0x0000 | 0x800 | unused | Not used by this game (no change in any state) | - | confirmed |

## Saved fields (9)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xSRAM 0010-001f | 16 | sram_magic | code 4000:0000 test, 4000:0024 init | 4000:0024 |
| 0xSRAM 0020-0021 | 2 | sram_header_check | code 4000:00bc/4000:008e; recomputed | 4000:00bc |
| 0xSRAM 0032-004f | 30 | sram_hdr_shuffle | code 4000:00fa/4000:0144 | 4000:00fa |
| 0xSRAM 0050-00af | 96 | sram_hdr_progress | code 4000:00fa/4000:0144 | 4000:00fa |
| 0xSRAM 00b0-00bb | 12 | sram_hdr_system | code 4000:00fa/4000:0144 | 4000:00fa |
| 0xSRAM 00bc-0b7a | 2751 | sram_slotA0 | code 4000:0182 AX=0 via 5000:2f38 from 5000:07d4; diff a test save | 4000:0182 |
| 0xSRAM 0b7b-1639 | 2751 | sram_slotA1 | code 4000:0182 AX=1 via 5000:2f38 from 5000:09af/5000:0edf; diff test saves | 4000:0182 |
| 0xSRAM 163a-20c2 | 2697 | sram_slotB0 | code 4000:031a/4000:03bc; empty in runs | 4000:031a |
| 0xSRAM 20c3-2b4b | 2697 | sram_slotB1 | code 4000:031a/4000:03bc; empty in runs | 4000:031a |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 4000:0000 | save_magic_ok | CF |
| 4000:0024 | save_format | SRAM 0020-2b4b (zero),  magic,  all check words |
| 4000:008e | save_block_verify | CF |
| 4000:00bc | save_block_seal | SRAM check word |
| 4000:00fa | save_header_write | SRAM 0032-00bb,  0020 |
| 4000:0144 | save_header_read | RAM 0aaa,  0a12,  2580 |
| 4000:0182 | save_slotA_write | SRAM 00bc+n*0abf |
| 4000:0238 | save_slotA_read | RAM (same as writer) |
| 4000:02f8 | save_slotA_in_use | CF |
| 4000:031a | save_slotB_write | SRAM 163a+n*0a89 |
| 4000:03bc | save_slotB_read | RAM (same),  2580 bits 0x0f00 |
| 4000:0472 | save_slotB_in_use | CF |
| 4000:0494 | progress_merge_header | RAM 0a12 bits 0x1ffe |
| 5000:2f38 | game_save(AX: bit0 slot, bit1 force) | RAM 0dcc/0dce,  0db1/0db2,  then slot + header |
| 5000:2f9a | game_load | RAM via 4000:0238/03bc,  0dc0 \|= 0x80 |
| 6000:09be | boot_save_check | RAM 2580,  2582,  25a4; header |
| 6000:245a | story_menu_continue_check | RAM 2580 \|= 0x4080 if slot A1 in use |

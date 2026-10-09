# Memories Off Festa: save map

Part of [Memories Off Festa](Memories-Off-Festa#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (25 fields, 19 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 32 | unused | Never written; zero in every state. | - | confirmed |
| cartridge SRAM | 0x0020 | 1 | progress sum | Check byte 1 of the story block: 8-bit sum of the 5 bytes at 0x22-0x26. | u8 | confirmed |
| cartridge SRAM | 0x0021 | 1 | progress xor | Check byte 2 of the story block: XOR of the 5 bytes at 0x22-0x26. | u8 | confirmed |
| cartridge SRAM | 0x0022 | 1 | story chapter | Story Mode progress: number of the chapter the game resumes at with Continue (0 = new game, set to 1..12 at chapter starts). 0x0a in the verified save. | u8 | confirmed |
| cartridge SRAM | 0x0023 | 1 | match adjust | Story value that starts at 10 and is raised or lowered after card matches depending on the result; story scripts test it against thresholds (11, 14). Probably the opponent strength or a handicap. | u8 | guessed |
| cartridge SRAM | 0x0024 | 1 | heroine | Heroine chosen on the heroine-select screen for this story (1-based list position; 2 = Ayaka in the verified save). | u8 | confirmed |
| cartridge SRAM | 0x0025 | 1 | story flag | A story on/off flag set and cleared by two story scenes; meaning not identified. 0 in all our states. | u8 | guessed |
| cartridge SRAM | 0x0026 | 1 | last match result | Result flag of the last card match, copied in when the story autosaves and copied back on load (1 after a won match). | u8 | likely |
| cartridge SRAM | 0x0027 | 89 | unused | Never written; zero. | - | confirmed |
| cartridge SRAM | 0x0080 | 2 | progress backup check | Sum and XOR check bytes of the backup copy (same rule as 0x20-0x21). | u8,u8 | confirmed |
| cartridge SRAM | 0x0082 | 5 | progress backup | Backup copy of 0x22-0x26, written right after the main copy; read only when the main copy fails its check. | bytes | confirmed |
| cartridge SRAM | 0x0087 | 121 | unused | Never written; zero. | - | confirmed |
| cartridge SRAM | 0x0100 | 1 | collection sum | Check byte 1 of the collection block: 8-bit sum of the 68 bytes at 0x102-0x145. | u8 | confirmed |
| cartridge SRAM | 0x0101 | 1 | collection xor | Check byte 2 of the collection block: XOR of the 68 bytes at 0x102-0x145. | u8 | confirmed |
| cartridge SRAM | 0x0102 | 8 | heroine clear | One value per heroine route (8 entries, values 0-3), set by the closing scene of that heroine's story. Byte 0x103 (Ayaka) became 1 when her story ended. | u8 x8 | likely |
| cartridge SRAM | 0x010a | 27 | yaku record | 27 values 0-3, one per hand (yaku); read one by one by the hand-list / hand-achievement screens. All 0 in our states. | u8 x27 | guessed |
| cartridge SRAM | 0x0125 | 1 | last heroine | Heroine picked most recently (same numbering as 0x24); kept outside the story so it survives a new game. 2 = Ayaka. | u8 | confirmed |
| cartridge SRAM | 0x0126 | 32 | album flags | 32 picture-unlocked flags for the Album (0 = locked, 1 = seen), each set by one story scene. Byte 0x12a became 1 during Ayaka's ending. | u8 x32 (0/1) | likely |
| cartridge SRAM | 0x0146 | 186 | unused | Never written; zero. | - | confirmed |
| cartridge SRAM | 0x0200 | 2 | collection backup check | Sum and XOR check bytes of the backup collection block. | u8,u8 | confirmed |
| cartridge SRAM | 0x0202 | 68 | collection backup | Backup copy of 0x102-0x145; read only when the main copy fails its check (if both fail the block is zeroed). | bytes | confirmed |
| cartridge SRAM | 0x0246 | 3772 | unused | Never written; zero. | - | confirmed |
| cartridge SRAM | 0x1102 | 2 | scratch hand check | Not save data: the hand-checking routine writes its loop counter here on every pass (last value 0x1b); never read back. | u16le | confirmed |
| cartridge SRAM | 0x1104 | 28412 | unused | Never written; zero. | - | confirmed |
| built-in EEPROM | 0x0000 | 2048 | not used | Internal EEPROM holds only the console owner data; the game never changes it. | - | confirmed |

## Saved fields (10)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x2b10 | 1 | story_chapter | script sets 1..12 at chapter starts (ROM 0x1c2ba2 etc), 0 at new game (0x1c08b5); diff test saves | script assign via f000:1b3e; load copy f000:2896 |
| 0x2b11 | 1 | match_adjust | script ROM 0x1c82e9-0x1c8310 (+1/-1 after a match), set 10 at chapter starts | f000:1b3e (script) |
| 0x2b12 | 1 | story_heroine | script ROM 0x1c08ad: 2b12 = 2412 + 1 (select cursor) | f000:1b3e (script) |
| 0x2b13 | 1 | story_flag | script ROM 0x1cee4f / 0x1d0504 | f000:1b3e (script) |
| 0x2b14 | 1 | last_match_result | script ROM 0x1c8190: 2b14 = 2417 before save; 0x1c81fc: 2417 = 2b14 after load | f000:1b3e (script) |
| 0x2b3a-2b41 | 8 | heroine_clear[8] | set to 1 by one story script each (e.g. 0x1c7b27); load check rejects >3; diff a test save | f000:1b3e (script) |
| 0x2b42-2b5c | 27 | yaku_record[27] | read by list screens ROM 0x1c1490.., 0x1bb4d4..; cleared ROM 0x1c1c9c | not found |
| 0x2b5d | 1 | last_heroine | script ROM 0x1c0516 (= 2b12), 0x1c0671/0x1c082e (= 2412+1); diff a test save | f000:1b3e (script) |
| 0x2b5e-2b7d | 32 | album_flags[32] | one script set-to-1 site each (e.g. 0x1c7cf5); load check accepts 0/1 only; diff a test save | f000:1b3e (script) |
| 0x2b3a-2b7d | 68 | sram_0102 | (earlier round; kept, now split into the five rows above) | 3 |

## Game code that changes saved values (8)

| Address | Name | Updates |
|---|---|---|
| f000:2813 | script_op27_block_copy | SRAM 0x20/0x80/0x100/0x200 blocks (mode 10),  RAM 2b10/2b3a (mode 11),  241d |
| f000:19e2 script_run | script_interpreter | script state |
| f000:1abc | script_store_var | script variables 0x2400-0x2fff (incl. 2b10-2b14,  2b3a-2b7d) |
| f000:1b94 script_read_operand | script_read_operand | - |
| f000:1cee script_eval_expr | script_eval_expr | - |
| f000:0053 | set_sram_0102_etc_const *(guessed)* | sram_0102, sram_0102_work |
| f000:2ac2 | set_sram_0102_work_const *(guessed)* | sram_0102_work |
| f000:1470 hand_check_loop | hand_check_loop | SRAM 0x1102 (scratch) |

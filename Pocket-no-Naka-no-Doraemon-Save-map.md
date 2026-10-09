# Pocket no Naka no Doraemon: save map

Part of [Pocket no Naka no Doraemon](Pocket-no-Naka-no-Doraemon#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (51 fields, 12 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM (16 Kbit, 2 KB) | 0x000 | 0x2c0 | copy A checkpoint | Copy A, the "chapter" copy (EEPROM 0x000-0x2BF). Same layout as copy B. Written at the very start of a story chapter (chapter 0, checkpoint 0) and by one other save call; used for Continue only when copy B is missing or corrupt, then copied over copy B | block | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x400 | 0x2c0 | copy B resume | Copy B, the "resume" copy (EEPROM 0x400-0x6BF). Rewritten automatically at story checkpoints; Continue loads this copy first and resumes exactly where play stopped | block | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x2c0-0x3ff / 0x6c0-0x7ff | 0x140 each | unknown | Never written by the game (stays at the blank value) | - | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x000 / 0x400 | 0x4 | magic | Signature bytes 01 02 03 04; a copy without them is treated as empty | bytes | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x004 / 0x404 | 0x2 | checksum | 16-bit sum of all 352 little-endian words of the 0x2C0-byte copy, counted with this field as zero | u16le | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x006 / 0x406 | 0x1 | title menu flag | Header flag read at the title screen; when the header is invalid it is cleared, and it selects a 3-item or 4-item title menu. 0 in every observed save | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x007 / 0x407 | 0x1 | current scene | Current room/scene number (0xFF = none); selects the scene graphics, restored when resuming | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x008 / 0x408 | 0x2 | unknown 08 | Unknown; first byte is an option flag cleared at new game | u8 x2 | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x00a / 0x40a | 0x4 | birthday | Player birthday as four decimal digits: month tens, month units, day tens, day units (one digit per byte). Default 09/24; used to pick the star sign | 4 x u8 digit | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x00e / 0x40e | 0xb | date text template | Fixed text string copied from the ROM by the birthday entry screen (game character codes, ends with 0xFF); not player data | game text codes | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x019 / 0x419 | 0x1 | unknown 19 | Unknown | u8 | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x01a / 0x41a | 0x1 | chapter | Story chapter / script group number; picks the automatic-save rule from a table, and chapter 0 + checkpoint 0 also writes copy A | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x01b / 0x41b | 0x1 | checkpoint | Story checkpoint number inside the chapter; set by the script at each checkpoint, which then saves copy B | u8 | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x01c / 0x41c | 0x1 | scene resource | Current scene resource number (background or music); 0xFF at new game | u8 | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x01d / 0x41d | 0x1 | scene resource at checkpoint | Copy of 0x1C taken at the last checkpoint; replayed when resuming | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x01e / 0x41e | 0x1 | scene resource copy2 | Second copy of 0x1C taken by the checkpoint script command | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x01f / 0x41f | 0x22 | unknown 1f | Unknown; bytes 0x21 and 0x31 became 02 together at one checkpoint | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x041 / 0x441 | 0x2 | saved game mode | Saved game mode pair (main mode, sub mode) restored on return | u8 x2 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x043 / 0x443 | 0x1 | scene resource copy3 | Copy of 0x1C | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x044 / 0x444 | 0x15 | unknown 44 | Unknown (0x54 and 0x55 are cleared at new game) | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x059 / 0x459 | 0x6 | chapter return stack | Return stack of (chapter, checkpoint) pairs for nested scripts: 3 chapter bytes at 0x59, 3 checkpoint bytes at 0x5C | u8 x3 + u8 x3 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x05f / 0x45f | 0x1 | script state | Story script run state (1, 2 or 4); set to 2 when resuming from a checkpoint | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x060 / 0x460 | 0x4 | script position | Current story script position (offset, then segment) inside the ROM | u16le offset + u16le segment | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x064 / 0x464 | 0x1d | script call stack | Saved script positions for nested script calls (4 bytes each); only 0x69-0x6A changed in play | u16le pairs | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x081 / 0x481 | 0x1 | script call depth | Depth for the call stack above; cleared on load | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x082 / 0x482 | 0x1 | unknown 82 | Unknown flag (alternates 0/1 between saves) | u8 | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x083 / 0x483 | 0x24 | unknown 83 | Unknown; 0x83 is a mode flag set to 0/1/2 by several routines | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x0a7 / 0x4a7 | 0x100 | name table | Table of 32 names, 8 bytes each, game character codes, 0xFF ends a name; all 0xFF at new game. Entry 0 was filled (6 characters) at the name-entry step | 32 x 8 game text codes | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1a7 / 0x5a7 | 0x1 | unknown 1a7 | Unknown | u8 | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1a8 / 0x5a8 | 0x1 | screen layout | Number of the last screen layout loaded | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1a9 / 0x5a9 | 0x2 | unknown 1a9 | Unknown; 0x1AA is cleared at new game | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1ab / 0x5ab | 0x2 | doraemon action param | Value set together with 0x1AD by a script command | u16le | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1ad / 0x5ad | 0x2 | doraemon action state | Doraemon behaviour state number (selects the routine run each frame) | u16le | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1af / 0x5af | 0x1 | doraemon action sub | Sub-state for 0x1AD | u8 | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1b0 / 0x5b0 | 0xd | unknown 1b0 | Unknown | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1bd / 0x5bd | 0x2 | meter 1 | First mood meter, 0-100; together with meter 2 decides Doraemon's mood | u16le | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1bf / 0x5bf | 0x2 | meter 2 | Second mood meter, 0-100 (raised by 5 per action, capped at 100) | u16le | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1c1 / 0x5c1 | 0x3 | unknown 1c1 | Unknown | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1c4 / 0x5c4 | 0x1 | mood | Doraemon mood class 0-4 computed from the two meters | u8 | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1c5 / 0x5c5 | 0x6 | sprite1 at checkpoint | On-screen character 1 at the last checkpoint: shown flag, X (u16le), Y (u16le), one more byte at 0x1CA; restored when resuming | u8 + u16le + u16le + u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1cb / 0x5cb | 0x6 | sprite2 at checkpoint | On-screen character 2 at the last checkpoint: shown flag, X, Y, one more byte | u8 + u16le + u16le + u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1d1 / 0x5d1 | 0x1 | chapter save count | How many times the chapter save call has run; reset at new game; picks extra scenes when 1 or above 2 | u8 | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1d2 / 0x5d2 | 0x1b | unknown 1d2 | Unknown (0x1D3=01, 0x1D7-0x1D8=23 23, 0x1E7=01, 0x1EC=4F constant since new game) | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x1ed / 0x5ed | 0x9b | unknown 1ed | Unknown | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x288 / 0x688 | 0x4 | checkpoint script position | Story script position (offset, segment) of the last checkpoint; Continue from copy A restarts here | u16le offset + u16le segment | confirmed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x28c / 0x68c | 0xe | unknown 28c | Unknown (0x28E became 01 in a test save) | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x29a / 0x69a | 0xa | text buffer 1 | Short text string used by the script (0xFF ends it) | game text codes | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x2a4 / 0x6a4 | 0xa | text buffer 2 | Second short text string used by the script | game text codes | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x2ae / 0x6ae | 0x4 | unknown 2ae | Unknown | bytes | guessed |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x2b2 / 0x6b2 | 0x5 | pending jump | Flag plus saved script position (offset, segment) taken when the flag is set and the matching button is pressed | u8 + u16le + u16le | likely |
| cartridge EEPROM (16 Kbit, 2 KB) | 0x2b7 / 0x6b7 | 0x9 | unknown 2b7 | Unknown | bytes | guessed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xc:000-2bf | 704 | eep_copy_a | code d000:9dfb AX=0; diff a test save-a test save; checksum recomputed | d000:9dfb |
| 0xc:400-6bf | 704 | eep_copy_b | code d000:9dfb AX=1; diff test saves; checksum recomputed | d000:9dfb |

## Game code that changes saved values (25)

| Address | Name | Updates |
|---|---|---|
| d000:9dfb | save_block_to_eeprom | eep_copy_a or eep_copy_b (AX=0 -> word 0x000,  else 0x200),  save_magic,  save_checksum |
| d000:68ef | load_block_from_eeprom | ram 0ce6-0fa5 |
| d000:6a5c | load_header_from_eeprom | ram 0ce6-0ced |
| d000:6938 | validate_copy | - |
| d000:6a11 | header_magic_ok | - |
| d000:6a00 | title_check_resume_header | 0cec |
| d000:59f8 | title_menu_select | 0eb7, 0d46, 0d48, 0770, 0771, 0799 |
| d000:9f33 | autosave_resume_copy | eep_copy_b |
| d000:9dd5 | save_chapter_copy | eep_copy_a,  0eb7 |
| d000:9ec5 | erase_copy | eep copy (zero fill) |
| d000:9e9d | set_checkpoint_from_call_stack | 0f6e, 0f70, 0eab, 0eb1 |
| f000:5c16 | story_script_interpreter | 0d00, 0d01, 0d04, 0eab-0eb0, 0eb1-0eb6, 0e91, 0e93 |
| f000:7051 | record_checkpoint_position | 0f6e, 0f70, 0d03 |
| d000:6730 | resume_after_load | 0d46, 0d48, 0d45, 0d67,  sprites |
| f000:3ebb | birthday_to_star_sign | 0b01 text |
| f000:2729 | new_game_init | 0cf0-0cf3 (09/24),  0cee,  0d3a,  0d8d-0e8c (FF),  0e8e,  0e90 |
| f000:26c8 | new_game_init2 | 0d00, 0f80, 0f8a |
| a000:00e2 | compute_mood | 0eaa |
| a000:00b6 | add_meter_2 | 0ea5 |
| a000:0168 | set_meters_from_table | 0ea3, 0ea5 |
| f000:78b2 | save_game_mode | 0d27, 0d28 |
| f000:78cc | push_chapter_checkpoint | 0d3f+n, 0d42+n |
| a000:1125 | eeprom_read_word | - |
| a000:11cb | eeprom_write_word | cart EEPROM |
| a000:10c9 | eeprom_write_enable | - |

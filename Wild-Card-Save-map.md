# Wild Card: save map

Part of [Wild Card](Wild-Card#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (50 fields, 25 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x10 | signature | Text WILDCARDSD927Ver. Checked at power-on; if it does not match, the whole save memory is formatted (all three files and the suspend area marked empty, album cleared) | ascii | confirmed |
| cartridge SRAM | 0x0020 | 0x2 | last file | Number of the file saved last (0 = file 1, 1 = file 2, 2 = file 3); read at power-on to preselect the file | u16le | confirmed |
| cartridge SRAM | 0x0022 | 0xE | unused sig pad | Zero padding written together with the signature | zero | confirmed |
| cartridge SRAM | 0x0030 | 0x10 | build date | Text 00/12/1916:14:36 (program build date and time), written with the signature; not checked | ascii | confirmed |
| cartridge SRAM | 0x0040 | 0x10 | unused hdr | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0050 | 0x10 | file1 tag | THISAREAISUSED!! when the file holds a game, THISAREAISEMPTY! when empty. Same layout for file 2 at 0x0E50 and file 3 at 0x1C50 (each file is 0xE00 bytes) | ascii | confirmed |
| cartridge SRAM | 0x0060 | 0x100 | file1 progress block | Game progress block (copy of RAM c400-c4ff): scenario, level, deck and place shown on the file list are believed to be here; individual bytes not yet identified | raw copy | confirmed (layout); meaning guessed |
| cartridge SRAM | 0x0160 | 0x200 | file1 packed ca00 | Game state block from RAM ca00-cdff, stored two values per byte (each RAM byte keeps only its low 4 bits); meaning unknown | nibble pack: byte = RAM[2k]&0x0F \| (RAM[2k+1]&0x0F)<<4 | confirmed (layout); meaning unknown |
| cartridge SRAM | 0x0360 | 0xA00 | file1 packed records | Twenty 0x80-byte records (RAM d300-e6ff, 0x100 bytes each, stored two values per byte). Each record has a group of small values 1..5 at record offset 0x48-0x4C; probably one record per character or card | nibble pack (as above), 20 x 0x80 | confirmed (layout); meaning guessed |
| cartridge SRAM | 0x0D60 | 0x80 | file1 album flags | 1024 seen-flags for this file (RAM e700-e77f), highest bit first: bit n is byte n/8, mask 0x80>>(n%8). Setting a flag also sets the same bit in the shared album at 0x7F60 | bitflags (MSB first) | confirmed |
| cartridge SRAM | 0x0DE0 | 0x5 | file1 party ids | Five member slots (RAM e780-e784); 0xFF = empty. At test save: 02 FF FF FF FF (one member) | u8 x5 | likely |
| cartridge SRAM | 0x0DE5 | 0x5 | file1 second list | Second five-entry list (RAM e785-e789); 0xFF = empty | u8 x5 | guessed |
| cartridge SRAM | 0x0DEA | 0xA | file1 start table | Ten bytes (RAM e78a-e793) loaded from a ROM table chosen by a ROM setting when a new game starts; in a test save: 05 11 12 16 00 00 00 00 00 00 | raw | likely (source); meaning unknown |
| cartridge SRAM | 0x0DF4 | 0x4 | file1 play time | Play time: frames (0-74), seconds (0-59), minutes (0-59), hours; stops at 99:59:59. Shown on the file list as hours;minutes;seconds | u8 x4 (frames, s, min, h) | confirmed |
| cartridge SRAM | 0x0DF8 | 0x2 | file1 var 0674 | Value from RAM 0674 (set from ROM at new game, changed by a scene routine, 0xFFFF disables a sound/scene step); in a test save 0x0184 | u16le | guessed |
| cartridge SRAM | 0x0DFA | 0x4 | file1 var 06fc | Four bytes from RAM 06fc-06ff; 06fd-06ff are cleared at new game; in a test save 13 00 00 00 | raw | guessed |
| cartridge SRAM | 0x0DFE | 0x42 | file1 unused | Not written by the save routine; stays zero (still inside the checksummed range) | zero | confirmed |
| cartridge SRAM | 0x0E40 | 0x8 | file1 unused tail | Not written, not checksummed; stays zero | zero | confirmed |
| cartridge SRAM | 0x0E48 | 0x2 | file1 check magic | Text CS marking a valid checksum | u16le 0x5343 | confirmed |
| cartridge SRAM | 0x0E4A | 0x6 | file1 checksum | Sum of the 0x6F8 little-endian 16-bit words at file offset 0x000-0xDEF (tag included), kept as a 48-bit number: low word, carry word, carry-of-carry word | u16le x3 | confirmed |
| cartridge SRAM | 0x0E50 | 0xE00 | file2 | File 2, same layout as file 1 (base 0x0E50) | as file 1 | confirmed |
| cartridge SRAM | 0x1C50 | 0xE00 | file3 | File 3, same layout as file 1 (base 0x1C50); empty in all states | as file 1 | confirmed |
| cartridge SRAM | 0x2A50 | 0x10 | suspend tag | Suspend snapshot status: THISAREAISUSED!! = a suspended game exists (title menu shows Continue), THISAREAISEMPTY! = none. Written USED when the in-play Y menu opens; set back to EMPTY when the player resumes; choosing Suspend (中断) keeps it and returns to the title | ascii | confirmed |
| cartridge SRAM | 0x2A60 | 0x200 | suspend 0600 | Suspend snapshot of game variables (RAM 0600-07ff), including play time at RAM 0670 (SRAM 0x2AD0) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x2C60 | 0x14 | suspend 0980 | Suspend snapshot of game variables (RAM 0980-0993) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x2C74 | 0x100 | suspend 0800 | Suspend snapshot of screen object table (RAM 0800-08ff, 16 objects of 16 bytes) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x2D74 | 0x80 | suspend 0a00 | Suspend snapshot of effect/actor slots (RAM 0a00-0a7f, 8 records of 16 bytes, re-started on load) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x2DF4 | 0x400 | suspend c000 | Suspend snapshot of work area (RAM c000-c3ff) | raw copy | confirmed (layout); meaning unknown |
| cartridge SRAM | 0x31F4 | 0x100 | suspend c400 | Suspend snapshot of game progress block (RAM c400-c4ff; same data as file offset 0x010) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x32F4 | 0x100 | suspend c500 | Suspend snapshot of battle work area (RAM c500-c5ff) | raw copy | confirmed (layout); meaning unknown |
| cartridge SRAM | 0x33F4 | 0x200 | suspend c600 | Suspend snapshot of work area (RAM c600-c9ff) | nibble pack: byte = RAM[2k]&0x0F \| (RAM[2k+1]&0x0F)<<4 | confirmed (layout); meaning unknown |
| cartridge SRAM | 0x35F4 | 0x200 | suspend ca00 | Suspend snapshot of game state block (RAM ca00-cdff; same data as file offset 0x110) | nibble pack: byte = RAM[2k]&0x0F \| (RAM[2k+1]&0x0F)<<4 | confirmed (layout); meaning likely |
| cartridge SRAM | 0x37F4 | 0x280 | suspend ce00 | Suspend snapshot of work area (RAM ce00-d2ff) | nibble pack: byte = RAM[2k]&0x0F \| (RAM[2k+1]&0x0F)<<4 | confirmed (layout); meaning unknown |
| cartridge SRAM | 0x3A74 | 0xA00 | suspend d300 | Suspend snapshot of twenty records (RAM d300-e6ff; same data as file offset 0x310) | nibble pack: byte = RAM[2k]&0x0F \| (RAM[2k+1]&0x0F)<<4 | confirmed (layout); meaning likely |
| cartridge SRAM | 0x4474 | 0x80 | suspend e700 | Suspend snapshot of seen-flags of the current game (RAM e700-e77f; same as file offset 0xD10) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x44F4 | 0xA | suspend e780 | Suspend snapshot of two five-entry lists (RAM e780-e789; same as file offset 0xD90) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x44FE | 0xA | suspend e78a | Suspend snapshot of start table (RAM e78a-e793; same as file offset 0xD9A) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x4508 | 0x3400 | suspend 4600 | Suspend snapshot of graphics tiles in video memory (RAM 4600-79ff) as shown at the moment of suspending | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x7908 | 0x400 | suspend ea00 | Suspend snapshot of work area (RAM ea00-edff) | raw copy | confirmed (layout); meaning unknown |
| cartridge SRAM | 0x7D08 | 0x200 | suspend fc00 | Suspend snapshot of colour palette work copy (RAM fc00-fdff, 12-bit colours) | raw copy | confirmed (layout); meaning likely |
| cartridge SRAM | 0x7F08 | 0x38 | suspend unused | Not written by the snapshot; zero (inside the checksummed range) | zero | confirmed |
| cartridge SRAM | 0x7F40 | 0x8 | suspend unused tail | Not written, not checksummed; zero | zero | confirmed |
| cartridge SRAM | 0x7F48 | 0x2 | suspend check magic | Text CS marking a valid suspend checksum | u16le 0x5343 | confirmed |
| cartridge SRAM | 0x7F4A | 0x6 | suspend checksum | Sum of the 0x2A78 little-endian 16-bit words at 0x2A50-0x7F3F (tag included) as a 48-bit number: low word, carry word, carry-of-carry word. Continue is offered only when this matches | u16le x3 | confirmed |
| cartridge SRAM | 0x7F50 | 0x10 | album tag | Text INITIALIZEDforGC; if missing, the album below is cleared and the tag rewritten | ascii | confirmed |
| cartridge SRAM | 0x7F60 | 0x80 | album flags | Shared album: 1024 seen-flags kept for all files (highest bit first, same numbering as the per-file flags). Not covered by any checksum | bitflags (MSB first) | confirmed |
| cartridge SRAM | 0x7FE0 | 0x10 | unused chk | Reserved for a memory test (text INITforCHK) that is switched off in this release; stays zero | - | confirmed |
| cartridge SRAM | 0x7FF0 | 0x10 | unused end | Not used; stays zero | - | confirmed |
| built-in EEPROM | 0x0000 | 0x800 | internal eeprom | Not used by this game (console owner data only; unchanged in every state) | - | confirmed |

## Saved fields (6)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010 | 0x30 | sram_signature | code f000:0d7a writes/checks; boot read f000:0e72 | f000:0d7a |
| 0x10020 | 2 | sram_last_file | code f000:0889 writes; diff test saves | f000:0889 |
| 0x10050 | 0x2a00 | sram_files | code f000:0889/08fe/0911; recomputed test saves | f000:0889,f000:08fe,f000:0911,f000:0d7a |
| 0x12a50 | 0x5500 | sram_suspend | code f000:09c2/0a37 write, f000:0af5/0b48 read; recomputed test saves | f000:09c2,f000:0a37,f000:0de4 |
| 0x17f50 | 0x10 | sram_album_tag | code f000:0e04/0e27 | f000:0e27 |
| 0x17f60 | 0x80 | sram_album_flags | code f000:2c41,f000:2f09 set; f000:6c95 tests; diff test saves | f000:2c41,f000:2f09,f000:0e27 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| f000:0889 | save_file | sram_files (base 0x50+file*0xE00),  sram_last_file |
| f000:08fe | write_used_tag | file tag |
| f000:0911 | file_checksum_write | file +0xDF8..+0xDFF |
| f000:095a | file_checksum_verify | - |
| f000:09c2 | save_suspend | sram_suspend |
| f000:0a37 | suspend_checksum_write | SRAM 7f48-7f4f |
| f000:0af5 | suspend_checksum_verify | - |
| f000:0b48 | load_suspend | RAM (same 17 blocks,  unpacking 4-bit pairs) |
| f000:0de4 | clear_suspend_tag | SRAM 2a50 (EMPTY) |
| f000:0d7a | check_or_format_sram | signature,  all tags,  album clear; RAM 06de |
| f000:0e04 | check_album_tag | - |
| f000:0e27 | init_album | SRAM 7f50-7fdf |
| f000:2c41 | set_seen_flag | RAM e700 bit,  SRAM 7f60 bit |
| f000:1e38 | tick_play_time | RAM 0670-0673 |
| f000:1487 | new_game_init | RAM 0670-0673 and other game vars |
| f000:152a | load_start_table | RAM e78a-e793 |
| f000:0cc4 | sram_test_disabled | SRAM 7fe0-7fef (never,  ROM f000:ffe0=1) |

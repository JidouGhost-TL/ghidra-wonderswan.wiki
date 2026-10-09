# Ring Infinity: save map

Part of [Ring Infinity](Ring-Infinity#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (53 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0000 | 4 | magic | Save signature F3 A1 1F 5F. Checked when the game loads; if it is missing the save is treated as empty | bytes | confirmed |
| cartridge EEPROM | 0004 | 1 | bookmark flag | 1 = a bookmark is stored, so the title menu offers Continue (つづきから読む); 0 = no bookmark (cleared when an ending is reached) | u8 | confirmed |
| cartridge EEPROM | 0005 | 1 | story progress level | Counts how far the overall story has been unlocked; raised by one when an ending of a new group is reached (0..2 seen in code) | u8 | likely |
| cartridge EEPROM | 0006 | 2 | bookmark scene | Scene (story file) the bookmark resumes in | u16le | likely |
| cartridge EEPROM | 0008 | 2 | bookmark section | Section within the scene the bookmark resumes at. The bookmark returns to the start of the section, not to the exact page | u16le | likely |
| cartridge EEPROM | 000A | 1 | text speed | Text speed option: 0 fastest, 1 fast, 2 normal (default), 3 slow | u8 | confirmed |
| cartridge EEPROM | 000B | 1 | one-hand mode | One-hand mode option: 0 on, 1 off (default) | u8 | confirmed |
| cartridge EEPROM | 000C | 1 | extra menu unlock B | When 1, the title menu shows a sixth entry; set by a story event | u8 | likely |
| cartridge EEPROM | 000D | 1 | extra content index | Number of an extra event or bonus item reached (0 = none). When not 0 the title menu shows a fifth entry; values 0x16..0x1F start special routines | u8 | guessed |
| cartridge EEPROM | 000E | 2 | checksum | Checksum of the 7 words before it (see checksum row) | u16le | confirmed |
| cartridge EEPROM | 0010 | 2 | overlay picture | Picture shown over the scene at the bookmark point (FFFF = none) | u16le | likely |
| cartridge EEPROM | 0012 | 2 | background picture | Background picture at the bookmark point (FFFF = none) | u16le | likely |
| cartridge EEPROM | 0014 | 2 | background setting | Extra value passed with the background picture (position or style) | u16le | likely |
| cartridge EEPROM | 0016 | 2 | character picture 1 | Character picture in the first slot at the bookmark point (FFFF = none) | u16le | likely |
| cartridge EEPROM | 0018 | 2 | character picture 1 setting | Extra value for character picture 1 | u16le | likely |
| cartridge EEPROM | 001A | 2 | character picture 2 | Character picture in the second slot (FFFF = none) | u16le | likely |
| cartridge EEPROM | 001C | 2 | character picture 2 setting | Extra value for character picture 2 | u16le | likely |
| cartridge EEPROM | 001E | 2 | checksum | Checksum word | u16le | confirmed |
| cartridge EEPROM | 0020 | 14 | story variables 0-6 | Seven story counters/flags changed by script commands (add/subtract/set). Variable 1 also holds the number of the last ending in the second ending group | u16le x7 | likely |
| cartridge EEPROM | 002E | 2 | checksum | Checksum word | u16le | confirmed |
| cartridge EEPROM | 0030 | 14 | story variables 7-13 | Seven more story counters/flags | u16le x7 | likely |
| cartridge EEPROM | 003E | 2 | checksum | Checksum word | u16le | confirmed |
| cartridge EEPROM | 0040 | 2 | story variable 14 | Story counter/flag 14 | u16le | likely |
| cartridge EEPROM | 0042 | 1 | extra event pending flag A | Gate flag for the extra-event check (default 1; cleared when an extra item is reached, set again later) | u8 | guessed |
| cartridge EEPROM | 0043 | 1 | extra event pending flag B | Second gate flag for the extra-event check (default 1) | u8 | guessed |
| cartridge EEPROM | 0044 | 2 | endings reached total | Number of times any ending has been reached | u16le | likely |
| cartridge EEPROM | 0046 | 2 | endings group 1 count | Times an ending numbered 0-6 has been reached (stops at FFFF) | u16le | likely |
| cartridge EEPROM | 0048 | 2 | endings group 2 count | Times an ending numbered 7-11 has been reached | u16le | likely |
| cartridge EEPROM | 004A | 2 | endings group 3 count | Times an ending numbered 12-14 has been reached | u16le | likely |
| cartridge EEPROM | 004C | 2 | screen effect | Running screen effect handler at the bookmark point (FFFF = none); restarted on load | u16le | likely |
| cartridge EEPROM | 004E | 2 | checksum | Checksum word | u16le | confirmed |
| cartridge EEPROM | 0050 | 1 | unknown setting | Set to 3 by the story at start; used through a pointer by a script routine | u8 | guessed |
| cartridge EEPROM | 0051 | 1 | save present flag | 1 when the save holds game data (enables Delete Data on the title menu); 0 after the data is deleted | u8 | confirmed |
| cartridge EEPROM | 0052 | 12 | used episodes A | 96-bit record of which episodes 00-5F have already been picked by the random episode selection, so they do not repeat; cleared when more than 80 are used | bitflags (6 x u16le) | likely |
| cartridge EEPROM | 005E | 2 | checksum | Checksum word (the bit record skips it) | u16le | confirmed |
| cartridge EEPROM | 0060 | 4 | used episodes B | 32-bit record of which episodes 60-7F have been picked; cleared when more than 25 are used | bitflags (2 x u16le) | likely |
| cartridge EEPROM | 0064 | 10 | episode list 1-10 | Episodes chosen at random for this play-through, slots 1-10 (from range 00-5F) | u8 x10 | likely |
| cartridge EEPROM | 006E | 2 | checksum | Checksum word (the list skips it) | u16le | confirmed |
| cartridge EEPROM | 0070 | 7 | episode list 11-17 | Slot 11 (from 00-5F) and slots 12-17 (from 60-7F) of the random episode list; slot 17 is kept when an ending re-rolls the list | u8 x7 | likely |
| cartridge EEPROM | 0077 | 4 | extra items seen | 32-bit record of which extra items (numbered as at 000D) have been reached | bitflags (2 x u16le) | likely |
| cartridge EEPROM | 007B | 2 | picture layer count | Number of extra picture layers listed at 0150 (0-8) | u16le | likely |
| cartridge EEPROM | 007D | 1 | next extra event | Index of the next extra event to run (default 1) | u8 | guessed |
| cartridge EEPROM | 007E | 2 | checksum | Checksum word | u16le | confirmed |
| cartridge EEPROM | 0080 | 204 | section history | List of sections visited in the current scene (one byte each), used to page back across sections. Skips the checksum words at 008E,009E,...,013E | u8 list | confirmed |
| cartridge EEPROM | 014C | 2 | section history length | Number of entries in the section history | u16le | confirmed |
| cartridge EEPROM | 014E | 2 | checksum | Checksum word | u16le | confirmed |
| cartridge EEPROM | 0150 | 72 | picture layers | Up to 8 extra picture layers on screen at the bookmark point, 4 words each (picture, and three drawing values); skips checksum words at 015E,016E,017E,018E | u16le list | likely |
| cartridge EEPROM | 0198 | 6 | unknown | Inside the saved block but no code found that uses it; zero in all saves | - | guessed |
| cartridge EEPROM | 019E | 2 | checksum | Last checksum word | u16le | confirmed |
| cartridge EEPROM | 000E+10n | 52 | checksum (all groups) | The block is 0x1A0 bytes = 26 groups of 8 words. In each group the 8th word is the 16-bit sum of the first 7 words. On load each group is checked; a bad group in the first copy before 0x150 switches to the backup copy, any other bad group discards the save | sum16 per 8 words | confirmed |
| cartridge EEPROM | 01A0 | 416 | backup copy | Second copy of 0000-019F, written right after the first | same as 0000 | confirmed |
| cartridge EEPROM | 0340 | 1216 | unused | Never written; zero | - | confirmed |
| built-in EEPROM | 0000 | 128 | console owner data | WonderSwan owner profile (name, birthday etc.) kept by the console; not touched by this game | console format | confirmed |

## Saved fields (37)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0b97-0d36 | 416 | save_block | code 4000:7F4A/4000:801E; diff test saves | 4000:7F4A(to EEPROM);4000:801E(from EEPROM);4000:7E26(defaults) |
| 0x0b97 | 4 | save_magic | code 4000:80D0 | 4000:801E |
| 0x0b9b | 1 | bookmark_present | code 4000:B50C,4000:2EE9; diff test saves | 4000:B50C;4000:2EE9 |
| 0x0b9c | 1 | story_progress_level | code 4000:2E93 | 4000:2E93 |
| 0x0b9d | 2 | bookmark_scene | code 4000:B4F9 | 4000:B4F9;4000:2E74;4000:C2FF;4000:C7C8 |
| 0x0b9f | 2 | bookmark_section | code 4000:2A0E,4000:B508; diff test save: a test save | 4000:2A0E;4000:B508;4000:4455;4000:4506 |
| 0x0ba1 | 1 | opt_text_speed | diff test saves; code 4000:B5FA | 4000:B62F;4000:B65B;4000:4DCE;4000:7E52 |
| 0x0ba2 | 1 | opt_one_hand | code 4000:B606 | 4000:B62F;4000:B65B;4000:4DD2;4000:7E4C |
| 0x0ba3 | 1 | title_extra_b_unlocked | code 4000:C7D8 | 4000:C7D8 |
| 0x0ba4 | 1 | extra_item_index | code 4000:C7B2 | 4000:C7B2 |
| 0x0ba5 | 2 | cksum_scratch_g0 | code 4000:7F55..7FAF | 4000:7F4A |
| 0x0ba7 | 2 | snap_overlay_pic | code 4000:818F | 4000:818F(from 0b2b) |
| 0x0ba9 | 2 | snap_bg_pic | code 4000:818F | 4000:818F(from 0b2d) |
| 0x0bab | 2 | snap_bg_param | code 4000:818F | 4000:818F(from 0b2f) |
| 0x0bad | 2 | snap_chr1_pic | code 4000:818F | 4000:818F(from 0b31) |
| 0x0baf | 2 | snap_chr1_param | code 4000:818F | 4000:818F(from 0b33) |
| 0x0bb1 | 2 | snap_chr2_pic | code 4000:818F | 4000:818F(from 0b35) |
| 0x0bb3 | 2 | snap_chr2_param | code 4000:818F | 4000:818F(from 0b37) |
| 0x0bb7 | 14 | story_vars_0_6 | code 4000:3897 | 4000:399B;4000:2E9F(var1=ending id) |
| 0x0bc7 | 14 | story_vars_7_13 | code 4000:39CB | 4000:39CB |
| 0x0bd7 | 2 | story_var_14 | code 4000:39F6 | 4000:39F6 |
| 0x0bd9 | 1 | extra_gate_a | code 4000:C7B6,4000:C2F0 | 4000:C7B6;4000:C2F0;4000:BE2A;4000:7E40 |
| 0x0bda | 1 | extra_gate_b | code 4000:C30B,4000:B518 | 4000:C30B;4000:B518;4000:2EF5;4000:7E46 |
| 0x0bdb | 2 | endings_total | code 4000:2E5C | 4000:2E5C |
| 0x0bdd | 6 | endings_by_group | code 4000:2E69 | 4000:2E69 |
| 0x0be3 | 2 | snap_effect_handler | code 4000:818F | 4000:818F(from 0b39) |
| 0x0be7 | 1 | unk_setting_be7 | code 4000:248F | 4000:248F;4000:26EA |
| 0x0be8 | 1 | save_present | code 4000:B512,4000:C09F | 4000:B512;4000:2EEF;4000:C09F |
| 0x0be9 | 12 | episodes_used_a | code 4000:5324 | 4000:536C;4000:52EA |
| 0x0bf7 | 4 | episodes_used_b | code 4000:5324 | 4000:53AF;4000:5314 |
| 0x0bfb | 19 | episode_list | code 4000:5224,4000:53B6 | 4000:5270;4000:541B |
| 0x0c0e | 4 | extra_items_seen | code 4000:C2EB | 4000:C2EB |
| 0x0c12 | 2 | snap_layer_count | code 4000:818F | 4000:818F(from 0b83) |
| 0x0c14 | 1 | next_extra_event | code 4000:C7C0 | 4000:C7C0;4000:7E3A |
| 0x0c17 | 204 | section_history | code 4000:54B3 | 4000:54BC |
| 0x0ce3 | 2 | section_history_len | code 4000:54B3 | 4000:54C1;4000:54AE;4000:44DE;4000:4442 |
| 0x0ce7 | 72 | snap_layers | code 4000:818F | 4000:818F(from 0b3b) |

## Game code that changes saved values (20)

| Address | Name | Updates |
|---|---|---|
| 4000:7F4A | save_write_eeprom | EEPROM 000-19F and 1A0-33F |
| 4000:7FE3 | eeprom_write_word | EEPROM word |
| 4000:7F38 | eeprom_write_enable | EEPROM control |
| 4000:801E | save_read_eeprom | 0b97-0d36; loaded flag 0b85; working vars 0b2b-0b39, 0b3b-0b82, 0b83 |
| 4000:816D | eeprom_read_word | 0d5f |
| 4000:7E26 | save_defaults | 0b97-0d36 cleared; defaults 0ba1=2, 0ba2=1, 0bd9/0bda=1, 0c14=1, pictures FFFF |
| 4000:818F | save_snapshot_screen | 0ba7-0bb3, 0be3, 0ce7-0d2e, 0c12 |
| 4000:B4B7 | ingame_menu | 0ba1, 0ba2; bookmark 0b9b, 0b9d, 0b9f, 0be8, 0bda then 4000:7F4A |
| 4000:2E32 | script_ending | 0bdb, 0bdd-0be2, 0b9c, 0b9d, 0b9f, 0bb9, 0b9b=0, 0be8=1 then 4000:7F4A |
| 4000:2A04 | script_section_jump | 0b9f; history via 4000:54B3; snapshot 4000:818F |
| 4000:54B3 | section_history_push | 0c17[0ce3],  0ce3 |
| 4000:5224 | episode_list_roll | 0bfb-0c0d |
| 4000:53B6 | episode_list_reroll_part | 0bfb-0c0d (table-selected slots) |
| 4000:5324 | episode_mark_used | 0be9-0bf4, 0bf7-0bfa |
| 4000:5279 | episode_used_count_reset | 0be9-0bfa |
| 4000:3897 | script_story_var | 0bb7-0bd8 |
| 4000:C095 | delete_save | whole block via 4000:7E26,  0be8=0,  then 4000:7F4A |
| 4000:C2C6 | extra_item_mark_seen | 0c0e-0c11,  0bd9,  then 4000:7F4A (4000:C311) |
| 4000:C7AE | extra_item_set | 0ba4, 0bd9, 0c14 then 4000:7F4A |
| 4000:C7D8 | extra_unlock_b | 0ba3 then 4000:7F4A |

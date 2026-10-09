# Terrors 2: save map

Part of [Terrors 2](Terrors-2#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (37 fields, 22 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 0x4 | magic | Save signature F1 A1 12 5F; the game ignores the save unless it is present | u16le x2 (0xA1F1,0x5F12) | confirmed |
| cartridge EEPROM | 0x004 | 0x1 | bookmark present | 1 once a bookmark has been made; makes the title menu show the continue option (and puts the cursor on it) | u8 | confirmed |
| cartridge EEPROM | 0x005 | 0x2 | chapter | Story chapter (script block 0-13) of the bookmarked page; the four title-menu stories start at chapters 0, 3, 9 and 12 | u16le | confirmed |
| cartridge EEPROM | 0x007 | 0x2 | scene | Scene number inside the chapter of the bookmarked page | u16le | confirmed |
| cartridge EEPROM | 0x009 | 0x1 | text speed | Text speed option, 0-3 (default 2; 3 = slow) | u8 | confirmed |
| cartridge EEPROM | 0x00A | 0x1 | one hand mode | One-hand mode option: 0 = on, 1 = off (default 1) | u8 | confirmed |
| cartridge EEPROM | 0x00B | 0x1 | extra menu unlocked | When 1 the title menu shows an extra selectable item instead of a locked one | u8 flag | likely |
| cartridge EEPROM | 0x00C | 0x2 | unknown 00C | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x00E | 0x2 | check group 00 | Check word for bytes 0x00-0x0D | u16le sum | confirmed |
| cartridge EEPROM | 0x010 | 0x2 | background picture | Picture shown in the background at the bookmark (FFFF = none); redrawn on resume | u16le id | confirmed |
| cartridge EEPROM | 0x012 | 0x4 | picture layer 1 | First extra picture layer at the bookmark: picture id (FFFF = none) and a parameter | u16le id, u16le param | likely |
| cartridge EEPROM | 0x016 | 0x4 | picture layer 2 | Second extra picture layer: picture id (FFFF = none) and a parameter | u16le id, u16le param | likely |
| cartridge EEPROM | 0x01A | 0x4 | picture layer 3 | Third extra picture layer: picture id (FFFF = none) and a parameter | u16le id, u16le param | likely |
| cartridge EEPROM | 0x01E | 0x2 | check group 01 | Check word for bytes 0x10-0x1D | u16le sum | confirmed |
| cartridge EEPROM | 0x020 | 0xE | story vars 0 6 | Story variables 0-6 (counters/flags the script adds to, subtracts from and tests); cleared when a new story starts | u16le x7 | confirmed |
| cartridge EEPROM | 0x02E | 0x2 | check group 02 | Check word for bytes 0x20-0x2D | u16le sum | confirmed |
| cartridge EEPROM | 0x030 | 0xE | story vars 7 13 | Story variables 7-13; cleared when a new story starts | u16le x7 | confirmed |
| cartridge EEPROM | 0x03E | 0x2 | check group 03 | Check word for bytes 0x30-0x3D | u16le sum | confirmed |
| cartridge EEPROM | 0x040 | 0x4 | story vars 14 15 | Story variables 14-15; cleared at a new story; variable 15 is set from a system value each time a story is started or resumed | u16le x2 | likely |
| cartridge EEPROM | 0x044 | 0xA | story vars 16 20 | Story variables 16-20; NOT cleared by a new story, so they carry over between playthroughs; variables 17, 18, 19 steer how variables 0-2 change in the first, second and third story | u16le x5 | likely |
| cartridge EEPROM | 0x04E | 0x2 | check group 04 | Check word for bytes 0x40-0x4D | u16le sum | confirmed |
| cartridge EEPROM | 0x050 | 0x2 | resume script | Script routine to rerun when the bookmark is resumed (FFFF = none) | u16le code address | likely |
| cartridge EEPROM | 0x052 | 0x1 | new story marker | Set to 3 whenever a story is started from the title menu; read by the text engine | u8 | guessed |
| cartridge EEPROM | 0x053 | 0x1 | bookmarked once | Set to 1 by every bookmark | u8 flag | likely |
| cartridge EEPROM | 0x054 | 0x2 | sprite count | Number of extra sprite/overlay records in use at the bookmark (0-8) | u16le | likely |
| cartridge EEPROM | 0x056 | 0x8 | unknown 056 | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x05E | 0x2 | check group 05 | Check word for bytes 0x50-0x5D | u16le sum | confirmed |
| cartridge EEPROM | 0x060 | 0xCC | scene history | Read-back history of visited scenes, one byte per scene number; on a chapter change the entry is FF, new chapter, previous chapter, FF, scene. Used to step back to earlier pages. The check words at 0x6E,0x7E,...,0x11E sit inside this range and are skipped | bytes | confirmed |
| cartridge EEPROM | 0x06E | 0x2 | check words in lists | Check words at every offset ending in E inside 0x060-0x17F (0x6E ... 0x16E), one per 16-byte group | u16le sum | confirmed |
| cartridge EEPROM | 0x12C | 0x2 | history length | Write position in the scene history (counts data bytes plus skipped check words) | u16le | confirmed |
| cartridge EEPROM | 0x12E | 0x2 | unknown 12E | Unknown; equal to the history length in every save seen | u16le | guessed |
| cartridge EEPROM | 0x130 | 0x48 | sprite records | Up to 8 extra sprite/overlay records of 4 words each, redrawn on resume; only the first sprite_count are used, the rest is leftover. The check words at 0x13E,0x14E,0x15E,0x16E sit inside and are skipped | u16le x4 per record | likely |
| cartridge EEPROM | 0x178 | 0x6 | unknown 178 | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x17E | 0x2 | check group 17 | Check word for bytes 0x170-0x17D | u16le sum | confirmed |
| cartridge EEPROM | 0x180 | 0x180 | backup copy | Second, identical copy of bytes 0x000-0x17F with its own check words; read only when the first copy fails a check in bytes 0x000-0x14F | same as first copy | confirmed |
| cartridge EEPROM | 0x300 | 0x500 | unused | Not used (zero in every save) | - | confirmed |
| built-in EEPROM | 0x000 | 0x800 | not used | The game does not write the console internal memory for its save | - | confirmed |

## Saved fields (20)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0bb6-0d35 | 384 | save_image | code 4000:8f18/8fec | 4000:8fec,4000:8e06 |
| 0x0bb6 | 4 | save_magic | code 4000:8e06,4000:909e | 4000:8e06 |
| 0x0bba | 1 | bookmark_present | code 4000:d2e2, diff blank vs a test save | 4000:d294 |
| 0x0bbb | 2 | cur_chapter | code | 4000:d294,4000:e1aa,4000:390d,4000:3fa3,4000:4e5c(read),4000:21e7,4000:49cd |
| 0x0bbd | 2 | cur_scene | code; diff test saves | 4000:d294,4000:390d,4000:3a8b,4000:3cdb,4000:3fa3,4000:49cd,4000:e1aa |
| 0x0bbf | 1 | opt_text_speed | code 4000:d294; diff a test save | 4000:d294,4000:8e06,4000:49cd |
| 0x0bc0 | 1 | opt_one_hand | code 4000:d294; diff a test save | 4000:d294,4000:8e06,4000:49cd |
| 0x0bc1 | 1 | extra_menu_unlocked | code 4000:d813 | - |
| 0x0bc6 | 2 | save_bg_picture | code 4000:9155 | 4000:9155,4000:8e06,4000:8ead |
| 0x0bc8 | 12 | save_picture_layers | code 4000:9155 | 4000:9155,4000:8e06,4000:8ead |
| 0x0bd6 | 14 | story_vars_a | code 4000:3670; diff a test save | 4000:3670,4000:8e85 |
| 0x0be6 | 14 | story_vars_b | code 4000:3670 | 4000:3670,4000:8e85 |
| 0x0bf6 | 14 | story_vars_c | code 4000:3670,4000:e20b,4000:db76 | 4000:3670,4000:8e85,4000:e1aa,4000:d949 |
| 0x0c06 | 2 | save_resume_script | code 4000:9155 | 4000:9155,4000:8e06,4000:8ead |
| 0x0c08 | 1 | new_story_marker | code 4000:e1ed | 4000:e1aa |
| 0x0c09 | 1 | bookmarked_once | code 4000:d2e8 | 4000:d294 |
| 0x0c0a | 2 | save_sprite_count | code 4000:91af | 4000:9155,4000:8ead |
| 0x0c16 | 204 | scene_history | code 4000:4e5c; diff test saves | 4000:4e5c |
| 0x0ce2 | 2 | history_pos | code; diff | 4000:4e5c,4000:3fa3,4000:2906,4000:3da3,4000:8e85,4000:8ead |
| 0x0ce6 | 72 | save_sprite_records | code 4000:9155 | 4000:9155 |

## Game code that changes saved values (20)

| Address | Name | Updates |
|---|---|---|
| 4000:8f18 | eeprom_save_write | EEPROM 0x000-0x2ff |
| 4000:8fb1 | eeprom_write_word | EEPROM word |
| 4000:8f06 | eeprom_write_enable | EEPROM control |
| 4000:8fec | eeprom_save_load | save_image 0bb6,  0bb4,  0b5a-0b68,  0b6a,  0bb2 |
| 4000:9133 | eeprom_read_word | 0d5e |
| 4000:8e06 | save_image_init | save_image (zero,  defaults,  magic) |
| 4000:8e85 | new_story_clear_vars | 0bd6-0bf9,  0ce2 |
| 4000:8ead | new_story_clear_pictures | 0ce2, 0c0a, 0bc6-0bd0, 0c06, 0b5a-0b68 |
| 4000:e1aa | start_new_story | 0bbb, 0bbd, 0c08, 0bf8 |
| 4000:d294 | pause_menu_bookmark | 0bba, 0bbb, 0bbd, 0c09, 0bbf, 0bc0 then calls 8f18 |
| 4000:9155 | pictures_to_save_image | 0bc6-0bd2, 0c06, 0ce6, 0c0a |
| 4000:4e1a | snapshot_shown_page | 0b0e, 0b10, 0b12, 0b14 |
| 4000:4e5c | history_append | 0c16[], 0ce2 |
| 4000:3670 | script_var_op | 0bd6[], 0be6[], 0bf6[] |
| 4000:390d | goto_scene | 0bbd, 0bbb |
| 4000:3fa3 | history_step_back | 0bbb, 0bbd, 0ce2 |
| 4000:91da | script_picture_ops | 0b5a, 0b5c-0b66, 0b68, 0b6a[], 0bb2 |
| 4000:4c8d | resume_redraw | screen |
| 4000:d76f | title_menu_build | 0aec, 0af6, 0af8 |
| 4000:d949 | title_menu | 0b0e, 0b12, 0bf8 |

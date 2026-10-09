# Another Heaven: Memory of Those Days: save map

Part of [Another Heaven: Memory of Those Days](Another-Heaven-Memory-of-Those-Days#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (36 fields, 16 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 2 | init mark | Format mark 0x1234. If it is missing at power-on the game clears the whole memory and writes the mark | u16le | confirmed |
| cartridge EEPROM | 0x002 | 2 | unused | Never written (the settings record starts at 0x004) | - | confirmed |
| cartridge EEPROM | 0x004 | 2 | sys magic | Settings record marker, text "SY" | ascii | confirmed |
| cartridge EEPROM | 0x006 | 2 | sys check | Check value of the settings record: 16-bit sum of the 16 words at 0x004-0x023 with this word counted as 0 | u16le sum16 | confirmed |
| cartridge EEPROM | 0x008 | 4 | story marks | 32 story marks shared by all save slots (bit n-1 = mark n). Set or cleared by story commands; story commands branch on them; mark 20 is checked by one menu screen | bitflags u32le | likely |
| cartridge EEPROM | 0x00C | 2 | play minutes | Total play time in minutes (stops at 5999 = 99 h 59 min). Copied into a slot when saving and shown as 00時間10分 in the slot list | u16le | confirmed |
| cartridge EEPROM | 0x00E | 2 | play frames | Frames counted toward the next play-time minute (0-4500, about 60 s); counts only while playing, not in menus | u16le | confirmed |
| cartridge EEPROM | 0x010 | 1 | menu choice a | Remembered cursor of a four-picture menu screen (picture 0x514+n is shown for the remembered entry) | u8 | guessed |
| cartridge EEPROM | 0x011 | 1 | menu choice b | Remembered choice 0-2 of a three-way menu that plays music 11/12/13 for the choice | u8 | guessed |
| cartridge EEPROM | 0x012 | 1 | sys 0x12 | Unknown, default 0x23 | u8 | unknown |
| cartridge EEPROM | 0x013 | 1 | sys 0x13 | Unknown, default 0x23 | u8 | unknown |
| cartridge EEPROM | 0x014 | 1 | sys 0x14 | Unknown, default 0 | u8 | unknown |
| cartridge EEPROM | 0x015 | 15 | sys reserved | Rest of the settings record, always 0; part of the check sum | - | unknown |
| cartridge EEPROM | 0x024 | 60 | unused | Never written after the power-on clear | - | confirmed |
| cartridge EEPROM | 0x060 | 32 | seen chapters | One bit per story file (bit n of byte 0x060+n/8): set the first time that story file is entered. Not tied to a slot. Read by the in-game contents (もくじ) page | bitflags | confirmed |
| cartridge EEPROM | 0x080 | 384 | seen scenes | Four bytes per story file (0x080+file*4): bit b of the first word = scene b of that file has been reached. Scenes 16 and higher go to the second word, and the code then uses the high byte of the scene number as bit index (a quirk). Not tied to a slot. Written immediately to memory, followed by a settings-record save | bitflags | confirmed |
| cartridge EEPROM | 0x200 | 2 | slot1 magic | Save slot 1 (捜査メモ その1) marker "AH"; slots 2 and 3 are the same 32-byte record at 0x400 and 0x600 | ascii | confirmed |
| cartridge EEPROM | 0x202 | 2 | slot check | Slot check value: 16-bit sum of the slot's 16 words with this word counted as 0. A slot is listed as empty if the marker or sum is wrong | u16le sum16 | confirmed |
| cartridge EEPROM | 0x204 | 2 | slot minutes | Play time in minutes at the moment of saving (copy of 0x00C); shown in the save/load list | u16le | confirmed |
| cartridge EEPROM | 0x206 | 2 | story file | Current story file number (1 = start of a new game; 0x5c/0x5d are other start points) | u16le | confirmed |
| cartridge EEPROM | 0x208 | 2 | scene | Current scene number inside the story file | u16le | confirmed |
| cartridge EEPROM | 0x20A | 2 | script pos | Read position inside the current scene | u16le | likely |
| cartridge EEPROM | 0x20C | 2 | resume pos | Read position to resume from; the restore code copies it into the read position | u16le | likely |
| cartridge EEPROM | 0x20E | 1 | background | Background picture number shown when the save was made | u8 | likely |
| cartridge EEPROM | 0x20F | 1 | slot 0x0f | Unknown (RAM 0231), 0 in saves | u8 | unknown |
| cartridge EEPROM | 0x210 | 1 | portrait | Character picture on screen (0xFF = none; below 0x80 = picture number) | u8 | likely |
| cartridge EEPROM | 0x211 | 1 | picture2 | Second picture number (0xFF = none) | u8 | likely |
| cartridge EEPROM | 0x212 | 2 | picture2 pos | Position/parameters of the second picture (two bytes) | 2 x u8 | likely |
| cartridge EEPROM | 0x214 | 1 | text speed | Text speed: 0 = fast (速), 1 = normal (普), 2 = slow (遅) | u8 | confirmed |
| cartridge EEPROM | 0x215 | 1 | music | Background music track playing when saved (0 = none); restarted on load | u8 | likely |
| cartridge EEPROM | 0x216 | 1 | slot 0x16 | Flag restored on load (RAM 0238), 0 in saves | u8 | guessed |
| cartridge EEPROM | 0x217 | 1 | menu toggle | Two-way setting of the in-game notebook menu (0/1), changed with left/right on its menu line | u8 | likely |
| cartridge EEPROM | 0x218 | 1 | window mode | Text window mode set by story command (0 or 1, default 1) | u8 | likely |
| cartridge EEPROM | 0x219 | 2 | window pos | Text window position/size (default 0x19,0x0f; other layout 0x15,0x03) | 2 x u8 | likely |
| cartridge EEPROM | 0x21B | 5 | slot tail | Rest of the slot record (RAM 023d-0241), zero in saves; 023d and 023f are cleared at new game | - | unknown |
| cartridge EEPROM | 0x220 | 480 | unused | Rest of the 0x200-byte area after each slot record (0x220-0x3FF, 0x420-0x5FF, 0x620-0x7FF) | - | confirmed |

## Saved fields (4)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0200-021f | 32 | sys_record | code 4200:800d/8065/8093; recomputed sum on test saves | 4200:800d (builds magic+sum), 4200:8065 (load), 4200:0195 (defaults) |
| 0x0222-0241 | 32 | slot_record | code 4200:7e77/7edf/7f0f; diff test saves, test saves | 4200:7e77 (magic, sum, 0226), 4200:7edf (load) |
| 0xeeprom 0060-007f | 32 | seen_chapters | code 4200:818d set, 4200:81c1 test; diff test saves | 4200:818d |
| 0xeeprom 0080-01ff | 384 | seen_scenes | code 4200:8157 set, 4200:81e8 test; diff test saves | 4200:8157 |

## Game code that changes saved values (22)

| Address | Name | Updates |
|---|---|---|
| 4000:0359 | eep_write_enable | - |
| 4000:03b6 | eep_read_word | - |
| 4000:045c | eep_write_word | - |
| 4200:80e5 | eep_read | - |
| 4200:8125 | eep_write | - |
| 4200:7cf0 | eep_format_check | EEPROM word 0,  all words |
| 4200:7e40 | eep_erase_all | EEPROM word 0 |
| 4200:800d | sys_save | EEPROM 0x004-0x023 |
| 4200:8065 | sys_load | RAM 0200-021f |
| 4200:8093 | sys_check | - |
| 4200:0195 | sys_defaults | RAM 0204-0210 |
| 4200:7e77 | slot_save | EEPROM (n+1)*0x200 +0x00..0x1f |
| 4200:7edf | slot_load | RAM 0222-0241 |
| 4200:7f0f | slot_check | - |
| 4200:7f6f | any_slot_valid | - |
| 4200:818d | mark_seen_chapter | EEPROM 0x060-0x07f |
| 4200:8157 | mark_seen_scene | EEPROM 0x080-0x1ff |
| 4200:81c1 | test_seen_chapter | - |
| 4200:81e8 | test_seen_scene | - |
| 4200:8ce6 | frame_tick_playtime | RAM 020a,  0208 |
| 4200:450b | cmd_story_mark | RAM 0204-0207 |
| 4200:1481 | notebook_menu | RAM 0236 (text speed),  0239,  0294 |

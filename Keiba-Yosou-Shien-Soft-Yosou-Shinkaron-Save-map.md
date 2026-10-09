# Keiba Yosou Shien Soft: Yosou Shinkaron: save map

Part of [Keiba Yosou Shien Soft: Yosou Shinkaron](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (34 fields, 14 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| sram | 0x0000 | 4 | magic | Save signature 'YS91'; if it does not match the copy in the cartridge ROM the whole save is wiped and rebuilt from the built-in samples | ascii | confirmed |
| sram | 0x0004 | 1 | active logic slot | Which of the three prediction-logic slots is in use (0-2) | u8 | confirmed |
| sram | 0x0005 | 11 | unused | Always zero | - | unknown |
| sram | 0x0010 | 12 | logic1 name | Name of prediction-logic slot 1 (factory value 'SAMPLE-1') | ascii, zero padded | confirmed |
| sram | 0x001C | 2 | logic1 used | Number of non-empty instruction words in logic slot 1 (shown on the logic menu) | u16le | confirmed |
| sram | 0x001E | 2 | unknown | Zero | - | unknown |
| sram | 0x0020 | 12 | logic2 name | Name of logic slot 2 (empty when all zero; menu then shows a placeholder) | ascii | likely |
| sram | 0x002C | 2 | logic2 used | Used-word count of logic slot 2 | u16le | likely |
| sram | 0x002E | 2 | unknown | Zero | - | unknown |
| sram | 0x0030 | 12 | logic3 name | Name of logic slot 3 | ascii | likely |
| sram | 0x003C | 2 | logic3 used | Used-word count of logic slot 3 | u16le | likely |
| sram | 0x003E | 2 | unknown | Zero | - | unknown |
| sram | 0x0040 | 0xDC8 | logic1 rules | Prediction-logic slot 1: 21 rule lines of 0xA8 bytes (84 words each); factory copy of the built-in sample logic, 14 lines used | u16le words; word layout (type in top nibble, operand below) not decoded | confirmed |
| sram | 0x0E08 | 0xDC8 | logic2 rules | Prediction-logic slot 2 rule lines (same layout) | u16le words | likely |
| sram | 0x1BD0 | 0xDC8 | logic3 rules | Prediction-logic slot 3 rule lines (same layout) | u16le words | likely |
| sram | 0x2998+0x369*n+0x00 | 2 (bits 0-3) | race number | Race number of race-card entry n (n=0..13), e.g. 11 for '11R' | u16le bitfield | confirmed |
| sram | 0x2998+0x369*n+0x00 | (bits 4-8) | race day | Day of month; whole word zero = empty slot | u16le bitfield | confirmed |
| sram | 0x2998+0x369*n+0x00 | (bits 9-15) | race month | Months counted from January of Heisei 10: year = value/12 + 10 (Heisei), month = value%12 + 1 | u16le bitfield | confirmed |
| sram | 0x2998+0x369*n+0x02 | 2 (bit 0) | unknown | Zero in all samples | - | unknown |
| sram | 0x2998+0x369*n+0x02 | (bits 1-5) | distance | Race distance: (value + 9) x 100 metres | u16le bitfield | confirmed |
| sram | 0x2998+0x369*n+0x02 | (bits 6-7) | surface | Track surface symbol index (1 = turf in all samples) | u16le bitfield | likely |
| sram | 0x2998+0x369*n+0x03 | (bits 8-11) | venue | Racecourse: 1 Tokyo, 2 Nakayama, 3 Kyoto, 4 Hanshin, 7 Chukyo (2-character name table at ROM 9000:56D0) | u16le bitfield | confirmed |
| sram | 0x2998+0x369*n+0x03 | (bits 12-15) | unknown | 1 in all samples | - | unknown |
| sram | 0x2998+0x369*n+0x04 | 1 (bits 0-4) | runners | Number of horses in the race (filled runner entries) | u8 bitfield | confirmed |
| sram | 0x2998+0x369*n+0x04 | (bits 5-7) | unknown | 1 in all samples | - | unknown |
| sram | 0x2998+0x369*n+0x05 | 1 | unknown | Flags (0x40/0x80/0xC0 in samples) | bitflags? | unknown |
| sram | 0x2998+0x369*n+0x06 | 3 | unknown | Varies per race; meaning not found | - | unknown |
| sram | 0x2998+0x369*n+0x09+0x30*k | 9 | horse name | Name of runner k (k=0..17) | game character codes, zero padded | likely |
| sram | 0x2998+0x369*n+0x12+0x30*k | 39 | horse data | Per-runner data used by the prediction (past form etc.), packed | not decoded | unknown |
| sram | 0x2998+0x369*n+0x365 | 4 | unknown | Last 4 bytes of the record; hold 2B 06 34 01 even when the 18th runner slot is empty | - | unknown |
| sram | 0x5AE4 | 0x51A | unused | After the 14th race slot; always zero | - | likely |
| sram | 0x5FFE | 2 | checksum | Sum of all bytes 0x0000-0x5FFD as 16-bit, little-endian; a mismatch wipes the save and restores the samples | u16le | confirmed |
| sram | 0x6000 | 0x2000 | work area | Not save data: scratch memory the game uses while running; not read at power-on | - | confirmed |
| ieep | 0x00 | 128 | not used | Console internal EEPROM is not touched by this game (owner name/profile area only) | - | confirmed |

## Saved fields (35)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x1a00-1a01 | 2 | var_1a00 | MOV BL,byte ptr [0x1a00] before JZ 0x8000:8d6c at 8000:8d60 (target e0075 8000:8d62); MOV BL,byte ptr [0x1a00] before JZ 0x8000:b339 at 8000:b32d (target e0110 8000:b32f) | 42 |
| 0x1a02 | 1 | var_1a02 | CMP [1a02],3 then JZ at 88b92 (fn 8000:8b77); the target side was not seen running (18 B); CMP [1a02],0 then JZ at 8b7b0 (fn 8000:b761); the fallthrough side was not seen running (17 B); CMP [1a02],1 then JZ at 8b108 (fn 8000:b0e1); the fallthrough side was not seen running (3 B) | 19 |
| 0x1a03 | 1 | rec_1a03 | - | 19 |
| 0x1a04 | 1 | rec_1a04 | - | 23 |
| 0x1a05 | 1 | var_1a05 | CMP byte ptr [0x1a05],0x8 before JZ 0x8000:8d44 at 8000:8d25 (target e0073 8000:8d27) | 17 |
| 0x1a06-1a0b | 6 | rec_gap1a06 | - | 18 |
| 0x1a0c | 1 | rec_1a0c | - | 15 |
| 0x1a0d | 1 | var_1a0d | CMP [1a0d],7 then JNZ at 8b48e (fn 8000:b441); the fallthrough side was not seen running (7 B) | 11 |
| 0x1a0e | 1 | var_1a0e | MOV BL,byte ptr [0x1a0e] before JZ 0x8000:b4d9 at 8000:b4cd (target e0115 8000:b4cf) | 11 |
| 0x1a0f-1b4f | 321 | rec_gap1a0f | - | 22 |
| 0x1b50 | 1 | var_1b50 | CMP byte ptr [0x1b50],0xb before JNC 0x8000:7d84 at 8000:7d71 (target F6 8000:7d84); CMP [1b50],b then JC at 877fe (fn 8000:77bd); the fallthrough side was not seen running (99 B); CMP [1b50],b then JC at 882a3 (fn 8000:829d); the fallthrough side was not seen running (81 B); CMP [1b50],b then JNC at 87d6c (fn 8000:7d26); the target side was not seen running (77 B) | 9 |
| 0x1b51 | 1 | rec_1b51 | - | 10 |
| 0x1b52 | 1 | rec_1b52 | - | 10 |
| 0x1b53 | 1 | rec_1b53 | - | 5 |
| 0x1b54 | 1 | rec_1b54 | - | 5 |
| 0x1b55 | 1 | rec_1b55 | - | 7 |
| 0x1b56 | 1 | rec_1b56 | - | 7 |
| 0x1b57 | 1 | rec_1b57 | - | 7 |
| 0x1b58 | 1 | rec_1b58 | - | 7 |
| 0x1b59 | 1 | rec_1b59 | - | 8 |
| 0x1b5a | 1 | rec_1b5a | - | 6 |
| 0x1b5b | 1 | rec_1b5b | - | 6 |
| 0x1b5c | 1 | rec_1b5c | - | 7 |
| 0x1b5d | 1 | rec_1b5d | - | 9 |
| 0x1b5e | 1 | rec_1b5e | - | 8 |
| 0x1b5f | 1 | rec_1b5f | - | 6 |
| 0x1b60 | 1 | rec_1b60 | - | 6 |
| 0x1b61 | 1 | rec_1b61 | - | 7 |
| 0x1b62 | 1 | rec_1b62 | - | 8 |
| 0x1b63 | 1 | rec_1b63 | - | 7 |
| 0x1b64 | 1 | rec_1b64 | - | 7 |
| 0x1b65 | 1 | rec_1b65 | - | 7 |
| 0x1b66 | 1 | rec_1b66 | - | 6 |
| 0x1b67 | 1 | rec_1b67 | - | 7 |
| 0x1b68-1d68 | 513 | rec_gap1b68 | - | 11 |

## Game code that changes saved values (76)

| Address | Name | Updates |
|---|---|---|
| 8000:016a | add_to_v0118 *(guessed)* | - |
| 8000:0184 | set_var_1a00_work_const *(guessed)* | -, var_1a00_work |
| 8000:4cd0 | add_to_var_1a00_etc *(guessed)* | rec_1a03, var_1a00 |
| 8000:4d39 | set_var_1a00_const *(guessed)* | var_1a00 |
| 8000:4d5f | add_sub_var_1a02_etc *(guessed)* | var_1a00_work, var_1a02 |
| 8000:4f51 | sub_from_rec_1a04 *(guessed)* | rec_1a04 |
| 8000:4f99 | writes_6_vars_var_1a05_etc *(guessed)* | rec_1a0c, rec_gap1a06, rec_gap1a0f, var_1a05, var_1a0d, var_1a0e |
| 8000:4ff9 | writes_6_vars_var_1a05_etc *(guessed)* | rec_1a0c, rec_gap1a06, rec_gap1a0f, var_1a05, var_1a0d, var_1a0e |
| 8000:5026 | writes_10_vars_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, rec_1a0c, rec_gap1a06, rec_gap1a0f, var_1a00, var_1a02, var_1a05, var_1a0d, var_1a0e |
| 8000:57e6 | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:595f | modify_rec_gap1a0f *(guessed)* | rec_gap1a0f |
| 8000:59a9 | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:6eaf | set_bits_rec_gap1a0f_etc *(guessed)* | rec_1b62, rec_gap1a0f, rec_gap1b68 |
| 8000:6f42 | write_v1da8 *(guessed)* | - |
| 8000:6f99 | load_record_369 | rec_1a03, rec_1a04, rec_1a0c, rec_1b51, rec_1b52, rec_1b53, rec_1b54, rec_1b55, rec_1b56, rec_1b57, rec_1b58, rec_1b59, rec_1b5a, rec_1b5b, rec_1b5c, rec_1b5d, rec_1b5e, rec_1b5f, rec_1b60, rec_1b61, rec_1b62, rec_1b63, re |
| 8000:706e | write_rec_gap1a06 *(guessed)* | rec_gap1a06 |
| 8000:730b | save_record_369b | var_1a00_work |
| 8000:73dc | writes_36_vars_var_1a00_etc *(guessed)* | -, rec_1a03, rec_1a04, rec_1a0c, rec_1b51, rec_1b52, rec_1b53, rec_1b54, rec_1b55, rec_1b56, rec_1b57, rec_1b58, rec_1b59, rec_1b5a, rec_1b5b, rec_1b5c, rec_1b5d, rec_1b5e, rec_1b5f, rec_1b60, rec_1b61, rec_1b62, rec_1b63,  |
| 8000:74d0 | clear_bits_rec_1b59_etc *(guessed)* | rec_1b59, rec_1b5d |
| 8000:7576 | writes_10_vars_var_1b50_etc *(guessed)* | rec_1b51, rec_1b52, rec_1b59, rec_1b5d, rec_1b5e, rec_1b5f, rec_1b60, rec_1b61, var_1a00_work, var_1b50 |
| 8000:772c | add_sub_rec_1b59_etc *(guessed)* | rec_1b59, rec_1b5a, rec_1b5b |
| 8000:77bd | set_var_1a00_etc_const *(guessed)* | rec_1a0c, rec_1b5c, rec_gap1a0f, var_1a00, var_1a02 |
| 8000:78d5 | set_var_1a00_const *(guessed)* | var_1a00 |
| 8000:7912 | modify_var_1a00_etc *(guessed)* | rec_1a03, rec_gap1a0f, var_1a00, var_1a0d |
| 8000:799e | sub_from_rec_1b63 *(guessed)* | rec_1b63 |
| 8000:7b5f | add_sub_rec_1b5e_etc *(guessed)* | rec_1b5e, rec_1b61 |
| 8000:7bed | update_var_1a00_etc *(guessed)* | rec_1a0c, rec_1b64, rec_1b65, rec_gap1a0f, var_1a00 |
| 8000:7c49 | update_rec_gap1a0f_etc *(guessed)* | rec_1b64, rec_1b65, rec_1b66, rec_gap1a0f |
| 8000:7cc7 | write_var_1a00 *(guessed)* | var_1a00 |
| 8000:7d26 | write_rec_1b62 *(guessed)* | rec_1b62 |
| 8000:7f49 | update_rec_1b55_etc *(guessed)* | rec_1b55, rec_1b56, rec_1b57, rec_1b58 |
| 8000:81fa | add_sub_rec_1b5c_etc *(guessed)* | rec_1b5c, rec_1b5d |
| 8000:843c | copy_into_rec_gap1a0f *(guessed)* | rec_gap1a0f |
| 8000:8467 | update_var_1a00_etc *(guessed)* | rec_gap1a0f, var_1a00 |
| 8000:849b | add_to_rec_1b67_etc *(guessed)* | rec_1b67, rec_gap1b68 |
| 8000:84d6 | sub_from_var_1b50_etc *(guessed)* | rec_1b51, rec_1b52, rec_1b67, var_1b50 |
| 8000:850b | load_record_a8 | rec_1a04, rec_1a0c, rec_1b63, rec_gap1a06, rec_gap1a0f, var_1a00, var_1a02, var_1a0e |
| 8000:85d3 | writes_35_vars_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, rec_1a0c, rec_1b51, rec_1b52, rec_1b53, rec_1b54, rec_1b55, rec_1b56, rec_1b57, rec_1b58, rec_1b59, rec_1b5a, rec_1b5b, rec_1b5c, rec_1b5d, rec_1b5e, rec_1b5f, rec_1b60, rec_1b61, rec_1b62, rec_1b63, re |
| 8000:86de | add_sub_var_1a00_etc *(guessed)* | var_1a00, var_1a00_work |
| 8000:89b0 | add_sub_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, var_1a00, var_1a02, var_1a05 |
| 8000:8adb | add_sub_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, var_1a00 |
| 8000:8b77 | set_var_1a00_etc_const *(guessed)* | rec_1a04, var_1a00, var_1a05 |
| 8000:8d18 | add_sub_var_1a00_etc *(guessed)* | var_1a00, var_1a05 |
| 8000:8d82 | add_to_var_1a00_etc *(guessed)* | var_1a00, var_1a05 |
| 8000:8e12 | update_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, var_1a00, var_1a02, var_1a05 |
| 8000:8ed5 | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:8fef | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:914a | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:9189 | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:ad0b | add_sub_var_1a00_etc *(guessed)* | var_1a00, var_1a00_work |
| 8000:afa6 | add_sub_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, var_1a00, var_1a00_work, var_1a02 |
| 8000:b0e1 | add_sub_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, var_1a00 |
| 8000:b17f | set_var_1a00_etc_const *(guessed)* | rec_1a04, var_1a00 |
| 8000:b2e3 | add_sub_var_1a00 *(guessed)* | var_1a00 |
| 8000:b38d | update_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, var_1a00, var_1a02, var_1a05 |
| 8000:b441 | add_sub_var_1a0d_etc *(guessed)* | var_1a00_work, var_1a0d, var_1a0e |
| 8000:b53a | add_to_var_1a00_etc *(guessed)* | rec_1a0c, rec_gap1a06, var_1a00 |
| 8000:b58d | sub_from_var_1a00_etc *(guessed)* | rec_1a0c, var_1a00, var_1a00_work |
| 8000:b6c3 | writes_9_vars_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, rec_1a0c, rec_gap1a06, var_1a00, var_1a02, var_1a05, var_1a0d, var_1a0e |
| 8000:b761 | add_sub_var_1a00_etc *(guessed)* | var_1a00, var_1a00_work, var_1a02 |
| 8000:b9e1 | set_var_1a00_etc_const *(guessed)* | var_1a00, var_1a02 |
| 8000:ba71 | set_var_1a00_work_const *(guessed)* | var_1a00_work |
| 8000:bb9b | writes_35_vars_var_1a00_etc *(guessed)* | rec_1a03, rec_1a04, rec_1a0c, rec_1b51, rec_1b52, rec_1b53, rec_1b54, rec_1b55, rec_1b56, rec_1b57, rec_1b58, rec_1b59, rec_1b5a, rec_1b5b, rec_1b5c, rec_1b5d, rec_1b5e, rec_1b5f, rec_1b60, rec_1b61, rec_1b62, rec_1b63, re |
| 8000:bdff | writes_36_vars_var_1a00_etc *(guessed)* | -, rec_1a03, rec_1a04, rec_1a0c, rec_1b51, rec_1b52, rec_1b53, rec_1b54, rec_1b55, rec_1b56, rec_1b57, rec_1b58, rec_1b59, rec_1b5a, rec_1b5b, rec_1b5c, rec_1b5d, rec_1b5e, rec_1b5f, rec_1b60, rec_1b61, rec_1b62, rec_1b63,  |
| 8000:0184 | boot_init_load_active_slot | 012d |
| 8000:0231 | save_validate_or_rebuild | sram 0000-5FFF |
| 8000:02b3 | save_write_checksum | sram 5FFE |
| 8000:02ce | restore_sample_race | sram 2998+0x369*AL |
| 8000:02ff | restore_sample_logic | sram 0040+0xDC8*AL,  0010+0x10*AL |
| 8000:856a | count_logic_words | sram 001C+0x10*slot |
| 8000:853c | save_logic_line | sram 0040+0xDC8*[012d]+0xA8*n |
| 8000:6f79 | save_race_record | sram 2998+0x369*[1da5] |
| 8000:ae05 | set_active_logic_slot | sram 0004,  012d |
| 8000:8c41 | copy_race_record | sram race[1a00] |
| 8000:8c74 | clear_race_record | sram race[1a01] |
| 8000:87c1 | draw_race_list | - |

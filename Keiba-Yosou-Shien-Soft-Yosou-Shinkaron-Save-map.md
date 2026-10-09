# Keiba Yosou Shien Soft: Yosou Shinkaron: save map

Part of [Keiba Yosou Shien Soft: Yosou Shinkaron](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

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

## Game code that changes saved values (64)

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

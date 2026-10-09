# X: Card of Fate: save map

Part of [X: Card of Fate](X-Card-of-Fate#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (35)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x2000 | 1 | key_held | button-reading code | 25 |
| 0x2001 | 1 | key_held | button-reading code | 17 |
| 0x2002 | 1 | eep_002 | - | 6 |
| 0x2003 | 1 | eep_003 | - | 6 |
| 0x2004 | 1 | eep_004 | - | 7 |
| 0x2005 | 1 | eep_005 | - | 9 |
| 0x2006 | 1 | eep_006 | - | 5 |
| 0x2007 | 1 | eep_007 | - | 3 |
| 0x2008 | 1 | eep_008 | - | 2 |
| 0x2009 | 1 | eep_009 | - | 1 |
| 0x200a | 1 | eep_00a | - | 2 |
| 0x200b | 1 | eep_00b | - | 1 |
| 0x200c | 1 | eep_00c | - | 2 |
| 0x200d | 1 | eep_00d | - | 1 |
| 0x200e | 1 | eep_00e | - | 2 |
| 0x200f | 1 | eep_00f | - | 1 |
| 0x2010 | 1 | eep_010 | - | 2 |
| 0x2011 | 1 | eep_011 | - | 1 |
| 0x2012 | 1 | eep_012 | - | 2 |
| 0x2013 | 1 | eep_013 | - | 1 |
| 0x2014 | 1 | eep_014 | - | 2 |
| 0x2015 | 1 | eep_015 | - | 1 |
| 0x2016 | 1 | eep_016 | - | 2 |
| 0x2017 | 1 | eep_017 | - | 1 |
| 0x2018 | 1 | eep_018 | - | 2 |
| 0x2019 | 1 | eep_019 | - | 1 |
| 0x201a | 1 | eep_01a | - | 2 |
| 0x201b | 1 | eep_01b | - | 1 |
| 0x201c | 1 | eep_01c | - | 2 |
| 0x201d | 1 | eep_01d | - | 8 |
| 0x201e-201f | 2 | eep_01e | - | 3 |
| 0x2020-2021 | 2 | eep_020 | - | 3 |
| 0x2022-2023 | 2 | eep_022 | - | 4 |
| 0x2024-2029 | 6 | eep_024 | - | 3 |
| 0x202a-202b | 2 | eep_02a | - | 3 |

## Game code that changes saved values (31)

| Address | Name | Updates |
|---|---|---|
| 4000:0000 reset | reset | key_held |
| 4000:01ab | writes_23_vars_key_held_etc *(guessed)* | -, eep_002, eep_004, eep_006, eep_008, eep_00a, eep_00c, eep_00e, eep_010, eep_012, eep_014, eep_016, eep_018, eep_01a, eep_01c, eep_01d_work, eep_01e, eep_020, eep_022, eep_024, eep_02a, key_held, key_held_work |
| 4000:09f7 | set_key_held_work_const *(guessed)* | key_held_work |
| 4000:327e | add_to_v0442 *(guessed)* | - |
| 4000:3340 | add_to_key_held_work *(guessed)* | -, key_held_work |
| 5000:0314 | read_input_into_key_held *(guessed)* | key_held |
| 5000:13ad | read_input_into_key_held *(guessed)* | key_held |
| 5000:1e9c | update_eep_022_etc *(guessed)* | eep_022, eep_024, eep_02a |
| 5000:21c4 | read_input_into_key_held_etc *(guessed)* | eep_004, eep_005, eep_01d, eep_01d_work, key_held |
| 5000:25dc | load_eep_01d_work_from_rom *(guessed)* | eep_01d_work |
| 5000:2eaf | add_to_eep_01d *(guessed)* | eep_01d |
| 5000:3d8a | write_eep_006_etc *(guessed)* | eep_006, eep_007 |
| 5000:3e4e | read_input_into_key_held *(guessed)* | key_held |
| 5000:3e8e | read_input_into_key_held_etc *(guessed)* | eep_002, eep_004, eep_005, key_held |
| 5000:43a2 | add_sub_eep_003_etc *(guessed)* | eep_003, eep_005 |
| 5000:4c14 | add_sub_eep_003_etc *(guessed)* | eep_003, eep_005 |
| 5000:4da8 | modify_eep_002 *(guessed)* | eep_002 |
| 5000:4ee2 | modify_eep_002 *(guessed)* | eep_002 |
| 5000:56f3 | set_eep_006_const *(guessed)* | eep_006 |
| 5000:58ab | read_input_into_key_held_etc *(guessed)* | eep_004, key_held |
| 5000:5900 | set_key_held_etc_const *(guessed)* | eep_004, key_held |
| 5000:6bd3 | read_input_into_key_held *(guessed)* | key_held |
| 5000:7137 | read_input_into_key_held_etc *(guessed)* | eep_01d, key_held |
| 5000:7792 | read_input_into_eep_01d_work *(guessed)* | eep_01d_work |
| 5000:7d31 | read_input_into_key_held_etc *(guessed)* | eep_004, key_held |
| 5000:7ebc | read_input_into_key_held *(guessed)* | key_held |
| 5000:8ecb | read_input_into_key_held *(guessed)* | key_held |
| 5000:c0fe | writes_28_vars_eep_002_etc *(guessed)* | eep_002, eep_003, eep_004, eep_005, eep_006, eep_007, eep_008, eep_009, eep_00a, eep_00b, eep_00c, eep_00d, eep_00e, eep_00f, eep_010, eep_011, eep_012, eep_013, eep_014, eep_015, eep_016, eep_017, eep_018, eep_019, eep_01a,  |
| b000:0000 | set_bits_eep_02a *(guessed)* | eep_02a |
| b000:0296 | add_to_eep_01e_etc *(guessed)* | eep_01e, eep_020 |
| b000:23bd | update_eep_01e_etc *(guessed)* | eep_01e, eep_020, eep_022 |

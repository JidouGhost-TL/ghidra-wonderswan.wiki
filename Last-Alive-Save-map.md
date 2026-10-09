# Last Alive: save map

Part of [Last Alive](Last-Alive#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (22)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0b59-0b5a | 2 | eep_01a | - | 4 |
| 0x0b5b-0b5c | 2 | eep_01b | - | 2 |
| 0x0b5d-0b5e | 2 | eep_01d | - | 1 |
| 0x0b5f-0b60 | 2 | eep_01f | - | 11 |
| 0x0b61-0b62 | 2 | eep_021 | - | 9 |
| 0x0b63-0b64 | 2 | eep_023 | - | 8 |
| 0x0b65-0b66 | 2 | eep_025 | - | 9 |
| 0x0b67-0b68 | 2 | eep_027 | - | 9 |
| 0x0b69-0b6a | 2 | eep_029 | - | 9 |
| 0x0b6b-0b6c | 2 | eep_02b | - | 9 |
| 0x0b6d-0b6e | 2 | eep_02d | - | 1 |
| 0x0b6f-0b70 | 2 | eep_02f | - | 10 |
| 0x0bb3-0bcc | 26 | eep_074 | - | 1 |
| 0x0c09-0c18 | 16 | eep_0ca | - | 1 |
| 0x0cc3 | 1 | eep_184 | - | 1 |
| 0x0cc4 | 1 | eep_184 | - | 1 |
| 0x0cc5-0cce | 10 | eep_185 | - | 1 |
| 0x0ccf | 1 | eep_18f | - | 1 |
| 0x0cd0-0cd3 | 4 | eep_190 | - | 1 |
| 0x0cd4 | 1 | eep_194 | - | 1 |
| 0x0cd5-0cdc | 8 | eep_195 | - | 1 |
| 0x0d19-0d34 | 28 | eep_1da | - | 1 |

## Game code that changes saved values (95)

| Address | Name | Updates |
|---|---|---|
| - | writes_8_vars_eep_01a_work_etc *(guessed)* | -, eep_01a_work, eep_01b_work, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d67 |
| 4000:0000 reset | reset | -, scratch_0449, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d67 |
| 4000:02e7 | set_scratch_0449_const *(guessed)* | -, scratch_0449 |
| 4000:04d4 | set_scratch_0449_const *(guessed)* | scratch_0449 |
| 4000:0642 | load_v0d69_from_rom *(guessed)* | - |
| 4000:0681 | load_v0d69_from_rom *(guessed)* | - |
| 4000:2164 | update_scratch_0d3f *(guessed)* | -, scratch_0d3f |
| 4000:218d | write_scratch_0d67 *(guessed)* | scratch_0d67 |
| 4000:2250 | modify_v097a *(guessed)* | - |
| 4000:226f | set_v098e_const *(guessed)* | - |
| 4000:22c3 | update_scratch_0d67 *(guessed)* | -, scratch_0d67 |
| 4000:231b | write_scratch_0d67 *(guessed)* | scratch_0d67 |
| 4000:23eb | add_to_scratch_0d67_etc *(guessed)* | -, scratch_0d45, scratch_0d67 |
| 4000:2992 | update_scratch_0d67 *(guessed)* | -, scratch_0d67 |
| 4000:2a6b | add_to_scratch_0d67_etc *(guessed)* | -, scratch_0d3f, scratch_0d45, scratch_0d67 |
| 4000:3636 | update_eep_01f_etc *(guessed)* | -, eep_01f, eep_02f |
| 4000:379e | add_to_v0b46 *(guessed)* | - |
| 4000:380d | add_to_v0994 *(guessed)* | - |
| 4000:3850 | copy_into_v0a38 *(guessed)* | - |
| 4000:38da | copy_into_v0a38 *(guessed)* | - |
| 4000:391c | update_scratch_0d3f_etc *(guessed)* | -, scratch_0a75, scratch_0d3f |
| 4000:3a1c | writes_6_vars_scratch_0d3f_etc *(guessed)* | -, scratch_0a75, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |
| 4000:3b6c | update_scratch_0d3f *(guessed)* | -, scratch_0d3f |
| 4000:3bd0 | update_scratch_0d3f_etc *(guessed)* | scratch_0a75, scratch_0d3f, scratch_0d41 |
| 4000:3c34 | add_sub_scratch_0d67_etc *(guessed)* | scratch_0a75, scratch_0d3f, scratch_0d41, scratch_0d67 |
| 4000:3e02 | update_scratch_0d3f_etc *(guessed)* | scratch_0d3f, scratch_0d41, scratch_0d43 |
| 4000:3e2c | writes_7_vars_scratch_0d67_etc *(guessed)* | -, scratch_0a75, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d67 |
| 4000:437d | add_sub_scratch_0d67_etc *(guessed)* | -, scratch_0d43, scratch_0d45, scratch_0d67 |
| 4000:44c0 | writes_6_vars_scratch_0d67_etc *(guessed)* | -, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d55, scratch_0d67 |
| 4000:481a | writes_7_vars_scratch_0d3f_etc *(guessed)* | -, scratch_0449, scratch_0a75, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |
| 4000:4975 | set_scratch_0449_const *(guessed)* | scratch_0449 |
| 4000:4997 | set_scratch_0449_const *(guessed)* | scratch_0449 |
| 4000:49f4 | set_scratch_0449_const *(guessed)* | -, scratch_0449 |
| 4000:4a19 | update_scratch_0d3f_etc *(guessed)* | scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |
| 4000:4ac3 | update_scratch_0d3f_etc *(guessed)* | scratch_0449, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |
| 4000:4bce | copy_into_v0a99 *(guessed)* | - |
| 4000:4c10 | copy_into_v0b9f *(guessed)* | - |
| 4000:4dd0 | add_sub_scratch_0d67_etc *(guessed)* | -, scratch_0d55, scratch_0d67 |
| 4000:58f2 | add_sub_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:5a4b | add_to_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:5bc1 | add_to_scratch_0d55 *(guessed)* | scratch_0d55 |
| 4000:5cb6 | add_to_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:5e31 | copy_into_v0d53 *(guessed)* | - |
| 4000:5f18 | set_scratch_0d55_const *(guessed)* | scratch_0d55 |
| 4000:5fea | writes_6_vars_scratch_0d3f_etc *(guessed)* | -, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d55 |
| 4000:6758 | set_v0a34_const *(guessed)* | - |
| 4000:67c2 | set_scratch_0d45_const *(guessed)* | scratch_0d45 |
| 4000:67fe | add_sub_v0a34 *(guessed)* | - |
| 4000:6880 | load_scratch_0d67_from_rom *(guessed)* | -, scratch_0d67 |
| 4000:68d6 | set_clear_bits_scratch_0d45_etc *(guessed)* | -, scratch_0d45, scratch_0d55 |
| 4000:6a5c | add_to_v04b0 *(guessed)* | - |
| 4000:6c83 | add_to_v0d57 *(guessed)* | - |
| 4000:70bf | add_sub_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:73bf | add_to_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:751b | set_clear_bits_scratch_0d67_etc *(guessed)* | -, scratch_0d45, scratch_0d55, scratch_0d67 |
| 4000:771a | write_vc020 *(guessed)* | - |
| 4000:7942 | add_sub_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:7bfa | add_to_scratch_0d55 *(guessed)* | scratch_0d55 |
| 4000:834d | write_scratch_0d67 *(guessed)* | scratch_0d67 |
| 4000:88b7 | write_scratch_0d67_etc *(guessed)* | scratch_0d43, scratch_0d67 |
| 4000:8930 | set_scratch_0d41_const *(guessed)* | scratch_0d41 |
| 4000:894f | set_scratch_0d43_const *(guessed)* | scratch_0d43 |
| 4000:89ce | set_scratch_0d41_const *(guessed)* | scratch_0d41 |
| 4000:8e66 | set_eep_01a_etc_const *(guessed)* | -, eep_01a, eep_01a_work |
| 4000:8ee5 | set_eep_01f_const *(guessed)* | eep_01f |
| 4000:8f0d | set_eep_01a_etc_const *(guessed)* | -, eep_01a, eep_01a_work |
| 4000:909f | add_to_scratch_0d67_etc *(guessed)* | -, scratch_0d55, scratch_0d67 |
| 4000:9138 | write_scratch_0d67 *(guessed)* | scratch_0d67 |
| 4000:9173 | writes_31_vars_eep_01a_etc *(guessed)* | -, eep_01a, eep_01a_work, eep_01b, eep_01b_work, eep_01d, eep_01f, eep_01f_work, eep_021, eep_023, eep_025, eep_027, eep_027_work, eep_029, eep_029_work, eep_02b, eep_02b_work, eep_02d, eep_02f, eep_02f_work, eep_074, eep |
| 4000:92ba | write_scratch_0d67 *(guessed)* | scratch_0d67 |
| 4000:92dc | update_eep_01a_etc *(guessed)* | -, eep_01a, eep_01b |
| 4000:9345 | writes_8_vars_eep_01f_etc *(guessed)* | eep_01f, eep_021, eep_023, eep_025, eep_027, eep_029, eep_02b, eep_02f |
| 4000:943f | writes_8_vars_eep_01f_etc *(guessed)* | eep_01f, eep_021, eep_023, eep_025, eep_027, eep_029, eep_02b, eep_02f |
| 4000:9542 | writes_8_vars_eep_01f_etc *(guessed)* | eep_01f, eep_021, eep_023, eep_025, eep_027, eep_029, eep_02b, eep_02f |
| 4000:9645 | writes_8_vars_eep_01f_etc *(guessed)* | eep_01f, eep_021, eep_023, eep_025, eep_027, eep_029, eep_02b, eep_02f |
| 4000:9810 | writes_9_vars_eep_01a_work_etc *(guessed)* | -, eep_01a_work, eep_01b_work, scratch_0449, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d67 |
| 4000:c68e | update_scratch_0d3f *(guessed)* | -, scratch_0d3f |
| 4000:c69f | load_scratch_0d67_from_rom *(guessed)* | -, scratch_0d67 |
| 4000:c6f5 | update_scratch_0d3f_etc *(guessed)* | scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |
| 4000:c71d | writes_7_vars_scratch_0d67_etc *(guessed)* | -, scratch_0449, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45, scratch_0d67 |
| 4000:c7a0 | write_scratch_0d55 *(guessed)* | -, scratch_0d55 |
| 4000:c81b | write_scratch_0d67_etc *(guessed)* | -, scratch_0d55, scratch_0d67 |
| 4000:c860 | add_sub_scratch_0d67_etc *(guessed)* | -, scratch_0449, scratch_0a75, scratch_0d55, scratch_0d67 |
| 4000:ca6c | modify_scratch_0d55 *(guessed)* | scratch_0d55 |
| 4000:cabe | set_scratch_0d3f_etc_const *(guessed)* | -, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |
| 4000:cd8a | write_scratch_0d67_etc *(guessed)* | -, scratch_0449, scratch_0d43, scratch_0d67 |
| 4000:ceb7 | set_scratch_0449_const *(guessed)* | -, scratch_0449 |
| 4000:cee8 | set_scratch_0449_const *(guessed)* | -, scratch_0449 |
| 4000:cf19 | set_v0d6b_const *(guessed)* | - |
| 4000:cf39 | add_sub_scratch_0d67_etc *(guessed)* | -, scratch_0449, scratch_0a75, scratch_0d67 |
| 4000:d790 | set_scratch_0449_const *(guessed)* | scratch_0449 |
| 4000:d83e | set_scratch_0449_etc_const *(guessed)* | -, scratch_0449, scratch_0a75 |
| 4000:da6a | set_scratch_0a75_const *(guessed)* | -, scratch_0a75 |
| 4000:dae7 | set_scratch_0a75_const *(guessed)* | -, scratch_0a75 |
| 4000:db4b | update_scratch_0d3f_etc *(guessed)* | -, scratch_0d3f, scratch_0d41, scratch_0d43, scratch_0d45 |

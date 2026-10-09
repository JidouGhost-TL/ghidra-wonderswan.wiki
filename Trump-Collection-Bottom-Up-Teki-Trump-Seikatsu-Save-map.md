# Trump Collection: Bottom-Up Teki Trump Seikatsu: save map

Part of [Trump Collection: Bottom-Up Teki Trump Seikatsu](Trump-Collection-Bottom-Up-Teki-Trump-Seikatsu#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (8)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x008b-009a | 16 | owner_gap008b(contains var_0098,var_0099,var_009a) | read 209 accesses before gate 8000:4375 ran (pc 8000:0037, value 37, recipe 1; target F17) | 2 |
| 0x00c2 | 1 | ieep_00c2 | - | 4 |
| 0x00c3 | 1 | ieep_00c3 | - | 4 |
| 0x00c4 | 1 | ieep_00c4 | - | 5 |
| 0x00c5-00c6 | 2 | var_00c5 | read 159 accesses before gate 8000:4375 ran (pc 8000:44eb, value 64, recipe 1; target F17); crafted ff: no target opened (loaded ff/64 vs control) | 11 |
| 0x00c7-00c8 | 2 | var_00c7 | read 161 accesses before gate 8000:4375 ran (pc 8000:44e8, value 0, recipe 1; target F17) | 11 |
| 0x00c9 | 1 | var_00c9 | read 54 accesses before gate 8000:4375 ran (pc 8000:4548, value 0, recipe 1; target F17); crafted ff: no target opened (loaded ff/0 vs control) | 5 |
| 0x00ca-00cb | 2 | ieep_gap00ca | - | 2 |

## Game code that changes saved values (35)

| Address | Name | Updates |
|---|---|---|
| - | write_v0229 *(guessed)* | - |
| 8000:0000 reset | reset | -, ieep_00c2, ieep_00c4, ieep_gap00ca, var_00c5, var_00c5_work, var_00c7, var_00c7_work |
| 8000:003a | set_owner_gap008b_const *(guessed)* | owner_gap008b(contains var_0098, var_0099, var_009a) |
| 8000:0356 | copy_into_ieep_00c4_work *(guessed)* | ieep_00c4_work |
| 8000:0386 | set_ieep_00c3_etc_const *(guessed)* | ieep_00c3, ieep_00c4_work, var_00c5, var_00c7, var_00c9 |
| 8000:03bb | update_ieep_00c2_etc *(guessed)* | ieep_00c2, ieep_00c4 |
| 8000:0453 | set_var_00c5_work_etc_const *(guessed)* | -, var_00c5_work, var_00c7_work |
| 8000:0b25 | write_v0229 *(guessed)* | - |
| 8000:0b35 | read_input_into_v0229 *(guessed)* | - |
| 8000:12c7 | add_to_v0470 *(guessed)* | - |
| 8000:130b | add_sub_var_00c5_etc *(guessed)* | var_00c5, var_00c5_work, var_00c7, var_00c7_work |
| 8000:137d | update_var_00c5_work_etc *(guessed)* | var_00c5_work, var_00c7_work |
| 8000:13c9 | read_input_into_v0229 *(guessed)* | - |
| 8000:1450 | write_v0229 *(guessed)* | - |
| 8000:1f4a | load_var_00c5_work_etc_from_rom *(guessed)* | var_00c5_work, var_00c7_work |
| 8000:2078 | write_v0229 *(guessed)* | - |
| 8000:2911 | write_v0229 *(guessed)* | - |
| 8000:29e4 | write_v0229 *(guessed)* | - |
| 8000:2a1c | write_v0229 *(guessed)* | - |
| 8000:2bb7 | read_input_into_v0229 *(guessed)* | - |
| 8000:2c11 | write_v0229 *(guessed)* | - |
| 8000:39e0 | read_input_into_v0229 *(guessed)* | - |
| 8000:439b | read_input_into_v0229 *(guessed)* | - |
| 8000:465f | read_input_into_v0229 *(guessed)* | - |
| 8000:4f77 | read_input_into_v0229 *(guessed)* | - |
| 8000:521f | update_ieep_00c4_etc *(guessed)* | -, ieep_00c4, ieep_00c4_work |
| 8000:574c | read_input_into_v0229 *(guessed)* | - |
| 8000:589d | modify_ieep_00c3 *(guessed)* | ieep_00c3 |
| 8000:5b11 | write_ieep_00c2_etc *(guessed)* | ieep_00c2, ieep_00c4, var_00c5, var_00c7 |
| 8000:5c11 | write_ieep_00c2_etc *(guessed)* | ieep_00c2, ieep_00c4, ieep_gap00ca, var_00c5, var_00c7 |
| 8000:69ad | set_var_00c5_etc_const *(guessed)* | var_00c5, var_00c7 |
| 8000:6be0 | set_var_00c5_etc_const *(guessed)* | var_00c5, var_00c7, var_00c9 |
| 8000:7f90 | set_var_00c5_etc_const *(guessed)* | var_00c5, var_00c7 |
| 8000:9ce0 | set_var_00c5_etc_const *(guessed)* | var_00c5, var_00c7 |
| 8000:c77e | add_to_var_00c9 *(guessed)* | var_00c9 |

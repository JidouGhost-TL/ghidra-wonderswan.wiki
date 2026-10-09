# Makaimura for WonderSwan: save map

Part of [Makaimura for WonderSwan](Makaimura-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (92)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-10008 | 9 | sram_0000 | - | 1 |
| 0x10009 | 1 | sram_0009 | - | 1 |
| 0x1000a-1000b | 2 | sram_000a | - | 2 |
| 0x1000c | 1 | sram_000c | - | 1 |
| 0x1000d | 1 | sram_000d | - | 1 |
| 0x1000e | 1 | sram_000e | - | 2 |
| 0x1000f | 1 | sram_000f | - | 3 |
| 0x10010-10011 | 2 | sram_0010 | - | 0 |
| 0x10012 | 1 | sram_0012 | - | 0 |
| 0x10013 | 1 | sram_0013 | - | 0 |
| 0x10014-10015 | 2 | sram_0014 | - | 1 |
| 0x10016-10017 | 2 | sram_0016 | - | 2 |
| 0x10018 | 1 | sram_0018 | - | 3 |
| 0x10019-1001a | 2 | sram_0019 | - | 2 |
| 0x1001b | 1 | sram_001b | - | 3 |
| 0x1001c-1004b | 48 | sram_001c | - | 6 |
| 0x1004c | 1 | sram_004c | - | 1 |
| 0x1004d-10061 | 21 | sram_004d | - | 4 |
| 0x10062 | 1 | sram_0062 | - | 2 |
| 0x10063 | 1 | sram_0063 | - | 2 |
| 0x10064 | 1 | sram_0064 | - | 5 |
| 0x10065 | 1 | sram_0065 | - | 2 |
| 0x10066-10149 | 228 | sram_0066 | - | 4 |
| 0x1014a | 1 | sram_014a | - | 6 |
| 0x1014b-1014c | 2 | sram_014b | - | 4 |
| 0x1014d-1018c | 64 | sram_014d | - | 4 |
| 0x1018d-1018e | 2 | sram_018d | - | 2 |
| 0x1018f-10190 | 2 | sram_018f | - | 3 |
| 0x10191-10192 | 2 | sram_0191 | - | 2 |
| 0x10193-10194 | 2 | sram_0193 | - | 2 |
| 0x10195-10196 | 2 | sram_0195 | - | 2 |
| 0x10197-10198 | 2 | sram_0197 | - | 2 |
| 0x10199-1019a | 2 | sram_0199 | - | 2 |
| 0x1019b | 1 | sram_019b | - | 2 |
| 0x1019c | 1 | sram_019c | - | 2 |
| 0x1019d | 1 | sram_019d | - | 2 |
| 0x1019e-1019f | 2 | sram_019e | - | 1 |
| 0x101a0 | 1 | sram_01a0 | - | 2 |
| 0x101a1 | 1 | sram_01a1 | - | 2 |
| 0x101a2 | 1 | sram_01a2 | - | 2 |
| 0x101a3-101a4 | 2 | sram_01a3 | - | 1 |
| 0x101a5 | 1 | sram_01a5 | - | 2 |
| 0x101a6 | 1 | sram_01a6 | - | 2 |
| 0x101a7 | 1 | sram_01a7 | - | 2 |
| 0x101a8-101a9 | 2 | sram_01a8 | - | 1 |
| 0x101aa | 1 | sram_01aa | - | 1 |
| 0x101ab | 1 | sram_01ab | - | 1 |
| 0x101ac | 1 | sram_01ac | - | 1 |
| 0x101ad | 1 | sram_01ad | - | 3 |
| 0x101ae-101de | 49 | sram_01ae | - | 2 |
| 0x101df | 1 | sram_01df | - | 1 |
| 0x101e0 | 1 | sram_01e0 | - | 3 |
| 0x101e1-101e2 | 2 | sram_01e1 | - | 3 |
| 0x101e3-101e4 | 2 | sram_01e3 | - | 3 |
| 0x101e5-101e6 | 2 | sram_01e5 | - | 3 |
| 0x101e7-101e8 | 2 | sram_01e7 | - | 4 |
| 0x101e9 | 1 | sram_01e9 | - | 2 |
| 0x101ea | 1 | sram_01ea | - | 2 |
| 0x101eb-101f8 | 14 | sram_01eb | - | 0 |
| 0x101f9 | 1 | sram_01f9 | - | 1 |
| 0x101fa | 1 | sram_01fa | - | 1 |
| 0x101fb-10201 | 7 | sram_01fb | - | 1 |
| 0x10202 | 1 | sram_0202 | - | 2 |
| 0x10203 | 1 | sram_0203 | - | 1 |
| 0x10204 | 1 | sram_0204 | - | 0 |
| 0x10205 | 1 | sram_0205 | - | 2 |
| 0x10206-1020b | 6 | sram_0206 | - | 0 |
| 0x1020c | 1 | sram_020c | - | 1 |
| 0x1020d-10218 | 12 | sram_020d | - | 1 |
| 0x10219 | 1 | sram_0219 | - | 3 |
| 0x1021a | 1 | sram_021a | - | 2 |
| 0x1021b | 1 | sram_021b | - | 1 |
| 0x1021c-1021f | 4 | sram_021c | - | 0 |
| 0x10220 | 1 | sram_0220 | - | 1 |
| 0x10221-10223 | 3 | sram_0221 | - | 0 |
| 0x10224 | 1 | sram_0224 | - | 1 |
| 0x10225-10229 | 5 | sram_0225 | - | 0 |
| 0x1022a | 1 | sram_022a | - | 3 |
| 0x1022b | 1 | sram_022b | - | 2 |
| 0x1022c | 1 | sram_022c | - | 0 |
| 0x1022d | 1 | sram_022d | - | 1 |
| 0x1022e | 1 | sram_022e | - | 2 |
| 0x1022f | 1 | sram_022f | - | 2 |
| 0x10230-1023c | 13 | sram_0230 | - | 1 |
| 0x1023d-1023e | 2 | sram_023d | - | 2 |
| 0x1023f | 1 | sram_023f | - | 2 |
| 0x10240 | 1 | sram_0240 | - | 2 |
| 0x10241-10244 | 4 | sram_0241 | - | 4 |
| 0x10245-10246 | 2 | sram_0245 | - | 1 |
| 0x10247-10248 | 2 | sram_0247 | - | 1 |
| 0x10249-1024a | 2 | sram_0249 | - | 1 |
| 0x1024b-10284 | 58 | sram_024b | - | 2 |

## Game code that changes saved values (92)

| Address | Name | Updates |
|---|---|---|
| - | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:0060 | write_v01e7 *(guessed)* | - |
| 4000:0490 | write_v01e7 *(guessed)* | - |
| 4000:053f | update_sram_000a *(guessed)* | -, sram_000a |
| 4000:05be | writes_9_vars_sram_000e_etc *(guessed)* | -, sram_000e, sram_000f, sram_0014, sram_001b_work, sram_0064, sram_0065, sram_0205, sram_0241 |
| 4000:0653 | update_sram_001b_work *(guessed)* | -, sram_001b_work |
| 4000:075f | writes_11_vars_sram_001c_etc *(guessed)* | sram_001c, sram_004c, sram_004d, sram_0062, sram_0063, sram_0064, sram_0065, sram_0066, sram_014a, sram_014b, sram_014d |
| 4000:078a | set_sram_014a_etc_const *(guessed)* | sram_014a, sram_014b, sram_014d, sram_018d |
| 4000:07ab | update_sram_01ad_etc *(guessed)* | -, sram_000c_work, sram_001b_work, sram_01ad, sram_01ae |
| 4000:08f2 | writes_6_vars_sram_0062_etc *(guessed)* | sram_0062, sram_0063, sram_023d, sram_023f, sram_0240, sram_0241 |
| 4000:093b | copy_into_sram_0000 *(guessed)* | sram_0000 |
| 4000:0b7c | set_v1b74_const *(guessed)* | - |
| 4000:0e7e | add_to_sram_01e7 *(guessed)* | -, sram_01e7 |
| 4000:0f09 | add_to_sram_01e7 *(guessed)* | sram_01e7 |
| 4000:0f3f | add_to_sram_01e3 *(guessed)* | sram_01e3 |
| 4000:1279 | write_sram_001b_etc *(guessed)* | sram_001b, sram_001b_work |
| 4000:1535 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:1695 | add_sub_sram_000c_work *(guessed)* | -, sram_000c_work |
| 4000:1890 | copy_into_v1b74 *(guessed)* | - |
| 4000:19aa | write_sram_0230_etc *(guessed)* | sram_0230, sram_023d, sram_023f, sram_0240 |
| 4000:1d70 | load_v1b74_from_rom *(guessed)* | - |
| 4000:2027 | sub_from_v1e88 *(guessed)* | - |
| 4000:3efe | writes_21_vars_sram_018f_etc *(guessed)* | sram_018f, sram_0191, sram_0193, sram_0195, sram_0197, sram_0199, sram_019b, sram_019c, sram_019d, sram_019e, sram_01a0, sram_01a1, sram_01a2, sram_01a3, sram_01a5, sram_01a6, sram_01a7, sram_01a8, sram_01aa, sram_01ab,  |
| 4000:42fa | writes_7_vars_sram_01e0_etc *(guessed)* | sram_01e0, sram_01e1, sram_01e3, sram_01e5, sram_01e7, sram_01e9, sram_01ea |
| 4000:4640 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:4748 | set_v0215_const *(guessed)* | - |
| 4000:486b | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:4c85 | sub_from_v0064 *(guessed)* | - |
| 4000:4f0c | write_sram_000c_work *(guessed)* | -, sram_000c_work |
| 4000:5283 | set_bits_sram_01ad_etc *(guessed)* | sram_01ad, sram_022a |
| 4000:6996 | set_sram_0202_const *(guessed)* | -, sram_0202 |
| 4000:6b78 | set_sram_0018_const *(guessed)* | sram_0018 |
| 4000:6b90 | set_sram_000e_etc_const *(guessed)* | sram_000e, sram_000f |
| 4000:6e67 | add_to_v1e58 *(guessed)* | - |
| 4000:7f57 | add_to_sram_0193 *(guessed)* | sram_0193 |
| 4000:7f71 | add_to_sram_0195 *(guessed)* | sram_0195 |
| 4000:83fe | add_sub_sram_0018_etc *(guessed)* | sram_0018, sram_001b_work, sram_018f |
| 4000:84e2 | add_to_sram_018d_etc *(guessed)* | sram_018d, sram_0199, sram_0202 |
| 4000:86e5 | add_to_sram_0197 *(guessed)* | sram_0197 |
| 4000:8ca5 | add_sub_sram_0018_etc *(guessed)* | sram_0018, sram_001b_work, sram_018f |
| 4000:a06d | add_to_sram_0191_etc *(guessed)* | sram_0191, sram_01fb |
| 4000:b0a4 | writes_6_vars_sram_020d_etc *(guessed)* | -, sram_020d, sram_0219, sram_021a, sram_021b, sram_022e |
| 4000:b62e | write_sram_001b_work *(guessed)* | sram_001b_work |
| 4000:b680 | set_bits_sram_022b *(guessed)* | sram_022b |
| 4000:b796 | set_bits_sram_022b *(guessed)* | sram_022b |
| 4000:b7bf | set_sram_0205_const *(guessed)* | sram_0205 |
| 4000:deda | add_to_v1b74 *(guessed)* | - |
| 4000:e151 | add_to_v1b74 *(guessed)* | - |
| 4000:e2e9 | set_sram_0064_etc_const *(guessed)* | -, sram_0064, sram_0203 |
| 4000:e361 | copy_into_v0064 *(guessed)* | - |
| 4000:e45b | update_sram_0019_etc *(guessed)* | -, sram_0019, sram_001b |
| 4000:e66b | copy_into_sram_01e5 *(guessed)* | sram_01e5 |
| 6000:bff3 | set_v1e90_const *(guessed)* | - |
| 6000:c732 | add_to_sram_0224_etc *(guessed)* | sram_0224, sram_022f |
| 6000:c857 | add_to_sram_01f9_etc *(guessed)* | sram_01f9, sram_022a |
| 6000:c86f | add_to_sram_01fa_etc *(guessed)* | sram_01fa, sram_022a |
| 6000:cc0d | add_to_sram_020c_etc *(guessed)* | sram_020c, sram_022d |
| 6000:cc25 | add_to_sram_0220_etc *(guessed)* | sram_0220, sram_022f |
| 9000:1194 | copy_into_sram_0016 *(guessed)* | sram_0016 |
| 9000:11a8 | add_to_v1b74 *(guessed)* | - |
| 9000:11c8 | add_to_v1b74 *(guessed)* | - |
| 9000:11e8 | add_to_v1b74 *(guessed)* | - |
| 9000:1208 | add_to_v1b74 *(guessed)* | - |
| 9000:1228 | add_to_v1b74 *(guessed)* | - |
| 9000:1248 | add_to_v1b74 *(guessed)* | - |
| a000:0c94 | add_to_v1e5c *(guessed)* | - |
| a000:102e | add_to_sram_001b_work *(guessed)* | -, sram_001b_work |
| a000:8370 | set_v1b74_const *(guessed)* | - |
| a000:87b2 | set_v1b74_const *(guessed)* | - |
| a000:958b | add_to_sram_001b_work *(guessed)* | sram_001b_work |
| d000:0189 | write_sram_000c_work *(guessed)* | -, sram_000c_work |
| d000:0235 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| d000:0407 | set_sram_001c_const *(guessed)* | sram_001c |
| d000:0431 | write_sram_001c *(guessed)* | sram_001c |
| d000:054e | add_to_sram_014a_etc *(guessed)* | sram_014a, sram_014b |
| d000:05a4 | set_sram_014a_const *(guessed)* | sram_014a |
| d000:0fab | writes_13_vars_sram_019b_etc *(guessed)* | sram_019b, sram_019c, sram_019d, sram_01a0, sram_01a1, sram_01a2, sram_01a5, sram_01a6, sram_01a7, sram_01df, sram_01e0, sram_01e1, sram_01e5 |
| d000:111d | set_sram_01ad_etc_const *(guessed)* | sram_01ad, sram_01ae |
| d000:112a | update_sram_0009_etc *(guessed)* | sram_0009, sram_000a, sram_000c, sram_000d, sram_000f |
| d000:1153 | copy_into_v1b74 *(guessed)* | - |
| d000:1194 | update_sram_0016_etc *(guessed)* | sram_0016, sram_0019, sram_001b |
| d000:11ba | update_sram_001b_work *(guessed)* | -, sram_001b_work |
| d000:11f0 | write_v025a *(guessed)* | - |
| d000:1279 | load_sram_0245_etc_from_rom *(guessed)* | sram_0245, sram_0247, sram_0249, sram_024b |
| e000:0df4 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:0ede | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:0fba | set_v0215_const *(guessed)* | - |
| e000:1150 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:143f | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:15f6 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:1fd5 | write_sram_000c_work *(guessed)* | -, sram_000c_work |
| e000:20cf | write_v0064 *(guessed)* | - |

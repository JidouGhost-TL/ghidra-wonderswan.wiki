# Romancing SaGa: save map

Part of [Romancing SaGa](Romancing-SaGa#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x3a80-3b7f | 256 | party_gap3a80 | - | 13 |
| 0x148c2-148d4 | 19 | dyn_148c2 | - | 3 |
| 0x17000-171ee | 495 | dyn_17000 | - | 5 |
| 0x17400-174f0 | 241 | dyn_17400 | - | 5 |
| 0x17800-17fff | 2048 | dyn_17800 | - | 5 |

## Game code that changes saved values (98)

| Address | Name | Updates |
|---|---|---|
| - | add_to_scratch_005d_etc *(guessed)* | -, dyn_17800_work, scratch_005d, scratch_050a |
| 4000:04e0 | write_v0140 *(guessed)* | - |
| 4000:065f | load_v0140_from_rom *(guessed)* | - |
| 4000:08b9 | write_v005c *(guessed)* | - |
| 4000:0a4b | set_v0140_const *(guessed)* | - |
| 4000:0e18 | set_v0140_const *(guessed)* | - |
| 4000:114b | write_v0140 *(guessed)* | - |
| 5000:0000 | set_party_gap3a80_const *(guessed)* | party_gap3a80 |
| 5000:011e | write_scratch_050a *(guessed)* | scratch_050a |
| 5000:133d | set_v0046_const *(guessed)* | - |
| 5000:2490 | set_v0506_const *(guessed)* | - |
| 7000:013d | set_v0506_const *(guessed)* | - |
| 7000:0336 | set_v0506_const *(guessed)* | - |
| 8000:01ed | write_scratch_050a *(guessed)* | scratch_050a |
| 8000:0229 | write_scratch_050a *(guessed)* | scratch_050a |
| 8000:02f7 | sub_from_scratch_005d_etc *(guessed)* | -, scratch_005d, scratch_050a |
| 8000:0503 | update_party_gap3a80_etc *(guessed)* | -, party_gap3a80, scratch_005d, scratch_050a |
| 8000:07d0 | set_scratch_005d_const *(guessed)* | -, scratch_005d |
| 8000:092d | set_v8000_const *(guessed)* | - |
| 8000:0972 | write_vf1fe *(guessed)* | - |
| 8000:09ff | copy_into_party_gap3a80 *(guessed)* | party_gap3a80 |
| 8000:184d | write_v8020 *(guessed)* | - |
| 8000:206e | copy_into_ve0dd *(guessed)* | - |
| 8000:29ec | update_dyn_17800_work *(guessed)* | -, dyn_17800_work |
| 8000:2f87 | copy_into_scratch_0056 *(guessed)* | scratch_0056 |
| 8000:35bb | write_scratch_050a *(guessed)* | scratch_050a |
| 8000:4ae3 | set_vf03d_const *(guessed)* | - |
| 8000:4bc1 | set_vf03d_const *(guessed)* | - |
| 9000:4c2c | set_v0508_const *(guessed)* | - |
| 9000:5c08 | set_v0140_const *(guessed)* | - |
| 9000:7a66 | write_v0140 *(guessed)* | - |
| a000:5c82 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:5f80 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:6014 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:60e2 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:6197 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:a99f | set_v8000_const *(guessed)* | - |
| a000:a9c2 | set_v8000_const *(guessed)* | - |
| a000:c741 | write_dyn_17800_work *(guessed)* | -, dyn_17800_work |
| a000:c91e | write_scratch_050a *(guessed)* | scratch_050a |
| a000:c9eb | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cc0c | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cef3 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cf5c | write_scratch_050a *(guessed)* | scratch_050a |
| a000:cfd8 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d04a | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d0bc | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d138 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d1d0 | write_scratch_050a *(guessed)* | scratch_050a |
| a000:d425 | write_scratch_050a *(guessed)* | scratch_050a |
| b000:34ba | write_scratch_050a *(guessed)* | scratch_050a |
| c000:0428 | set_bits_scratch_005d *(guessed)* | -, scratch_005d |
| c000:0ae2 | write_v0046 *(guessed)* | - |
| c000:17d5 | load_v0052_from_rom *(guessed)* | - |
| c000:1a05 | write_v0052 *(guessed)* | - |
| e000:0251 | copy_into_v8000 *(guessed)* | - |
| e000:0278 | set_vde6a_const *(guessed)* | - |
| e000:02bb | modify_dyn_17000_etc *(guessed)* | dyn_17000, dyn_17400 |
| e000:04e1 | copy_into_v013f *(guessed)* | - |
| e000:056a | update_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:09b6 | load_scratch_005d_etc_from_rom *(guessed)* | -, scratch_0056, scratch_005d |
| e000:1908 | set_v1900_const *(guessed)* | - |
| e000:19ce | set_vf03d_const *(guessed)* | - |
| e000:1ada | copy_into_vf03d *(guessed)* | - |
| e000:204c | add_sub_vf03d *(guessed)* | - |
| e000:21f7 | add_sub_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:245b | modify_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:2c12 | update_scratch_050a_etc *(guessed)* | -, scratch_0056, scratch_050a |
| e000:3f46 | add_sub_scratch_0056 *(guessed)* | scratch_0056 |
| e000:447a | add_sub_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:4bc6 | load_ve077_from_rom *(guessed)* | - |
| e000:5275 | add_to_scratch_005d *(guessed)* | -, scratch_005d |
| e000:5d3f | set_vdd27_const *(guessed)* | - |
| e000:5e3c | update_party_gap3a80 *(guessed)* | -, party_gap3a80 |
| e000:614f | set_bits_v8000 *(guessed)* | - |
| e000:62c5 | update_scratch_005d_etc *(guessed)* | -, scratch_0056, scratch_005d |
| e000:65e7 | set_bits_v8000 *(guessed)* | - |
| e000:679e | write_v8000 *(guessed)* | - |
| e000:69fa | copy_into_dyn_17800 *(guessed)* | dyn_17800 |
| e000:6a3c | copy_into_party_gap3a80 *(guessed)* | party_gap3a80 |
| e000:ba57 | add_sub_vf03d *(guessed)* | - |
| e000:bf4c | add_sub_vf03d *(guessed)* | - |
| e000:c165 | add_sub_scratch_0056 *(guessed)* | -, scratch_0056 |
| e000:c388 | set_bits_dyn_148c2_etc *(guessed)* | dyn_148c2, dyn_17800 |
| e000:c3eb | clear_bits_dyn_148c2 *(guessed)* | dyn_148c2 |
| e000:c450 | set_dyn_148c2_etc_const *(guessed)* | dyn_148c2, dyn_17800 |
| e000:e024 | set_clear_bits_vddea *(guessed)* | - |
| e000:ef56 | set_dyn_17800_work_const *(guessed)* | -, dyn_17800_work |
| e000:f02e | set_v0140_const *(guessed)* | - |
| e000:f296 | set_vf03d_const *(guessed)* | - |
| f000:1a31 | write_party_gap3a80_etc *(guessed)* | -, party_gap3a80, scratch_050a |
| f000:1bcf | set_v0506_const *(guessed)* | - |
| f000:284c | write_v8000 *(guessed)* | - |
| f000:4b4b | set_v0506_const *(guessed)* | - |
| f000:4b81 | write_scratch_050a *(guessed)* | scratch_050a |
| f000:4e45 | load_party_gap3a80_from_rom *(guessed)* | party_gap3a80 |
| f000:4f1f | load_party_gap3a80_from_rom *(guessed)* | party_gap3a80 |
| f000:5004 | copy_into_party_gap3a80 *(guessed)* | party_gap3a80 |

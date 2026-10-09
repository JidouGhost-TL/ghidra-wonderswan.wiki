# Tokyo Majin Gakuen: Fuju Houroku: save map

Part of [Tokyo Majin Gakuen: Fuju Houroku](Tokyo-Majin-Gakuen-Fuju-Houroku#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (38)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10125 | 1 | sram_0125 | - | 3 |
| 0x10138-10139 | 2 | sram_0138 | - | 2 |
| 0x10140-10141 | 2 | sram_0140 | - | 6 |
| 0x10142 | 1 | sram_0142 | - | 6 |
| 0x10143-10220 | 222 | sram_0143 | - | 5 |
| 0x10b9a-10d3f | 422 | sram_0b9a | - | 3 |
| 0x10dac-10dad | 2 | sram_0dac | - | 3 |
| 0x10dae-10dbf | 18 | sram_0dae | - | 3 |
| 0x10dc0 | 1 | sram_0dc0 | - | 4 |
| 0x10dc1-10ddf | 31 | sram_0dc1 | - | 3 |
| 0x10de0 | 1 | sram_0de0 | - | 3 |
| 0x10de1-10fff | 543 | sram_0de1 | - | 9 |
| 0x11000-11001 | 2 | sram_1000 | - | 5 |
| 0x11002-11003 | 2 | sram_1002 | - | 4 |
| 0x11004 | 1 | sram_1004 | - | 3 |
| 0x11005 | 1 | sram_1005 | - | 4 |
| 0x11006-11007 | 2 | sram_1006 | - | 3 |
| 0x11008 | 1 | sram_1008 | - | 3 |
| 0x11009 | 1 | sram_1009 | - | 2 |
| 0x1100a | 1 | sram_100a | - | 3 |
| 0x1100b | 1 | sram_100b | - | 4 |
| 0x1100c | 1 | sram_100c | - | 6 |
| 0x1100d | 1 | sram_100d | - | 6 |
| 0x1100e | 1 | sram_100e | - | 6 |
| 0x1100f | 1 | sram_100f | - | 6 |
| 0x11010-11011 | 2 | sram_1010 | - | 3 |
| 0x11012-1101d | 12 | sram_1012 | - | 3 |
| 0x1101e | 1 | sram_101e | - | 3 |
| 0x1101f | 1 | sram_101f | - | 3 |
| 0x11020 | 1 | sram_1020 | - | 3 |
| 0x11021 | 1 | sram_1021 | - | 3 |
| 0x11022 | 1 | sram_1022 | - | 3 |
| 0x11023 | 1 | sram_1023 | - | 2 |
| 0x11024-11025 | 2 | sram_1024 | - | 4 |
| 0x12d9a-12d9d | 4 | sram_2d9a | - | 2 |
| 0x12d9e-12d9f | 2 | sram_2d9e | - | 2 |
| 0x12da0-12dc5 | 38 | sram_2da0 | - | 2 |
| 0x13600-13601 | 2 | sram_3600 | - | 11 |

## Game code that changes saved values (26)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_3600 *(guessed)* | sram_3600 |
| 4000:0508 | set_sram_3600_const *(guessed)* | sram_3600 |
| 4000:05e2 | writes_9_vars_sram_0125_etc *(guessed)* | sram_0125, sram_0138, sram_0140, sram_0142, sram_0143, sram_100c, sram_100d, sram_100e, sram_100f |
| 4000:0dc7 | load_sram_0140_etc_from_rom *(guessed)* | sram_0140, sram_0142, sram_0dc0 |
| 4000:2164 | add_to_sram_3600 *(guessed)* | sram_3600 |
| 4000:2193 | sub_from_sram_3600 *(guessed)* | sram_3600 |
| 4000:21bd | add_to_sram_3600 *(guessed)* | sram_3600 |
| 4000:21e2 | sub_from_sram_3600 *(guessed)* | sram_3600 |
| 4000:220b | add_to_sram_3600 *(guessed)* | sram_3600 |
| 4000:2227 | sub_from_sram_3600 *(guessed)* | sram_3600 |
| 4000:224e | copy_into_sram_1005 *(guessed)* | sram_1005 |
| 4000:226e | add_sub_sram_1024 *(guessed)* | sram_1024 |
| 4000:22b2 | write_sram_100b *(guessed)* | sram_100b |
| 4000:22c4 | write_sram_1002 *(guessed)* | sram_1002 |
| 4000:22d4 | write_sram_100a *(guessed)* | sram_100a |
| 4000:22e6 | writes_6_vars_sram_0dac_etc *(guessed)* | sram_0dac, sram_0dae, sram_0dc0, sram_0dc1, sram_0de0, sram_0de1 |
| 4000:231b | writes_23_vars_sram_0140_etc *(guessed)* | sram_0140, sram_0142, sram_0143, sram_0b9a, sram_0de1, sram_1000, sram_1002, sram_1004, sram_1005, sram_1006, sram_1008, sram_100b, sram_1010, sram_1012, sram_101e, sram_101f, sram_1020, sram_1021, sram_1022, sram_1024,  |
| 4000:253a | add_to_sram_0138 *(guessed)* | sram_0138 |
| 4000:34c5 | set_clear_bits_sram_1000 *(guessed)* | sram_1000 |
| 4000:354c | writes_32_vars_sram_0140_etc *(guessed)* | sram_0140, sram_0142, sram_0143, sram_0b9a, sram_0dac, sram_0dae, sram_0dc0, sram_0dc1, sram_0de0, sram_0de1, sram_1000, sram_1002, sram_1004, sram_1005, sram_1006, sram_1008, sram_1009, sram_100a, sram_100b, sram_100c,  |
| 4000:3659 | writes_35_vars_sram_0140_etc *(guessed)* | sram_0140, sram_0142, sram_0143, sram_0b9a, sram_0dac, sram_0dae, sram_0dc0, sram_0dc1, sram_0de0, sram_0de1, sram_1000, sram_1002, sram_1004, sram_1005, sram_1006, sram_1008, sram_1009, sram_100a, sram_100b, sram_100c,  |
| 4000:3aec | load_v15fc0_from_rom *(guessed)* | - |
| 4000:b580 | set_sram_0125_const *(guessed)* | sram_0125 |
| 4000:ba7d | set_sram_0125_const *(guessed)* | sram_0125 |
| 8000:1262 | modify_sram_100c_etc *(guessed)* | sram_100c, sram_100d, sram_100e, sram_100f |
| 8000:8901 | write_v17c73 *(guessed)* | - |

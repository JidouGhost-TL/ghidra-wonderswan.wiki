# Mahjong Touryuumon: save map

Part of [Mahjong Touryuumon](Mahjong-Touryuumon#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (36)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0400-040d | 14 | sram_7ca8 | - | 2 |
| 0x0410-0427 | 24 | sram_7cb8 | - | 2 |
| 0x2044-2058 | 21 | sram_215e | - | 6 |
| 0x2384-23b2 | 47 | sram_249e | - | 7 |
| 0x23b6-23ec | 55 | sram_24d0 | - | 7 |
| 0x2574-258a | 23 | sram_268e | - | 7 |
| 0x258e-25b6 | 41 | sram_26a8 | - | 8 |
| 0x269a-26d2 | 57 | sram_27b4 | - | 5 |
| 0x26d6-2700 | 43 | sram_27f0 | - | 5 |
| 0x2712-2726 | 21 | sram_282c | - | 6 |
| 0x27b0-27c0 | 17 | sram_28ca | - | 6 |
| 0x2adc-2b1a | 63 | sram_2bf6 | - | 6 |
| 0x2b24-2b48 | 37 | sram_2c3e | - | 7 |
| 0x2cac-2ccc | 33 | sram_2dc6 | - | 6 |
| 0x2ce6-2cfc | 23 | sram_2e00 | - | 6 |
| 0x2df2-2e3e | 77 | sram_2f0b | - | 6 |
| 0x2e42-2e56 | 21 | sram_2f5c | - | 6 |
| 0x2e9c-2eb0 | 21 | sram_2fb6 | - | 6 |
| 0x2eea-2efa | 17 | sram_3004 | - | 6 |
| 0x3242-32b0 | 111 | sram_335c | - | 6 |
| 0x3424-3442 | 31 | sram_353e | - | 6 |
| 0x3444-3462 | 31 | sram_355e | - | 6 |
| 0x346e-347c | 15 | sram_3588 | - | 6 |
| 0x3558-35ba | 99 | sram_3672 | - | 7 |
| 0x360a-3618 | 15 | sram_3724 | - | 7 |
| 0x3636-3646 | 17 | sram_3750 | - | 6 |
| 0x3658-3668 | 17 | sram_3772 | - | 6 |
| 0x39ae-39ec | 63 | sram_3ac8 | - | 5 |
| 0x39f0-3a16 | 39 | sram_3b0a | - | 5 |
| 0x3b8c-3b9c | 17 | sram_3ca6 | - | 5 |
| 0x3ba8-3bc2 | 27 | sram_3cc2 | - | 5 |
| 0x3bca-3be6 | 29 | sram_3ce4 | - | 5 |
| 0x3cc6-3d34 | 111 | sram_3de0 | - | 5 |
| 0x3d68-3d78 | 17 | sram_3e82 | - | 5 |
| 0x3d7c-3d8e | 19 | sram_3e96 | - | 5 |
| 0x3de6-3df4 | 15 | sram_3eff | - | 6 |

## Game code that changes saved values (6)

| Address | Name | Updates |
|---|---|---|
| - | writes_34_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:0000 reset | reset | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:c6cb | writes_34_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:cd73 | load_sram_7ca8_etc_from_rom *(guessed)* | sram_7ca8, sram_7cb8 |
| 4000:fee8 | writes_25_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |
| 4000:ff3f | writes_34_vars_sram_215e_etc *(guessed)* | sram_215e, sram_249e, sram_24d0, sram_268e, sram_26a8, sram_27b4, sram_27f0, sram_282c, sram_28ca, sram_2bf6, sram_2c3e, sram_2dc6, sram_2e00, sram_2f0b, sram_2f5c, sram_2fb6, sram_3004, sram_335c, sram_353e, sram_355e,  |

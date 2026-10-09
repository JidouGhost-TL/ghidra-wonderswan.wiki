# Pro Mahjong Kiwame for WonderSwan: save map

Part of [Pro Mahjong Kiwame for WonderSwan](Pro-Mahjong-Kiwame-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (38)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0367 | 1 | sram_0c26 | - | 5 |
| 0x0368 | 1 | sram_0c27 | - | 3 |
| 0x0369-037f | 23 | sram_0c28 | - | 2 |
| 0x0380 | 1 | sram_0c3f | - | 56 |
| 0x0381 | 1 | sram_0c40 | - | 47 |
| 0x0382-0383 | 2 | sram_0c41 | - | 31 |
| 0x0384-0385 | 2 | sram_0c43 | - | 28 |
| 0x0386 | 1 | sram_0c45 | - | 17 |
| 0x0387 | 1 | sram_0c46 | - | 13 |
| 0x0388 | 1 | sram_0c47 | - | 23 |
| 0x0389 | 1 | sram_0c48 | - | 10 |
| 0x038a-038b | 2 | sram_0c49 | - | 10 |
| 0x038c-038d | 2 | sram_0c4b | - | 8 |
| 0x038e-038f | 2 | sram_0c4d | - | 4 |
| 0x0390 | 1 | sram_0c4f | - | 5 |
| 0x0391 | 1 | sram_0c50 | - | 7 |
| 0x0392 | 1 | sram_0c51 | - | 4 |
| 0x0393 | 1 | sram_0c52 | - | 8 |
| 0x0394-0395 | 2 | sram_0c53 | - | 6 |
| 0x0396-0397 | 2 | sram_0c55 | - | 17 |
| 0x0398-039a | 3 | sram_0c57 | - | 2 |
| 0x039b | 1 | sram_0c5a | - | 4 |
| 0x039c-03ab | 16 | sram_0c5b | - | 2 |
| 0x03ac | 1 | sram_0c6b | - | 4 |
| 0x03ad-03af | 3 | sram_0c6c | - | 2 |
| 0x03b0 | 1 | sram_0c6f | - | 3 |
| 0x03b1 | 1 | sram_0c70 | - | 2 |
| 0x03b2 | 1 | sram_0c71 | - | 4 |
| 0x03b3-03b4 | 2 | sram_0c72 | - | 2 |
| 0x03b5 | 1 | sram_0c74 | - | 2 |
| 0x03b6-03b8 | 3 | sram_0c75 | - | 2 |
| 0x03b9 | 1 | sram_0c78 | - | 2 |
| 0x03ba-03e5 | 44 | sram_0c79 | - | 2 |
| 0x03e6 | 1 | sram_0ca5 | - | 2 |
| 0x03e7-03ef | 9 | sram_0ca6 | - | 2 |
| 0x1800-1941 | 322 | sram_0301 | - | 6 |
| 0x1942-1943 | 2 | sram_0443 | - | 5 |
| 0x1944-198e | 75 | sram_0445 | - | 5 |

## Game code that changes saved values (40)

| Address | Name | Updates |
|---|---|---|
| 4000:01d0 | add_to_sram_0c3f *(guessed)* | sram_0c3f |
| 4000:02b9 | add_to_sram_0c3f *(guessed)* | sram_0c3f |
| 4000:039e | add_to_sram_0c3f *(guessed)* | sram_0c3f |
| 4000:0487 | add_to_sram_0c3f *(guessed)* | sram_0c3f |
| 4000:07ac | writes_6_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c43, sram_0c52, sram_0c53 |
| 4000:090d | add_sub_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c43, sram_0c52 |
| 4000:094a | writes_8_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c47, sram_0c49, sram_0c4b, sram_0c4d, sram_0c55, sram_0c5a |
| 4000:09b4 | add_sub_sram_0c41_etc *(guessed)* | sram_0c41, sram_0c43 |
| 4000:0ad1 | add_sub_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c4b, sram_0c4d, sram_0c5a |
| 4000:0b3d | writes_6_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c45, sram_0c47, sram_0c48 |
| 4000:0ecc | writes_6_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c43, sram_0c45, sram_0c47 |
| 4000:147f | add_to_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c45, sram_0c49 |
| 4000:14fa | add_sub_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c45, sram_0c49 |
| 4000:173e | writes_8_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c43, sram_0c45, sram_0c46, sram_0c47, sram_0c48, sram_0c49 |
| 4000:17bc | writes_7_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c45, sram_0c46, sram_0c47, sram_0c49 |
| 4000:1b2c | set_sram_0c45_const *(guessed)* | sram_0c45 |
| 4000:1b78 | add_sub_sram_0c43_etc *(guessed)* | sram_0c43, sram_0c48 |
| 4000:1ba7 | add_to_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c45, sram_0c46, sram_0c4f, sram_0c55 |
| 4000:1c62 | writes_7_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c45, sram_0c45_work, sram_0c46, sram_0c4f, sram_0c50, sram_0c55 |
| 4000:280a | add_to_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c45 |
| 4000:2883 | add_sub_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c41, sram_0c45, sram_0c46 |
| 4000:2b30 | add_to_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c41, sram_0c45_work |
| 4000:2c0b | sub_from_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c41 |
| 4000:2e79 | add_to_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40 |
| 4000:2e9a | add_to_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c71_work |
| 4000:30f1 | writes_11_vars_sram_0c3f_etc *(guessed)* | sram_0c3f, sram_0c40, sram_0c48, sram_0c50, sram_0c51, sram_0c52, sram_0c53, sram_0c55, sram_0c6b, sram_0c6f, sram_0c71 |
| 4000:9b70 | add_to_sram_0c55 *(guessed)* | sram_0c55 |
| 4000:9c40 | write_sram_0301_etc *(guessed)* | sram_0301, sram_0443, sram_0445 |
| 4000:9c79 | write_sram_0301_etc *(guessed)* | sram_0301, sram_0445 |
| 4000:9cc3 | add_to_v0124 *(guessed)* | - |
| 4000:9cde | writes_38_vars_sram_0c26_etc *(guessed)* | -, sram_0c26, sram_0c27, sram_0c28, sram_0c3f, sram_0c40, sram_0c41, sram_0c43, sram_0c45, sram_0c45_work, sram_0c46, sram_0c47, sram_0c48, sram_0c49, sram_0c4b, sram_0c4d, sram_0c4f, sram_0c50, sram_0c51, sram_0c52, sra |
| 4000:a652 | update_sram_0c26_etc *(guessed)* | sram_0c26, sram_0c27 |
| 6000:0030 | add_to_sram_0c41_etc *(guessed)* | sram_0301, sram_0443, sram_0445, sram_0c41, sram_0c53 |
| 6000:0087 | add_to_sram_0c41 *(guessed)* | sram_0c41 |
| 6000:00c9 | add_to_sram_0c41_etc *(guessed)* | sram_0c41, sram_0c43, sram_0c47, sram_0c55 |
| 6000:120f | write_sram_0301_etc *(guessed)* | sram_0301, sram_0443, sram_0445 |
| 6000:12ee | write_sram_0443 *(guessed)* | sram_0443 |
| 6000:152e | write_sram_0301 *(guessed)* | sram_0301 |
| 6000:2e2f | writes_35_vars_sram_0c26_etc *(guessed)* | sram_0c26, sram_0c27, sram_0c28, sram_0c3f, sram_0c40, sram_0c41, sram_0c43, sram_0c45, sram_0c46, sram_0c47, sram_0c48, sram_0c49, sram_0c4b, sram_0c4d, sram_0c4f, sram_0c50, sram_0c51, sram_0c52, sram_0c53, sram_0c55,  |
| 6000:4036 | load_sram_0301_etc_from_rom *(guessed)* | sram_0301, sram_0443, sram_0445 |

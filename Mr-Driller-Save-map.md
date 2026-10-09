# Mr. Driller: save map

Part of [Mr. Driller](Mr-Driller#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (10)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0000 | 1 | st0000_gap0000 | - | 0 |
| 0x0001 | 1 | st0000_0001 | - | 2 |
| 0x1000-1001 | 2 | st1000_gap1000 | - | 1 |
| 0x1048-1049 | 2 | st1048_gap1048 | - | 1 |
| 0xc998 | 1 | stc998_c998 | - | 9 |
| 0xc999 | 1 | stc998_c999 | - | 2 |
| 0xcb47 | 1 | stcb47_cb47 | - | 3 |
| 0xcb48 | 1 | stcb47_cb48 | - | 2 |
| 0xcd45 | 1 | stcd45_cd45 | - | 6 |
| 0xcd46 | 1 | stcd45_gapcd46 | - | 4 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| - | add_to_st0000_0001 *(guessed)* | st0000_0001 |
| f000:08e6 reset | reset | st1000_gap1000, st1048_gap1048, stc998_c998, stc998_c998_work |
| f000:161b | set_stc998_c998_work_const *(guessed)* | stc998_c998_work |
| f000:1645 | add_to_stc998_c998_work *(guessed)* | stc998_c998_work |
| f000:1689 | set_stcb47_cb47_const *(guessed)* | stcb47_cb47 |
| f000:16d0 | set_stc998_c998_work_const *(guessed)* | stc998_c998_work |
| f000:1999 | clear_bits_stcb47_cb47_etc *(guessed)* | stcb47_cb47, stcb47_cb48 |
| f000:1a53 | set_stc998_c998_const *(guessed)* | stc998_c998 |
| f000:1f14 | set_stc998_c999_const *(guessed)* | stc998_c999 |
| f000:2174 | add_sub_stc998_c998 *(guessed)* | stc998_c998 |
| f000:22b8 | set_stc998_c998_work_const *(guessed)* | stc998_c998_work |
| f000:34d1 | add_to_stc998_c999 *(guessed)* | stc998_c999 |
| f000:3d4e | load_from_save *(guessed)* | stcd45_cd45, stcd45_gapcd46 |
| f000:545a | set_stc998_c998_const *(guessed)* | stc998_c998 |
| f000:58b0 | add_sub_stc998_c998 *(guessed)* | stc998_c998 |
| f000:8836 | write_stcd45_cd45 *(guessed)* | stcd45_cd45 |
| f000:894e | set_stcd45_cd45_const *(guessed)* | stcd45_cd45 |
| f000:8b4f | load_stcd45_cd45_etc_from_rom *(guessed)* | stcd45_cd45, stcd45_gapcd46 |
| f000:91dd | set_stc998_c998_work_const *(guessed)* | stc998_c998_work |
| f000:91ff | sub_from_stc998_c998_work *(guessed)* | stc998_c998_work |
| f000:acc4 | set_stc998_c998_work_const *(guessed)* | stc998_c998_work |

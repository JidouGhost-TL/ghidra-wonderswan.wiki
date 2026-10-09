# Tetris: save map

Part of [Tetris](Tetris#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (6)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x054e-054f | 2 | eep_000 | - | 18 |
| 0x0550 | 1 | eep_002 | - | 7 |
| 0x0551 | 1 | eep_003 | - | 2 |
| 0x0552 | 1 | eep_004 | - | 3 |
| 0x0553 | 1 | eep_005 | - | 2 |
| 0x0554-05be | 107 | eep_006 | - | 2 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 4000:0d18 | set_v0423_const *(guessed)* | - |
| 4000:1b5a | set_v041b_const *(guessed)* | - |
| 4000:1c24 | set_v041b_const *(guessed)* | - |
| 4000:1cf6 | set_v0419_const *(guessed)* | - |
| 4000:326f | load_eep_000_from_rom *(guessed)* | eep_000 |
| 4000:3380 | set_eep_000_const *(guessed)* | eep_000 |
| 4000:35fc | add_to_eep_000 *(guessed)* | -, eep_000 |
| 4000:3aa6 | set_eep_000_const *(guessed)* | eep_000 |
| 4000:3bb7 | add_sub_eep_000_work *(guessed)* | -, eep_000_work |
| 4000:4e6b | update_eep_000_work_etc *(guessed)* | eep_000_work, eep_002_work |
| 4000:6151 | add_sub_eep_002_work_etc *(guessed)* | eep_000_work, eep_002_work, eep_003_work, eep_004_work, eep_005_work |
| 4000:72cb | update_eep_000_work_etc *(guessed)* | eep_000_work, eep_002_work, eep_003_work, eep_004_work, eep_005_work |
| 4000:77b6 | update_eep_000_etc *(guessed)* | eep_000, eep_002, eep_003, eep_004, eep_005 |
| 4000:7a41 | write_eep_000_etc *(guessed)* | eep_000, eep_002, eep_004, eep_006 |
| 4000:9f20 | write_eep_000_work_etc *(guessed)* | eep_000_work, eep_002_work |
| 4000:9f58 | writes_6_vars_eep_000_etc *(guessed)* | eep_000, eep_002, eep_003, eep_004, eep_005, eep_006 |
| 4000:a3d5 | add_sub_v0419 *(guessed)* | - |

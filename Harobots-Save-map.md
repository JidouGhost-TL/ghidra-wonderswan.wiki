# Harobots: save map

Part of [Harobots](Harobots#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x102a5-102a6 | 2 | sram_02a5 | - | 3 |
| 0x102a7-103c4 | 286 | sram_02a7 | - | 3 |

## Game code that changes saved values (7)

| Address | Name | Updates |
|---|---|---|
| 4000:0967 | write_v06a6 *(guessed)* | - |
| 4000:0986 | write_v06a6 *(guessed)* | - |
| 4000:0c44 | add_sub_v06a6 *(guessed)* | - |
| 4000:2183 | write_v06a6 *(guessed)* | - |
| 4000:4d4b | set_sram_02a5_etc_const *(guessed)* | sram_02a5, sram_02a7 |
| 4000:4d63 | add_to_sram_02a5_etc *(guessed)* | sram_02a5, sram_02a7 |
| 4000:59e0 | copy_into_v06a6 *(guessed)* | - |

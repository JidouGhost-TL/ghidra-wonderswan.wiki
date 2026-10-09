# Dokodemo Hamster: save map

Part of [Dokodemo Hamster](Dokodemo-Hamster#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1031f | 800 | sram_0000 | - | 6 |
| 0x10320 | 1 | sram_0320 | - | 2 |
| 0x10321-10324 | 4 | sram_0321 | - | 1 |
| 0x10325 | 1 | sram_0325 | - | 4 |
| 0x10326-103ff | 218 | sram_0326 | - | 1 |

## Game code that changes saved values (8)

| Address | Name | Updates |
|---|---|---|
| 8000:0bea | write_sram_0000_work *(guessed)* | sram_0000_work |
| 8000:0c5c | load_sram_0000_work_from_rom *(guessed)* | sram_0000_work |
| 8000:1c68 | set_sram_0000_etc_const *(guessed)* | sram_0000, sram_0320, sram_0321, sram_0325, sram_0326 |
| 8000:1f2e | load_sram_0000_work_from_rom *(guessed)* | -, sram_0000_work |
| 8000:42de | add_to_sram_0000_etc *(guessed)* | sram_0000, sram_0325 |
| 8000:43c9 | add_to_sram_0000_etc *(guessed)* | sram_0000, sram_0325 |
| 8000:67f3 | load_sram_0000_work_from_rom *(guessed)* | sram_0000_work |
| 8000:7025 | write_sram_0320 *(guessed)* | sram_0320 |

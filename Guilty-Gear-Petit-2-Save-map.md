# Guilty Gear Petit 2: save map

Part of [Guilty Gear Petit 2](Guilty-Gear-Petit-2#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010-1019f | 400 | sram_0010 | - | 49 |
| 0x12000-12003 | 4 | sram_2000 | - | 2 |

## Game code that changes saved values (2)

| Address | Name | Updates |
|---|---|---|
| 4000:ed23 | set_sram_2000_const *(guessed)* | sram_2000 |
| 5000:bd3a | set_sram_0010_const *(guessed)* | sram_0010 |

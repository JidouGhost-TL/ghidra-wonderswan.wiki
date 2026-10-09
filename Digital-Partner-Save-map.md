# Digital Partner: save map

Part of [Digital Partner](Digital-Partner#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (15)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-101d9 | 474 | sram_0000 | - | 2 |
| 0x101da | 1 | sram_01da | - | 1 |
| 0x101db | 1 | sram_01db | - | 1 |
| 0x101dc | 1 | sram_01dc | - | 1 |
| 0x101dd-101de | 2 | sram_01dd | - | 1 |
| 0x101df-101e4 | 6 | sram_01df | - | 0 |
| 0x101e5 | 1 | sram_01e5 | - | 1 |
| 0x101e6-101e7 | 2 | sram_01e6 | - | 1 |
| 0x101e8-1038a | 419 | sram_01e8 | - | 1 |
| 0x1038b-1038c | 2 | sram_038b | - | 2 |
| 0x1038d-10d80 | 2548 | sram_038d | - | 1 |
| 0x10d81 | 1 | sram_0d81 | - | 1 |
| 0x10d82-10deb | 106 | sram_0d82 | - | 1 |
| 0x10dec | 1 | sram_0dec | - | 2 |
| 0x10ded-11fff | 4627 | sram_0ded | - | 2 |

## Game code that changes saved values (2)

| Address | Name | Updates |
|---|---|---|
| 4000:0380 | writes_10_vars_sram_0000_etc *(guessed)* | sram_0000, sram_01da, sram_01db, sram_01dc, sram_01dd, sram_01e5, sram_01e6, sram_038b, sram_0dec, sram_0ded |
| 4000:a550 | writes_8_vars_sram_0000_etc *(guessed)* | sram_0000, sram_01e8, sram_038b, sram_038d, sram_0d81, sram_0d82, sram_0dec, sram_0ded |

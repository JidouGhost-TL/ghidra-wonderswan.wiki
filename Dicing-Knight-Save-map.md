# Dicing Knight.: save map

Part of [Dicing Knight.](Dicing-Knight#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x2182-2310 | 399 | sram_e082 | - | 2 |

## Game code that changes saved values (2)

| Address | Name | Updates |
|---|---|---|
| f000:d90b | set_sram_e082_const *(guessed)* | sram_e082 |
| f000:e176 | set_sram_e082_const *(guessed)* | sram_e082 |

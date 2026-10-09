# Alchemist Marie & Elie: Futari no Atelier: save map

Part of [Alchemist Marie & Elie: Futari no Atelier](Alchemist-Marie-and-Elie-Futari-no-Atelier#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x15b00-16711 | 3090 | sram_5b00 | - | 1 |

## Game code that changes saved values (1)

| Address | Name | Updates |
|---|---|---|
| e000:1467 | copy_into_sram_5b00 *(guessed)* | sram_5b00 |

# Rockman EXE N1 Battle: save map

Part of [Rockman EXE N1 Battle](Rockman-EXE-N1-Battle#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0842-1730 | 3823 | sram_580c | - | 5 |

## Game code that changes saved values (3)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_580c *(guessed)* | sram_580c |
| f000:f800 reset | reset | sram_580c |
| f000:f8a9 | set_sram_580c_const *(guessed)* | sram_580c |

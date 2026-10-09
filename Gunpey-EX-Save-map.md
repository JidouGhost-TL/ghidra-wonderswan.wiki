# Gunpey EX: save map

Part of [Gunpey EX](Gunpey-EX#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (16)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0e46 | 1 | eep_210 | - | 5 |
| 0x0e47 | 1 | eep_211 | - | 1 |
| 0x0e48 | 1 | eep_212 | - | 2 |
| 0x0e49 | 1 | eep_213 | - | 1 |
| 0x0e4a | 1 | eep_214 | - | 2 |
| 0x0e4b | 1 | eep_215 | - | 1 |
| 0x0e4c-0e4f | 4 | eep_216 | - | 1 |
| 0x0e50 | 1 | eep_21a | - | 2 |
| 0x0e51-0e54 | 4 | eep_21b | - | 1 |
| 0x0e55 | 1 | eep_21f | - | 1 |
| 0x0e56-0e59 | 4 | eep_220 | - | 1 |
| 0x0e5a | 1 | eep_224 | - | 2 |
| 0x0e5b-0e65 | 11 | eep_225 | - | 1 |
| 0x12e4-1309 | 38 | st12e4_gap12e4 | - | 0 |
| 0xe000-e001 | 2 | ste000_gape000 | - | 0 |
| 0xf000-f001 | 2 | stf000_gapf000 | - | 0 |

## Game code that changes saved values (2)

| Address | Name | Updates |
|---|---|---|
| e000:4192 | writes_9_vars_eep_210_etc *(guessed)* | eep_210, eep_211, eep_212, eep_213, eep_214, eep_215, eep_21a, eep_21f, eep_224 |
| e000:469c | writes_9_vars_eep_210_etc *(guessed)* | eep_210, eep_212, eep_214, eep_216, eep_21a, eep_21b, eep_220, eep_224, eep_225 |

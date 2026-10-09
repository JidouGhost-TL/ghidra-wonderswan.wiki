# Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!: save map

Part of [Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (11)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1003f | 64 | sram_0000 | - | 3 |
| 0x10040-10041 | 2 | sram_0040 | - | 3 |
| 0x10042-10a3f | 2558 | sram_0042 | - | 4 |
| 0x11000-1101f | 32 | sram_1000 | - | 2 |
| 0x1792b | 1 | sram_792b | - | 2 |
| 0x1792c | 1 | sram_792c | - | 1 |
| 0x1792d-1792e | 2 | sram_792d | - | 6 |
| 0x1792f | 1 | sram_792f | - | 2 |
| 0x17930 | 1 | sram_7930 | - | 3 |
| 0x17931-17932 | 2 | sram_7931 | - | 1 |
| 0x17fd0-17fef | 32 | sram_7fd0 | - | 1 |

## Game code that changes saved values (11)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_0000_etc *(guessed)* | sram_0000, sram_0040, sram_0042 |
| 4000:1ec0 | set_sram_792d_etc_const *(guessed)* | sram_792d, sram_792f, sram_7930 |
| 4000:1edd | copy_into_sram_7931 *(guessed)* | sram_7931 |
| 4000:1eee | copy_into_sram_7931_work *(guessed)* | sram_7931_work |
| 4000:1f13 | set_clear_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f29 | clear_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f3a | set_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f49 | clear_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f5b | add_to_sram_792f_etc *(guessed)* | sram_792f, sram_7930 |
| 4000:c040 | load_sram_1000_etc_from_rom *(guessed)* | sram_1000, sram_792b, sram_792c, sram_7fd0 |
| 4000:c250 | set_sram_792b_const *(guessed)* | sram_792b |

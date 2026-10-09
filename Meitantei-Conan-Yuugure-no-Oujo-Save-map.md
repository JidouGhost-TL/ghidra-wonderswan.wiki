# Meitantei Conan: Yuugure no Oujo: save map

Part of [Meitantei Conan: Yuugure no Oujo](Meitantei-Conan-Yuugure-no-Oujo#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x12000-12001 | 2 | sram_2000 | - | 5 |
| 0x12002-12aef | 2798 | sram_2002 | - | 1 |
| 0x12af0-12af1 | 2 | sram_2af0 | - | 0 |
| 0x12af2-12b7b | 138 | sram_2af2 | - | 0 |
| 0x16400-17fff | 7168 | sram_6400 | - | 1 |

## Game code that changes saved values (5)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_2000_etc *(guessed)* | sram_2000, sram_2002, sram_6400 |
| ROM 0x20cac | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x23411 | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x2345e | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x2ab50 | set_sram_2000_const *(guessed)* | sram_2000 |

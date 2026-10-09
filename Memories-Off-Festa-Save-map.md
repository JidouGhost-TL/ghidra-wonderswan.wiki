# Memories Off Festa: save map

Part of [Memories Off Festa](Memories-Off-Festa#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x2b3a-2b7d | 68 | sram_0102 | - | 3 |

## Game code that changes saved values (4)

| Address | Name | Updates |
|---|---|---|
| f000:0053 | set_sram_0102_etc_const *(guessed)* | sram_0102, sram_0102_work |
| f000:1abc | set_clear_bits_sram_0102_etc *(guessed)* | sram_0102, sram_0102_work |
| f000:2813 | copy_into_sram_0102 *(guessed)* | sram_0102 |
| f000:2ac2 | set_sram_0102_work_const *(guessed)* | sram_0102_work |

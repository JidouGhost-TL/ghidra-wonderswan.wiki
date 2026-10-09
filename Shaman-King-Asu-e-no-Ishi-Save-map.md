# Shaman King: Asu e no Ishi: save map

Part of [Shaman King: Asu e no Ishi](Shaman-King-Asu-e-no-Ishi#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0ef0 | 1 | sram_0021 | - | 6 |
| 0x0ef1-0ef7 | 7 | sram_0022 | - | 6 |
| 0x0ef8 | 1 | sram_0029 | - | 7 |
| 0x0ef9 | 1 | sram_002a | - | 2 |
| 0x0efa-107c | 387 | sram_002b | - | 15 |

## Game code that changes saved values (12)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_0022_etc *(guessed)* | sram_0022, sram_002b |
| 4000:003e | set_sram_0021_work_const *(guessed)* | -, sram_0021_work |
| 4000:01c1 | add_to_sram_0021_etc *(guessed)* | sram_0021, sram_0021_work |
| 4000:0286 | load_from_save *(guessed)* | -, sram_0021, sram_0022, sram_0029, sram_002b |
| 4000:0305 | update_sram_0021_etc *(guessed)* | sram_0021, sram_0022 |
| 4000:06a0 | writes_6_vars_sram_0021_etc *(guessed)* | -, sram_0021, sram_0021_work, sram_0022, sram_0029, sram_002b |
| 4000:7712 | set_sram_002b_const *(guessed)* | sram_002b |
| 4000:7856 | write_sram_0029 *(guessed)* | sram_0029 |
| 4000:7ccc | modify_sram_0029_etc *(guessed)* | sram_0029, sram_002a, sram_002b |
| 4000:87f0 | set_sram_0029_etc_const *(guessed)* | sram_0029, sram_002b |
| 4000:ca9a | write_sram_002b *(guessed)* | sram_002b |
| 5000:0018 | writes_6_vars_sram_0021_etc *(guessed)* | -, sram_0021, sram_0021_work, sram_0022, sram_0029, sram_002b |

# Uzumaki: Denshi Kaiki Hen: save map

Part of [Uzumaki: Denshi Kaiki Hen](Uzumaki-Denshi-Kaiki-Hen#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0643-0644 | 2 | st0643_0643 | - | 6 |
| 0x0645-0646 | 2 | st0645_0645 | - | 8 |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| - | write_st0643_0643_etc *(guessed)* | st0643_0643, st0645_0645, st0645_0645_work |
| 4000:2000 | set_st0643_0643_etc_const *(guessed)* | st0643_0643, st0643_0643_work, st0645_0645, st0645_0645_work |
| 4000:2701 | set_st0643_0643_work_const *(guessed)* | st0643_0643_work |
| 4000:2c94 | copy_into_st0645_0645 *(guessed)* | st0645_0645 |
| 4000:2e01 | copy_into_st0643_0643_work *(guessed)* | st0643_0643_work |
| 4000:308a | sub_from_st0643_0643_work *(guessed)* | st0643_0643_work |
| 4000:30d0 | add_to_st0643_0643_work *(guessed)* | st0643_0643_work |
| 4000:3444 | set_st0643_0643_etc_const *(guessed)* | st0643_0643, st0645_0645, st0645_0645_work |
| 4000:34a0 | modify_st0643_0643_etc *(guessed)* | st0643_0643, st0645_0645, st0645_0645_work |
| 4000:34f6 | copy_into_st0645_0645 *(guessed)* | st0645_0645 |
| 4000:35be | add_to_st0645_0645 *(guessed)* | -, st0645_0645 |
| 4000:4472 | set_st0643_0643_const *(guessed)* | st0643_0643 |
| 4000:4795 | add_to_st0643_0643_work *(guessed)* | st0643_0643_work |
| 4000:5d2b | write_st0643_0643_etc *(guessed)* | st0643_0643, st0645_0645, st0645_0645_work |

# With You: Mitsumete Itai: save map

Part of [With You: Mitsumete Itai](With-You-Mitsumete-Itai#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0066 | 1 | st0066_0066 | - | 23 |
| 0x0067 | 1 | st0066_0067 | - | 23 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| f000:0000 reset | reset | st0066_0066 |
| f000:1e18 | write_st0066_0066_work *(guessed)* | st0066_0066_work |
| f000:1f30 | set_st0066_0067_const *(guessed)* | st0066_0067 |
| f000:20fe | set_st0066_0066_etc_const *(guessed)* | st0066_0066, st0066_0067 |
| f000:2795 | add_to_st0066_0067 *(guessed)* | st0066_0067 |
| f000:2ad1 | add_sub_st0066_0067 *(guessed)* | st0066_0067 |
| f000:3300 | sub_from_st0066_0067 *(guessed)* | st0066_0067 |
| f000:41bd | add_sub_st0066_0066 *(guessed)* | st0066_0066 |
| f000:426c | set_st0066_0066_const *(guessed)* | st0066_0066 |
| f000:46b8 | add_sub_st0066_0066_etc *(guessed)* | st0066_0066, st0066_0067 |
| f000:47f9 | set_st0066_0067_const *(guessed)* | st0066_0067 |
| f000:4b91 | set_st0066_0066_etc_const *(guessed)* | st0066_0066, st0066_0067 |
| f000:50a5 | add_sub_st0066_0066_etc *(guessed)* | st0066_0066, st0066_0067 |
| f000:51a2 | set_st0066_0066_etc_const *(guessed)* | st0066_0066, st0066_0067 |
| f000:5395 | copy_into_st0066_0066 *(guessed)* | st0066_0066 |
| f000:6ea0 | set_st0066_0066_const *(guessed)* | st0066_0066 |
| f000:a061 | add_sub_st0066_0066_etc *(guessed)* | st0066_0066, st0066_0067 |
| f000:a95c | add_sub_st0066_0066 *(guessed)* | st0066_0066 |
| f000:aab9 | set_st0066_0066_work_const *(guessed)* | st0066_0066_work |
| f000:ab02 | copy_into_st0066_0066 *(guessed)* | st0066_0066 |
| f000:ac75 | copy_into_st0066_0066 *(guessed)* | st0066_0066 |

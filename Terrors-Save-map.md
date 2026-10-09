# Terrors: save map

Part of [Terrors](Terrors#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (9)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1013b | 316 | sram_0000 | - | 3 |
| 0x10190-114dd | 4942 | sram_0190 | - | 4 |
| 0x114de-114df | 2 | sram_14de | - | 2 |
| 0x114e0-114e3 | 4 | sram_14e0 | - | 1 |
| 0x114e4-114e5 | 2 | sram_14e4 | - | 2 |
| 0x114e6-11b3d | 1624 | sram_14e6 | - | 1 |
| 0x11cce-14894 | 11207 | sram_1cce | - | 2 |
| 0x14a25-175eb | 11207 | sram_4a25 | - | 2 |
| 0x1777c-17d33 | 1464 | sram_777c | - | 0 |

## Game code that changes saved values (109)

| Address | Name | Updates |
|---|---|---|
| - | write_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c90, scratch_0c92 |
| 4000:0000 reset | reset | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90, scratch_0c92 |
| 4000:0d22 | load_scratch_0c92_etc_from_rom *(guessed)* | -, scratch_0c92, scratch_0c96 |
| 4000:0d61 | write_scratch_0c92 *(guessed)* | -, scratch_0c92 |
| 4000:0f40 | add_sub_sram_0190 *(guessed)* | -, sram_0190 |
| 4000:13cf | set_v0a46_const *(guessed)* | - |
| 4000:1425 | add_to_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:1633 | write_scratch_0c68_etc *(guessed)* | scratch_0c68, scratch_0c90 |
| 4000:16de | add_to_scratch_0c90_etc *(guessed)* | -, scratch_0c6e, scratch_0c90 |
| 4000:1b29 | read_input_into_scratch_0c68 *(guessed)* | scratch_0c68 |
| 4000:1bad | write_scratch_0c68_etc *(guessed)* | scratch_0c68, scratch_0c6e |
| 4000:1c80 | write_scratch_0c96 *(guessed)* | -, scratch_0c96 |
| 4000:1dfb | set_scratch_0c96_const *(guessed)* | scratch_0c96 |
| 4000:2175 | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:21cd | copy_into_v0a30 *(guessed)* | - |
| 4000:21f6 | write_scratch_0c68_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e |
| 4000:2310 | write_scratch_0c68_etc *(guessed)* | -, scratch_0c68, scratch_0c6a |
| 4000:2380 | update_scratch_0c6e *(guessed)* | -, scratch_0c6e |
| 4000:23dd | update_scratch_0c96_etc *(guessed)* | -, scratch_0c7c, scratch_0c96 |
| 4000:2541 | load_scratch_0c92_etc_from_rom *(guessed)* | -, scratch_0c90, scratch_0c92 |
| 4000:2607 | copy_into_v0c64 *(guessed)* | - |
| 4000:2649 | copy_into_v0c64 *(guessed)* | - |
| 4000:268b | add_to_scratch_0c96_etc *(guessed)* | -, scratch_0c7c, scratch_0c96 |
| 4000:2829 | add_to_v0a16 *(guessed)* | - |
| 4000:295c | add_sub_v0a54 *(guessed)* | - |
| 4000:2b63 | set_scratch_0c6e_const *(guessed)* | scratch_0c6e |
| 4000:2be1 | write_scratch_0c68 *(guessed)* | scratch_0c68 |
| 4000:2c03 | writes_6_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90, scratch_0c92 |
| 4000:2ec2 | sub_from_scratch_0c68_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e |
| 4000:2fbc | modify_scratch_0c92_etc *(guessed)* | -, scratch_0c6e, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:30d1 | writes_6_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c6a, scratch_0c6e, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:32de | update_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:3338 | update_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:345c | update_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:34a0 | set_scratch_0c96_const *(guessed)* | scratch_0c96 |
| 4000:34e0 | set_scratch_0c96_const *(guessed)* | scratch_0c96 |
| 4000:3522 | write_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:3559 | write_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:35ed | writes_6_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90, scratch_0c92 |
| 4000:377e | write_scratch_0c68 *(guessed)* | scratch_0c68 |
| 4000:38c2 | write_scratch_0c68_etc *(guessed)* | -, scratch_0c68, scratch_0c6a |
| 4000:39da | add_to_scratch_0c90 *(guessed)* | -, scratch_0c90 |
| 4000:3a62 | writes_6_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:3ba1 | copy_into_v0a32 *(guessed)* | - |
| 4000:3cab | write_scratch_0c68_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c90 |
| 4000:3dc8 | set_v0a2c_const *(guessed)* | - |
| 4000:3e20 | add_sub_scratch_0c90 *(guessed)* | -, scratch_0c90 |
| 4000:4172 | update_scratch_0c7c *(guessed)* | -, scratch_0c7c |
| 4000:4260 | sub_from_scratch_0c7c_etc *(guessed)* | -, scratch_0c6e, scratch_0c7c |
| 4000:451d | set_scratch_0c6e_const *(guessed)* | scratch_0c6e |
| 4000:4552 | add_sub_v0c8e *(guessed)* | - |
| 4000:45d0 | load_scratch_0c92_etc_from_rom *(guessed)* | -, scratch_0c7c, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:467c | add_to_v051c *(guessed)* | - |
| 4000:47ee | add_to_v0c80 *(guessed)* | - |
| 4000:497d | write_v04dc *(guessed)* | - |
| 4000:4bab | set_bits_scratch_0c7c *(guessed)* | -, scratch_0c7c |
| 4000:4eab | add_to_scratch_0c7c *(guessed)* | -, scratch_0c7c |
| 4000:5010 | set_v0bdc_const *(guessed)* | - |
| 4000:512f | copy_into_v0c20 *(guessed)* | - |
| 4000:5462 | update_scratch_0c90 *(guessed)* | -, scratch_0c90 |
| 4000:54cb | set_sram_0190_const *(guessed)* | -, sram_0190 |
| 4000:598e | set_v0c18_const *(guessed)* | - |
| 4000:601e | load_v0c18_from_rom *(guessed)* | - |
| 4000:738b | copy_into_v0a66 *(guessed)* | - |
| 4000:73ad | copy_into_v0c9c *(guessed)* | - |
| 4000:73ca | set_bits_v0a66 *(guessed)* | - |
| 4000:740c | set_bits_v0a66 *(guessed)* | - |
| 4000:744e | copy_into_v0a66 *(guessed)* | - |
| 4000:7478 | copy_into_v0a66 *(guessed)* | - |
| 4000:74b0 | copy_into_v0a66 *(guessed)* | - |
| 4000:74e8 | copy_into_v0a66 *(guessed)* | - |
| 4000:7520 | copy_into_v0a66 *(guessed)* | - |
| 4000:7535 | copy_into_v0c9a *(guessed)* | - |
| 4000:754a | add_to_v0a66 *(guessed)* | - |
| 4000:7581 | copy_into_v0a66 *(guessed)* | - |
| 4000:759b | update_scratch_0c92 *(guessed)* | -, scratch_0c92 |
| 4000:7610 | copy_into_v0a66 *(guessed)* | - |
| 4000:7624 | write_v0a66 *(guessed)* | - |
| 4000:7660 | update_scratch_0c92 *(guessed)* | -, scratch_0c92 |
| 4000:76fd | writes_8_vars_sram_0000_etc *(guessed)* | scratch_0c92, sram_0000, sram_14de, sram_14e0, sram_14e4, sram_14e6, sram_1cce, sram_4a25 |
| 4000:7795 | add_to_v0a66 *(guessed)* | - |
| 4000:7828 | set_sram_0000_etc_const *(guessed)* | sram_0000, sram_14de, sram_14e4, sram_1cce, sram_4a25 |
| 4000:786a | add_to_scratch_0c92_etc *(guessed)* | -, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:7926 | add_to_scratch_0c92_etc *(guessed)* | -, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:79b8 | add_to_scratch_0c92_etc *(guessed)* | -, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:7a50 | load_scratch_0c68_etc_from_rom *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90 |
| 4000:db0c | write_scratch_0c68 *(guessed)* | scratch_0c68 |
| 4000:db1d | load_scratch_0c92_etc_from_rom *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:db5c | update_scratch_0c68_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e |
| 4000:db84 | writes_7_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:dc7b | write_scratch_0c92_etc *(guessed)* | -, scratch_0c90, scratch_0c92, scratch_0c96 |
| 4000:dd8d | write_scratch_0c7c *(guessed)* | -, scratch_0c7c |
| 4000:de05 | add_sub_scratch_0c7c_etc *(guessed)* | -, scratch_0c7c, scratch_0c90 |
| 4000:dff9 | write_scratch_0c92_etc *(guessed)* | -, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:e07f | modify_v0c7e *(guessed)* | - |
| 4000:e0d0 | add_sub_scratch_0c7c *(guessed)* | -, scratch_0c7c |
| 4000:e1e7 | add_sub_scratch_0c92_etc *(guessed)* | -, scratch_0c7c, scratch_0c90, scratch_0c92 |
| 4000:e37b | set_v0a16_const *(guessed)* | - |
| 4000:e3e6 | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e440 | writes_6_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90, scratch_0c92 |
| 4000:e54f | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e593 | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e64b | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e68f | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e763 | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e7fd | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e85e | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |
| 4000:e8e4 | writes_6_vars_scratch_0c92_etc *(guessed)* | -, scratch_0c68, scratch_0c6a, scratch_0c6e, scratch_0c90, scratch_0c92 |
| 4000:eb39 | set_scratch_0c6e_const *(guessed)* | -, scratch_0c6e |

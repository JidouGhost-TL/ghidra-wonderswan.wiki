# Sangokushi for WonderSwan: save map

Part of [Sangokushi for WonderSwan](Sangokushi-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (71)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1038b | 908 | sram_0000 | - | 3 |
| 0x103b0-103df | 48 | sram_03b0 | - | 22 |
| 0x103ee | 1 | sram_03ee | - | 1 |
| 0x103fd | 1 | sram_03fd | - | 1 |
| 0x1040c | 1 | sram_040c | - | 1 |
| 0x1041b | 1 | sram_041b | - | 1 |
| 0x1042a | 1 | sram_042a | - | 1 |
| 0x10439 | 1 | sram_0439 | - | 1 |
| 0x10448 | 1 | sram_0448 | - | 1 |
| 0x10457 | 1 | sram_0457 | - | 1 |
| 0x10466 | 1 | sram_0466 | - | 1 |
| 0x10475 | 1 | sram_0475 | - | 1 |
| 0x10484 | 1 | sram_0484 | - | 1 |
| 0x10493 | 1 | sram_0493 | - | 1 |
| 0x104a2 | 1 | sram_04a2 | - | 1 |
| 0x104b1 | 1 | sram_04b1 | - | 1 |
| 0x104c0 | 1 | sram_04c0 | - | 1 |
| 0x104cf | 1 | sram_04cf | - | 1 |
| 0x104de | 1 | sram_04de | - | 1 |
| 0x104ed | 1 | sram_04ed | - | 1 |
| 0x104fc | 1 | sram_04fc | - | 1 |
| 0x1050b | 1 | sram_050b | - | 1 |
| 0x1051a | 1 | sram_051a | - | 1 |
| 0x10529 | 1 | sram_0529 | - | 1 |
| 0x10538 | 1 | sram_0538 | - | 1 |
| 0x10547 | 1 | sram_0547 | - | 1 |
| 0x10556 | 1 | sram_0556 | - | 1 |
| 0x10565 | 1 | sram_0565 | - | 1 |
| 0x10574 | 1 | sram_0574 | - | 1 |
| 0x10583 | 1 | sram_0583 | - | 1 |
| 0x10592 | 1 | sram_0592 | - | 1 |
| 0x105a1 | 1 | sram_05a1 | - | 1 |
| 0x105b0-105c0 | 17 | sram_05b0 | - | 13 |
| 0x105d0 | 1 | sram_05d0 | - | 1 |
| 0x105e0 | 1 | sram_05e0 | - | 1 |
| 0x105e1-105e2 | 2 | sram_05e1 | - | 1 |
| 0x105e3-105e4 | 2 | sram_05e3 | - | 1 |
| 0x105e5-105e6 | 2 | sram_05e5 | - | 1 |
| 0x105e7-105e8 | 2 | sram_05e7 | - | 1 |
| 0x105e9-105ea | 2 | sram_05e9 | - | 3 |
| 0x105eb-105ec | 2 | sram_05eb | - | 3 |
| 0x105ed-105ee | 2 | sram_05ed | - | 6 |
| 0x105ef | 1 | sram_05ef | - | 0 |
| 0x105f0 | 1 | sram_05f0 | - | 1 |
| 0x105f1-105f2 | 2 | sram_05f1 | - | 1 |
| 0x105f3-105f4 | 2 | sram_05f3 | - | 1 |
| 0x105f5-105f6 | 2 | sram_05f5 | - | 1 |
| 0x105f7-105f8 | 2 | sram_05f7 | - | 1 |
| 0x105f9-105fa | 2 | sram_05f9 | - | 3 |
| 0x105fb-105fc | 2 | sram_05fb | - | 3 |
| 0x105fd-105fe | 2 | sram_05fd | - | 6 |
| 0x105ff | 1 | sram_05ff | - | 0 |
| 0x10600 | 1 | sram_0600 | - | 1 |
| 0x10601-10602 | 2 | sram_0601 | - | 1 |
| 0x10603-10604 | 2 | sram_0603 | - | 1 |
| 0x10605-10606 | 2 | sram_0605 | - | 1 |
| 0x10607-10608 | 2 | sram_0607 | - | 1 |
| 0x10609-1060a | 2 | sram_0609 | - | 1 |
| 0x1060b-1060c | 2 | sram_060b | - | 1 |
| 0x1060d-1060e | 2 | sram_060d | - | 1 |
| 0x1060f | 1 | sram_060f | - | 0 |
| 0x10610-10611 | 2 | sram_0610 | - | 2 |
| 0x10612-10613 | 2 | sram_0612 | - | 2 |
| 0x10614-10615 | 2 | sram_0614 | - | 2 |
| 0x10616-10617 | 2 | sram_0616 | - | 2 |
| 0x10618-10627 | 16 | sram_0618 | - | 1 |
| 0x10698-1138f | 3320 | sram_0698 | - | 93 |
| 0x11a82-11a83 | 2 | sram_1a82 | - | 4 |
| 0x11a84-11a85 | 2 | sram_1a84 | - | 4 |
| 0x11a86-11a87 | 2 | sram_1a86 | - | 4 |
| 0x11a88 | 1 | sram_1a88 | - | 1 |

## Game code that changes saved values (53)

| Address | Name | Updates |
|---|---|---|
| 8000:175a | writes_62_vars_sram_0000_etc *(guessed)* | sram_0000, sram_03b0, sram_03ee, sram_03fd, sram_040c, sram_041b, sram_042a, sram_0439, sram_0448, sram_0457, sram_0466, sram_0475, sram_0484, sram_0493, sram_04a2, sram_04b1, sram_04c0, sram_04cf, sram_04de, sram_04ed,  |
| 8000:2b41 | load_sram_0610_etc_from_rom *(guessed)* | sram_0610, sram_0612, sram_0614, sram_0616 |
| 8000:35ab | write_sram_05b0 *(guessed)* | sram_05b0 |
| 8000:3c4d | write_sram_0618 *(guessed)* | sram_0618 |
| 8000:48bb | write_sram_0000 *(guessed)* | sram_0000 |
| 8000:4909 | set_sram_0000_const *(guessed)* | sram_0000 |
| 8000:493e | writes_7_vars_sram_03b0_etc *(guessed)* | sram_03b0, sram_05e9, sram_05eb, sram_05ed, sram_05f9, sram_05fb, sram_05fd |
| 8000:49ac | writes_7_vars_sram_03b0_etc *(guessed)* | sram_03b0, sram_05e9, sram_05eb, sram_05ed, sram_05f9, sram_05fb, sram_05fd |
| 8000:49f3 | write_sram_03b0 *(guessed)* | sram_03b0 |
| 8000:4a88 | set_sram_03b0_etc_const *(guessed)* | sram_03b0, sram_05b0 |
| 8000:4bc1 | write_sram_03b0 *(guessed)* | sram_03b0 |
| 8000:4c54 | load_sram_03b0_etc_from_rom *(guessed)* | sram_03b0, sram_05ed, sram_05fd |
| 8000:4f49 | write_sram_03b0_etc *(guessed)* | sram_03b0, sram_05b0, sram_05ed, sram_05fd |
| 8000:5017 | write_sram_05b0 *(guessed)* | sram_05b0 |
| 8000:5159 | write_sram_03b0_etc *(guessed)* | sram_03b0, sram_05ed, sram_05fd |
| 8000:63f0 | write_sram_0698 *(guessed)* | sram_0698 |
| 8000:6436 | write_sram_0698 *(guessed)* | sram_0698 |
| 8000:647b | write_sram_0698 *(guessed)* | sram_0698 |
| 8000:8970 | write_sram_1a82_etc *(guessed)* | sram_1a82, sram_1a84, sram_1a86 |
| 8000:8d7b | write_sram_1a82_etc *(guessed)* | sram_1a82, sram_1a84 |
| 9000:58b7 | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:5960 | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:5a11 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5ac1 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5b6d | add_sub_sram_0698 *(guessed)* | sram_0698 |
| 9000:5bea | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5c63 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5cdc | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:5e05 | add_sub_sram_0698 *(guessed)* | sram_0698 |
| 9000:5e7e | add_to_sram_0698 *(guessed)* | sram_0698 |
| 9000:5ef7 | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:5fbf | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:66b8 | load_sram_0698_from_rom *(guessed)* | sram_0698 |
| 9000:6867 | add_to_sram_0698 *(guessed)* | sram_0698 |
| 9000:6bae | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:6bf2 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:6d1a | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:6e1b | set_bits_sram_0698 *(guessed)* | sram_0698 |
| 9000:6f54 | add_to_sram_0698 *(guessed)* | sram_0698 |
| 9000:7053 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:70c8 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:74e1 | load_sram_0698_from_rom *(guessed)* | sram_0698 |
| 9000:790f | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7a18 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7a9e | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7af2 | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:7d8d | write_sram_0698 *(guessed)* | sram_0698 |
| 9000:9a40 | set_sram_1a88_work_const *(guessed)* | sram_1a88_work |
| 9000:adb3 | write_sram_1a82_work_etc *(guessed)* | sram_1a82_work, sram_1a84_work |
| 9000:b0e2 | write_sram_1a82_work_etc *(guessed)* | sram_1a82_work, sram_1a84_work |
| 9000:bc3a | copy_into_sram_1a86 *(guessed)* | sram_1a86 |
| 9000:bd42 | update_sram_1a82_etc *(guessed)* | sram_1a82, sram_1a84, sram_1a88 |
| b000:9ac3 | load_sram_0698_from_rom *(guessed)* | sram_0698 |

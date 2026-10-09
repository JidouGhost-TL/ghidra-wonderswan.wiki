# Ultraman: Hikari no Kuni no Shisha: save map

Part of [Ultraman: Hikari no Kuni no Shisha](Ultraman-Hikari-no-Kuni-no-Shisha#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (26 fields, 13 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| sram | 0x0000 | 16482 | unknown (not save data) | Working memory used by the game while running; the game also keeps its working copies of the saved settings here (0x4027-0x4061). Not read back as a save. | - | confirmed |
| sram | 0x4062 | 2 | settings block checksum | Check value of the 10 setting bytes: low byte = 8-bit sum, high byte = XOR of all bytes | u16le (sum8 \| xor8<<8) | confirmed |
| sram | 0x4064 | 2 | settings block marker | Fixed letters 'UM'; block counts as present only when these match | ascii | confirmed |
| sram | 0x4066 | 10 | button settings | Button assignment table; default is 0,1,2...9 (each button keeps its own action); changed from the Option > button setup screen | u8 x10 | likely |
| sram | 0x4070 | 14 | settings block copy | Second copy of 0x4062-0x406F (checksum, marker, data); if one copy is damaged the game restores it from the other | same as 0x4062 | confirmed |
| sram | 0x407E | 2 | story block checksum | Check value of the 33 story bytes 0x4082-0x40A2: low byte = 8-bit sum, high byte = XOR | u16le (sum8 \| xor8<<8) | confirmed |
| sram | 0x4080 | 2 | story block marker | Fixed letters 'UM' | ascii | confirmed |
| sram | 0x4082 | 1 | play level setting | Play level chosen in Option > Play Level (0-based; default 1). A new story game starts at this level | u8 | likely |
| sram | 0x4083 | 1 | saved story play level | Play level of the story run that was saved; restored on Continue | u8 | likely |
| sram | 0x4084 | 1 | story continue stage | Stage the story continues from; 0 = no story save, so Continue is not offered | u8 | confirmed |
| sram | 0x4085 | 1 | game cleared flag | Set to 1 once the story has been finished | u8 (0/1) | likely |
| sram | 0x4086 | 15 | stages reached | One flag per stage (byte 0 = stage 0 ... byte 14); 1 = stage reached/opened. Stages 0 and 1 start opened. The last byte is also set when the game is cleared on the top level | u8 flags x15 | likely |
| sram | 0x4095 | 14 | per-stage event flags | One flag per stage (byte 0 = stage 0 ... byte 13); set during a stage and checked when the stage plays again (exact meaning not proven, probably a scene already shown) | u8 flags x14 | guessed |
| sram | 0x40A3 | 37 | story block copy | Second copy of 0x407E-0x40A2 | same as 0x407E | confirmed |
| sram | 0x40C8 | 2 | training slot 1 checksum | Check value of the 16 slot bytes: low byte = 8-bit sum, high byte = XOR | u16le (sum8 \| xor8<<8) | confirmed |
| sram | 0x40CA | 2 | training slot 1 marker | 'UM' when the slot holds data; empty slot shows NO DATA | ascii | confirmed |
| sram | 0x40CC | 1 | training slot 1 character | Which character is being trained (0 = Ultraman) | u8 | likely |
| sram | 0x40CD | 5 | training slot 1 skill levels | Levels of Punch, Kick, Defence, Special, Energy (start at 1) | u8 x5 | likely |
| sram | 0x40D2 | 10 | training slot 1 experience | Experience points of Punch, Kick, Defence, Special, Energy | u16le x5 | likely |
| sram | 0x40DC | 20 | training slot 1 copy | Second copy of 0x40C8-0x40DB | same as 0x40C8 | confirmed |
| sram | 0x40F0 | 20 | training slot 2 | Same layout as training slot 1 (checksum, 'UM', character, 5 levels, 5 experience values) | as slot 1 | confirmed |
| sram | 0x4104 | 20 | training slot 2 copy | Second copy of 0x40F0-0x4103 | as slot 1 | confirmed |
| sram | 0x4118 | 20 | training slot 3 | Same layout as training slot 1 | as slot 1 | likely |
| sram | 0x412C | 20 | training slot 3 copy | Second copy of 0x4118-0x412B | as slot 1 | likely |
| sram | 0x4140 | 16064 | unknown (not save data) | Working memory used while the game runs | - | likely |
| ieep | 0x000 | 2048 | unknown (not used by the game) | Console's own internal memory (owner name etc.); this game does not save here | - | likely |

## Saved fields (6)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x14062-1406f | 14 | sav_settings_a | code e000:0fa9 writes hdr+data; e000:0f1b validates | e000:0fa9 via e000:112a |
| 0x14070-1407d | 14 | sav_settings_b | code e000:0f93 second call; e000:0f1b repair copy | e000:0fa9 via e000:112a; e000:0f1b repair |
| 0x1407e-140a2 | 37 | sav_story_a | code e000:10d3 -> 0f93(0x21, 4031 -> 407e) | e000:0fa9 via e000:10d3 |
| 0x140a3-140c7 | 37 | sav_story_b | code e000:0f93 | e000:0fa9 via e000:10d3; e000:0f1b repair |
| 0x140c8-14117 | 80 | sav_train_slot1_2 | code e000:1185 slot table; diff s125->s126 slot 2 | e000:0fa9 via e000:1185 |
| 0x14118-1413f | 40 | sav_train_slot3 | code e000:1185 slot table | e000:0fa9 via e000:1185 |

## Game code that changes saved values (26)

| Address | Name | Updates |
|---|---|---|
| e000:0f00 | save_checksum | ax |
| e000:0f1b | save_block_validate_repair | block A/B |
| e000:0f6d | save_block_check | CF |
| e000:0f93 | save_block_write_both | block A and B |
| e000:0fa9 | save_block_write | block hdr+data |
| e000:0fd5 | save_block_load | RAM dest |
| e000:0fea | save_block_erase_both | block headers |
| e000:101a | story_validate | sram 407e/40a3 |
| e000:102a | story_reset_defaults | 4031 (=1),  via 1040 |
| e000:1040 | story_new_defaults | 4032-4051 then save |
| e000:10d3 | story_save | sram 407e/40a3 |
| e000:10e8 | story_load | 4031-4051 |
| e000:110d | settings_default | 4027-4030 then save |
| e000:112a | settings_save | sram 4062/4070 |
| e000:113f | settings_load | 4027-4030 |
| e000:1154 | train_slot_validate | slot |
| e000:1185 | train_slot_save | sram slot |
| e000:11b9 | train_slot_load | 4052-4061 |
| e000:11ed | train_slot_erase | slot headers |
| e000:1220 | save_boot_load | 4027-4051 |
| e000:1408 | story_continue | 400f, 4010 |
| e000:13c8 | story_new_game | 400f=1, 4010 |
| e000:9379 | story_gameover_save | 4035[stage], 4033, 4032, 4034, 4043 then save |
| e000:d6e1 | option_play_level_set | 4031 then save |
| d000:7628(bank1d) | story_ending_record | 4033=13, 4042, 4034, 4043 then save |
| d000:7e73(bank1d) | stage_event_flag_set | 4044[stage] |

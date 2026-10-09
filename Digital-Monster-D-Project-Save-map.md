# Digital Monster: D-Project: save map

Part of [Digital Monster: D-Project](Digital-Monster-D-Project#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (48 fields, 30 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| built-in EEPROM | 0000 | 2048 | console settings | Not used by this game: unchanged in every state (console owner data only) | - | confirmed |
| cartridge SRAM | 0000 | 15120 | work memory | Scratch space the game uses while running (map, picture and text buffers). Not part of the save: after loading, the game writes these bytes before it ever reads them; with no valid save the whole chip is wiped to zero | - | confirmed |
| cartridge SRAM | 3b10 | 16 | signature 1 | Text "DEGITAL MONSTER " (spelled this way). Checked at power-on; if it does not match, the game treats the memory as empty and starts fresh | ASCII const | confirmed |
| cartridge SRAM | 3b20 | 1 | clock hour | In-game clock hour (0-23); a new game starts at 9 (in play kept at work address 1fa4) | u8 | confirmed |
| cartridge SRAM | 3b21 | 1 | clock minute | In-game clock minute (0-59) (work 1fa5) | u8 | confirmed |
| cartridge SRAM | 3b22 | 1 | clock ticks | Sub-minute counter; one game minute passes when it reaches 50, 25 or 5 depending on the clock speed setting (work 1fa6) | u8 | confirmed |
| cartridge SRAM | 3b23 | 1 | time of day | Time-of-day phase 0/1/2 worked out from the clock hour; a change triggers a scene update (work 1fa7) | u8 | likely |
| cartridge SRAM | 3b24 | 1 | clock speed | Clock speed setting 0-2 (0 slowest, 2 fastest), cycled by an option; picks 50/25/5 ticks per game minute (work 1fa8) | u8 | confirmed |
| cartridge SRAM | 3b25 | 2 | current area | Number of the area (room/map) the player is in when saving; 5 = the player's bedroom. Copied from the live area number at save and put back on load (work 1fa9 <- 0c7a) | u16le | confirmed |
| cartridge SRAM | 3b27 | 2 | return x | Player x position remembered while in the first areas (area number below 5); a return point (work 1fab) | u16le | likely |
| cartridge SRAM | 3b29 | 2 | return y | Player y position for the return point (work 1fad) | u16le | likely |
| cartridge SRAM | 3b2b | 1 | return facing | Player facing for the return point (work 1faf) | u8 | likely |
| cartridge SRAM | 3b2c | 17 | player name | Player name in Shift-JIS (2 bytes per character), ended by a 00 byte; a new game fills in "PLAYER" in full-width letters. a test save holds "あ" (one character) (work 1fb0) | sjis, 00-terminated | likely |
| cartridge SRAM | 3b3d | 2 | player x | Player x position in the area, in pixels (work 1fc1) | u16le | confirmed |
| cartridge SRAM | 3b3f | 2 | player y | Player y position in the area, in pixels (work 1fc3) | u16le | confirmed |
| cartridge SRAM | 3b41 | 1 | player facing | Direction the player faces (new game 4; a test save 2 after facing the machines; a test save 6 after walking left) (work 1fc5) | u8 | confirmed |
| cartridge SRAM | 3b42 | 2 | partner 1 | Which Digimon slot is the first partner following the player: the work address of its record (1fcc = slot 1), 0 = none (work 1fc6) | u16le pointer | confirmed |
| cartridge SRAM | 3b44 | 2 | partner 2 | Second partner slot pointer, 0 = none (work 1fc8) | u16le pointer | confirmed |
| cartridge SRAM | 3b46 | 2 | partner 3 | Third partner slot pointer, 0 = none (work 1fca) | u16le pointer | confirmed |
| cartridge SRAM | 3b48 | 1 | Digimon slot 1: kind | Kind of Digimon in this slot; ff = empty slot. test save: 15 (Botamon) (work 1fcc) | u8 (ff empty) | confirmed |
| cartridge SRAM | 3b49 | 16 | Digimon slot 1: name | Digimon nickname, 8 characters Shift-JIS; a test save "ボタモンあああ２" (matches the name shown in dialogue) | sjis x8 | confirmed |
| cartridge SRAM | 3b59 | 1 | Digimon slot 1: name end | 00 after the name | u8 | likely |
| cartridge SRAM | 3b5a | 41 | Digimon slot 1: stats block | Digimon values (levels, health, attack/defense/speed and similar; screen shows HP/POW/DEF/SPD). Exact byte meanings not mapped. a test save bytes start 00 00 02 00 00 a0 00 a0 00 0b 08 0a ... | mixed | guessed |
| cartridge SRAM | 3b83 | 1 | Digimon slot 1: growing value | Value raised by the amount at +0x3c (capped at 99) when a timer entry for this Digimon runs out | u8 | likely |
| cartridge SRAM | 3b84 | 1 | Digimon slot 1: growth step | Amount added to +0x3b when the timer runs out | u8 | likely |
| cartridge SRAM | 3b85 | 18 | Digimon slot 1: more values | Unmapped Digimon values | mixed | guessed |
| cartridge SRAM | 3b97 | 2 | Digimon slot 1: object link | Work-memory address of the on-screen object for this Digimon; only meaningful while running (saved as is) | u16le pointer | likely |
| cartridge SRAM | 3b99 | 11 | Digimon slot 1: tail | Unmapped, all 00 in every save seen | - | guessed |
| cartridge SRAM | 3ba4 | 92 | Digimon slot 2 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3c00 | 92 | Digimon slot 3 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3c5c | 92 | Digimon slot 4 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3cb8 | 92 | Digimon slot 5 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3d14 | 92 | Digimon slot 6 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3d70 | 92 | Digimon slot 7 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3dcc | 92 | Digimon slot 8 | Same 92-byte layout as slot 1; first byte ff = empty. Empty in all saves seen | record | confirmed |
| cartridge SRAM | 3e28 | 168 | Digimon timers | 24 entries of 7 bytes: countdown byte (+2), state word (+3), and the address of a Digimon record (+5); when the countdown ends, that Digimon's +0x3b value grows. All 00 in saves seen | 7-byte x 24 | likely |
| cartridge SRAM | 3ed0 | 72 | item list | 36 two-byte entries (item number, count); empty = 00. Food to give to Digimon is likely kept here (the give menu did nothing with an empty list) | u8 pair x36 | likely |
| cartridge SRAM | 3f18 | 1 | streak counter | Counter raised by 1 (up to 99) after a result with a success flag, reset to 0 otherwise, then the game saves at once (likely a win streak) | u8 | likely |
| cartridge SRAM | 3f19 | 2 | grid counter | Counter starting at 450 that one scene counts down one at a time, clearing one cell of a 28-wide grid each step (some clean-up task progress) | u16le | likely |
| cartridge SRAM | 3f1b | 88 | event flags | 704 one-bit story/event flags (flag n = bit n%8 of byte n/8). Talking through the partner tutorial set flag 0x128 (byte +0x421: 04 -> 05) | bitflags | confirmed |
| cartridge SRAM | 3f73 | 9 | unknown tail | Last record bytes before the check value; 00 in all saves seen | - | guessed |
| cartridge SRAM | 3f7c | 4 | check value | 32-bit sum of the 1116 record bytes 3b20-3f7b; 0 means no save | u32le sum | confirmed |
| cartridge SRAM | 3f80 | 10 | signature 2 | Text "SRAM 0628" + 00; checked after the record check passes | ASCII const | confirmed |
| cartridge SRAM | 3f8a | 12406 | work memory | Scratch space, not part of the save (same evidence as 0000) | - | confirmed |
| cartridge SRAM | 7000 | 1116 | backup record | Second copy of the record (same layout as 3b20-3f7b), written together with the main copy. Used only if the main copy fails its check: then it is copied back over the main copy | same as 3b20 | confirmed |
| cartridge SRAM | 745c | 4 | backup check value | 32-bit sum of 7000-745b, same rule as 3f7c | u32le sum | confirmed |
| cartridge SRAM | 7460 | 2960 | work memory | Not part of the save; never seen written | - | likely |
| cartridge SRAM | 7ff0 | 16 | signature 3 | Text "2002BANDAI/STING"; checked at power-on with signature 1 | ASCII const | confirmed |

## Saved fields (7)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x13b20-13f7b | 0x45c | sram_save_main | code 9000:7b5d writes, 2000:0a1e sums, 2000:0a65/9000:901a/2000:9280 copy back; recomputed sum test saves | 9000:7b49 |
| 0x13f7c-13f7f | 4 | sram_save_sum | code 9000:7b81; recomputed | 9000:7b49,2000:0ac0 |
| 0x17000-1745b | 0x45c | sram_save_backup | code 9000:7b68; diff test saves identical | 9000:7b49 |
| 0x1745c-1745f | 4 | sram_backup_sum | code 9000:7b8a | 9000:7b49 |
| 0x13b10-13b1f | 16 | sram_sig_name | code 2000:09d7/0ad9 | 2000:0ad9 |
| 0x13f80-13f89 | 10 | sram_sig_ver | code 2000:0a38/0afe | 2000:0afe |
| 0x17ff0-17fff | 16 | sram_sig_maker | code 2000:09f0/0aed | 2000:0aed |

## Game code that changes saved values (13)

| Address | Name | Updates |
|---|---|---|
| 9000:7b38 | save_menu_save | save_image.saved_area,  sram_save_main,  sram_save_backup |
| 9000:7b49 | save_write_both | sram_save_main,  sram_save_backup,  sram_save_sum,  sram_backup_sum |
| 2000:09d2 | boot_check_load | save_image (from main or restored backup),  cur_area; on failure wipes sram 0000-7fff,  writes signatures,  marks 8 slots empty |
| 2000:9280 | load_continue | save_image,  cur_area |
| 2000:9b4d | new_game_init | save_image (cleared),  clock 9:00,  cur_area 6,  player x 120 y 224 facing 4,  name "PLAYER",  grid_counter 450 |
| 2000:0282 | clock_tick | clock_ticks,  clock_minute,  clock_hour |
| 7000:0300 | day_phase_update | day_phase 1fa7 |
| 4000:7085 | digimon_swap_and_save | digimon slot [1f9f] <-> record at 2400,  then save |
| 6000:5a8e | wake_in_bedroom_and_save | clock 9:00,  saved_area 5,  player pos 200, 192 facing 4,  then save |
| c000:3428 | streak_update_and_save | streak_count 239c |
| 5000:1231 | set_event_flag | event_flags 239f |
| 8000:0590 | remove_digimon | digimon_slots,  party_ptrs |
| 9000:7e06 | fix_timer_pointers | digimon_timers |

# Gunpey EX: save map

Part of [Gunpey EX](Gunpey-EX#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (57 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 16 | magic | Format marker text "HENO_EX_VER_00.3"; if it does not match at power-on the game wipes and re-creates all save data | ascii | confirmed |
| cartridge EEPROM | 0x010 | 4 | endless best score | ENDLESS mode personal best score, stored in units of 100 points (screen shows value x 100) | u32le | confirmed |
| cartridge EEPROM | 0x014 | 2 | endless best 2nd | ENDLESS mode: panels erased (count, max 9999) at the time of the best score | u16le | likely |
| cartridge EEPROM | 0x016 | 2 | endless best aux | ENDLESS mode: a per-game status value (game variable copied with the best score; meaning not established) | u16le | guessed |
| cartridge EEPROM | 0x018 | 24 | unused 018 | Unused padding of this mode's record block (always zero, cleared on reset) | zero | confirmed |
| cartridge EEPROM | 0x030 | 4 | stage best score | STAGE mode personal best score, stored in units of 100 points (screen shows value x 100) | u32le | likely |
| cartridge EEPROM | 0x034 | 2 | stage best 2nd | STAGE mode: stage reached at the time of the best score | u16le | likely |
| cartridge EEPROM | 0x036 | 2 | stage best aux | STAGE mode: a per-game status value (game variable copied with the best score; meaning not established) | u16le | guessed |
| cartridge EEPROM | 0x038 | 24 | unused 038 | Unused padding of this mode's record block (always zero, cleared on reset) | zero | confirmed |
| cartridge EEPROM | 0x050 | 2 | puzzle best stage | PUZZLE mode best: highest puzzle number reached (record kept when this is equal or higher) | u16le | likely |
| cartridge EEPROM | 0x052 | 1 | puzzle best b1 | PUZZLE mode best: extra byte stored with the record (low byte of a game counter; meaning not established) | u8 | guessed |
| cartridge EEPROM | 0x053 | 1 | puzzle best b2 | PUZZLE mode best: extra byte stored with the record (low byte of a game counter; meaning not established) | u8 | guessed |
| cartridge EEPROM | 0x054 | 2 | puzzle best aux | PUZZLE mode: a per-game status value copied with the record (meaning not established) | u16le | guessed |
| cartridge EEPROM | 0x058 | 24 | unused 058 | Unused padding of this mode's record block (always zero, cleared on reset) | zero | confirmed |
| cartridge EEPROM | 0x070 | 4 | time attack best score | TIME ATTACK mode personal best score, stored in units of 100 points (screen shows value x 100) | u32le | likely |
| cartridge EEPROM | 0x074 | 2 | time attack best 2nd | TIME ATTACK mode: panels erased (count) at the time of the best score | u16le | likely |
| cartridge EEPROM | 0x076 | 2 | time attack best aux | TIME ATTACK mode: a per-game status value (game variable copied with the best score; meaning not established) | u16le | guessed |
| cartridge EEPROM | 0x078 | 24 | unused 078 | Unused padding of this mode's record block (always zero, cleared on reset) | zero | confirmed |
| cartridge EEPROM | 0x090 | 4 | free best score | FREE mode personal best score, stored in units of 100 points (screen shows value x 100) | u32le | likely |
| cartridge EEPROM | 0x094 | 2 | free best 2nd | FREE mode: panels erased (count) at the time of the best score | u16le | likely |
| cartridge EEPROM | 0x096 | 2 | free best aux | FREE mode: a per-game status value (game variable copied with the best score; meaning not established) | u16le | guessed |
| cartridge EEPROM | 0x098 | 24 | unused 098 | Unused padding of this mode's record block (always zero, cleared on reset) | zero | confirmed |
| cartridge EEPROM | 0x0b0 | 8 | play counter | Total play-time counter across all games (counts up during play; most likely in frames) | u64le | likely |
| cartridge EEPROM | 0x0b8 | 24 | unused 0b8 | Unused (zero) | zero | likely |
| cartridge EEPROM | 0x0d0 | 2 | history index | Next slot (0-9) of a 10-entry history list | u16le | confirmed |
| cartridge EEPROM | 0x0d2 | 6 | unused 0d2 | Unused (zero) | zero | likely |
| cartridge EEPROM | 0x0d8 | 312 | history entries | 10 history entries, 0x20 bytes apart: 2-byte value at +0 and 16 bytes at +8 (meaning not established; empty in all play so far) | 10 x {u16le, pad 6, 16 bytes, pad 6} | guessed |
| cartridge EEPROM | 0x210 | 32 | scene unlocked | One flag per background scene (32 scenes): 1 = scene available; scenes 0, 5, 10, 15 and 20 start unlocked | u8 x32 (0/1) | confirmed |
| cartridge EEPROM | 0x230 | 5 | mode scene | Per game mode (ENDLESS, STAGE, PUZZLE, TIME ATTACK, FREE): the background scene the mode is on; defaults 0,5,10,15,20 | u8 x5 | confirmed |
| cartridge EEPROM | 0x235 | 3 | mode scene pad | Padding of the scene block (written as zero with it) | zero | confirmed |
| cartridge EEPROM | 0x238 | 8 | unused 238 | Unused (zero) | zero | likely |
| cartridge EEPROM | 0x240 | 32 | unknown 240 | Cleared on reset; no other use found | zero | guessed |
| cartridge EEPROM | 0x260 | 16 | continue marker | Suspend-save marker text "EXIST_CONTINUE_D": present = CONTINUE is offered on the title menu; erased again when the saved game is resumed | ascii | confirmed |
| cartridge EEPROM | 0x270 | 2 | rng a | Random number generator state, word 1 | u16le | confirmed |
| cartridge EEPROM | 0x272 | 2 | rng b | Random number generator state, word 2 | u16le | confirmed |
| cartridge EEPROM | 0x274 | 2 | game state | Game program state at the moment of saving | u16le (low byte used) | likely |
| cartridge EEPROM | 0x276 | 2 | mode | Game mode + 6 (6 ENDLESS, 7 STAGE, 8 PUZZLE, 9 TIME ATTACK, 10 FREE); example save: 7 = STAGE | u16le (low byte used) | confirmed |
| cartridge EEPROM | 0x278 | 2 | sub state | Game sub-state at save | u16le (low byte used) | likely |
| cartridge EEPROM | 0x27a | 2 | state aux | Saved copy of a state value | u16le | guessed |
| cartridge EEPROM | 0x27c | 2 | scene | Background scene of the saved game (example save: 5, the castle scene) | u16le | confirmed |
| cartridge EEPROM | 0x27e | 2 | unknown 27e | Game variable (example save: 4) | u16le | guessed |
| cartridge EEPROM | 0x280 | 4 | score | Current score in units of 100 points (max 999999 = 99999900 on screen) | u32le | confirmed |
| cartridge EEPROM | 0x284 | 2 | score gain | Points to add for the current clear | u16le | likely |
| cartridge EEPROM | 0x286 | 2 | panels erased | Panels erased in this game (max 9999) | u16le | confirmed |
| cartridge EEPROM | 0x288 | 4 | unknown 288 | Game variables (zero in a test save) | 2 x u16le | guessed |
| cartridge EEPROM | 0x28c | 8 | play counter copy | Copy of the total play-time counter (same variable as 0x0b0) | u64le | confirmed |
| cartridge EEPROM | 0x294 | 2 | panel count | PANEL number shown on screen (example save: 15, "PANEL 015") | u16le (low byte used) | confirmed |
| cartridge EEPROM | 0x296 | 10 | unknown 296 | Game variables (zero in a test save) | 5 x u16le | guessed |
| cartridge EEPROM | 0x2a0 | 2 | stage | Stage number (example save: 1, "STAGE 1") | u16le | confirmed |
| cartridge EEPROM | 0x2a2 | 74 | game vars | Further game variables of the running game (RAM 0ebc-0f09 as listed in the save table) | u16le words | guessed |
| cartridge EEPROM | 0x2ec | 96 | board a | Playfield data, first array of 48 words | u16le x48 | likely |
| cartridge EEPROM | 0x34c | 96 | board b | Playfield data, second array of 48 words | u16le x48 | likely |
| cartridge EEPROM | 0x3ac | 96 | board c | Playfield data, third array of 48 words | u16le x48 | likely |
| cartridge EEPROM | 0x40c | 98 | game vars 2 | Further game variables (RAM 10f6-1157; example save: 0x420=1, 0x422=0x01e7, 0x45e=0x02a4, 0x464=0xd382) | u16le words | guessed |
| cartridge EEPROM | 0x46e | 18 | unused 46e | Unused (zero) | zero | likely |
| cartridge EEPROM | 0x480 | 18 | wondergate data | Data read by the WonderGate (online) feature; zero in all states | u16le x9 | guessed |
| cartridge EEPROM | 0x492 | 878 | unused tail | Unused (zero) | zero | likely |

## Saved fields (38)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0e46 | 1 | eep_210 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 5 |
| 0x0e47 | 1 | eep_211 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e48 | 1 | eep_212 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 2 |
| 0x0e49 | 1 | eep_213 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e4a | 1 | eep_214 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 2 |
| 0x0e4b | 1 | eep_215 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e4c-0e4f | 4 | eep_216 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e50 | 1 | eep_21a | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 2 |
| 0x0e51-0e54 | 4 | eep_21b | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e55 | 1 | eep_21f | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e56-0e59 | 4 | eep_220 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x0e5a | 1 | eep_224 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 2 |
| 0x0e5b-0e65 | 11 | eep_225 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 1 |
| 0x12e4-1309 | 38 | st12e4_gap12e4 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 0 |
| 0xe000-e001 | 2 | ste000_gape000 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 0 |
| 0xf000-f001 | 2 | stf000_gapf000 | kept from earlier round; RAM 0e46-0e65 is a scratch buffer reused for EEPROM 0x000/0x210/0x230/0x260 blocks (code e000:40c0,4192,44a4,44fa,4536,4558) | 0 |
| 0x0e46 | 32 | eep_scratch | code e000:40c0,4192,44a4,44c8,44fa,451e,4536,4558 | e000:4192,e000:44a4,e000:44fa,e000:469c |
| 0x12e4 | 8 | rec_endless | code f000:5e06 -> e000:4226 | f000:5ec0 |
| 0x12ec | 8 | rec_stage | code f000:5edc | f000:5f96 |
| 0x12f4 | 6 | rec_puzzle | code f000:5fb2 | f000:6052 |
| 0x12fa | 8 | rec_timeattack | code f000:606e | f000:6128 |
| 0x1302 | 8 | rec_free | code f000:6144 | f000:61fe |
| 0x0ea6 | 8 | play_counter | code f000:6bcc,6fec,76ec,7c6c,815c,82ec; diff test saves, test saves | f000:6bcc (+5 more) |
| 0x0e6e | 2 | history_idx | code e000:43ea/443e | e000:43ea |
| 0x1158 | 2 | history_val | code e000:43ea | - |
| 0x135e | 16 | history_data | code e000:43ea | - |
| 0x0e0a | 2 | rng_a | code e000:0b08 (e0a=old e0c) | e000:0b0f,e000:5ccf |
| 0x0e0c | 2 | rng_b | code e000:0b08 (e0c=ax+e0c+0x3711) | e000:0b16 |
| 0x0e8e | 1 | game_state | code (set 0x85 at f000:b2ec etc.) | f000:b2ec,e000:56c3 |
| 0x0e90 | 1 | game_mode | code f000:a85a (mode index = value-6); test save: 7 STAGE | e000:47d4 (+9) |
| 0x0e96 | 2 | scene | code f000:a85f,b45d | f000:6e97 (+13) |
| 0x0e9a | 4 | score | code f000:347c-349c | f000:347f,f000:4066,f000:43e1 |
| 0x0e9e | 2 | score_gain | code f000:347c | - |
| 0x0eae | 1 | panel_display | code f000:34e4,3c39; a test save PANEL 015 | f000:3c39 |
| 0x0eba | 2 | stage_no | code f000:3c3e (inc), f000:3c48/441a | f000:3c3e |
| 0x0f0e | 96 | board_a | save table e000:49f0 | - |
| 0x0fce | 96 | board_b | save table e000:49f0 | - |
| 0x108e | 96 | board_c | save table e000:49f0 | - |

## Game code that changes saved values (25)

| Address | Name | Updates |
|---|---|---|
| e000:4192 | writes_9_vars_eep_210_etc *(guessed)* | eep_210, eep_211, eep_212, eep_213, eep_214, eep_215, eep_21a, eep_21f, eep_224 |
| e000:469c | eep_read_words (was h_writes_9_vars_eep_210_etc: disproven, it is the EEPROM block READER) | eep_210, eep_212, eep_214, eep_216, eep_21a, eep_21b, eep_220, eep_224, eep_225 |
| e000:464e | eep_write_words | EEPROM words at DI/2.. (CX/2 words) |
| e000:469c | eep_read_words | RAM words at DI |
| e000:46ec | eep_fill | EEPROM bytes BX..BX+CX (word fill with AX) |
| e000:40c0 | eep_boot_check | whole layout on magic mismatch |
| e000:4136 | eep_clear_records | EEPROM 0x010-0x20f |
| e000:4192 | eep_reset_scene_tables | EEPROM 0x210-0x22f,  0x230-0x237 |
| e000:420a | eep_clear_continue_marker | EEPROM 0x260-0x26f |
| e000:4218 | eep_clear_240 | EEPROM 0x240-0x25f |
| e000:4226 | eep_save_records | EEPROM 0x010-0x097,  0x0b0-0x0b7 |
| e000:4308 | eep_load_records | RAM 12e4-1309,  0ea6 |
| e000:43ea | eep_history_append | EEPROM 0x0d0,  0x0d8+i*0x20 |
| e000:443e | eep_history_read | RAM 0e6e, 1158, 135e |
| e000:44a4 | eep_scene_unlock | EEPROM 0x210+AX = 1 |
| e000:44c8 | eep_scene_is_unlocked | - |
| e000:44fa | eep_mode_scene_set | EEPROM 0x230+AX = DL |
| e000:451e | eep_mode_scene_get | - |
| e000:4536 | eep_continue_exists | RAM 0e46 (scratch) |
| e000:4558 | eep_continue_mark | EEPROM 0x260-0x26f |
| e000:458a | eep_continue_save | EEPROM 0x270-0x46d |
| e000:45ec | eep_continue_load | RAM per table e000:49f0 |
| f000:ad9b | pause_save_yes | calls e000:458a then e000:4558 |
| f000:5e06 | rec_update_endless | RAM 12e4-12eb (+ unsaved top-3 130a-131b) |
| f000:347c | score_add | 0e9a/0e9c,  0ea0 |

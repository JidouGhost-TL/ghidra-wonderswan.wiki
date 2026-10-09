# Wasabi Produce: Street Dancer: save map

Part of [Wasabi Produce: Street Dancer](Wasabi-Produce-Street-Dancer#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (48 fields, 22 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 02ba | work memory | Game working memory (screen, sprite and input state). The game keeps its normal variables in the cartridge memory, so this area changes every frame; it is not part of the save (none of it is used at power-on before being rewritten) | - | confirmed |
| cartridge SRAM | 02ba | 9 | songs open | One flag per song (1 = available); song 0 open from the start, the current song is marked when its stage is cleared | u8 flags x9 | likely |
| cartridge SRAM | 02c3 | 068b | work memory | Working memory (current song, dancer, stage and menu variables that the save code copies from) | - | confirmed |
| cartridge SRAM | 094e | 2 | running counter | Counter that keeps counting up while the game waits for the next frame and is never reset, so it carries over across power-offs; stops at FFFF. Not shown to the player | u16le | likely |
| cartridge SRAM | 0950 | 8 | work memory | Working memory (screen timing flag, menu cursor and state bytes such as the slot cursor at 094a) | - | likely |
| cartridge SRAM | 0958 | 5 | signature | Save signature, the letters UCHI! (55 43 48 49 21). If any letter does not match at power-on the whole save area is wiped and set to defaults | ascii | confirmed |
| cartridge SRAM | 095d | 1 | unknown | Byte between the signature and the move table; never set by the rebuild routine, 00 in every save seen | u8 | guessed |
| cartridge SRAM | 095e | c0 | learned moves | Step book: one flag per dance move, 4 groups (one per dancer) of 48 moves (1 = move available, 0 = locked). Moves 1, 17 and 33 of each group start unlocked. Address = 095e + dancer x 0x30 + move - 1 | u8 flags x192 | confirmed |
| cartridge SRAM | 0a1e | 1 | level | Difficulty shown as LEVEL on the setup menu: 0, 1 = NORMAL (default), 2; changed with left/right and wraps around | u8 | confirmed |
| cartridge SRAM | 0a1f | 1 | unknown | Not set by the rebuild routine; 00 in all saves seen | u8 | guessed |
| cartridge SRAM | 0a20 | 1 | unknown flag | Cleared by the rebuild routine; when not 0 the mode-select screen draws one item differently (possibly an unlocked extra) | u8 | guessed |
| cartridge SRAM | 0a21 | 1 | unknown | Not set by the rebuild routine; 00 in all saves seen | u8 | guessed |
| cartridge SRAM | 0a22 | 1 | unknown flag | Cleared by the rebuild routine; read by code in another bank (not traced) | u8 | guessed |
| cartridge SRAM | 0a23 | 1 | unknown | Not set by the rebuild routine; 00 in all saves seen | u8 | guessed |
| cartridge SRAM | 0a24 | 144 | score table | High scores: 18 groups (one per song number) of 3 entries x 6 bytes, best first. Group address = 0a24 + song x 0x12 | 6-byte records x54 | confirmed |
| cartridge SRAM | 0a24+6n | 2 | score | Score of this entry (default 0) | u16le | confirmed |
| cartridge SRAM | 0a26+6n | 1 | score dancer | Dancer used for this score (defaults cycle 0,1,2) | u8 | confirmed |
| cartridge SRAM | 0a27+6n | 3 | score name | First 3 letters of the name typed after the stage (default letters W Z B, bytes 37 3A 22) | game alphabet (A=21 .. Z=3A, 3B=space) | confirmed |
| cartridge SRAM | 0b68 | 60 | step data slots | The D-DATA / STEP DATA screen: 3 slots of 0x20 bytes each (slot n at 0b68 + n x 0x20) holding a saved dance routine | 32-byte records x3 | confirmed |
| cartridge SRAM | 0b68+20n | 1 | slot used | 1 = slot holds a routine; 0 = shows NO-DATA | u8 | confirmed |
| cartridge SRAM | 0b69+20n | 1 | slot song | Song the routine was made for; shown as the label (HIPHOP#1 for 0) | u8 | likely |
| cartridge SRAM | 0b6a+20n | 1 | slot dancer | Dancer the routine belongs to; picks the face shown at the right of the slot | u8 | likely |
| cartridge SRAM | 0b6b+20n | 1 | slot rating | Best completion percentage reached with this routine (0-100), shown as 000%. Written when saved, and raised later if a new run does better | u8 | confirmed |
| cartridge SRAM | 0b6c+20n | 8 | slot name | Name typed on the name-entry screen | game alphabet (A=21, B=22, 3B=space) | confirmed |
| cartridge SRAM | 0b74+20n | 14 | slot routine | The dance routine itself: 20 move numbers (1-based index into that dancer's move list), 14 used in the normal routine plus 6 spare (00) | u8 x20 | confirmed |
| cartridge SRAM | 0bc8 | 1 | unknown | Not written by any save code seen; 00 | u8 | guessed |
| cartridge SRAM | 0bc9 | 1 | replay saved | 1 = a dance replay is saved (REPLAY D-SAVE on the pause menu) | u8 | confirmed |
| cartridge SRAM | 0bca | 1 | replay level | Level the replay was danced on | u8 | confirmed |
| cartridge SRAM | 0bcb | 1 | replay mode | Game mode at the time of the replay | u8 | likely |
| cartridge SRAM | 0bcc | 1 | replay song | Song of the replay | u8 | likely |
| cartridge SRAM | 0bcd | 1 | replay extra 1 | Copy of a stage setting at replay time (meaning not traced) | u8 | guessed |
| cartridge SRAM | 0bce | 1 | replay dancer | Dancer of the replay | u8 | likely |
| cartridge SRAM | 0bcf | 1 | replay course | Story course length setting at replay time | u8 | likely |
| cartridge SRAM | 0bd0 | 1 | replay stage | Stage number within the course | u8 | likely |
| cartridge SRAM | 0bd1 | 1 | replay extra 2 | Copy of another stage setting (meaning not traced) | u8 | guessed |
| cartridge SRAM | 0bd2 | 10 | replay name | Name typed when saving the replay | game alphabet | confirmed |
| cartridge SRAM | 0be2 | 14 | replay routine | The dance routine used in the replay (same 20-byte form as the step data slots) | u8 x20 | confirmed |
| cartridge SRAM | 0bf6 | e20 | replay inputs | Button presses of the recorded dance, packed as pairs of 16-bit words (number of frames, buttons held), ended by FFFF | u16le pairs | confirmed |
| cartridge SRAM | 1a16 | 51e2 | work memory | Working memory, including the packing buffer for the replay (1bf6-) and the frame-by-frame button log (2bf8-6bf7, cleared by the rebuild routine) | - | likely |
| cartridge SRAM | 6bf8 | 1 | continue saved | 1 = a story game can be continued (CONTINUE on the title menu); set after each cleared stage, cleared when the course is finished | u8 | confirmed |
| cartridge SRAM | 6bf9 | 1 | continue stage | Stage reached in the story course | u8 | confirmed |
| cartridge SRAM | 6bfa | 1 | continue dancer | Dancer used in the story | u8 | likely |
| cartridge SRAM | 6bfb | 1 | continue course | Story course setting (course ends after 3, 6 or 8 stages for values 0, 1, 2) | u8 | likely |
| cartridge SRAM | 6bfc | 1 | continue extra | Another story setting kept for continue (meaning not traced) | u8 | guessed |
| cartridge SRAM | 6bfd | 9 | continue song states | Per-song story progress copied for continue | u8 x9 | likely |
| cartridge SRAM | 6c06 | 4 | unknown flags | Four bytes cleared by the rebuild routine; used by code elsewhere (not traced) | u8 x4 | guessed |
| cartridge SRAM | 6c0a | 13f6 | work memory | Working memory (name-entry buffer at 6c78, result counters at 6c50-6c54, menu state); unused above | - | likely |
| built-in EEPROM | 0000 | 80 | not used | The console's own memory is not changed by the game | - | confirmed |

## Saved fields (14)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10958 | 5 | sram_signature_UCHI | code 4000:b73f/b841; boot-time reads a test save | 4000:b841 |
| 0x1094e | 2 | sram_run_counter | code 4000:00e8; boot-time reads 4000:00e5 | 4000:00e8 |
| 0x1095e | 192 | sram_move_unlock | code 4000:b764, 4000:621c, 4000:7621 | 4000:b764,4000:ba1c |
| 0x10a1e | 1 | sram_level | code 4000:6b85-6bf3, 4000:b7ab; boot-time reads 4000:6a7b | 4000:6b8c,4000:6b91,4000:6bee,4000:6bf3,4000:ca19 |
| 0x10a20 | 1 | sram_flag_0a20 | code 4000:b7b0 | 4000:b7b0 |
| 0x10a22 | 1 | sram_flag_0a22 | code 4000:b7fa | 4000:b7fa |
| 0x10a24 | 324 | sram_score_table | code 4000:b4ec, 4000:b531 | 4000:b531,4000:b7ba |
| 0x10b68 | 96 | sram_ddata_slots | code 4000:cb17, 4000:cbfb, 4000:c6da; diff test saves | 4000:cb17,4000:cd5a,4000:b828 |
| 0x10bc9 | 1 | sram_replay_valid | code 4000:7d6d | 4000:7d6d,4000:b7ff |
| 0x10bca | 44 | sram_replay_header | code 4000:7cfd; diff test saves | 4000:7cfd |
| 0x10bf6 | 3616 | sram_replay_inputs | code 4000:7d54, 4000:1cd3; diff a test save | 4000:7d54 |
| 0x102ba | 9 | sram_song_open | code 4000:b804, 4000:b3f8 | 4000:b3f8,4000:b83c |
| 0x16bf8 | 14 | sram_continue_block | code 4000:b443-b470, 4000:64fe | 4000:b443 |
| 0x16c06 | 4 | sram_flags_6c06 | code 4000:b7e6 | 4000:b7e6 |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| 4000:b73a | save_check_signature | - |
| 4000:b764 | save_format_defaults | sram_move_unlock, sram_level, sram_flag_0a20, sram_score_table, sram_flags_6c06, sram_flag_0a22, sram_replay_valid, sram_song_open, replay_frame_log, sram_ddata_slots, sram_continue_block, sram_signature_UCHI |
| 4000:cb0d | ddata_slot_save | sram_ddata_slots |
| 4000:cd35 | ddata_slot_best_percent | sram_ddata_slots(+3) |
| 4000:cbf4 | ddata_slot_load | cur_song, cur_dancer, routine_edit |
| 4000:c6da | ddata_slot_draw | - |
| 4000:7cfd | replay_save | sram_replay_valid, sram_replay_header, sram_replay_inputs |
| 4000:1c7a | replay_pack | replay_pack_buf |
| 4000:1cd3 | replay_unpack | replay_frame_log |
| 4000:b3ee | story_stage_clear_continue | sram_song_open, sram_continue_block |
| 4000:64fe | story_continue_load | cur_stage, cur_dancer, cur_course |
| 4000:b531 | score_insert | sram_score_table |
| 4000:6b80 | setup_level_change | sram_level |
| 4000:7990 | result_percent_calc | result_percent |

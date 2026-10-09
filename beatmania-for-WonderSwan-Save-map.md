# beatmania for WonderSwan: save map

Part of [beatmania for WonderSwan](beatmania-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (60 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x2 | unknown | never written or read in any observed state | - | unknown |
| cartridge SRAM | 0x0002 | 0x4 | magic | save signature, ASCII 'Beat'; if missing at power-on the game clears 0x0000-0x03FF and writes defaults | ascii | confirmed |
| cartridge SRAM | 0x0006 | 0x7a | unknown | cleared on first start, never seen non-zero | - | unknown |
| cartridge SRAM | 0x0080 | 0x1 | option a | OPTION menu setting, stored 0-2 (game uses value+1) | u8 | likely |
| cartridge SRAM | 0x0081 | 0x1 | option b | OPTION menu setting, 0-1; also sent to the other player over the link cable | u8 | likely |
| cartridge SRAM | 0x0082 | 0x1 | option c | OPTION menu setting, 0-1 | u8 | likely |
| cartridge SRAM | 0x0083 | 0x1 | option d | OPTION menu setting, 0-2; when not 0 no ranking entry is made at game end | u8 | likely |
| cartridge SRAM | 0x0084 | 0x2 | songs unlocked | song unlock bits (bit n = song n+1); set for each song played; first start sets songs 1 and 3 | u16le bitflags | confirmed |
| cartridge SRAM | 0x0086 | 0x2 | extras unlocked | extra unlock bits (5 bits), set when special clear conditions are met; copied to 0x0212-0x0216 | u16le bitflags | likely |
| cartridge SRAM | 0x0088 | 0x2 | unknown | no code reference found | - | unknown |
| cartridge SRAM | 0x008a | 0x1 | extra unlock flag | set to 1 when all ten base songs are unlocked and a special clear is made | u8 flag | likely |
| cartridge SRAM | 0x008b | 0x1 | practice progress | PRACTICE progress: 0 none, 1 started, 2 passed with a full gauge | u8 | likely |
| cartridge SRAM | 0x008c | 0x1 | link state | link-cable work byte, rewritten every start | u8 | guessed |
| cartridge SRAM | 0x008d | 0x1 | unknown | no code reference found | - | unknown |
| cartridge SRAM | 0x008e | 0x1 | expert course1 clear | set when EXPERT course 1 is cleared | u8 flag | likely |
| cartridge SRAM | 0x008f | 0x1 | expert course2 clear | set when EXPERT course 2 is cleared | u8 flag | likely |
| cartridge SRAM | 0x0090 | 0x1 | normal all clear | set when a NORMAL game is cleared | u8 flag | likely |
| cartridge SRAM | 0x0091 | 0x1 | link clear | set when a game is finished in link-cable battle | u8 flag | guessed |
| cartridge SRAM | 0x0092 | 0x1 | continue chosen | 1 when CONTINUE was picked on the main menu, 0 for a new game | u8 flag | confirmed |
| cartridge SRAM | 0x0093 | 0x1 | stage in progress | 1 while a stage is being played, 0 once its result is recorded; on CONTINUE an unfinished stage drops the running total | u8 flag | confirmed |
| cartridge SRAM | 0x0094 | 0x1 | link session | link-cable session flag, cleared at every power-on | u8 flag | likely |
| cartridge SRAM | 0x0095 | 0x1 | game mode | mode of the game in progress: 0 none, 1 PRACTICE, 2 NORMAL, 3 EXPERT; CONTINUE is offered when not 0 | u8 enum | confirmed |
| cartridge SRAM | 0x0096 | 0x1 | course | sound/course choice of the game in progress (picks songs and ranking table) | u8 | likely |
| cartridge SRAM | 0x0097 | 0x1 | play type | 0 single player, 1 or 2 link-cable play | u8 enum | guessed |
| cartridge SRAM | 0x0098 | 0x1 | current song | song number of the current stage (1-14, 0 none) | u8 | likely |
| cartridge SRAM | 0x0099 | 0x1 | current stage | stage number of the game in progress (1-based) | u8 | confirmed |
| cartridge SRAM | 0x009a | 0x1 | unknown | no code reference found | - | unknown |
| cartridge SRAM | 0x009b | 0x1 | final stage | 1 when the current stage is the last one of the mode | u8 flag | likely |
| cartridge SRAM | 0x009c | 0x2 | songs cleared this game | bits of songs cleared in the current game | u16le bitflags | likely |
| cartridge SRAM | 0x009e | 0x4 | stage score | score of the last finished stage (binary of the 6-digit on-screen score) | u32le | confirmed |
| cartridge SRAM | 0x00a2 | 0x2 | stage notes | notes judged in the last stage (sum of the four judgement counts) | u16le | confirmed |
| cartridge SRAM | 0x00a4 | 0x4 | total score | running total score of the game in progress (stage scores plus clear bonuses) | u32le | confirmed |
| cartridge SRAM | 0x00a8 | 0x4 | total before stage | running total before the last stage | u32le | likely |
| cartridge SRAM | 0x00ac | 0x1 | grade | grade from the running total: 7 minus total/50000 (0 best, 7 lowest) | u8 | confirmed |
| cartridge SRAM | 0x00ad | 0x1 | ranking place | place (1-3) reached in the ranking at the end of the game | u8 | likely |
| cartridge SRAM | 0x00ae | 0x2 | game notes | notes judged over the whole game | u16le | likely |
| cartridge SRAM | 0x00b0 | 0x8 | game judgements | judgement totals over the whole game: GREAT, GOOD, BAD, POOR | 4 x u16le | likely |
| cartridge SRAM | 0x00b8 | 0x8 | game percents | judgement percentages over the whole game (rounded, max 100) | 4 x u16le | likely |
| cartridge SRAM | 0x00c0 | 0x8 | stage percents | judgement percentages of the last stage: GREAT, GOOD, BAD, POOR (rounded, max 100) | 4 x u16le | confirmed |
| cartridge SRAM | 0x00c8 | 0xa | stage songs | song number played at each stage (stages 1-10) | 10 x u8 | confirmed |
| cartridge SRAM | 0x00d2 | 0x2 | unknown | not written by the stage recorder; cleared with 0x00c8 block | - | unknown |
| cartridge SRAM | 0x00d4 | 0x50 | stage judgements | judgement counts for each stage, 10 stages x (GREAT, GOOD, BAD, POOR) | 10 x 4 x u16le | confirmed |
| cartridge SRAM | 0x0124 | 0x8 | unknown | never seen non-zero | - | unknown |
| cartridge SRAM | 0x012c | 0x36 | ranking normal | ranking for PRACTICE and NORMAL games: 3 records of 18 bytes, best first | 3 x record | confirmed |
| cartridge SRAM | 0x0162 | 0x36 | ranking expert a | EXPERT ranking for odd course numbers: 3 records | 3 x record | likely |
| cartridge SRAM | 0x0198 | 0x36 | ranking expert b | EXPERT ranking for even course numbers: 3 records | 3 x record | likely |
| cartridge SRAM | 0x01ce | 0x36 | ranking expert c | EXPERT ranking for course 5: 3 records | 3 x record | likely |
| cartridge SRAM | rec+0x00 | 0x4 | rank name | player name, 4 letters (1=A ... 26=Z, 27 is a symbol); taken from the console owner name or the name entered | 4 x u8 letter code | confirmed |
| cartridge SRAM | rec+0x04 | 0x4 | rank score | total score | u32le | confirmed |
| cartridge SRAM | rec+0x08 | 0x8 | rank judgements | whole-game GREAT, GOOD, BAD, POOR totals | 4 x u16le | confirmed |
| cartridge SRAM | rec+0x10 | 0x1 | rank grade | grade (as 0x00AC) | u8 | confirmed |
| cartridge SRAM | rec+0x11 | 0x1 | rank mark | 1 when the game was played over the link cable or on EXPERT courses 3/4 | u8 flag | likely |
| cartridge SRAM | 0x0204 | 0xe | song available | one byte per song (14 songs): 1 = may be picked; rebuilt from the unlock bits | 14 x u8 flag | likely |
| cartridge SRAM | 0x0212 | 0x5 | extra available | five extra flags rebuilt from 0x0086 | 5 x u8 flag | likely |
| cartridge SRAM | 0x0217 | 0x4 | entered name | name entered on the name screen (letter codes as rank_name); used instead of the owner name when set | 4 x u8 | likely |
| cartridge SRAM | 0x021b | 0x1 | menu flag | main-menu flag read at start (retry/continue related) | u8 flag | guessed |
| cartridge SRAM | 0x021c | 0x1 | ranking category | ranking table of the game in progress: 1 PRACTICE/NORMAL, 2-4 EXPERT courses | u8 | confirmed |
| cartridge SRAM | 0x021d | 0x1 | link flag | set to 10 when a link-cable session starts | u8 | guessed |
| cartridge SRAM | 0x021e | 0x7de2 | unused | never written; zero in all states | - | confirmed |
| built-in EEPROM | 0x00 | 0x80 | owner profile | console owner name and birthday; only read (for ranking names), never written by the game | console format | confirmed |

## Saved fields (28)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10002 | 4 | sram_magic | code fff0:006b/009e; diff boot->a test save | fff0:009e |
| 0x10080 | 4 | sram_options | code 7000:10a9,1244,124b,1252; load 7000:17bd-17f0 | 7000:10a9,7000:1244,7000:124b,7000:1252 |
| 0x10084 | 2 | sram_songs_unlocked | code e000:6d4c, fff0:0065/0098 | e000:6d4c,fff0:0065,fff0:0098 |
| 0x10086 | 2 | sram_extras_unlocked | code e000:6781,6793 | e000:6781,e000:6793,fff0:005a |
| 0x1008a | 1 | sram_extra_flag | code | e000:6787,fff0:0060 |
| 0x1008b | 1 | sram_practice_progress | code | e000:680d,e000:6827 |
| 0x1008e | 3 | sram_clear_flags | code | e000:6760,e000:676e,e000:6799 |
| 0x10092 | 1 | sram_continue_chosen | code | 7000:0a7a,7000:0e58,7000:0ea1,7000:0ee9 |
| 0x10093 | 1 | sram_stage_in_progress | diff test saves; code | e000:6890,e000:6b40,e000:6d7d,e000:66b9 |
| 0x10095 | 1 | sram_game_mode | diff a test save; code; reviewer verify a test save | 7000:0e4e,7000:0e97,7000:0edf,e000:6665,e000:6d78,e000:679e |
| 0x10096 | 1 | sram_course | code | 7000:55d2,7000:5450 |
| 0x10098 | 1 | sram_current_song | diff a test save; code | 7000:544c,e000:6acf,e000:6ade |
| 0x10099 | 1 | sram_current_stage | diff a test save; code | 7000:5c45,e000:6695,e000:6d72 |
| 0x1009c | 2 | sram_songs_cleared_game | code | e000:6d67,e000:690e |
| 0x1009e | 4 | sram_stage_score | diff a test save (1948); code | e000:6be2 |
| 0x100a2 | 2 | sram_stage_notes | diff a test save; recomputed | e000:6b88 |
| 0x100a4 | 4 | sram_total_score | diff test saves; code | e000:6bf1,e000:6c13,e000:692a |
| 0x100a8 | 4 | sram_total_before_stage | code | e000:6b8f |
| 0x100ac | 1 | sram_grade | diff a test save; code | e000:6c7d |
| 0x100ae | 0x12 | sram_game_totals | code | e000:6d83 |
| 0x100c0 | 8 | sram_stage_percents | diff a test save; recomputed | e000:6cab,e000:6cd8,e000:6d05,e000:6d32 |
| 0x100c8 | 10 | sram_stage_songs | diff a test save; code | e000:6b59 |
| 0x100d4 | 0x50 | sram_stage_judgements | diff test saves; code | e000:6b64,e000:6b6e,e000:6b78,e000:6b82 |
| 0x1012c | 0xd8 | sram_rankings | code e000:6ea7; defaults fff0:0095 from rom e000:7030 | e000:6f1e-6f54,fff0:0095 |
| 0x10204 | 0x13 | sram_song_flags | diff a test save; code | e000:6aad,e000:69cf |
| 0x10217 | 4 | sram_entered_name | code | 7000:4de2 |
| 0x1021b | 1 | sram_menu_flag | diff test saves | e000:697a,e000:69d4,e000:69ee |
| 0x1021c | 1 | sram_ranking_category | diff a test save; code | e000:701e |

## Game code that changes saved values (16)

| Address | Name | Updates |
|---|---|---|
| fff0:0000 | boot_check_or_init_save | sram_magic, sram_rankings, sram_songs_unlocked, sram_extras_unlocked |
| 7000:1774 | load_settings_to_menu | ram 0500 menu block (+28..+124) |
| 7000:07e0 | read_ranking_record | ram 05de..05ef |
| 7000:0e2d | start_game_mode_a | sram_game_mode, play_type, continue_chosen |
| 7000:0a65 | start_continue | sram_continue_chosen=1 |
| e000:6630 | game_sequencer | sram_current_stage, sram_game_mode, sram_menu_flag, sram_final_stage |
| e000:6862 | play_stage | sram_stage_in_progress=1 |
| e000:6b46 | record_stage_result | sram_stage_songs, sram_stage_judgements, sram_stage_notes, sram_stage_score, sram_total_score, sram_total_before_stage, sram_grade, sram_stage_percents, sram_songs_unlocked, sram_songs_cleared_game, sram_stage_in_progress=0 |
| e000:68e8 | new_game_reset | game_totals, current_stage, songs_cleared_game, stage blocks 0xc8-0x121 |
| e000:691f | reset_total_score | sram_total_score |
| e000:6d83 | compute_game_totals | sram_game_totals |
| e000:6ea7 | insert_ranking | sram_rankings, sram_ranking_place |
| e000:6a14 | rebuild_song_flags | sram_song_flags (0x204-0x211) |
| e000:69bd | rebuild_extra_flags | 0x212-0x216 |
| e000:7003 | ranking_category | sram_ranking_category |
| e000:49f2 | stage_score_lookup | ram_stage_score_bcd |

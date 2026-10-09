# Makaimura for WonderSwan: save map

Part of [Makaimura for WonderSwan](Makaimura-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (73 fields, 29 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| SRAM | 0x0000 | 9 | signature | Fixed text "MAKAIMURA"; if it does not match at power-on the game writes it and wipes all progress and records | tile codes (A=0x0B ... Z=0x24) | confirmed |
| SRAM | 0x0009 | 1 | practice active | 1 while a stage is being played from the LIBRARY practice mode; the real progress below is then restored on return | u8 flag | confirmed |
| SRAM | 0x000A | 2 | practice backup area | Area number held aside during LIBRARY practice (valid 0..17) | u16le | confirmed |
| SRAM | 0x000C | 1 | practice backup map | Map number held aside during LIBRARY practice (copied back to 0x000E) | u8 | confirmed |
| SRAM | 0x000D | 1 | practice backup section | Map section held aside during LIBRARY practice (copied back to 0x000F) | u8 | confirmed |
| SRAM | 0x000E | 1 | current map | Current stage map number (0x0A for the first stage at a new game; 0x14, 0x1F, 0x20, 0x28, 0x32 ... for later maps) | u8 | likely |
| SRAM | 0x000F | 1 | current section | Section within the current map (reset to 0 at each map start) | u8 | likely |
| SRAM | 0x0010 | 1 | option level | OPTION LEVEL: 0 EASY, 1 NORMAL (default), 2 HARD | u8 | confirmed |
| SRAM | 0x0011 | 1 | option players | OPTION PLAYER: lives at the start of a game (default 3); the game starts with this minus 1 in reserve | u8 | confirmed |
| SRAM | 0x0012 | 1 | option buttons | OPTION BUTTON CONFIG: 0 = jump A / shot B, 1 = swapped | u8 | confirmed |
| SRAM | 0x0013 | 1 | unknown | Cleared when the save is created; no reader found | u8 | guessed |
| SRAM | 0x0014 | 2 | checkpoint weapon | Weapon Arthur holds at the last checkpoint (0..7; 6 is the weapon needed for the true final area) | u16le (low byte used) | likely |
| SRAM | 0x0016 | 2 | checkpoint area | Area reached at the last checkpoint (0..17); CONTINUE restarts here | u16le | confirmed |
| SRAM | 0x0018 | 1 | score resume flag | 1 = set when an area starts, 0 = cleared when a life is lost; when 1 the checkpoint score is restored too | u8 flag | confirmed |
| SRAM | 0x0019 | 2 | checkpoint score | Score at the last checkpoint (capped at 9999 in the stored unit) | u16le | likely |
| SRAM | 0x001B | 1 | checkpoint lives | Lives in reserve at the last checkpoint (0..8) | u8 | confirmed |
| SRAM | 0x001C+7n | 1 | demon book seen | Monster book (LIBRARY): entry n has been met (n = 0..41; entry 0 = Zombie) | u8 flag | confirmed |
| SRAM | 0x001D+7n | 2 | demon book unknown | Monster book entry n: word with no writer found | u16le | guessed |
| SRAM | 0x001F+7n | 2 | demon book count a | Monster book entry n: counter (one of the two per-monster tallies; likely times defeated) | u16le, stops at 0xFFFF | likely |
| SRAM | 0x0021+7n | 2 | demon book count b | Monster book entry n: second counter | u16le, stops at 0xFFFF | guessed |
| SRAM | 0x0142 | 8 | unknown | Tail of the monster-book area cleared at creation (entries 42-43), never written otherwise | - | guessed |
| SRAM | 0x014A+3n | 1 | item book seen | Item book (LIBRARY): item n has been found (entry 0 = Lance, set at NEW GAME; up to 21 entries before 0x018D) | u8 flag | confirmed |
| SRAM | 0x014B+3n | 2 | item book count | Item book entry n: times picked up | u16le, stops at 0xFFFF | likely |
| SRAM | 0x018D | 2 | times hit | Times Arthur was hit (not shown in the LIBRARY) | u16le, stops at 0xFFFF | likely |
| SRAM | 0x018F | 2 | deaths | Arthur record: deaths (shibou kaisuu) | u16le | confirmed |
| SRAM | 0x0191 | 2 | jumps | Arthur record: jumps | u16le | confirmed |
| SRAM | 0x0193 | 2 | crouches | Arthur record: crouches | u16le | confirmed |
| SRAM | 0x0195 | 2 | ladder climbs | Arthur record: ladder climbs | u16le | likely |
| SRAM | 0x0197 | 2 | walks | Arthur record: times walked | u16le | confirmed |
| SRAM | 0x0199 | 2 | underwear count | Arthur record: times reduced to underwear (armour lost) | u16le | confirmed |
| SRAM | 0x019B | 3 | underwear time | Arthur record: total time in underwear (seconds, minutes, hours) | 3 x u8 (s,m,h) | confirmed |
| SRAM | 0x019E | 2 | baby count | Arthur record: times turned into a baby | u16le | likely |
| SRAM | 0x01A0 | 3 | baby time | Arthur record: time as a baby (s,m,h) | 3 x u8 | likely |
| SRAM | 0x01A3 | 2 | old man count | Arthur record: times turned into an old man | u16le | likely |
| SRAM | 0x01A5 | 3 | old man time | Arthur record: time as an old man (s,m,h) | 3 x u8 | likely |
| SRAM | 0x01A8 | 2 | woman count | Arthur record: times turned into a woman | u16le | likely |
| SRAM | 0x01AA | 3 | woman time | Arthur record: time as a woman (s,m,h), counted in place | 3 x u8 | likely |
| SRAM | 0x01AD | 50 | tips unlocked | TIPS book: one byte per tip, 1 = unlocked | 50 x u8 flags | likely |
| SRAM | 0x01DF | 3 | play time | System record: total play time (seconds, minutes, then hours in 0x01E1) | u8 s, u8 m | confirmed |
| SRAM | 0x01E1 | 2 | play time hours | System record: play time hours (shown capped at 99h59m) | u16le | likely |
| SRAM | 0x01E3 | 2 | new game count | System record: NEW GAME count; 0 means no game was ever started and CONTINUE acts as NEW GAME | u16le, stops at 0xFFFF | confirmed |
| SRAM | 0x01E5 | 2 | high score | System record: HI-SCORE (best score, capped at 9999 in the stored unit) | u16le | confirmed |
| SRAM | 0x01E7 | 2 | continue count | System record: CONTINUE count (menu CONTINUE and continue after game over) | u16le, stops at 0xFFFF | confirmed |
| SRAM | 0x01E9 | 16 | stage best times | System record: fastest clear time per stage, 8 entries of (minutes, seconds): STAGE1, STAGE2, STAGE3A, STAGE3B, STAGE4, STAGE5, then two more | 8 x (u8 min, u8 s) | likely |
| SRAM | 0x01F9 | 1 | tip counter a | Hidden counter; at 10 it unlocks a tip | u8 | likely |
| SRAM | 0x01FA | 1 | tip counter b | Hidden counter; at 100 it unlocks a tip (also marks item book entry 20) | u8 | likely |
| SRAM | 0x01FB | 7 | area counters | Per-area counters; when one reaches 10 a tip for that area unlocks | 7 x u8 | guessed |
| SRAM | 0x0202 | 1 | hits this area | Hits taken since the area started | u8 | likely |
| SRAM | 0x0203 | 1 | true final reached | 1 after the last boss is beaten holding weapon 6 (sent to the true final area) | u8 flag | likely |
| SRAM | 0x0204 | 1 | unknown | No writer found | - | guessed |
| SRAM | 0x0205 | 1 | unknown flag | Set to 1 at NEW GAME, cleared by an in-game event | u8 flag | guessed |
| SRAM | 0x0206 | 6 | unknown | No writer found | - | guessed |
| SRAM | 0x020C | 1 | game start counter | Count of game starts (NEW GAME + CONTINUE); at 250 a tip unlocks | u8 | confirmed |
| SRAM | 0x020D | 3 | old man timer | Running time as an old man (s,m,h), copied to 0x01A5 on return to title | 3 x u8 | likely |
| SRAM | 0x0210 | 1 | unknown | - | - | guessed |
| SRAM | 0x0211 | 3 | baby timer | Running time as a baby (s,m,h), copied to 0x01A0 | 3 x u8 | likely |
| SRAM | 0x0214 | 1 | unknown | - | - | guessed |
| SRAM | 0x0215 | 3 | underwear timer | Running time in underwear (s,m,h), copied to 0x019B | 3 x u8 | confirmed |
| SRAM | 0x0218 | 1 | unknown | - | - | guessed |
| SRAM | 0x0219 | 2 | play timer | Running play time (seconds, minutes), copied to 0x01DF | 2 x u8 | confirmed |
| SRAM | 0x021B | 2 | play timer hours | Running play time hours, copied to 0x01E1 | u16le | likely |
| SRAM | 0x021D | 3 | unknown | - | - | guessed |
| SRAM | 0x0220 | 1 | tip counter c | Hidden counter; at 10 it unlocks a tip | u8 | likely |
| SRAM | 0x0221 | 3 | unknown | - | - | guessed |
| SRAM | 0x0224 | 6 | tip counters d | Six hidden counters (one per kind of event); at 30 each unlocks a tip | 6 x u8 | likely |
| SRAM | 0x022A | 7 | tips pending bits | Tips earned during play, one bit each; turned into 0x01AD flags on return to title | bitflags | likely |
| SRAM | 0x0231 | 12 | owner name | Copy of the console owner's name from the WonderSwan's own settings memory | tile codes, 0 padded | confirmed |
| SRAM | 0x023D | 6 | owner profile | Copy of the console owner's birthday and profile from the WonderSwan's settings | bytes | likely |
| SRAM | 0x0243 | 1 | game clear state | Set when the last boss is beaten: 1 = sent to the start / true final area, 2 = sent back to area 15 | u8 | guessed |
| SRAM | 0x0244 | 1 | stage record mask | One bit per stage whose clear time is still to be recorded in this run; FF at NEW GAME | bitflags | likely |
| SRAM | 0x0245 | 64 | sprite text buffer | Work buffer: sprite list for on-screen text (count + 4-byte entries); not progress | u16 count + entries | likely |
| SRAM | 0x0285 | 0x7D7B | unused | Never written (zero in every state) | - | confirmed |
| IEEP | 0x0060 | 16 | console owner name | WonderSwan internal settings (owner name); the game only reads it | tile codes | confirmed |

## Saved fields (92)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-10008 | 9 | signature | code 4000:093b; diff boot->a test save | 1 |
| 0x10009 | 1 | practice_active | code d000:112a/d000:1153 | 1 |
| 0x1000a-1000b | 2 | practice_backup_area | code d000:112a, 4000:053f | 2 |
| 0x1000c | 1 | practice_backup_map | code d000:112a/1153 | 1 |
| 0x1000d | 1 | practice_backup_section | code d000:112a/1153 | 1 |
| 0x1000e | 1 | current_map | code 4000:05be, 4000:6be3..; diff test saves | 2 |
| 0x1000f | 1 | current_section | code 4000:6b90.. | 3 |
| 0x10010-10011 | 2 | option_level, option_players | diff test saves, test saves; code 4000:1279, 4000:07ab | 0 |
| 0x10012 | 1 | option_buttons | diff test saves; code 4000:06f6 | 0 |
| 0x10013 | 1 | sram_0013 | - | 0 |
| 0x10014-10015 | 2 | checkpoint_weapon | code 4000:e422, 4000:053f | 1 |
| 0x10016-10017 | 2 | checkpoint_area | code 4000:e422, d000:1194, 4000:053f, d000:11ba; verify a test save | 2 |
| 0x10018 | 1 | score_resume_flag | diff test saves; code 4000:6b78, 4000:83fe, 4000:8ca5, d000:11ba | 3 |
| 0x10019-1001a | 2 | checkpoint_score | code 4000:e422, d000:1194, d000:11ba | 2 |
| 0x1001b | 1 | checkpoint_lives | diff test saves; code 4000:e422, 4000:0653 | 3 |
| 0x1001c-1004b | 48 | demon_book (entries 0-6) | diff test saves; code d000:0407/0431/044c; screen a test save | 6 |
| 0x1004c | 1 | demon_book | layout from d000:0407 (n*7+0x1c) | 1 |
| 0x1004d-10061 | 21 | demon_book | layout | 4 |
| 0x10062 | 1 | demon_book | layout | 2 |
| 0x10063 | 1 | demon_book | layout | 2 |
| 0x10064 | 1 | demon_book | layout | 5 |
| 0x10065 | 1 | demon_book | layout | 2 |
| 0x10066-10149 | 228 | demon_book / unused tail | layout | 4 |
| 0x1014a | 1 | item_book | diff test saves; code d000:05a4; screen a test save | 6 |
| 0x1014b-1014c | 2 | item_book | code d000:054e | 4 |
| 0x1014d-1018c | 64 | item_book | code d000:054e | 4 |
| 0x1018d-1018e | 2 | times_hit | code 4000:84e2 | 2 |
| 0x1018f-10190 | 2 | deaths | screen a test save; diff test saves | 3 |
| 0x10191-10192 | 2 | jumps | screen a test save | 2 |
| 0x10193-10194 | 2 | crouches | screen a test save | 2 |
| 0x10195-10196 | 2 | ladder_climbs | screen a test save order | 2 |
| 0x10197-10198 | 2 | walks | screen a test save | 2 |
| 0x10199-1019a | 2 | underwear_count | screen a test save | 2 |
| 0x1019b | 1 | underwear_time_s | screen a test save; diff test saves | 2 |
| 0x1019c | 1 | underwear_time_m | screen a test save | 2 |
| 0x1019d | 1 | underwear_time_h | code d000:0fab | 2 |
| 0x1019e-1019f | 2 | baby_count | screen a test save order | 1 |
| 0x101a0 | 1 | baby_time_s | code d000:0fab | 2 |
| 0x101a1 | 1 | baby_time_m | code d000:0fab | 2 |
| 0x101a2 | 1 | baby_time_h | code d000:0fab | 2 |
| 0x101a3-101a4 | 2 | old_man_count | screen a test save order | 1 |
| 0x101a5 | 1 | old_man_time_s | code d000:0fab | 2 |
| 0x101a6 | 1 | old_man_time_m | code d000:0fab | 2 |
| 0x101a7 | 1 | old_man_time_h | code d000:0fab | 2 |
| 0x101a8-101a9 | 2 | woman_count | screen a test save order | 1 |
| 0x101aa | 1 | woman_time_s | code 4000:b0a4 | 1 |
| 0x101ab | 1 | woman_time_m | code 4000:b0a4 | 1 |
| 0x101ac | 1 | woman_time_h | code 4000:b0a4 | 1 |
| 0x101ad | 1 | tips_unlocked[0] | code d000:0fab, 4000:5283 | 3 |
| 0x101ae-101de | 49 | tips_unlocked[1..49] | code d000:0fab | 2 |
| 0x101df | 1 | play_time_s | screen a test save; diff test saves | 1 |
| 0x101e0 | 1 | play_time_m | screen a test save | 3 |
| 0x101e1-101e2 | 2 | play_time_h | code d000:0fab | 3 |
| 0x101e3-101e4 | 2 | new_game_count | screen a test save; diff test saves; code 4000:0f3f, 4000:0e7e | 3 |
| 0x101e5-101e6 | 2 | high_score | code 4000:e66b, d000:0fab; screen a test save | 3 |
| 0x101e7-101e8 | 2 | continue_count | screen a test save; diff test saves | 4 |
| 0x101e9 | 1 | stage_best_times[0].min | code 4000:40d9, 4000:b56f | 2 |
| 0x101ea | 1 | stage_best_times[0].sec | code 4000:40d9 | 2 |
| 0x101eb-101f8 | 14 | stage_best_times[1..7] | code 4000:40d9 items 7..13 | 0 |
| 0x101f9 | 1 | tip_counter_a | code 6000:c857 | 1 |
| 0x101fa | 1 | tip_counter_b | code 6000:c86f | 1 |
| 0x101fb-10201 | 7 | area_counters | code 4000:a06d pointer table | 1 |
| 0x10202 | 1 | hits_this_area | code 4000:84e2, 4000:6996 | 2 |
| 0x10203 | 1 | true_final_reached | code 4000:e2e9 | 1 |
| 0x10204 | 1 | sram_0204 | - | 0 |
| 0x10205 | 1 | unknown_flag_0205 | code 4000:05be, 4000:b7bf | 2 |
| 0x10206-1020b | 6 | sram_0206 | - | 0 |
| 0x1020c | 1 | game_start_counter | diff test saves; code 6000:cc0d | 1 |
| 0x1020d-10218 | 12 | form_timers (old man 020d, baby 0211, underwear 0215) | code 4000:b0a4, d000:0fab | 1 |
| 0x10219 | 1 | play_timer_s | code 4000:b0a4; diff test saves | 3 |
| 0x1021a | 1 | play_timer_m | code 4000:b0a4 | 2 |
| 0x1021b | 1 | play_timer_h | code 4000:b0a4 | 1 |
| 0x1021c-1021f | 4 | sram_021c | - | 0 |
| 0x10220 | 1 | tip_counter_c | code 6000:cc25 | 1 |
| 0x10221-10223 | 3 | sram_0221 | - | 0 |
| 0x10224 | 1 | tip_counters_d[0] | code 6000:c732 | 1 |
| 0x10225-10229 | 5 | tip_counters_d[1..5] / tips_pending_bits | code 6000:c732; 0x022A bits by 4000:a06d | 0 |
| 0x1022a | 1 | tips_pending_bits[0] | code d000:0fab | 3 |
| 0x1022b | 1 | tips_pending_bits[1] | code 4000:b680/b796 | 2 |
| 0x1022c | 1 | tips_pending_bits[2] | code 6000:c7cf | 0 |
| 0x1022d | 1 | tips_pending_bits[3] | code 6000:cc0d | 1 |
| 0x1022e | 1 | tips_pending_bits[4] | code 4000:b0a4 | 2 |
| 0x1022f | 1 | tips_pending_bits[5] | code 6000:c732 | 2 |
| 0x10230-1023c | 13 | tips_pending_bits[6] + owner_name | code 6000:c732, 4000:08f2; diff boot->a test save | 1 |
| 0x1023d-1023e | 2 | owner_profile | code 4000:08f2 | 2 |
| 0x1023f | 1 | owner_profile | code 4000:08f2 | 2 |
| 0x10240 | 1 | owner_profile | code 4000:08f2 | 2 |
| 0x10241-10244 | 4 | owner_profile / game_clear_state / stage_record_mask | code 4000:08f2, 4000:e2e9, 4000:05be | 4 |
| 0x10245-10246 | 2 | sprite_text_buffer.count | code d000:1279 | 1 |
| 0x10247-10248 | 2 | sprite_text_buffer | code d000:1279 | 1 |
| 0x10249-1024a | 2 | sprite_text_buffer | code d000:1279 | 1 |
| 0x1024b-10284 | 58 | sprite_text_buffer | code d000:1279 | 2 |

## Game code that changes saved values (96)

| Address | Name | Updates |
|---|---|---|
| - | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:0060 | write_v01e7 *(guessed)* | - |
| 4000:0490 | write_v01e7 *(guessed)* | - |
| 4000:053f | load_or_wipe_save | -, sram_000a |
| 4000:05be | new_game_init | -, sram_000e, sram_000f, sram_0014, sram_001b_work, sram_0064, sram_0065, sram_0205, sram_0241 |
| 4000:0653 | continue_init | -, sram_001b_work |
| 4000:075f | wipe_demon_book | sram_001c, sram_004c, sram_004d, sram_0062, sram_0063, sram_0064, sram_0065, sram_0066, sram_014a, sram_014b, sram_014d |
| 4000:078a | wipe_item_book | sram_014a, sram_014b, sram_014d, sram_018d |
| 4000:07ab | wipe_records | -, sram_000c_work, sram_001b_work, sram_01ad, sram_01ae |
| 4000:08f2 | copy_owner_info | sram_0062, sram_0063, sram_023d, sram_023f, sram_0240, sram_0241 |
| 4000:093b | check_signature | sram_0000 |
| 4000:0b7c | set_v1b74_const *(guessed)* | - |
| 4000:0e7e | menu_continue | -, sram_01e7 |
| 4000:0f09 | gameover_continue | sram_01e7 |
| 4000:0f3f | menu_new_game | sram_01e3 |
| 4000:1279 | option_level_draw | sram_001b, sram_001b_work |
| 4000:1535 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:1695 | add_sub_sram_000c_work *(guessed)* | -, sram_000c_work |
| 4000:1890 | copy_into_v1b74 *(guessed)* | - |
| 4000:19aa | write_sram_0230_etc *(guessed)* | sram_0230, sram_023d, sram_023f, sram_0240 |
| 4000:1d70 | load_v1b74_from_rom *(guessed)* | - |
| 4000:2027 | sub_from_v1e88 *(guessed)* | - |
| 4000:3efe | debug_fill_records | sram_018f, sram_0191, sram_0193, sram_0195, sram_0197, sram_0199, sram_019b, sram_019c, sram_019d, sram_019e, sram_01a0, sram_01a1, sram_01a2, sram_01a3, sram_01a5, sram_01a6, sram_01a7, sram_01a8, sram_01aa, sram_01ab,  |
| 4000:42fa | debug_fill_system | sram_01e0, sram_01e1, sram_01e3, sram_01e5, sram_01e7, sram_01e9, sram_01ea |
| 4000:4640 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:4748 | set_v0215_const *(guessed)* | - |
| 4000:486b | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| 4000:4c85 | sub_from_v0064 *(guessed)* | - |
| 4000:4f0c | write_sram_000c_work *(guessed)* | -, sram_000c_work |
| 4000:5283 | set_bits_sram_01ad_etc *(guessed)* | sram_01ad, sram_022a |
| 4000:6996 | set_sram_0202_const *(guessed)* | -, sram_0202 |
| 4000:6b78 | area_start | sram_0018 |
| 4000:6b90 | set_sram_000e_etc_const *(guessed)* | sram_000e, sram_000f |
| 4000:6e67 | add_to_v1e58 *(guessed)* | - |
| 4000:7f57 | count_crouch | sram_0193 |
| 4000:7f71 | count_ladder | sram_0195 |
| 4000:83fe | player_hit | sram_0018, sram_001b_work, sram_018f |
| 4000:84e2 | count_hit | sram_018d, sram_0199, sram_0202 |
| 4000:86e5 | count_walk | sram_0197 |
| 4000:8ca5 | player_death_b | sram_0018, sram_001b_work, sram_018f |
| 4000:a06d | count_jump | sram_0191, sram_01fb |
| 4000:b0a4 | tick_timers | -, sram_020d, sram_0219, sram_021a, sram_021b, sram_022e |
| 4000:b62e | write_sram_001b_work *(guessed)* | sram_001b_work |
| 4000:b680 | set_bits_sram_022b *(guessed)* | sram_022b |
| 4000:b796 | set_bits_sram_022b *(guessed)* | sram_022b |
| 4000:b7bf | set_sram_0205_const *(guessed)* | sram_0205 |
| 4000:deda | add_to_v1b74 *(guessed)* | - |
| 4000:e151 | add_to_v1b74 *(guessed)* | - |
| 4000:e2e9 | end_of_game_route | -, sram_0064, sram_0203 |
| 4000:e361 | stage_clear_record | - |
| 4000:e45b | update_sram_0019_etc *(guessed)* | -, sram_0019, sram_001b |
| 4000:e66b | update_high_score | sram_01e5 |
| 6000:bff3 | set_v1e90_const *(guessed)* | - |
| 6000:c732 | add_to_sram_0224_etc *(guessed)* | sram_0224, sram_022f |
| 6000:c857 | add_to_sram_01f9_etc *(guessed)* | sram_01f9, sram_022a |
| 6000:c86f | add_to_sram_01fa_etc *(guessed)* | sram_01fa, sram_022a |
| 6000:cc0d | count_game_start | sram_020c, sram_022d |
| 6000:cc25 | add_to_sram_0220_etc *(guessed)* | sram_0220, sram_022f |
| 9000:1194 | save_area | sram_0016 |
| 9000:11a8 | add_to_v1b74 *(guessed)* | - |
| 9000:11c8 | add_to_v1b74 *(guessed)* | - |
| 9000:11e8 | add_to_v1b74 *(guessed)* | - |
| 9000:1208 | add_to_v1b74 *(guessed)* | - |
| 9000:1228 | add_to_v1b74 *(guessed)* | - |
| 9000:1248 | add_to_v1b74 *(guessed)* | - |
| a000:0c94 | add_to_v1e5c *(guessed)* | - |
| a000:102e | add_score | -, sram_001b_work |
| a000:8370 | set_v1b74_const *(guessed)* | - |
| a000:87b2 | set_v1b74_const *(guessed)* | - |
| a000:958b | add_to_sram_001b_work *(guessed)* | sram_001b_work |
| d000:0189 | write_sram_000c_work *(guessed)* | -, sram_000c_work |
| d000:0235 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| d000:0407 | demon_book_mark | sram_001c |
| d000:0431 | demon_book_count_a | sram_001c |
| d000:054e | item_book_pickup | sram_014a, sram_014b |
| d000:05a4 | item_book_mark | sram_014a |
| d000:0fab | commit_records | sram_019b, sram_019c, sram_019d, sram_01a0, sram_01a1, sram_01a2, sram_01a5, sram_01a6, sram_01a7, sram_01df, sram_01e0, sram_01e1, sram_01e5 |
| d000:111d | set_sram_01ad_etc_const *(guessed)* | sram_01ad, sram_01ae |
| d000:112a | practice_enter | sram_0009, sram_000a, sram_000c, sram_000d, sram_000f |
| d000:1153 | practice_leave | - |
| d000:1194 | save_checkpoint_b | sram_0016, sram_0019, sram_001b |
| d000:11ba | load_checkpoint | -, sram_001b_work |
| d000:11f0 | write_v025a *(guessed)* | - |
| d000:1279 | build_text_sprites | sram_0245, sram_0247, sram_0249, sram_024b |
| e000:0df4 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:0ede | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:0fba | set_v0215_const *(guessed)* | - |
| e000:1150 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:143f | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:15f6 | set_sram_000c_work_const *(guessed)* | -, sram_000c_work |
| e000:1fd5 | write_sram_000c_work *(guessed)* | -, sram_000c_work |
| e000:20cf | write_v0064 *(guessed)* | - |
| 4000:e422 | save_checkpoint | - |
| 4000:06f6 | apply_button_config | - |
| 4000:40d9 | records_screen | - |
| d000:044c | demon_book_count_b | - |

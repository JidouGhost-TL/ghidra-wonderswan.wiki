# Shanghai Pocket: save map

Part of [Shanghai Pocket](Shanghai-Pocket#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (20 fields, 5 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x7e00 | work memory | The game's working memory (board, screens, sound). Rebuilt at every power-on; not part of the save. | - | confirmed |
| cartridge SRAM | 0x7e00 | 4 | signature | Save signature "MS" 01 03. If it does not match at power-on the whole 0x120-byte save block is reset to factory defaults. | bytes 4d 53 01 03 | confirmed |
| cartridge SRAM | 0x7e04 | 2 | Shanghai: BGM | SHANGHAI mode option BGM: 0 = ON, 1 = OFF (music starts only when 0). | u16le | confirmed |
| cartridge SRAM | 0x7e06 | 2 | Shanghai: unknown | Not shown on the option screen and not copied by the option loader; always 0. | u16le | guessed |
| cartridge SRAM | 0x7e08 | 2 | Shanghai: TIME | SHANGHAI mode option TIME: time limit in minutes (default 7 = 7:00). Values 5-10 are minutes; 11 is drawn differently (probably no limit). | u16le | confirmed (value 11 guessed) |
| cartridge SRAM | 0x7e0a | 2 | Shanghai: LEVEL | SHANGHAI mode option LEVEL: 1 = Normal (default), 2 = Hard (0 likely Easy). | u16le | confirmed |
| cartridge SRAM | 0x7e0c | 10 | Shanghai: ROW1-ROW5 tile design | SHANGHAI mode tile art per row of the tile set (ROW1..ROW5), one word each: 0 = standard mahjong faces, 1 = alternate faces (e.g. ROW1 becomes plain numbers). | 5 x u16le | confirmed (ROW1); likely (ROW2-5) |
| cartridge SRAM | 0x7e16 | 18 | CHALLENGE options | Option record for CHALLENGE mode, same layout as the SHANGHAI record at 0x7e04 (BGM, unknown, TIME, LEVEL, ROW1-5). Defaults BGM ON, TIME 7, LEVEL 2, rows 0. Its option screen shows BGM and rows only. | 9 x u16le | likely |
| cartridge SRAM | 0x7e28 | 18 | KONG KONG options | Option record for KONG KONG mode, same layout. Option screen shows BGM and rows only. | 9 x u16le | likely |
| cartridge SRAM | 0x7e3a | 18 | GOLD RUSH options | Option record for GOLD RUSH mode, same layout. Option screen shows BGM, LEVEL and rows. | 9 x u16le | likely |
| cartridge SRAM | 0x7e4c | 12 | Shanghai: cleared layouts | One byte per zodiac board layout of SHANGHAI mode (12 layouts): 1 = cleared. When all 12 are cleared the flags (and the SHANGHAI options) are reset to defaults. | 12 x u8 flag | likely (zodiac order guessed) |
| cartridge SRAM | 0x7e58 | 2 | CHALLENGE: current stage | Next CHALLENGE stage to play, counted from 0 (shown as stage number + 1); 20 means all 20 stages done. | u16le | likely |
| cartridge SRAM | 0x7e5a | 100 | CHALLENGE: stage times | Play time per CHALLENGE stage, 25 slots of 4 bytes (20 used). The rank screen sums them for the total play time that sets the rank. | 25 x u32le time count | likely (time unit not proven) |
| cartridge SRAM | 0x7ebe | 50 | CHALLENGE: undo counts | Number of undos per CHALLENGE stage, 25 slots (20 used); each undo adds one minute to the total time. | 25 x u16le | likely |
| cartridge SRAM | 0x7ef0 | 20 | KONG KONG: top 5 scores | KONG KONG high score table, 5 scores, highest first (defaults 10000, 9000, 8000, 7000, 6000). | 5 x u32le | likely |
| cartridge SRAM | 0x7f04 | 4 | KONG KONG: play counters | Two KONG KONG counters (+0 and +2), each raised by one at the end of a game depending on the result (probably wins and losses). | 2 x u16le | guessed (meaning) |
| cartridge SRAM | 0x7f08 | 20 | GOLD RUSH: top 5 scores | GOLD RUSH high score table, 5 scores, highest first (defaults 20000, 19000, 18000, 17000, 16000). | 5 x u32le | likely |
| cartridge SRAM | 0x7f1c | 4 | GOLD RUSH: play counters | Two GOLD RUSH counters, same as for KONG KONG. | 2 x u16le | guessed (meaning) |
| cartridge SRAM | 0x7f20 | 0xe0 | unknown | Not used: stays zero in every state seen. | - | confirmed (unused in tree) |
| built-in EEPROM | 0x00 | 0x80 | console owner data | Console owner profile only; the game does not write it. | - | confirmed |

## Saved fields (8)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x17e00 | 4 | save_signature | code 9000:828c; boot read trace a test save | 9000:828c |
| 0x17e04 | 0x48 | mode_options[4] | diffs test saves-a test save; code 8000:cccf | 8000:d180,9000:8059,9000:828c |
| 0x17e4c | 12 | shanghai_layout_cleared[12] | code 8000:67b5 | 8000:67b5,9000:80a5 |
| 0x17e58 | 2 | challenge_stage | code 8000:8304, 8000:900e | 8000:900e |
| 0x17e5a | 100 | challenge_time[25] | code 8000:74e8, 8000:8ef2, 8000:805c | 8000:805c (clear); add site not found |
| 0x17ebe | 50 | challenge_undos[25] | code 8000:79c8, 8000:805c | 8000:79c8,8000:7d4b area,8000:805c |
| 0x17ef0 | 0x18 | kongkong_scores | code 9000:67e4, 9000:69a0, 9000:685c | 9000:6a4f,9000:6905 |
| 0x17f08 | 0x18 | goldrush_scores | code 9000:67e4, 9000:69a0, 9000:685c | 9000:6a4f,9000:6928 |

## Game code that changes saved values (16)

| Address | Name | Updates |
|---|---|---|
| 9000:828c | save_check_or_format | save_signature,  whole block 7e00-7f1f |
| 9000:8059 | reset_mode_options | mode_options[n] |
| 9000:80a5 | reset_shanghai_progress | shanghai_layout_cleared,  mode_options[0] |
| 9000:8190 | layout_flags_are_default | - |
| 9000:81cf | challenge_is_default | - |
| 9000:820e | kongkong_scores_are_default | - |
| 9000:824d | goldrush_scores_are_default | - |
| 8000:cccf | option_screen_open | option_copy (0f82-0f90) |
| 8000:ce77 | option_screen_draw | - |
| 8000:d180 | option_screen_input | mode_options[game_mode] fields |
| 8000:7ff1 | start_music_if_bgm_on | - |
| 8000:67b5 | mark_layout_cleared | shanghai_layout_cleared[board_id] |
| 8000:805c | challenge_retry_clear | challenge_time[stage],  challenge_undos[stage] |
| 9000:685c - | ranking_count_result | score_table_work counters -> 7f04/7f06 or 7f1c/7f1e |
| 9000:69a0 - | ranking_insert_score | kongkong_scores / goldrush_scores |
| 9000:67e4 | ranking_load | score_table_work |

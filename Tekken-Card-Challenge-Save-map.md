# Tekken Card Challenge: save map

Part of [Tekken Card Challenge](Tekken-Card-Challenge#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (25 fields, 9 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| SRAM | 0x0000 | 0x100 | unused | Not used by the save; zero in every state | - | likely |
| SRAM | 0x0100 | 1 | battle rank setting | A value from 0 to 8, set to 4 when the save is created; moved up or down by one after battles of one game mode and shown on a menu. Exact meaning not confirmed | u8 (0-8) | guessed |
| SRAM | 0x0101 | 2 | reserved | Always zero; included in the header checksum | zero | confirmed |
| SRAM | 0x0103 | 1 | header check byte | Check byte for 0x100-0x102: sum of the 3 bytes plus 0x32, low 8 bits | sum8+0x32 | confirmed |
| SRAM | 0x0104 | 0x7c | unused | Not used; zero in every state | - | likely |
| SRAM | 0x0180 | 1 | current adventure character | Character the adventure was last started with, as character number x2 (JIN=0x00, XIAOYU=0x02); 0xFF = no adventure started yet (first-time three-character choice is shown) | u8 (index*2, FF=none) | confirmed |
| SRAM | 0x0181 | 3 | adventure cleared flags | One bit per character (bit n of byte 0x181+n/8): set when that character finishes the adventure; when all regular characters are set the two secret characters can be challenged | bitflags (21 bits) | likely |
| SRAM | 0x0184 | 1 | adventure byte 0 | First byte of the adventure block copied from work memory; meaning unknown (always zero) | u8 | guessed |
| SRAM | 0x0185 | 3 | characters available | One bit per character (bit n of byte 0x185+n/8): characters shown in the CHARACTER SELECT grid. Set for the starting character, for opponents met in the adventure, and for the two secret characters after their event | bitflags (21 bits) | confirmed |
| SRAM | 0x0188 | 21 | character join progress | One byte per character (0x188 + character index): progress from 0 to 100 toward that character joining; 100 = playable. The starting character is set to 100; beating certain opponents adds a fixed amount from a table chosen by the player character | u8 x21 (0-100) | likely |
| SRAM | 0x019D | 1 | adventure check byte | Check byte for 0x180-0x19C: sum of the 29 bytes plus 0x32, low 8 bits | sum8+0x32 | confirmed |
| SRAM | 0x019E | 0x62 | unused | Not used; zero in every state | - | likely |
| SRAM | 0x0200+n*0x22+0x00 | 1 | character record: stage number | Record n (n = character index 0-20, 21 records of 0x22 bytes, character number = 2n). Stage number minus 1; the adventure screen shows it as STAGE value+1 (STAGE 01 = 0) | u8 (stage-1) | likely |
| SRAM | 0x0200+n*0x22+0x00 | 1 | character record: stage number | Record n (n = character index 0-20, 21 records of 0x22 bytes, character number = 2n). Stage number minus 1; the adventure screen shows it as STAGE value+1 (STAGE 01 = 0) | u8 (stage-1) | likely |
| SRAM | 0x0200+n*0x22+0x02 | 4 | character record: battle card setting | Four card numbers used as the character's battle setting (new record: 1,2,3,4) | u8 x4 (card numbers) | likely |
| SRAM | 0x0200+n*0x22+0x06 | 15 | character record: card counts | How many of each of 15 card types the character owns (new record: 0,2,2,2,2,0,...); +1 per card won up to 15; a quarter of each count is lost when the stage time runs out (at least one each of cards 1-4 is kept); the last three types are special cards checked as owned/not owned | u8 x15 | likely |
| SRAM | 0x0200+n*0x22+0x15 | 2 | character record: 2-card combo | Card numbers of the 2-card combo (new record: 1,1) | u8 x2 | likely |
| SRAM | 0x0200+n*0x22+0x17 | 3 | character record: 3-card combo | Card numbers of the 3-card combo (new record: 1,1,1) | u8 x3 | likely |
| SRAM | 0x0200+n*0x22+0x1A | 4 | character record: 4-card combo | Card numbers of the 4-card combo (new record: 1,1,1,1) | u8 x4 | likely |
| SRAM | 0x0200+n*0x22+0x1E | 1 | character record: adventure flags | bit0 = adventure finished once with this character; bit1 = on the extra route (map areas 0x19-0x1D); bit2 = extra route earned, switched to bit1 at the next stage goal | bitflags | likely |
| SRAM | 0x0200+n*0x22+0x1F | 1 | character record: next map area | Map area where the character's next stage starts (0x00-0x1D; value/5 picks the map set). 0xFF = character never played. First set from a per-character start table, then +1 after each stage goal (wraps 0x18->0x00, extra route 0x19-0x1D) | u8 (FF=never played) | confirmed |
| SRAM | 0x0200+n*0x22+0x20 | 1 | character record: level | Character level minus 1 (shown as Lv value+1); +1 at each stage goal up to 0x62 (Lv 99) | u8 (level-1) | confirmed |
| SRAM | 0x0200+n*0x22+0x21 | 1 | character record: check byte | Check byte for the record's 0x21 data bytes: sum plus 0x32, low 8 bits (new record 0x4C, JIN after start 0x52) | sum8+0x32 | confirmed |
| SRAM | 0x04CA | 0x1B36 | unused | Rest of the 8 KB save memory; zero in every state | - | likely |
| built-in EEPROM | 0x0000 | 0x80 | not used by the game | The console's internal memory is identical in every state; the game does not save there | - | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x1000:0100 | 4 | sram_options_block | code f000:9aea,f000:9ce2,f000:9b60 | f000:9aea,f000:9ce2 |
| 0x1000:0180 | 0x1e | sram_adventure_block | code f000:7a06,f000:9c92,f000:9ad1,f000:9d00 | f000:7a06,f000:9c92,f000:9ad1,f000:84a1,f000:7cd6,f000:9d00 |
| 0x1000:0200 | 0x2ca | sram_char_records | code f000:9c30,f000:9a7d,f000:7a31,f000:9b22 | f000:9c30,f000:9a7d,f000:7a31,f000:9d00 |

## Game code that changes saved values (22)

| Address | Name | Updates |
|---|---|---|
| f000:9a70 | sram_sum8_check | - |
| f000:9a7d | sram_init_char_record | sram_char_records |
| f000:9ad1 | sram_init_adventure_block | sram_adventure_block |
| f000:9aea | sram_init_options_block | sram_options_block |
| f000:9b03 | sram_format_all | sram_char_records, sram_adventure_block, sram_options_block |
| f000:9b36 | sram_check_char_record | sram_char_records |
| f000:9b60 | sram_validate_all | sram_char_records, sram_adventure_block, sram_options_block |
| f000:9ba5 | load_char_record | cur_char_record, cur_char_flags, cur_char_map_area, cur_char_level |
| f000:9c77 | load_adventure_block | adv_saved_block |
| f000:9c30 | save_char_record | sram_char_records |
| f000:9bdf | advance_area_level | sram_char_records |
| f000:9c92 | save_adventure_block | sram_adventure_block |
| f000:7a06 | save_current_char | sram_adventure_block |
| f000:7a31 | first_play_start_area | sram_char_records |
| f000:7a64 | adventure_choose_char | adv_char_id |
| f000:84a1 | adventure_new_char | sram_adventure_block |
| f000:7cd6 | secret_pair_unlock | sram_adventure_block |
| f000:9ce2 | options_step | sram_options_block |
| f000:9d00 | sram_fill_all_unlocked | sram_adventure_block, sram_char_records |
| f000:25b3 | card_won | cur_card_counts |
| f000:85ec | time_out_card_loss | cur_card_counts |
| f000:4968 | join_progress_add | char_join_progress |

# Hanafuda Shiyouyo: save map

Part of [Hanafuda Shiyouyo](Hanafuda-Shiyouyo#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (35 fields, 15 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 16720 | work and scratch | Everything below the save area is the game's working memory (the game runs out of cartridge SRAM); none of it is read back at power-on before being rewritten | - | confirmed |
| cartridge SRAM | 0x4150 | 13 | koikoi signature | Koi-koi save present marker, the text ALREADYSAVED followed by a zero byte | ascii | confirmed |
| cartridge SRAM | 0x415d | 1 | koikoi match length | Match length setting (対戦方式): 0 = 半どん (6 months), 1 = 一年 (12 months), 2 = endless (months wrap, years counted) | u8 | confirmed |
| cartridge SRAM | 0x415e | 1 | koikoi moon viewing rule | Second settings line, 月見・花見 (moon/blossom viewing bonus; 0 = 3文 as shown on the settings screen) | u8 | likely |
| cartridge SRAM | 0x415f | 1 | koikoi dealer draw rule | Third settings line, 親けん (draw cards to decide the first dealer; 0 = あり) | u8 | likely |
| cartridge SRAM | 0x4160 | 2 | koikoi player order | One byte per player, 0 or 1, set as a swapped pair when the first dealer is decided | u8 x2 | likely |
| cartridge SRAM | 0x4162 | 1 | unknown | Not referenced by any found instruction; always 0 | u8 | guessed |
| cartridge SRAM | 0x4163 | 2 | koikoi player param | One byte per player chosen at match start (copied from the match setup); 00 01 in the first match, 00 04 in the second; meaning not identified (guess: computer opponent choice) | u8 x2 | guessed |
| cartridge SRAM | 0x4165 | 1 | unknown | Not referenced by any found instruction; always 0 | u8 | guessed |
| cartridge SRAM | 0x4166 | 4 | koikoi random seed | Random number generator state when the month ended; restored on continue so the next month is dealt from it | u32le | confirmed |
| cartridge SRAM | 0x416a | 16 | koikoi hands | Cards in the two players' hands at the end of the last month (8 slots each, card number 00-2f, ff = empty); left over, cleared when the next month is dealt | u8 x16 card ids | likely |
| cartridge SRAM | 0x417a | 1 | unknown | Byte after the hands; always 0 | u8 | guessed |
| cartridge SRAM | 0x417b | 1 | koikoi round flag | Per-month flag (0/1), cleared at month start | u8 | likely |
| cartridge SRAM | 0x417c | 96 | koikoi captured cards | Cards each player captured in the last month (two lists of 48, card ids, ff = empty); left over, cleared at month start | u8 x96 card ids | likely |
| cartridge SRAM | 0x41dc | 24 | koikoi month scores p1 | Points the player won in each month of the current match/year (12 entries) | s16le x12 | confirmed |
| cartridge SRAM | 0x41f4 | 24 | koikoi month scores p2 | Points the computer won in each month (12 entries) | s16le x12 | confirmed |
| cartridge SRAM | 0x420c | 2 | koikoi total p1 | Player's running total score, capped at 9999 | u16le | confirmed |
| cartridge SRAM | 0x420e | 2 | koikoi total p2 | Computer's running total score, capped at 9999 | u16le | confirmed |
| cartridge SRAM | 0x4210 | 1 | koikoi draw index | Draw pile position reached in the last month (0-48) | u8 | likely |
| cartridge SRAM | 0x4211 | 16 | koikoi table cards | Cards on the table at the end of the last month (16 slots, ff = empty); left over, cleared at month start | u8 x16 card ids | likely |
| cartridge SRAM | 0x4221 | 48 | koikoi draw pile | Shuffled order of the 48 cards for the last month; left over, cleared at month start | u8 x48 card ids | likely |
| cartridge SRAM | 0x4251 | 1 | koikoi dealer | Dealer (親) for the next month: 0 = player, 1 = computer | u8 | likely |
| cartridge SRAM | 0x4252 | 1 | koikoi last winner | Who took the last month: 0 = player, 1 = computer | u8 | likely |
| cartridge SRAM | 0x4253 | 1 | koikoi month | Number of months finished in the current match/year (the next month to play, 0-based) | u8 | confirmed |
| cartridge SRAM | 0x4254 | 2 | koikoi year | Year counter for endless play, starts at 1, +1 each 12 months, capped at 9999 | u16le | confirmed |
| cartridge SRAM | 0x4256 | 48 | koikoi card marks | 48 per-card bytes cleared to 0 at month start; meaning not identified | u8 x48 | guessed |
| cartridge SRAM | 0x4286 | 2 | koikoi round pair | Two bytes cleared at month start; meaning not identified | u8 x2 | guessed |
| cartridge SRAM | 0x4288 | 1 | koikoi end flag | Flag set during the month's scoring, cleared at month start | u8 | likely |
| cartridge SRAM | 0x4289 | 13 | hanaawase signature | Hana-awase save present marker, ALREADYSAVED and a zero byte | ascii | confirmed |
| cartridge SRAM | 0x4296 | 339 | hanaawase state | Hana-awase (3-player) match state, a copy of its working area at the month end; random seed at 0x429f (4 bytes, like koikoi); rest not mapped | bytes | guessed |
| cartridge SRAM | 0x43e9 | 1 | unknown | Byte between the two areas; unused by the save routines | u8 | guessed |
| cartridge SRAM | 0x43ea | 1 | koikoi checksum | Check byte for 0x4150-0x4288: sum of (byte XOR its index) over the 313 bytes, low 8 bits | u8 | confirmed |
| cartridge SRAM | 0x43eb | 1 | hanaawase checksum | Check byte for 0x4289-0x43e8, same method over 352 bytes | u8 | confirmed |
| cartridge SRAM | 0x43ec | 15380 | work and scratch | Working memory again (menu state, settings screen, session flags); not read before written at power-on | - | confirmed |
| built-in EEPROM | 0x0000 | 128 | internal eeprom | Console internal EEPROM: not used by this game | - | confirmed |

## Saved fields (7)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x14150-1415c | 13 | save_a_signature | code 8000:81e8 (ROM c000:4ace), check 8000:828b | 8000:81cf |
| 0x1415d-1415f | 3 | save_a_settings | copy of match setup 1004:198b-198d | 8000:81cf |
| 0x14166-14169 | 4 | save_a_rng_seed | code 8000:81fe from 0000:00ea | 8000:81cf |
| 0x1416a-14288 | 287 | save_a_match_body | copy of 1004:1998-1ab6 | 8000:81cf |
| 0x143ea | 1 | save_a_checksum | recomputed s25,s92,s100,s120 | 8000:81cf |
| 0x14289-143e8 | 352 | save_b_hanaawase | copy of 1004:2408 + signature + seed | 8000:822d |
| 0x143eb | 1 | save_b_checksum | code 8000:8284 | 8000:822d |

## Game code that changes saved values (18)

| Address | Name | Updates |
|---|---|---|
| 8000:81cf | save_koikoi_block | save_a_*, save_a_checksum |
| 8000:822d | save_hanaawase_block | save_b_*, save_b_checksum |
| 8000:81ab | save_checksum_xor_index | - |
| 8000:828b | save_koikoi_valid | - |
| 8000:82e0 | save_hanaawase_valid | - |
| 8000:8335 | load_koikoi_block | koikoi_match_state, session_flags |
| 8000:8376 | load_hanaawase_block | 1004:2408 work, session_flags |
| 8000:817b | clear_koikoi_block | save_a_* |
| 8000:8193 | clear_hanaawase_block | save_b_* |
| 8000:8164 | clear_session_flags | session_flags |
| 8000:90bf | rng_get_state | - |
| 8000:90ce | rng_set_state | rng_state |
| 8000:90e7 | rng_next | rng_state |
| b000:9754 | koikoi_month_end | koikoi_month, koikoi_dealer, koikoi_year, save (calls 8000:81cf unless no-save flag) |
| b000:21b8 | koikoi_match_init | month scores, totals, winner, year, dealer, month |
| b000:2224 | koikoi_month_init | hands, captured, table, draw pile, card marks; restores rng from save on continue |
| a000:9c61 | hanaawase_month_end_save_call | save_b |
| 8000:2ba1 | title_continue_menu | menu |

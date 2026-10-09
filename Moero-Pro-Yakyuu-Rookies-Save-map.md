# Moero!! Pro Yakyuu Rookies: save map

Part of [Moero!! Pro Yakyuu Rookies](Moero-Pro-Yakyuu-Rookies#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (33 fields, 19 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 3 | unknown | Work bytes outside the save slots; bytes 0000-0001 are cleared when a new season starts, 0002 never seen non-zero; not part of a save slot | u8 | guessed |
| cartridge SRAM | 0003 | 280 | live stats, your team | Season statistics of your team, kept and updated directly in the cartridge memory during play (35 records of 8 bytes, same layout as the saved copy below). This live copy is what the save slot copies; it is not itself a save | records | confirmed |
| cartridge SRAM | 011b | 280 | live stats, opponent | Season statistics of the opposing side, live copy (35 records of 8 bytes), updated during play | records | confirmed |
| cartridge SRAM | 0233 | 2 | slot 1 checksum | 16-bit sum of the 0x281 slot bytes that follow (0235-04b5). A slot counts as used only if this matches and is not zero | u16le | confirmed |
| cartridge SRAM | 0235 | 1 | team | Which professional team you manage (0 = Chunichi Dragons, shown as the letter D in the slot list) | u8 team index | likely |
| cartridge SRAM | 0236 | 1 | games played | Number of season games played; shown in the slot list as N戦 | u8 | confirmed |
| cartridge SRAM | 0237 | 1 | wins | Number of games won (shown after a game as N勝) | u8 | likely |
| cartridge SRAM | 0238 | 1 | unknown result counter | Counter reset together with games and wins at season start; never seen non-zero (perhaps draws) | u8 | guessed |
| cartridge SRAM | 0239 | 1 | schedule day | Position in the season calendar (day index, 1 after the 1 April game) | u8 | likely |
| cartridge SRAM | 023a | 1 | same-opponent flag | 1 if the next scheduled opponent is the same team as the last one (the series continues), 0 if not; when 0 the opponent pitchers are refreshed on load | u8 | likely |
| cartridge SRAM | 023b | 9 | batting order | Your team batting order: record number of the player in each of the 9 batting slots | u8 x9 | likely |
| cartridge SRAM | 0244 | 17 | rest of roster order | Order of the remaining players of your team (bench and pitchers) | u8 x17 | guessed |
| cartridge SRAM | 0255 | 9 | fielding positions | Fielding position of each batting slot using the usual scorebook numbers (1 pitcher, 2 catcher ... 9 right field) | u8 x9 | confirmed |
| cartridge SRAM | 025e | 280 | saved stats, your team | Copy of the live stats of your team: 35 records of 8 bytes, records 0-16 batters, 17-34 pitchers | records | confirmed |
| cartridge SRAM | 025e+8n (n<17) | 2 | batter: batting average | Batting average x1000, rounded down (hits x 1000 / at-bats) | u16le | confirmed |
| cartridge SRAM | 025e+8n+2 (n<17) | 2 | batter: at-bats | Times at bat | u16le | confirmed |
| cartridge SRAM | 025e+8n+4 (n<17) | 2 | batter: hits | Hits | u16le | confirmed |
| cartridge SRAM | 025e+8n+6 (n<17) | 2 | batter: unknown count | Small count, values 0-2 seen (perhaps home runs or runs batted in) | u16le | guessed |
| cartridge SRAM | 025e+8n (n>=17) | 2 | pitcher: earned run average | ERA x100, rounded down (earned runs x 2700 / outs); 9999 when no outs recorded | u16le | confirmed |
| cartridge SRAM | 025e+8n+2 (n>=17) | 2 | pitcher: outs recorded | Outs recorded (27 = nine innings) | u16le | confirmed |
| cartridge SRAM | 025e+8n+4 (n>=17) | 2 | pitcher: earned runs | Earned runs allowed | u16le | confirmed |
| cartridge SRAM | 025e+8n+6 (n>=17) | 2 | pitcher: unused | Always written as 0 | u16le | confirmed |
| cartridge SRAM | 0376 | 280 | saved stats, opponent | Copy of the live opponent statistics (same record layout) | records | confirmed |
| cartridge SRAM | 048e | 20 | your pitchers stamina | Condition/stamina value for each of your 10 pitchers | u16le x10 | likely |
| cartridge SRAM | 04a2 | 20 | opponent pitchers stamina | Condition/stamina value for each of the opponent 10 pitchers | u16le x10 | likely |
| cartridge SRAM | 04b6 | 381 | unused | Rest of the 0x400-byte slot; never written | - | confirmed |
| cartridge SRAM | 0633 | 643 | slot 2 | Second save slot, same layout as slot 1 at +0x400 | as slot 1 | confirmed |
| cartridge SRAM | 0a33 | 643 | slot 3 | Third save slot, same layout at +0x800 | as slot 1 | confirmed |
| cartridge SRAM | 0e33 | 35 | live lineup | Working copy of batting order, roster order and fielding positions (the source of slot bytes 023b-025d); rewritten during play | u8 x35 | confirmed |
| cartridge SRAM | 0e56 | 93 | unknown | Cleared when a new season starts (0e33-0eb2), never seen non-zero beyond 0e55 | - | guessed |
| cartridge SRAM | 0fde | 1 | match work byte | Changes during matches only; not part of a save slot and not read at the load screen | u8 | guessed |
| cartridge SRAM | 10c1 | 54 | match work area | Changes during matches only (10c1-10f6); not part of a save slot | - | guessed |
| built-in EEPROM | 0000 | 128 | not used by the game save | Not changed by saving (identical before and after the save) | - | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10233 | 0x283 | sram_slot1 | code b000:dddf writes, c000:7c40/b000:e1fa check, b000:de6f loads; diff test saves and test saves; recomputed sum16; boot reads a test save | b000:dddf |
| 0x10633 | 0x283 | sram_slot2 | code (slot base 0233+0x400*n at 4000:27ba); boot reads a test save (empty) | b000:dddf |
| 0x10a33 | 0x283 | sram_slot3 | same as slot 2 | b000:dddf |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| b000:dddf | save_slot_write | sram_slot1..3 (ES:SI = 0233 + slot*0x400) |
| b000:de6f | save_slot_load | RAM 022a, 0301, 0304, 0305, 05f1, 03e8, 0232+1a, 03ac\|03b5+9,  SRAM 0003+230 (as 2 x 0x118),  RAM 0408+14,  041c+14 |
| b000:e1fa | slot_checksum | AX |
| c000:7c40 | count_valid_slots | RAM 0172 |
| 4000:2731 | save_screen_input | RAM 0708 (cursor),  0709 (confirm),  0700 (mode) |
| b000:ddb1 | lineup_to_sram | sram_lineup (0e33+23) |
| b000:f19f | stats_batter_read | RAM 03f0-03f7 |
| b000:f1e7 | stats_batter_write | sram_stats_own/opp record |
| b000:f22f | stats_pitcher_read | RAM 03fd-0402 |
| b000:f272 | stats_pitcher_write | sram_stats record 0x11+0403 (+6 = 0) |
| b000:f373 | stats_word_read | AX |
| b000:f33c | new_season_clear | SRAM 0000-0001,  0003-0232,  0e33-0eb2; RAM 03e8=ff |
| b000:f3aa | pitcher_stamina_fill | RAM 0408+14 or 041c+14 (by 0430) |
| b000:f2bf (loop body; entry not traced) | same_opponent_check | RAM 03e8 |

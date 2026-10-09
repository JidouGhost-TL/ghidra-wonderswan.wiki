# Trump Collection 2: Bottom-Up Teki Sekai Isshuu no Tabi: save map

Part of [Trump Collection 2: Bottom-Up Teki Sekai Isshuu no Tabi](Trump-Collection-2-Bottom-Up-Teki-Sekai-Isshuu-no-Tabi#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (12 fields, 9 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| built-in EEPROM | 0x00 | 7 | slot age | Shared age table for the 7 save slots of this memory (slot 1 at 0x00 ... slot 7 at 0x06). 0 = most recently written slot; others count up to 6. If all 7 are 0 the game first sets them all to 6. A new save goes into the oldest slot (largest age) when no slot carries this game's key | u8 x7 | confirmed |
| built-in EEPROM | 0x07 | 1 | slot age pad | Eighth byte of the age table word block; written back as read (0 here), not used | u8 | confirmed |
| built-in EEPROM | 0x08 | 4 | unused | Never written by this game (slot records start at 0x0c) | - | confirmed |
| built-in EEPROM | 0x0c | 2 | slot1 key | Slot owner key 0x0017 (maker number). The game searches slots 1-7 for this key to find its save. The first Trump Collection uses the same key, so both games share one slot | u16le | confirmed |
| built-in EEPROM | 0x0e | 1 | game marker | Which game owns the record: 2 = this game (1 = the first Trump Collection). Load treats any other value as no save | u8 | confirmed |
| built-in EEPROM | 0x0f | 1 | rules | House rules from the OPTION screen. Bits 0-1: number of Jokers used (0, 1 or 2). Bit 2 set = Joker forced take off (なし). Bit 3 set = Joker alone cannot be played (NO). Bit 4 set = A-K wrap-around off (NO). Bit 5: toggled by a button on the option screen, purpose not identified. Bits 6-7 unused. New game value 0x1c | bitflags | confirmed |
| built-in EEPROM | 0x10 | 1 | country | Current country on the world tour, 0 = Japan; goes up by 1 every 6 levels, 10 = tour finished | u8 | likely |
| built-in EEPROM | 0x11 | 4 | exp | Experience points (EXP NOW on the command screen). New game 100. After each match it is replaced by the player's final match score (capped at 99999) | u32le | confirmed |
| built-in EEPROM | 0x15 | 1 | level | Level; picks the EXP target shown as NEXT (150 at level 0, then 200, 250, 310 ... up to 50000 at level 60); raised when EXP reaches the target | u8 | likely |
| built-in EEPROM | 0x16 | 2 | unused | Part of the 10-byte record but no code reads or writes it; always 0 | - | likely |
| built-in EEPROM | 0x18 | 72 | other slots | Slots 2-7 (12 bytes each: 2-byte key + 10 data bytes) for other games using the same save scheme; this game only reads their keys | - | confirmed |
| built-in EEPROM | 0x60 | 32 | owner profile | Console owner profile (name, birthday, etc.) kept by the system; this game only reads it | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x00c0-00c9 | 10 | save_record | code 8000:0435 (save copy), 8000:015e (load target) | 8000:015e/0ca0 (load), 8000:0435, 8000:0419, 8000:03bc |
| 0x00ca-00d3 | 10 | save_out_buffer | code 8000:043f-044b, 8000:0172 (dx=00ca) | 8000:0435 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| 8000:0e52 | ieep_read_word | - |
| 8000:0e7f | ieep_write_word | internal EEPROM word bx |
| 8000:0b70 | ieep_lib_dispatch | - |
| 8000:0cd6 | slot_find | - |
| 8000:0d01 | slot_age_touch | EEPROM 0x00-0x07 |
| 8000:0d98 | slot_pick_oldest | - |
| 8000:0e24 | slot_write | EEPROM slot cx (key word + 5 words) |
| 8000:0e01 | slot_read | buffer dx |
| 8000:0cb6 | slot_save | EEPROM slot + age table |
| 8000:0ca0 | slot_load | buffer dx; age table |
| 8000:0172 | game_save_call | EEPROM 0x0c-0x17 |
| 8000:015e | game_load_call | RAM 00c0-00c9 |
| 8000:0435 | save_game | RAM 00c0 (=2),  00ca-00d3; EEPROM |
| 8000:0465 | load_game | RAM 00c0-00c9 |
| 8000:0419 | new_game_init | RAM 00c1=0x1c,  00c2=0,  00c3=100,  00c5=0,  00c7=0 |
| 8000:03bc | power_on_defaults | RAM 00c1-00c7 (rules 0x3c,  country 10,  EXP 30000,  level 60) and other vars |
| 8000:2d4f | exp_to_match_score | RAM 0417-041a |
| 8000:2d68 | match_score_to_exp | RAM 00c3-00c6 |
| 8000:1ae3 | levelup_check | - |
| 8000:51a6 | levelup_apply | RAM 00c7 (via 8000:5113),  00c2 |
| 8000:5fe5 | rules_menu_change | RAM 00c1 |

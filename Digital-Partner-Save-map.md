# Digital Partner: save map

Part of [Digital Partner](Digital-Partner#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (56 fields, 10 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 16 | unknown | Unused; zero (cleared when a new game starts) | - | guessed |
| cartridge SRAM | 0x0010 | 16830 | character lists | Eleven lists, one per character (record order as at 0x6019), each 1530 bytes = 170 entries of 9 bytes; 0xFF = empty entry. Written straight to the cart memory, not covered by the check sum. All empty in the verified save | table (11 x 170 x 9 bytes) | likely |
| cartridge SRAM | 0x41ce | 7730 | unknown | Unused; zero | - | guessed |
| cartridge SRAM | 0x6000 | 16 | magic | Save marker: the text -DIGITALPARTNER- (also stored in the game program). If it is missing the game treats the cart as having no save | ascii | confirmed |
| cartridge SRAM | 0x6010 | 1 | player gender | Player choice made at the start: 0 or 1. The default comes from the console owner profile (1 when the owner is registered as female) and left/right flips it before confirming | u8 | likely |
| cartridge SRAM | 0x6011 | 8 | player name | Name entered at the start , padded with 0xFF | game character codes, FF padded | likely |
| cartridge SRAM | 0x6019 | 1 | char[0] flags | Status bits of the character: bit0 = belongs to the second group (set for records 7-11 from a fixed table, kept across days), bit1 = met/joined, bit2 = while set the game skips autosaving; 0xFF = no character (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | bitflags | likely |
| cartridge SRAM | 0x601a | 1 | char[0] character id | Which character this record is (fixed per record: 00,04,08,0C,10,14,18,1D,20,23,26) (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x601b | 1 | char[0] daily value a | Set to 5 at the start of each day, cleared to 0 when the character joins (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | guessed |
| cartridge SRAM | 0x601c | 1 | char[0] level points | Points that give a bonus of +1..+9 at 25/50/75/.../225; reset each day (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | guessed |
| cartridge SRAM | 0x601d | 1 | char[0] list count | Number of used entries (0-170) in this character's list at 0x0010; shown on the status screen (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x601e | 1 | char[0] album bits | Bit flags; three of them unlock entries in the album flags at 0x7810 (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | bitflags | likely |
| cartridge SRAM | 0x601f | 1 | char[0] daily value b | Reset to 0 each day; meaning not found (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | guessed |
| cartridge SRAM | 0x6020 | 1 | char[0] stat a | Value shown on the status screen; reset each day (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x6021 | 1 | char[0] stat b | Value shown on the status screen; reset each day (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x6022 | 1 | char[0] order | Order/slot number 0-10 from a fixed table; renumbered when a character joins; 0xFF = none (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x6023 | 1 | char[0] init 10 | Set to 10 at new game; meaning not found (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | guessed |
| cartridge SRAM | 0x6024 | 1 | char[0] daily value c | Reset to 0 each day; meaning not found (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | guessed |
| cartridge SRAM | 0x6025 | 1 | char[0] wait seconds | Seconds counter (0-59, wraps) advanced every second of play for characters in the second group that have not joined (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | confirmed |
| cartridge SRAM | 0x6026 | 1 | char[0] daily 10 | Set to 10 at the start of each day; meaning not found (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | guessed |
| cartridge SRAM | 0x6027 | 1 | char[0] with seconds a | Seconds counter (0-59) advanced while the character is with the player (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x6028 | 1 | char[0] with countdown | Counts down by 1 each second while the character is with the player (stops at 0) (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x6029 | 1 | char[0] with seconds b | Seconds counter (0-59) feeding the minutes at +0x11 (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u8 | likely |
| cartridge SRAM | 0x602a | 2 | char[0] with minutes | Minutes this character has spent with the player (stops at 65535); reset each day (record 1 of 11; records are 19 bytes at 0x6019 + 19*n) | u16le | likely |
| cartridge SRAM | 0x602c | 19 | char[1] | Character record 2 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x603f | 19 | char[2] | Character record 3 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x6052 | 19 | char[3] | Character record 4 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x6065 | 19 | char[4] | Character record 5 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x6078 | 19 | char[5] | Character record 6 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x608b | 19 | char[6] | Character record 7 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x609e | 19 | char[7] | Character record 8 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x60b1 | 19 | char[8] | Character record 9 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x60c4 | 19 | char[9] | Character record 10 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x60d7 | 19 | char[10] | Character record 11 of 11, same 19-byte layout as record 1 at 0x6019 | struct (19 bytes) | likely |
| cartridge SRAM | 0x60ea | 1 | clock flags | Day clock flags: bit0 = clock running, bit7 = the day has ended (on the next continue a new day starts at 8:00) | bitflags | confirmed |
| cartridge SRAM | 0x60eb | 1 | clock frames | Frames left in the current second (75 down to 0) | u8 | confirmed |
| cartridge SRAM | 0x60ec | 1 | clock seconds | Seconds left in the current minute (59 down to 0) | u8 | confirmed |
| cartridge SRAM | 0x60ed | 2 | clock minutes left | Minutes left in the day, starts at 480 and counts down; shown as the clock | u16le | confirmed |
| cartridge SRAM | 0x60ef | 2 | clock minutes played | Minutes played in the current day | u16le | confirmed |
| cartridge SRAM | 0x60f1 | 2 | event flags | One bit per event, set the first time it happens | bitflags u16le | likely |
| cartridge SRAM | 0x60f3 | 1 | counter a | Counter increased by the game and compared against 20 | u8 | guessed |
| cartridge SRAM | 0x60f4 | 1 | counter b | Counter compared against 10 | u8 | guessed |
| cartridge SRAM | 0x60f5 | 1 | option | A player setting: low 7 bits = 0-4 (default 2) changed with left/right, bit7 = an on/off switch | u8 + bit7 | likely |
| cartridge SRAM | 0x60f6 | 2 | partners with player | Record numbers (0-10) of the two characters currently with the player; 0xFF = empty slot | 2 x u8 | likely |
| cartridge SRAM | 0x60f8 | 22 | items | Up to 11 items: pairs of (item number, count 1-99), kept sorted by item number; FF FF = empty | 11 x (u8,u8) | likely |
| cartridge SRAM | 0x610e | 2 | unknown | Filled with FF at new game; no use found | - | guessed |
| cartridge SRAM | 0x6110 | 70 | name list | Ten names of up to 6 characters (7 bytes each, 0xFF ends a name); empty in the verified save | 10 x 7 bytes, game character codes | guessed |
| cartridge SRAM | 0x6156 | 2 | checksum | Check value: 16-bit sum of all bytes from 0x6000 to 0x6155 | u16le | confirmed |
| cartridge SRAM | 0x6158 | 680 | unknown | Zero; not part of the save | - | guessed |
| cartridge SRAM | 0x6400 | 268 | work sprites | Working memory the game uses for screen object tables while playing; not save data (changes on almost every step) | - | likely |
| cartridge SRAM | 0x650c | 57 | work random | Random number generator state (55 bytes + position word at 0x6544), reseeded at new game; not save data | - | confirmed |
| cartridge SRAM | 0x6545 | 4795 | work other | Further working memory (0x6546.., 0x7000-0x770f used while playing); zero in the verified save | - | guessed |
| cartridge SRAM | 0x7800 | 16 | magic2 | Second marker -DIGITALPARTNER-; written at power-on when missing, and not erased by starting a new game | ascii | confirmed |
| cartridge SRAM | 0x7810 | 72 | album flags | 72 one-byte unlock flags (1 = unlocked) that survive starting a new game; all 0 in the verified save | 72 x u8 | likely |
| cartridge SRAM | 0x7858 | 2 | unknown | Set to 0 together with the second marker; no other use found | u16le | guessed |
| cartridge SRAM | 0x785a | 1958 | unknown | Unused; zero | - | guessed |

## Saved fields (21)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0100-0245 | 326 | save_image | code 4000:0331-0346 (save), 4000:036d-037c (load) | 4000:0367 |
| 0x0100 | 1 | sv_gender | code 4000:203f/2046 (from owner profile), 4000:2339 (toggle) | 4000:2027,4000:230a |
| 0x0101-0108 | 8 | sv_name | code 4000:222c | 4000:221c |
| 0x0109-01d9 | 209 | sv_chars | code 4000:0d20 init, 4000:0d75 new day | 4000:0d20,4000:0d75,4000:0f80,4000:0ff8,4000:1060,4000:106c,4000:107c |
| 0x01da | 1 | sv_clock_flags | code 4000:010e,4000:1a87,4000:1ae7,4000:26cf | 4000:03c0,4000:1887,4000:26cf,4000:1a87,4000:1e65,4000:353b,4000:3735,4000:3fd4 |
| 0x01db | 1 | sv_clock_frames | code 4000:0115; diff | 4000:00df |
| 0x01dc | 1 | sv_clock_seconds | code 4000:0125; diff | 4000:00df |
| 0x01dd-01de | 2 | sv_minutes_left | code 4000:0137; diff 01e0->01df; screenshot 07:59 | 4000:00df,4000:03c5,4000:1877,4000:9733 |
| 0x01df-01e0 | 2 | sv_minutes_played | code 4000:013b; diff 0->1 | 4000:00df,4000:188c |
| 0x01e1-01e2 | 2 | sv_event_flags | code 4000:0fa0 | 4000:0f98 |
| 0x01e3 | 1 | sv_counter_a | code f000:7278 | f000:7278 |
| 0x01e4 | 1 | sv_counter_b | code 4000:6cc4, f000:7290 | 4000:6cc4 |
| 0x01e5 | 1 | sv_option | code 4000:1f55-1fa8 | 4000:03bb,4000:1f55 |
| 0x01e6-01e7 | 2 | sv_partners | code 4000:5226-5290, 4000:107c | 4000:03da,4000:1892,4000:5232,4000:9927 |
| 0x01e8-01fd | 22 | sv_items | code 4000:11e0,4000:121b,4000:122e | 4000:03b1,4000:11e0,4000:121b,4000:122e,4000:9e3d |
| 0x0200-0245 | 70 | sv_name_list | code 4000:8d9d, 4000:93b4 | 4000:03b9,4000:93b4 |
| 0xSRAM 0010-41cd | 16830 | char_lists | code 4000:a550, 4000:b23a/b260/b285 | 4000:a550,4000:b260,4000:b285 |
| 0xSRAM 7810-7857 | 72 | album_flags | code 4000:2e23, 4000:34d8, 4000:3362 | 4000:0421,4000:2e23,4000:3495 |
| 0x10000-101d9 | 474 | sram_0000 | superseded by char_lists | 2 |
| 0x101da-101e7 | 14 | sram_01da..sram_01e6 | code 4000:03a1-03a5 sets DS=ES=0 | - |
| 0x10d81 | 1 | sram_0d81 | code 4000:0294-02be; boot reads 4000:02c2 | - |

## Game code that changes saved values (29)

| Address | Name | Updates |
|---|---|---|
| 4000:031d | save_write | SRAM 6010-6155,  6156 |
| 4000:0367 | save_load | RAM 0100-0245 |
| 4000:02df | save_check | carry flag |
| 4000:0380 | new_game_format | SRAM 0000-77ff cleared,  magic 6000,  RAM 01da-0245 defaults; calls 0d20,  a550,  031d,  0290 |
| 4000:a550 | clear_char_lists | SRAM 0010-41cd = FF |
| 4000:0421 | format_marker2 | SRAM 7800-7859 when marker missing |
| 4000:0290 | rng_seed | SRAM 650c-6544 |
| 4000:0266 | rng_step | SRAM 650d-6543 |
| 4000:0d20 | init_char_records | RAM 0109-01d9 |
| 4000:0d75 | new_day_records | RAM 0109-01d9 daily fields |
| 4000:185e | continue_game | loads save; if day ended resets clock (01da-01e7) and saves |
| 4000:00df | vblank_clock | RAM 01db, 01dc, 01dd, 01df, 04e7, 0d81 |
| 4000:26c8 | day_end_save | RAM 01da=80,  save |
| 4000:2027 | new_game_gender_default | RAM 0100 |
| 4000:221c | store_player_name | RAM 0101-0108 |
| 4000:230a | gender_select_input | RAM 0100 (toggle) |
| 4000:0f98 | set_event_flag | RAM 01e1 |
| 4000:0fae | level_bonus | - |
| 4000:0ff8 | character_joins | record +0, +2, +9 |
| 4000:1060 | list_count_inc | record +4 |
| 4000:106c | list_count_dec | record +4 |
| 4000:107c | tick_character_timers | record +0c, +0e, +0f, +10, +11 |
| 4000:11e0 | item_add | RAM 01e8-01fd |
| 4000:121b | item_use | RAM 01e8-01fd |
| 4000:122e | item_sort | RAM 01e8-01fd |
| 4000:1f38 | option_menu | RAM 01e5 |
| 4000:3495 | album_from_records | SRAM 7810-7857 |
| 4000:b260 | char_list_write | SRAM 0010 + c*1530 + n*9 (9 bytes) |
| 4000:b23a | char_list_read | RAM [bp] |

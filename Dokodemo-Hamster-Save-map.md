# Dokodemo Hamster: save map

Part of [Dokodemo Hamster](Dokodemo-Hamster#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (37 fields, 19 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x000 | 0x320 | word table | Words the hamster knows: up to 80 records of 10 bytes (record n at 10*n). A new game fills the first 54 from a fixed list in the game; each word the player teaches is appended. Written straight into save memory when the word is learned, not by the save command | 10-byte records | confirmed |
| cartridge SRAM | 0x000+10n | 6 | word text | Record field: the word, up to 6 characters, unused positions 0xFE. Hiragana use the Unicode code minus 0x3040 (e.g. 0A 0A 15 0B = osaka, 21 45 06 0C 08 4A = chuugaeri) | 6 x u8 char code, FE pad | confirmed |
| cartridge SRAM | 0x006+10n | 2 | word meaning | Record field: what the word means to the game. Top 6 bits = meaning group, low 10 bits = meaning number (preset words e.g. 0x503F; taught words take the value chosen when teaching) | u16le (6+10 bits) | confirmed |
| cartridge SRAM | 0x008+10n | 2 | word pad | Record field: unused, always 0 | zero | confirmed |
| cartridge SRAM | 0x320 | 5 | save magic | Save present marker: bytes 2F 40 19 1F F7 copied from the game program. If it matches at the title screen the menu cursor starts on Continue (tsuzukikara); no other check is made | 5 x u8 constant | confirmed |
| cartridge SRAM | 0x325 | 1 | word count | Number of records in the word table (54 after a new game, at most 100). Written straight into save memory with the word table | u8 | confirmed |
| cartridge SRAM | 0x326 | 1 | unknown 0100 | unknown (0 in all saves seen) | u8 | guessed |
| cartridge SRAM | 0x327 | 1 | fullness | Hamster fullness (status screen gauge, hungry to full), 0-127; 45 at a new game; drops 2 per game minute | u8 | confirmed |
| cartridge SRAM | 0x328 | 1 | happiness | Hamster happiness (status screen gauge, unhappy to happy), 0-127; 64 at a new game; changes every 6 game hours depending on fullness, +3 when petted | u8 | confirmed |
| cartridge SRAM | 0x329 | 1 | unknown 0103 | unknown hamster value, 30 at a new game | u8 | guessed |
| cartridge SRAM | 0x32a | 2 | timers 0104 | two small counters that count down each game minute (0 in saves seen) | u8 x2 | guessed |
| cartridge SRAM | 0x32c | 4 | unknown 0106 | unknown (0 in all saves seen) | u8 x4 | guessed |
| cartridge SRAM | 0x330 | 1 | room dirt | How dirty the cage is: rises during play, cleaning (soji) lowers it; the status screen room picture is this value / 26 (5 pictures). 0 at a new game | u8 | confirmed |
| cartridge SRAM | 0x331 | 4 | tendencies | Four tendency scores raised by the player's actions; when one passes 127 all four are lowered together | u8 x4 | likely |
| cartridge SRAM | 0x335 | 1 | flags 010f | Flags: low 3 bits = which of the four tendency scores is highest (set on day 20); top 2 bits enable the illness check | bitflags | likely |
| cartridge SRAM | 0x336 | 5 | unknown 0110 | unknown (0 in all saves seen) | u8 x5 | guessed |
| cartridge SRAM | 0x33b | 2 | list count 0115 | a count (1 at a new game, 2 in saves seen) used as the length of a scrolling list | u16le | guessed |
| cartridge SRAM | 0x33d | 2 | clock | In-game time of day in sixteenths of a minute since midnight (0x5A00 = 24 hours); the clock shown as AM/PM hh:mm | u16le | confirmed |
| cartridge SRAM | 0x33f | 1 | day | Day number (1 at a new game, +1 each time the clock passes midnight); shown on the save and status screens | u8 | confirmed |
| cartridge SRAM | 0x340 | 1 | stress | Illness risk counter: goes up while unhappy, hungry or in a dirty cage and down otherwise; above 10 can trigger an illness event | u8 | likely |
| cartridge SRAM | 0x341 | 2 | event timer | countdown that triggers a timed event when it reaches 0 (0 in saves seen) | u16le | likely |
| cartridge SRAM | 0x343 | 6 | name 2 | Second name the player teaches (meaning group 0x15), shown in messages; likely the player's own name | 6 x u8 char code, FE pad | likely |
| cartridge SRAM | 0x349 | 6 | hamster name | Hamster's name (meaning group 0x16): shown on the status and save screens and copied into each letter | 6 x u8 char code, FE pad | confirmed |
| cartridge SRAM | 0x34f | 20 | tricks learned | One byte per trick: 1 or more = trick learned. The number of learned tricks is the trick count on the save screen | u8 x20 | confirmed |
| cartridge SRAM | 0x363 | 20 | trick progress | One byte per trick: training value, 30 at a new game, changed by actions from a game table | u8 x20 | likely |
| cartridge SRAM | 0x377 | 30 | unknown 0151 | unknown (one byte 08 at 0x378 in saves seen, rest 0) | u8 x30 | guessed |
| cartridge SRAM | 0x395 | 90 | mailbox | Letters from the hamster: 6 records of 15 bytes, newest first; a read letter is removed and later ones move up | 15-byte records | likely |
| cartridge SRAM | 0x395+15n | 2 | mail id | Record field: which letter text it is | u16le | likely |
| cartridge SRAM | 0x397+15n | 6 | mail name | Record field: hamster name copied when the letter arrived | 6 x u8 char code, FE pad | confirmed |
| cartridge SRAM | 0x39d+15n | 6 | mail pad | Record field: unused (0 in saves seen) | u8 x6 | guessed |
| cartridge SRAM | 0x3a3+15n | 1 | mail extra | Record field: value from a routine that reads the clock (perhaps the time the letter arrived) | u8 | guessed |
| cartridge SRAM | 0x3ef | 2 | mail total | Number of letters received so far; shown as Mail N on the save screen | u16le | confirmed |
| cartridge SRAM | 0x3f1 | 1 | mailbox count | Number of letters currently in the mailbox (at most 6) | u8 | likely |
| cartridge SRAM | 0x3f2 | 1 | mail pending | Number of letters waiting to be delivered (at most 8) | u8 | confirmed |
| cartridge SRAM | 0x3f3 | 14 | mail queue | Letters waiting to be delivered: 7 letter numbers, newest first; the 8th queue slot is not saved | u16le x7 | confirmed |
| cartridge SRAM | 0x401 | 2 | load overrun | Not written by the save, but the loader reads these 2 extra bytes into the 8th queue slot (they are 0) | zero | confirmed |
| cartridge SRAM | 0x403 | 0x7bfd | unused | unused, always 0 | zero | confirmed |

## Saved fields (9)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1031f | 800 | sram_0000 | - | 6 |
| 0x10320 | 1 | sram_0320 | - | 2 |
| 0x10321-10324 | 4 | sram_0321 | - | 1 |
| 0x10325 | 1 | sram_0325 | - | 4 |
| 0x10326-103ff | 218 | sram_0326 | - | 1 |
| 0x10320-10324 | 5 | save_marker | written from ROM 8000:7043 by 8000:7025 on save; compared by 8000:6feb at the title | 8000:7025 |
| 0x10325 | 1 | word_count | count of word table records; 0x36 at new game (8000:1c90), +1 per taught word (8000:4360) | 8000:1c68,8000:42de,8000:43c9 |
| 0x10326-10394 | 111 | save_block_a | block copy of RAM 0100-016e by 8000:1c97; loaded by 8000:1cc0 | 8000:1c97 |
| 0x10395-10400 | 108 | save_block_b | block copy of RAM 0299-0304 by 8000:1c97; loader 8000:1cc0 reads 110 bytes (to 0x402) | 8000:1c97 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| 8000:0bea | write_sram_0000_work *(guessed)* | sram_0000_work |
| 8000:0c5c | load_sram_0000_work_from_rom *(guessed)* | sram_0000_work |
| 8000:1c68 | set_sram_0000_etc_const *(guessed)* | sram_0000, sram_0320, sram_0321, sram_0325, sram_0326 |
| 8000:1f2e | load_sram_0000_work_from_rom *(guessed)* | -, sram_0000_work |
| 8000:42de | add_to_sram_0000_etc *(guessed)* | sram_0000, sram_0325 |
| 8000:43c9 | add_to_sram_0000_etc *(guessed)* | sram_0000, sram_0325 |
| 8000:67f3 | load_sram_0000_work_from_rom *(guessed)* | sram_0000_work |
| 8000:7025 | write_sram_0320 *(guessed)* | sram_0320 |
| 8000:1c97 | save_copy_blocks | save_block_a, save_block_b |
| 8000:7025 | save_write_marker | save_marker |
| 8000:6feb | save_check_marker | ram:0293 (has-save flag) |
| 8000:1cc0 | load_blocks | ram:0100-016e, ram:0299-0306 |
| 8000:1c68 | new_game_clear_save | word_table, save_marker, save blocks, word_count |
| 8000:43c9 | add_preset_word | word_table, word_count |
| 8000:42de | add_taught_word | word_table, word_count, name_2, hamster_name |
| 8000:036c | new_game_init_ram | fullness, happiness, room_dirt, day, trick_progress, mail counters |
| 8000:51de | clock_tick | clock_ticks, day, stress, event_timer |
| 8000:56cc | minute_update | fullness, happiness, room_dirt, stress, 0104, 0105 |
| 8000:09de | deliver_letter | mailbox, mailbox_count |
| 8000:417f | queue_letter | mail_queue, mail_pending |
| 8000:4423 | pop_letter | mail_queue, mail_pending |

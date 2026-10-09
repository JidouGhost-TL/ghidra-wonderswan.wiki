# Meitantei Conan: Yuugure no Oujo: save map

Part of [Meitantei Conan: Yuugure no Oujo](Meitantei-Conan-Yuugure-no-Oujo#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (40 fields, 17 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM (32 KiB, bank 0) | 0x0000 | 0x0E00 | unknown | not used: never written in any recorded state (zero from power-on); no game code found that addresses it | - | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x0E00 | 0x1180 | cast table | 32 character cards (0x8C bytes each) for the people who appear in the cases; copied verbatim from the cartridge's built-in table whenever the game resets its data, so the content is fixed text, not progress. Each card uses the same layout as the player's card below | 32 x 140-byte records | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x0E00+0x8C*n+0x00 | 2 | cast status | per-card status word: FFFF after a data reset, set to 0000 for all 32 cards when a case is started (cards may then be overwritten with registered friends' details) | u16le | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x0E00+0x8C*n+0x02 | 0x8A | cast fields | family name, given name, birthday, blood type, gender, phone number and five favourites, same offsets as the player card (+0x02..+0x8B) | glyph words, see player card rows | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2000 | 0x0B7C | profile slots | 21 profile cards (0x8C bytes each): slots 0-19 are friends' cards, slot 20 (0x2AF0) is the player's own card. Empty slots are all FF | 21 x 140-byte records | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2000+0x8C*n (n=0..19) | 0x8C | friend cards | friends' profile cards, same layout as the player card; all empty (FF) in the verified save | as player card | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x00 | 2 | own status | card state: FFFF = no card registered (the game then runs the first-time setup at power-on); FFFE = registered; 0000 after a case has been started. The high byte later holds which cast card (index+1) this profile was cast into | u16le | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x02 | 10 | own family name | family name, 5 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x0C | 10 | own given name | given name, 5 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x16 | 4 | own birth day | birthday day of month, two digit glyphs (tens, ones); a one-digit day is stored as (digit, FFFF) by the card writer, built-in cards pad with blank 0xAC first; FFFF FFFF = not entered | 2 x u16 digit glyphs | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x1A | 4 | own birth month | birthday month, same two-digit form; FFFF FFFF = not entered | 2 x u16 digit glyphs | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x1E | 2 | own blood type | blood type as one letter glyph (0xAD A, 0xAE B, 0xBB O; 0xE0 is used for AB on cast cards); FFFF = not entered | u16 glyph | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x20 | 2 | own gender | gender glyph: 0x00DD male, 0x00DE female; bit 15 (0x8000) is set on the player's own card (slot 20) and kept on cards that already had it | u16: low byte glyph, bit 15 own-card flag | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x22 | 26 | own phone | phone number, 13 characters (3-4-4 digits with dashes on cast cards); FFFF = not entered | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x3C | 16 | own fav food | favourite food, 8 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x4C | 16 | own fav celebrity | favourite celebrity, 8 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x5C | 16 | own fav colour | favourite colour, 8 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x6C | 16 | own fav sport | favourite sport, 8 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x2AF0+0x7C | 16 | own nickname | nickname, 8 characters | text glyph codes, one per word: 0x00-0x09 digits, 0x0A-0x59 hiragana, 0x5A-0xA9 katakana, 0xAC blank, 0xAD-0xC6 latin A-Z, 0x100+ kanji; 0xFFFF = unused position | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x2B7C | 0x3484 | unknown | not used: zero in every recorded state; no code reference found | - | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x6000 | 0x300 | suspend snapshot | quick-save copy of the game's work memory (RAM 0x0100-0x03FF: case state, flags, random seed, ...). Written when the player suspends inside a case; restored at power-on only if the marker at 0x63F0 is valid | raw RAM image | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x6300 | 0x70 | unknown | zero; cleared together with the snapshot area by the data reset (2000:4CA9 clears 0x6000-0x636F) | - | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x6370 | 0x3C | best records | 30 best-result words for timed/scored games (index = game number - 12); a new result (frame counter / 75, i.e. seconds) replaces the stored one only if it is higher; FFFF = no record | 30 x u16le | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x63AC | 4 | unknown | zero, no access found | - | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x63B0 | 1 | colour hw flag | 1 when the game is running on a WonderSwan Color, 0 on a mono WonderSwan; rewritten at every start-up (also byte 0 of the flag array below) | u8 0/1 | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x63B1 | 3 | story flags | event flags set by the scenario script (flag array 0x63B0 + n, value 0/1) | u8 0/1 each | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x63B4 | 10 | case files open | one byte per case file 1-10: bit 0 set = file is listed on the FILE selection screen (FILE1..FILE10) | u8 bit 0 | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x63BE | 2 | story flags 2 | further flag bytes of the same array, tested by case code | u8 | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x63C0 | 0x10 | unknown | zero, no access found | - | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x63D0 | 12 | case ranks | best detective rank per case: 0 = A ... 5 = F (5 = no rank yet); shown after the file name as the letter 0xAD+rank; only a better (lower) rank replaces the stored one | u8 each | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x63DC | 4 | unknown | zero, no access found | - | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x63E0 | 16 | signature | save signature ASCII 'WONDERSWANCONAN3'. If it does not match (or the own card at 0x2AF0 is empty) the game treats the memory as blank and runs the first-time setup | ASCII | confirmed |
| cartridge SRAM (32 KiB, bank 0) | 0x63F0 | 16 | suspend marker | copy of the same signature written after a suspend snapshot; valid = snapshot at 0x6000 is restored at power-on. Byte 0x63F0 is zeroed by the data reset to invalidate it | ASCII | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x6400 | 0x2A | grid 42 | 7 x 6 grid of one-byte entries edited with an on-screen cursor (FF = empty cell); likely the sticker / mark layout of the notebook screen | u8 x 42 | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x642A | 0x1D6 | unknown | FF (formatted), no access found | - | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x6600 | 0x1400 | calendar marks | 1024 calendar entries of 5 bytes: year (u16), month, day, mark number; first word FFFF = free entry | 5-byte records | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x7A00 | 0x440 | calendar memos | 32 memo entries of 34 bytes: year (u16), month, day, 30 bytes of memo text; FFFF = free entry | 34-byte records | likely |
| cartridge SRAM (32 KiB, bank 0) | 0x7E40 | 0x1BD | unknown | FF (formatted), no access found | - | guessed |
| cartridge SRAM (32 KiB, bank 0) | 0x7FFD | 3 | calendar month | calendar page last shown: year (u16, 2001 used when FFFF or 0) and month (u8) | u16le + u8 | likely |
| built-in EEPROM | internal EEPROM 0x000 | 0x800 | not used | the console's internal EEPROM is never changed by this game | - | confirmed |

## Saved fields (20)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x12000-12001 | 2 | sram_2000 | - (earlier round; = status word of friend slot 0, see profile_slots) | 5 |
| 0x12002-12aef | 2798 | sram_2002 | - (earlier round; = friend slots 0-19 body, refined below) | 1 |
| 0x12af0-12af1 | 2 | sram_2af0 | - (earlier round; = own_card_status below) | 0 |
| 0x12af2-12b7b | 138 | sram_2af2 | - (earlier round; = own card fields below) | 0 |
| 0x16400-17fff | 7168 | sram_6400 | - (earlier round; = notebook calendar area, refined below) | 1 |
| 0x10e00-11f7f | 4480 | sram_cast_table | diff test saves; identical to ROM 21D3D4; code 2000:345E | 2000:345E,2000:35E5,2000:35C2 |
| 0x12000-12a13 | 2580 | sram_friend_cards | code 2000:AB50/2000:AA7A/2000:A8B4; formatted 2000:C940 | 2000:AB50,2000:A8B4,2000:C940,2000:345E,2000:0CD9,2000:3411,2000:35BA |
| 0x12af0-12af1 | 2 | sram_own_card_status | diff test saves, test saves; boot read 2000:0494 | 2000:AB7E,2000:345E,2000:3411,2000:0CD9 |
| 0x12af2-12b7b | 138 | sram_own_card | diff test saves; code 2000:AB50 | 2000:AB50 |
| 0x16000-162ff | 768 | sram_suspend_snapshot | code 2000:43FA/2000:4414 | 2000:43FA |
| 0x16370-163ab | 60 | sram_best_records | code 2000:93B4; reset 2000:4CB3 | 2000:93B4,2000:4CB3 |
| 0x163b0 | 1 | sram_colour_hw_flag | diff test saves; code 2000:0117 | 2000:0117,2000:145D |
| 0x163b4-163bd | 10 | sram_case_files_open | diff test saves; code 2000:0AB1; boot read 2000:0A51 | 2000:0AB1,2000:145D,2000:3949 |
| 0x163d0-163db | 12 | sram_case_ranks | diff test saves; screen FILE1:F; code 2000:039E | 2000:039E,2000:3951 |
| 0x163e0-163ef | 16 | sram_signature | diff test saves; boot read 2000:43C8 | 2000:439A |
| 0x163f0-163ff | 16 | sram_suspend_marker | code 2000:4382/2000:43E2; boot read 2000:43F8 | 2000:4382,2000:346C |
| 0x16400-16429 | 42 | sram_grid_42 | code 2000:CE4F/2000:CEFC | 2000:CE4F,2000:CEFC,2000:C95C |
| 0x16600-179ff | 5120 | sram_calendar_marks | code 2000:D55F/2000:E6A2 | - (writer not located) |
| 0x17a00-17e3f | 1088 | sram_calendar_memos | code 2000:D5A9/2000:E49F | - (writer not located) |
| 0x17ffd-17fff | 3 | sram_calendar_page | code 2000:DA29/2000:DA6E | 2000:DA6E |

## Game code that changes saved values (26)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_2000_etc *(guessed)* | sram_2000, sram_2002, sram_6400 |
| ROM 0x20cac | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x23411 | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x2345e | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x2ab50 | set_sram_2000_const *(guessed)* | sram_2000 |
| ROM 0x2ab50 | store_profile_card | sram_own_card, sram_own_card_status, sram_friend_cards |
| ROM 0x2aa7a | load_profile_card | RAM 0x1920-0x1962,  0x389,  0x38A,  0x3A2 |
| ROM 0x2c940 | format_profile_and_notebook | sram_friend_cards, sram_own_card (FF),  sram 0x6400-0x7FFF (FF) |
| ROM 0x2345e | reset_cast_table | sram_cast_table,  sram status words of profile slots (non-FFFF -> FFFE),  sram 0x63F0 |
| ROM 0x2393f | new_data_setup | sram_case_files_open (0),  sram_case_ranks (05) |
| ROM 0x24c96 | first_time_init | sram 0x6000-0x636F (0),  sram_best_records (FFFF),  sram_signature |
| ROM 0x2439a | write_signature | sram_signature |
| ROM 0x243b2 | check_signature | - |
| ROM 0x20485 | boot_save_check | - (decides first-time setup) |
| ROM 0x243fa | write_suspend_snapshot | sram_suspend_snapshot,  sram_suspend_marker |
| ROM 0x24414 | restore_suspend_snapshot | RAM 0x0100-0x03FF |
| ROM 0x20aa6 | open_case_file_1 | sram_case_files_open[0] |
| ROM 0x20376 | update_case_rank | sram_case_ranks[case] |
| ROM 0x2010c | store_colour_flag | sram_colour_hw_flag |
| ROM 0x21445 | script_set_flag | sram 0x63B0+n |
| ROM 0x2938c | update_best_record | sram_best_records |
| ROM 0x20cc7 | case_start_reset_profiles | profile status words (assigned -> 0) |
| ROM 0x23411 | profiles_fffe_to_zero | profile status words FFFE -> 0 |
| ROM 0x23505 | rebuild_cast_card | sram_cast_table card (ROM copy,  then fields of a chosen registered profile; status 0),  profile status high byte |
| ROM 0x2da6e | store_calendar_page | sram_calendar_page |
| ROM 0x2ce22 | store_grid_cell | sram_grid_42 |

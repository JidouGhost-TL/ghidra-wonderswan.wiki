# Gekitou! Crush Gear Turbo: Gear Champion League: save map

Part of [Gekitou! Crush Gear Turbo: Gear Champion League](Gekitou-Crush-Gear-Turbo-Gear-Champion-League#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (24 fields, 10 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x10 | signature | Text CRASHGEARTURBO_0 identifying the game's save memory. Written at first power-on; if it does not match, the game rewrites it (and, if neither data copy checks out, wipes the rest of the save memory) | ascii | confirmed |
| cartridge SRAM | 0x0020 | 0xa9c | main copy | Main copy of the single game record: 0x8EA bytes of game memory copied verbatim, then unused space, then a 16-bit check value. The rows below describe it by offset in the save memory | struct | confirmed |
| cartridge SRAM | 0x0020 | 0xfe | event flags | Story/event flag bits: flag n is bit (0x80 >> (n mod 8)) of byte 0x20 + n/8. Flag 1 (0x40 at 0x20) means 'a game has been started'; the title menu only offers Load when it is set and the check value is right. Flags 0x313-0x31E are cleared at each new year (month 13 -> 1); a test save shows flag 0x11B set by the February story event and flag 0x314 set on the month change | bitflags (MSB first) | confirmed (extent past 0x90 guessed) |
| cartridge SRAM | 0x011e | 0x02 | unknown 011e | Unknown; zero in all saves seen | - | unknown |
| cartridge SRAM | 0x0120 | 0x01 | save kind | Kind of save: 0 = normal save from the club menu, 1 = the other save point (written by a second save routine); after loading, a value of 1 makes the game take the alternative resume path | u8 | likely |
| cartridge SRAM | 0x0121 | 0x02 | title mode | Title menu state at the time of saving (1 = new game in progress). Rewritten at every power-on, so the saved value has no effect | u16le | likely |
| cartridge SRAM | 0x0123 | 0x07 | unknown 0123 | Small counters, zero in saves seen; 0x127 and 0x129 are reset at month start together with 0x8D2/0x8D4 | u16le x? | guessed |
| cartridge SRAM | 0x012a | 0x24 | unknown table 012a | Six 6-byte entries (00 6e 00 01 44 14, ...) set when the game was started; meaning not identified (possibly opponent or tournament setup) | 6-byte records | guessed |
| cartridge SRAM | 0x014e | 0x14 | battle vars | Battle working values that happen to sit inside the saved block (which side is the player, arena limits as 8.8 fixed-point numbers 4/10/3/6). Not progress data | u8/u16le | likely |
| cartridge SRAM | 0x0162 | 0x4b0 | parts owned | Owned parts, six lists (one per part type) of 50 entries x 4 bytes, at 0x162, 0x22A, 0x2F2, 0x3BA, 0x482, 0x54A. Entry byte 0 = which of the five gears the part is fitted to (0 = spare), byte 1 = part number (type ranges 0x01-0x0F, 0x10-0x1F, 0x40-0x4F, 0x20-0x3F, 0x50-0x8F, 0x90-0xCF), bytes 2-3 unknown (zero). a test save holds the six starting parts, all on gear 1 | struct[6][50] of 4 bytes | likely |
| cartridge SRAM | 0x0612 | 0xc3 | gear builds | Five gear records of 0x27 bytes (0x612 + n*0x27). +0x00: 7 words (likely the gear's name in game font codes); +0x20: non-zero = gear in use; +0x21..+0x26: position (1-based) of the fitted part in each parts list. test save: only gear 1 is set up | struct[5] of 0x27 | likely (name guessed) |
| cartridge SRAM | 0x06d5 | 0x1a1 | gear status | Three records of 0x8B bytes (0x6D5, 0x760, 0x7EB): working state of the player's gear and the opponent's gear (selected by the side flag at 0x150), plus a third record. Filled with the gear's stats and part numbers; mostly battle working data | struct[3] of 0x8b | likely |
| cartridge SRAM | 0x0876 | 0x36 | rival list | Table at 0x876 with an entry count / mode word (0x878) and a fixed 5 (0x87A); two 16-bit masks at 0x8CA and 0x8CC hold one bit per entry (set/clear/test helpers). Zero in saves seen | u16le + bitmasks | guessed |
| cartridge SRAM | 0x08ce | 0x04 | money | Money in yen (shown at top right of the club screen; 5000 at the start) | u32le | confirmed |
| cartridge SRAM | 0x08d2 | 0x04 | month counters | Two words reset at the start of each month | u16le x2 | guessed |
| cartridge SRAM | 0x08d6 | 0x01 | month | Current month 1-12 (shown as N月 on the club screen); after 12 comes 1 and the yearly flags are cleared | u8 | confirmed |
| cartridge SRAM | 0x08d7 | 0x01 | stage | Season/stage number (3 in the saves seen; selects tables by value, value 1 together with month 12 ends the game segment) | u8 | guessed |
| cartridge SRAM | 0x08d8 | 0x32 | unknown 08d8 | Remaining saved memory, zero in saves seen (0x906 has one code reference) | - | unknown |
| cartridge SRAM | 0x090a | 0x1b0 | unused in copy | Not covered by the copy or the check; stays zero | - | confirmed |
| cartridge SRAM | 0x0aba | 0x02 | check main | Check value of the main copy: minus (sum of the 0x8EA bytes at 0x20 as plain bytes), 16 bits. Sum of the bytes plus this word is 0 mod 0x10000 | u16le | confirmed |
| cartridge SRAM | 0x0abc | 0xa9c | backup copy | Backup copy, same layout as the main copy (data 0xABC-0x13A5, check at 0x1556). On each save the old main copy is first copied here, so it holds the previous save. At power-on a bad main copy is restored from it (up to 4 tries), and a bad backup is refreshed from a good main copy | struct | confirmed |
| cartridge SRAM | 0x1558 | 0x6aa8 | unused tail | Not used; stays zero (cleared by the game when both copies are bad) | - | confirmed |
| built-in EEPROM | 0x000 | 0x800 | not used | The console's internal memory is not changed by this game | - | confirmed |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010-1001f | 0x10 | sram_signature | code a000:0a42/0a64; diff boot->a test save | a000:0a64 |
| 0x10020-10909 | 0x8ea | sram_main_record | code a000:0c00; diff test saves | a000:0c00,a000:0ada |
| 0x10aba | 2 | sram_main_check | code a000:0c27; recomputed test saves | a000:0c00,a000:0ada |
| 0x10abc-113a5 | 0x8ea | sram_backup_record | code a000:0b1e; diff a test save backup == a test save main | a000:0b1e |
| 0x11556 | 2 | sram_backup_check | code a000:0b56; recomputed a test save | a000:0b1e |

## Game code that changes saved values (12)

| Address | Name | Updates |
|---|---|---|
| a000:0c00 | save_game | sram_main_record, sram_main_check, sram_backup_record, sram_backup_check |
| a000:0c34 | load_game | RAM ce02-d6eb |
| a000:0b6a | record_check | - |
| a000:0b1e | backup_main | sram_backup_record, sram_backup_check |
| a000:0ada | restore_from_backup | sram_main_record, sram_main_check |
| a000:09d0 | validate_save_at_boot | cc52 (status) |
| a000:0ba4 | report_and_wipe_bad_save | SRAM 0x10-0x7fff (when unrecoverable) |
| a000:0bdc | save_present | - |
| 9000:1e40 | set_event_flag | event_flags |
| 9000:1e20 | init_event_flags | event_flags |
| 9000:6dc6 | advance_month | month, event_flags |
| 9000:372e | link_gears_to_parts | gear_builds +0x21..+0x26 |

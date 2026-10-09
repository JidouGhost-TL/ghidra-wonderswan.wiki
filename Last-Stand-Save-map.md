# Last Stand: save map

Part of [Last Stand](Last-Stand#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (31 fields, 17 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x2000 | work area | Live game state the game keeps in battery memory while playing; not read by the load list and not part of a save file | raw | confirmed |
| cartridge SRAM | 0x2000+n*0x1000 | 0x1000 | slot n | Save file n (n = 0..3, four files); the load and save lists show these four | block | confirmed |
| cartridge SRAM | slot+0x000 | 2 | year | Calendar year of the save (1200 in the verified save); 0 means the file is empty | u16le | confirmed |
| cartridge SRAM | slot+0x002 | 1 | month | Calendar month minus 1 (6 = July) | u8 | confirmed |
| cartridge SRAM | slot+0x003 | 1 | unknown 003 | Unknown byte stored with the month (1 in the verified save); cleared when the year rolls over | u8 | guessed |
| cartridge SRAM | slot+0x004 | 14 | player name | Player name: 6 full-width characters then FFFF end mark (default アレク, verified save ああああああ) | sjis x6 + FFFF | confirmed |
| cartridge SRAM | slot+0x012 | 14 | second name | Second character name: 6 full-width characters then FFFF (default and verified save: レイリー) | sjis x6 + FFFF | likely |
| cartridge SRAM | slot+0x020 | 1 | home kingdom | Player kingdom number, 1-based (1 = キャスルロワ); picks the kingdom name shown in the load list | u8 | confirmed |
| cartridge SRAM | slot+0x021 | 1 | unknown 021 | Unknown byte (0 in the verified save) | u8 | guessed |
| cartridge SRAM | slot+0x022 | 2 | unknown 022 | Unknown word (3) | u16le | guessed |
| cartridge SRAM | slot+0x024 | 2 | unknown 024 | Unknown word (1) | u16le | guessed |
| cartridge SRAM | slot+0x026 | 4 | unknown 026 | Unknown two words (0, 0) | u16le x2 | guessed |
| cartridge SRAM | slot+0x02a | 4 | unknown 02a | Unknown two words (0, 0); the first is cleared by routine 2000:d15a when a month starts | u16le x2 | guessed |
| cartridge SRAM | slot+0x02e | 2 | unknown 02e | Unknown word (1) | u16le | guessed |
| cartridge SRAM | slot+0x030 | 0x10 | unknown 030 | Unknown 8 words (1,0,0,0,3,0,0,0) | u16le x8 | guessed |
| cartridge SRAM | slot+0x040 | 0x780 | ally table | 30 character records of 64 bytes each (the player side); an all-zero record is an unused place; 4 used in the verified save (グラッド, シナン, レグザ, ああああ) | 30 x 64-byte record | confirmed |
| cartridge SRAM | record+0x00 | 4 | rec header | Record header: word (class or type number, guessed) then two bytes (unknown); first word 0 for monster records | u16le,u8,u8 | guessed |
| cartridge SRAM | record+0x04 | 0x10 | rec name | Character or monster name: 8 full-width characters | sjis x8 | confirmed |
| cartridge SRAM | record+0x14 | 0x2c | rec stats | Level, strength and other numbers of the character (the builder computes words at +0x20..+0x28 from ROM growth tables and puts a random byte at +0x1f) | u8/u16le | guessed |
| cartridge SRAM | slot+0x7c0 | 0x500 | monster table | 20 records of 64 bytes, same layout, for monsters on the player side (8 used in the verified save: コボルト, キラードッグ x7) | 20 x 64-byte record | likely |
| cartridge SRAM | slot+0xcc0 | 0x240 | unknown cc0 | Unknown 576 bytes; starts with a word and the player name again, then numbers (country or army data, guessed) | mixed | guessed |
| cartridge SRAM | slot+0xf00 | 0x80 | unknown f00 | Unknown 128 bytes (64 words); the record builder also writes one word per character here | u16le x64 | guessed |
| cartridge SRAM | slot+0xf80 | 2 | play hours | Play time hours (stops at 999) | u16le | confirmed |
| cartridge SRAM | slot+0xf82 | 2 | play minutes | Play time minutes (0-59) | u16le | confirmed |
| cartridge SRAM | slot+0xf84 | 2 | play frames | Play time frames within the current minute (0-4499, 75 per second) | u16le | confirmed |
| cartridge SRAM | slot+0xf86 | 2 | save count | Number of times this game has been saved (stops at 999) | u16le | confirmed |
| cartridge SRAM | slot+0xf88 | 0x74 | unused f88 | Not written by the save routine (stays 0) | zero | confirmed |
| cartridge SRAM | slot+0xffc | 2 | check salt | Random number mixed into the check word (from the game random generator at work 0x003a) | u16le | confirmed |
| cartridge SRAM | slot+0xffe | 2 | checksum | Check word: 16-bit sum of the 2047 little-endian words at slot+0x000..0xffd (salt included) plus 0x579d. A file whose sum fails is wiped to zero (Empty) at power-on | u16le | confirmed |
| cartridge SRAM | 0x6000 | 0x2000 | unused 6000 | Not used (always zero) | zero | confirmed |
| built-in EEPROM | 0x00 | 0x80 | not used | The game does not store anything in the console memory | - | confirmed |

## Saved fields (0)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|

## Game code that changes saved values (10)

| Address | Name | Updates |
|---|---|---|
| 2000:fc8f | save_game | SRAM slot at work 0064 (all of 0x000-0xf87,  0xffc,  0xffe); work 0136 |
| 2000:fafd | load_game | work area (inverse copy) |
| 2000:fe6a | check_slots_at_boot | bad slots wiped to 0 with new salt + check |
| 2000:fa58 | build_file_list | work 1bc0-1c0f |
| 2000:5bfe | draw_file_panel | screen |
| 2000:0a2d | random | work 003a |
| 2000:0593 | next_month | work 0088 (year),  008a (month) |
| 2000:0b2f | vblank_timer | work 0020,  0130-0134 |
| 2000:6099 | name_confirm | work 00d2-00df |
| 2000:f906 (part; start not traced) | new_character | work 0980+64n (name,  stats),  18c0+2n |

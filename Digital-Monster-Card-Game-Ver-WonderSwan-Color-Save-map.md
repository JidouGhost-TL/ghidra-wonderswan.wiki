# Digital Monster Card Game Ver. WonderSwan Color: save map

Part of [Digital Monster Card Game Ver. WonderSwan Color](Digital-Monster-Card-Game-Ver-WonderSwan-Color#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (37 fields, 7 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 2 | magic | Game ID word 0x1452 (bytes 52 14). If it is missing at power-on the game treats the chip as new, writes it and builds a fresh file | u16le | confirmed |
| cartridge EEPROM | 0x002 | 2 | unknown d130 | Unknown value, loaded at power-on and cleared when a new file is made; 0 in every save seen | u16le | guessed |
| cartridge EEPROM | 0x004 | 1 | unknown d133 | Unknown value, cleared for a new file; read by the routine that packs the profile (probably for the link-cable feature) | u8 | guessed |
| cartridge EEPROM | 0x005 | 1 | unknown d132 | Unknown value, cleared for a new file | u8 | guessed |
| cartridge EEPROM | 0x006 | 32 | card found flags | One bit per card number (bit 0 of the first byte = card 0); a bit is set the first time that card is obtained. Feeds the card gallery | bitflags (LSB first) | confirmed |
| cartridge EEPROM | 0x026 | 256 | card counts | How many copies of each card the player owns, one byte per card number (card 0 unused). Capped at 9 copies | u8 x256 | confirmed |
| cartridge EEPROM | 0x126 | 1 | deck1 unknown | First byte of deck slot 1; 0 in all saves seen | u8 | guessed |
| cartridge EEPROM | 0x127 | 1 | deck1 state | State of deck slot 1: 0 = empty; 2 = the deck chosen for Story Mode battles | u8 | likely |
| cartridge EEPROM | 0x128 | 20 | deck1 name | Deck name, up to 10 characters, each a 16-bit code in the game's own character table, zero-filled. a test save holds the 4 characters of ギルモン (Guilmon); the game shows it as ギルモンデック | u16le x10 (game charset) | likely |
| cartridge EEPROM | 0x13c | 30 | deck1 cards | The 30 cards in deck slot 1, as card numbers (same numbering as card_counts) | u8 x30 | confirmed |
| cartridge EEPROM | 0x15a | 364 | decks2 8 | Deck slots 2-8, same 52-byte layout as slot 1 (state, name, 30 cards); all empty in the saves seen | 7 x 52-byte record | likely |
| cartridge EEPROM | 0x2c6 | 1 | unknown d3f5 | Unknown single value, cleared for a new file | u8 | guessed |
| cartridge EEPROM | 0x2c7 | 1 | unused 2c7 | Unused (kept as read when the byte before it is written) | - | likely |
| cartridge EEPROM | 0x2c8 | 12 | list d3f6 | Six 16-bit entries, 0xFFFF = empty. The first two became 1 when the player confirmed the name entry screen; a story command copies all six into a working list | u16le x6 | guessed |
| cartridge EEPROM | 0x2d4 | 1 | story started | 0 = Story Mode not started (choosing it plays the first-time introduction); 1 = started (Story Mode continues and shows the profile screen) | u8 | confirmed |
| cartridge EEPROM | 0x2d5 | 1 | unknown d40b | Unknown value; read only by the profile packing routine | u8 | guessed |
| cartridge EEPROM | 0x2d6 | 2 | story resume point | Where the story resumes: saved from the current story script position plus 2 by a story command, and copied back into the position by another | u16le? | likely |
| cartridge EEPROM | 0x2d8 | 26 | wins per opponent | Wins against each opponent, one byte per opponent; the profile screen shows battles = wins + losses | u8 x26 | likely |
| cartridge EEPROM | 0x2f2 | 26 | losses per opponent | Losses against each opponent, one byte per opponent | u8 x26 | likely |
| cartridge EEPROM | 0x30c | 24 | opponent flags | One byte per opponent or story partner, 1 = available. Only the first is 1 in a test save | u8 x24 | guessed |
| cartridge EEPROM | 0x324 | 1 | story d45a | Story state byte, set at story start | u8 | guessed |
| cartridge EEPROM | 0x325 | 4 | story d45b | Four story state bytes set to ff ff fe fe when a story begins | u8 x4 | guessed |
| cartridge EEPROM | 0x329 | 2 | story position | Current story script position, changes at every save | u16le? | likely |
| cartridge EEPROM | 0x32b | 1 | story d461 | Story value used when drawing the profile screen | u8 | guessed |
| cartridge EEPROM | 0x32c | 8 | unknown d462 | Four 16-bit values cleared for a new file; read by the profile packing routine | u16le x4 | guessed |
| cartridge EEPROM | 0x334 | 1 | story d46a | Story value set at story start to (a looked-up number)+1; 1 in a test save | u8 | guessed |
| cartridge EEPROM | 0x335 | 3 | unknown 335 | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x338 | 1 | story mode d46e | Story step selector: 2 when a story starts fresh, 0 when continuing; decides what the save-and-battle choice does next | u8 | likely |
| cartridge EEPROM | 0x339 | 1 | unknown 339 | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x33a | 1 | battle setup d470 | Battle set-up value written by story commands before a battle | u8 | guessed |
| cartridge EEPROM | 0x33b | 1 | unknown 33b | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x33c | 1 | battle setup d472 | Battle set-up value written by story commands (3, 4, 6, 0) | u8 | guessed |
| cartridge EEPROM | 0x33d | 3 | unknown 33d | Unknown, 0 in all saves | - | guessed |
| cartridge EEPROM | 0x340 | 2 | end marker | Completion word 0x0710 (bytes 10 07). Cleared first and written last when a new file is built; if word 0 is right but this is wrong, the game shows a broken-data message instead of loading | u16le | confirmed |
| cartridge EEPROM | 0x342 | 1206 | unused | Not used by the main save (always zero) | - | likely |
| cartridge EEPROM | 0x7f8 | 8 | extra check words | Four words checked by a separate routine against 0x141, 0x237, non-zero and 0x37; one routine writes the first. Zero in all saves; purpose unknown | u16le x4 | guessed |
| built-in EEPROM | 0x000 | 2048 | not used | The game does not write to the console's own memory; it is identical before and after saving | - | confirmed |

## Saved fields (0)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|

## Game code that changes saved values (24)

| Address | Name | Updates |
|---|---|---|
| 5000:0359 | eeprom_write_enable | cart EEPROM control |
| 5000:03b5 | eeprom_read_word | DX |
| 5000:045b | eeprom_write_word | EEPROM word BX |
| 8000:edba | save_word_retry | EEPROM word BX |
| 8000:eddb | load_word_retry | DX |
| 8000:ed88 | save_card_flags | EEPROM 0x006-0x025 |
| 8000:ed56 | save_card_counts | EEPROM 0x026-0x125 |
| 8000:ed10 | save_deck_slot | EEPROM 0x126+0x34*n |
| 8000:ecca | load_deck_slot | deck_slots 0xD254+0x34*n |
| 8000:ec3d | save_deck_states | EEPROM word 0 of each deck slot |
| 8000:ec74 | save_d3f5 | EEPROM 0x2c6 |
| 8000:ec97 | save_story_block | EEPROM 0x2d4-0x33f |
| 8000:ec1a | save_story_started_hi | EEPROM 0x2d5 (high byte of word 0x16a) |
| 8000:edff | new_save_file | whole EEPROM: word 0x1a0=0,  words 1-0x3ff=0,  RAM defaults,  211 starter cards,  all blocks,  word 0x1a0=0x0710 |
| 8000:f21e | add_card_copy | card_counts[n] (+1,  max 9) |
| 8000:f2b6 | set_card_found | card_found_flags bit n |
| 8000:81e4 | story_give_card | card_counts,  card_found_flags,  then saves both,  d472=6 |
| 8000:f357 | unlock_all | card_counts=6,  flags all set,  opponent_flags=1 |
| 8000:7e50 | story_begin | 0xD46E, 0xD45A-0xD45F, 0xD46A |
| 8000:9f08 | save_and_battle | EEPROM story block |
| c000:1c32 | load_save | RAM 0xD130-0xD475 |
| c000:1e0a | load_save_alt | same as c000:1c32 |
| 9000:1b97 | check_extra_words | AL (1 ok,  0 bad,  0xff partial) |
| 9000:1b40 | write_extra_word | EEPROM word 0x3fc |

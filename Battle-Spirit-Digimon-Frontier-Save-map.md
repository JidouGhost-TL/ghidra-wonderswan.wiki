# Battle Spirit: Digimon Frontier: save map

Part of [Battle Spirit: Digimon Frontier](Battle-Spirit-Digimon-Frontier#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (24 fields, 11 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x000 | 120 | work area low | Working memory the game keeps in the cartridge RAM (menu state, current option values, battle bookkeeping). It is rewritten during play and is not read back when the console is switched on, so it is not part of the save | mixed | confirmed |
| cartridge SRAM | 0x05d | 1 | work difficulty | Working copy of the difficulty setting (copied from the saved value at power-on, copied back into the save when OPTION is left) | u8 | confirmed |
| cartridge SRAM | 0x05e | 2 | work match time | Working copy of the match time setting (same handling as above) | u16le | confirmed |
| cartridge SRAM | 0x066 | 1 | work unlock flags | Working copy of the unlock flags saved at 0x146 | u8 | likely |
| cartridge SRAM | 0x067 | 1 | work flags 8a | Working copy of the flags saved at 0x08A | u8 | likely |
| cartridge SRAM | 0x06a | 2 | work cleared mask | Working copy of the per-character mask saved at 0x088 | u16le | likely |
| cartridge SRAM | 0x078 | 16 | magic | Game ID text "DIMPS Ver0.72" padded with spaces. At power-on the first 8 bytes are compared with the copy in the cartridge program; on a mismatch the whole save is reset to defaults and written back | ASCII | confirmed |
| cartridge SRAM | 0x088 | 2 | cleared mask | Bit mask with one bit per player character (bit = the selected character's number); a bit is set when that character finishes the one-player mode. Two or more bits set, or all six set with a high enough score, unlock extras (flags at 0x146). Only the low 8 bits are kept | u16le bitflags | likely |
| cartridge SRAM | 0x08a | 2 | flags 8a | Small flag set (3 bits kept); used as a mask when unlock flags are set (an unlock bit is only added if the matching bit here is clear). Exact meaning unknown | u16le bitflags | guessed |
| cartridge SRAM | 0x08c+8n | 1 | rank n flag | Ranking table entry n (n = 0..9), byte 0: a flag, only bit 0 kept | u8 | likely |
| cartridge SRAM | 0x08d+8n | 1 | rank n kind | Ranking entry byte 1: a number 0..7 (out-of-range values become 0); probably which character was used | u8 | likely |
| cartridge SRAM | 0x08e+8n | 4 | rank n name | Ranking entry name: 3 letters (A-Z and symbols, 0x20-0x5F) and a zero byte; an invalid name is replaced with "DMP". Defaults KEN, RYO, LEE, then DMP for the other seven | ASCII | confirmed |
| cartridge SRAM | 0x092+8n | 2 | rank n score | Ranking entry score, 0..9999 (larger values are cut to 9999, negative ones become 200). The table is kept sorted, highest score first. Defaults 500, 400, 300, then 3 | u16le | confirmed |
| cartridge SRAM | 0x0dc | 2 | extra graphics level | Value 0..31; when not zero the option screen and another menu screen use alternative graphics (value-1, at most 4, picks an animation). Who sets it was not found | u16le | guessed |
| cartridge SRAM | 0x0de | 72 | unknown de | Unknown; zero in every save and no code using it was found | - | guessed |
| cartridge SRAM | 0x126 | 4 | link data | Two 16-bit values copied from an on-screen object when a countdown runs out, then saved at once (likely from the connection feature). Cleared if byte 0x129 is not zero when saving | 2 x u16le | guessed |
| cartridge SRAM | 0x12a | 22 | level counters | Eleven counters, each 0..9 (values above 9 are cut to 9). After a two-player battle a win adds one at a chosen level (carrying into the next counter at 10) and a loss removes one from the highest level held; the highest non-empty counter chooses an emblem drawn on the title screen | 11 x u16le | likely |
| cartridge SRAM | 0x140 | 2 | wins | Win counter shown on the title screen as "000 WIN(S)", 0..999 | u16le | confirmed |
| cartridge SRAM | 0x142 | 2 | match time | Option しあいじかん (match time): 0 = 90, 1 = 120 (default), 2 = 180 | u16le | confirmed |
| cartridge SRAM | 0x144 | 1 | difficulty | Option むずかしさ (difficulty): 1 = ふつう (normal, default), 2 = むずかしい (hard); 0 is the lowest setting (probably easy) | u8 | confirmed |
| cartridge SRAM | 0x145 | 1 | unknown 145 | Unknown; always zero | u8 | guessed |
| cartridge SRAM | 0x146 | 2 | unlock flags | Unlock flags (low byte used): bit 0 set once two characters have cleared the one-player mode (or by another event), bits 1 and 2 set when all six are cleared with a score of 800 or more, depending on the character | u16le bitflags | likely |
| cartridge SRAM | 0x148 | 32440 | work area high | Working memory for battles and menus (not part of the save; never read at power-on) | mixed | confirmed |
| built-in EEPROM | 0x000 | 2048 | console profile | Not used by this game (unchanged from power-on in every state) | - | confirmed |

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0f930 | 208 | save_block | code 4000:fc73 (REP MOVSB 0xD0 bytes, ES/DS 0C00:3930) | 4000:fc73(load),4000:f97b(defaults),4000:fb1d(sanitize),4000:fd53(sort) |

## Game code that changes saved values (12)

| Address | Name | Updates |
|---|---|---|
| 4000:fc73 | save_block_io | SRAM 0x078-0x147 (save) or RAM 0xF930-0xF9FF (load) |
| 4000:fb1d | sanitize_save_block | RAM 0xF930 block fields |
| 4000:fd53 | sort_ranking | RAM 0xF944 ranking |
| 4000:f97b | load_or_reset_save | RAM 0xF930 block,  SRAM 0x078 |
| 8000:0134 | power_on_init | work SRAM 0x04a-0x070,  work option copies |
| 7000:2058 | option_screen_input | work SRAM option copies,  RAM 0x0114/0x0116 |
| 7000:21cd | option_screen_exit | work SRAM 0x05e/0x05d,  save |
| 6000:aea7 | record_character_clear | work SRAM 0x06a,  save |
| 6000:aefe | update_unlocks | work SRAM 0x066 |
| 7000:adec | link_battle_result | RAM 0xF9E2 counters,  save |
| 6000:e786 | store_link_data | RAM 0xF9DE/0xF9E0,  save |
| 7000:6125 | title_screen_stats | - |

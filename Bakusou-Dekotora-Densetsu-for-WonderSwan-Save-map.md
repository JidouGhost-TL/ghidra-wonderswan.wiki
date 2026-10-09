# Bakusou Dekotora Densetsu for WonderSwan: save map

Part of [Bakusou Dekotora Densetsu for WonderSwan](Bakusou-Dekotora-Densetsu-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (33 fields, 9 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 8 | signature | Save signature, the letters DECOTORA. The loader rejects the save ("no save data") if any letter differs | ascii | confirmed |
| cartridge SRAM | 0008 | 1 | unknown 0008 | Value set from a game routine before each run (5 in the verified save); meaning not identified | u8 | guessed |
| cartridge SRAM | 0009 | 1 | cargo condition (probable) | Set to 5 when a delivery run starts and lowered by one at random moments while driving; 5 after a run with no cargo damage | u8 | likely |
| cartridge SRAM | 000a | 1 | current town | Town the player is in now (0 = Tokyo, 1 = Shizuoka); printed in the hub greeting | u8 index | confirmed |
| cartridge SRAM | 000b | 1 | destination town | Final destination town of the current delivery | u8 index | confirmed |
| cartridge SRAM | 000c | 1 | route length | Number of legs of the current delivery route | u8 | likely |
| cartridge SRAM | 000d | 1 | origin town | Town where the current delivery started | u8 index | likely |
| cartridge SRAM | 000e | 1 | cargo kind of job | Cargo kind of the current delivery | u8 | likely |
| cartridge SRAM | 000f | 1 | route leg | Index of the leg of the route being driven | u8 | likely |
| cartridge SRAM | 0010 | 21 | unknown 0010 | Zero in every save made so far | - | guessed |
| cartridge SRAM | 0025 | 1 | rival index (probable) | Selects an entry in a per-rival table used for the driving stage; cleared after a run | u8 | guessed |
| cartridge SRAM | 0026 | 34 | item flags | Bit flags, one bit per item (bit n of the block = item n, low bit first). New game sets a starting set (21 bits in every save so far); shop purchases and won races set more bits | bitflags | likely |
| cartridge SRAM | 0048 | 4 | money (BP) | Money, shown as BP on screen | packed BCD, low byte first (8 digits) | confirmed |
| cartridge SRAM | 004c | 2 | unknown 004c | Zero in every save made so far | - | guessed |
| cartridge SRAM | 004e | 2 | unknown 004e | A 16-bit value computed when a route is set up; zero in every save so far | u16le | guessed |
| cartridge SRAM | 0050 | 4 | player name | Player name, 4 characters in the game's own character codes (0x42 = a hiragana A, 0xa2 = katakana A) | game charset | confirmed |
| cartridge SRAM | 0054 | 8 | truck name | Truck name, 8 characters in the game's own character codes | game charset | confirmed |
| cartridge SRAM | 005c | 1 | unknown 005c | Set to 1 when a run ends, 0x18 in the verified save | u8 | guessed |
| cartridge SRAM | 005d | 1 | auto-save setting | Auto-save switch from the daily report menu: 0 = ON, 1 = OFF | u8 bool (bit 0) | confirmed |
| cartridge SRAM | 005e | 16 | unknown 005e | Zero in every save; the game clears this block at a fixed point of each job | - | guessed |
| cartridge SRAM | 006e | 1 | loaded cargo | Cargo currently loaded on the truck; 0 = none | u8 | likely |
| cartridge SRAM | 006f | 1 | unknown 006f | Zero in every save made so far | - | guessed |
| cartridge SRAM | 0070 | 1 | unknown 0070 | 1 from the start of a new game | u8 | guessed |
| cartridge SRAM | 0071 | 9 | unknown 0071 | Zero in every save made so far | - | guessed |
| cartridge SRAM | 007a | 1 | unknown 007a | 5 from the start of a new game | u8 | guessed |
| cartridge SRAM | 007b | 5 | unknown 007b | Zero in every save made so far | - | guessed |
| cartridge SRAM | 0080 | 1 | cargo choice | Slot picked in the cargo list | u8 | likely |
| cartridge SRAM | 0081 | 1 | unknown 0081 | Zero in every save made so far | - | guessed |
| cartridge SRAM | 0082 | 1 | cargo kind | Kind of the picked cargo, looked up from the cargo list | u8 | likely |
| cartridge SRAM | 0083 | 5 | unknown 0083 | Zero in every save made so far | - | guessed |
| cartridge SRAM | 0088 | 32 | progress flags | Bit flags for story and event progress (bit n = flag n, low bit first) | bitflags | likely |
| cartridge SRAM | 00a8 | 2 | checksum | Sum of the 80 little-endian 16-bit words at 0008-00a7, kept to 16 bits. A wrong sum makes the game report no save data | u16le | confirmed |
| cartridge SRAM | 00aa | 32598 | unused | Never written; stays zero | - | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000 | 8 | sram_signature | code 2000:06ec writes, 2000:0745 compares; boot-time reads a test save | 2000:06ca |
| 0x10008 | 0xa0 | sram_save_block | code 2000:071c copy loop; diff test saves | 2000:06ca |
| 0x100a8 | 2 | sram_checksum | code 2000:06dd sum, 2000:0794 compare; recomputed 8 saves | 2000:06ca |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 2000:06ca | sram_save_write | sram_signature, sram_save_block, sram_checksum |
| 2000:0735 | sram_save_load | save_block |
| f000:c6cc | save_write_thunk | - |
| f000:c6db | save_load_thunk | - |
| f000:d6ff | new_game_save | sram |
| f000:d70d | autosave_if_enabled | sram |
| f000:d714 | save_now | sram |
| f000:d0ff | load_save | save_block |
| f000:d65f | new_game_init | save_block |
| 2400:09b1 | starter_items | item_flags |
| 2000:1fe9 | money_add_bcd | money_bp |
| 2000:1fb0 | money_sub_bcd | money_bp |
| 2000:1e11 | delivery_payout | money_bp, loaded_cargo, current_town |
| 2400:0680 | start_job_route | origin_town, job_cargo_kind, route_length, destination_town, route_leg |
| 2000:1e27 | pick_cargo | cargo_choice, loaded_cargo, cargo_kind |
| 2400:0789 | bit_index | - |
| f000:ddfe | daily_report_save | autosave_off |

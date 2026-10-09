# SD Gundam G Generation: Gather Beat: save map

Part of [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (33 fields, 12 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x5000 | work area | Scratch memory the game uses while running (map, units, menus, stack). Rebuilt at power-on and during play; not part of a save file, but the save copies several of its tables. | mixed | confirmed |
| cartridge SRAM | 0x5000 | 0x2 | magic | Save file marker, the letters "GV". While a file is being written it holds "ST" and becomes "GV" only after the check value is stored, so a half-written file is ignored. Without it the slot shows NO DATA. | ascii | confirmed |
| cartridge SRAM | 0x5002 | 0x1 | stage | Current stage number; the load list prints the stage name from it (1 = STAGE01 Side 7). | u8 | confirmed |
| cartridge SRAM | 0x5003 | 0x1 | turn / file kind | Battle turn at the moment of saving (1-99). 0 means the file was saved between stages; such a file uses the short layout (two 0x800-byte copies, see last rows) instead of the battle layout below. | u8 | confirmed |
| cartridge SRAM | 0x5004 | 0x2 | owned unit count | Number of entries used in the owned-unit table at 0x5B9C. | u16le | confirmed |
| cartridge SRAM | 0x5006 | 0x4 | supply points | Supply points (money); shown on the load list. Capped at 999,999. | u32le | confirmed |
| cartridge SRAM | 0x500A | 0x4 | value A | 32-bit value from work 0x04BC; cleared at stage setup (7000:05cc), read by the routines that also cap supply points (a000:f42f, a000:f569). Meaning not identified (possibly a pending bonus). | u32le | guessed |
| cartridge SRAM | 0x500E | 0xb8e | map units (58 x 51 bytes) | Up to 58 unit records for the battle map (player and enemy). Flag bit 15 at +0x1F marks a free record; bit 12 is cleared on save. The link at +0x2F/+0x31 is stored as an index: kind 0 = entry number in the owned-unit table, kind 1 = number of a fixed unit data record in ROM. | records | likely |
| cartridge SRAM | 0x5B9C | 0x200 | owned units (64 x 8 bytes) | The player's mobile suits: up to 64 entries of 8 bytes (byte 0 = kind, bytes 4-7 a 32-bit value). Count at 0x5004. | records | likely |
| cartridge SRAM | 0x5D9C | 0x2 | character count | Number of entries used in the list at 0x5D9E. | u16le | likely |
| cartridge SRAM | 0x5D9E | 0x180 | character list (128 x 3 bytes) | Up to 128 entries of 3 bytes (an id from a ROM table, then two links, 0xFF = none); probably the pilots/characters the player has. | records | guessed |
| cartridge SRAM | 0x5F1E | 0x24 | groups (4 x 9 bytes) | Up to 4 groups of 9 bytes: byte 1 a number, byte 2 member count, byte 3 owned-unit entry, bytes 4-8 member entries in the character list. Count at 0x5FCE. | records | likely |
| cartridge SRAM | 0x5F42 | 0x2c | block B (44 bytes) | 44 bytes copied from work 0x0716, cleared at new game. All zero in this save. Meaning not identified. | bytes | guessed |
| cartridge SRAM | 0x5F6E | 0x60 | progress flags (768 bits) | Probably story/event flags (96 bytes, cleared state unknown); the load list code computes a value from them (7000:cd3f) for each file. Two bytes changed between the turn-1 and turn-2 saves. | bitflags | likely |
| cartridge SRAM | 0x5FCE | 0x1 | group count | Number of groups used at 0x5F1E (0-4). | u8 | confirmed |
| cartridge SRAM | 0x5FCF | 0x1 | map view X | Left edge of the visible part of the battle map. | u8 | likely |
| cartridge SRAM | 0x5FD0 | 0x1 | map view Y | Top edge of the visible part of the battle map. | u8 | likely |
| cartridge SRAM | 0x5FD1 | 0x1 | cursor X | Map cursor column. | u8 | likely |
| cartridge SRAM | 0x5FD2 | 0x1 | cursor Y | Map cursor row. | u8 | likely |
| cartridge SRAM | 0x5FD3 | 0x1 | list C count | Number of entries used in the list at 0x5FD4 (max 15). | u8 | likely |
| cartridge SRAM | 0x5FD4 | 0xf | list C (15 bytes) | Up to 15 one-byte ids added by 7000:e17d. Empty in this save. Meaning not identified. | u8[15] | guessed |
| cartridge SRAM | 0x5FE3 | 0x4 | battle total | 32-bit total added to during battle (7000:596b adds a per-action value), cleared at stage setup. Possibly a score or experience tally. | u32le | guessed |
| cartridge SRAM | 0x5FE7 | 0x2 | map count D | Byte from work 0x0756 stored as a 16-bit value; computed when the map is set up (7000:9c56 via a000:dfdf, which counts over the owned units). | u16le | guessed |
| cartridge SRAM | 0x5FE9 | 0x1 | cleared-game mark | Set when the game has been cleared (new game started from cleared data); when set the load list shows an extra mark. | u8 | likely |
| cartridge SRAM | 0x5FEA | 0x1 | scenario mode | Mode byte; when nonzero the load list shows a fixed title instead of the stage name. Set to 2 for stage 0x1B. | u8 | guessed |
| cartridge SRAM | 0x5FEB | 0x10 | block E (16 bytes) | 16 bytes copied from work 0x1B04. a test save starts 23 23. Meaning not identified. | bytes | guessed |
| cartridge SRAM | 0x5FFB | 0x3 | unused | Not written; zero (the file is cleared before writing). | zero | confirmed |
| cartridge SRAM | 0x5FFE | 0x2 | check value | CRC-16 (reflected CCITT polynomial, start 0xFFFF, result inverted; same as CRC-16/X-25) over the 0xFFC bytes 0x5002-0x5FFD (the marker is not included). Bad value = NO DATA. | u16le | confirmed |
| cartridge SRAM | 0x6000 | 0x1000 | file 2 | Second save file, same layout as 0x5000-0x5FFF. Empty in this save. | slot | confirmed |
| cartridge SRAM | 0x7000 | 0x1000 | file 3 | Third save file, same layout. Empty in this save. | slot | confirmed |
| cartridge SRAM | +0x000 (turn 0 files) | 0x7fe | between-stage layout | When the turn byte is 0 the file holds the same values in a short layout: header +0..+0xD as above, owned units +0x0E (0x200), progress flags +0x3E0 (0x60), character count +0x20E, character list +0x210, groups +0x390, block B +0x3B4, group count +0x440, view/cursor +0x441..+0x444, list C count +0x445, list C +0x446, battle total +0x455, map count +0x459, cleared mark +0x45B, mode +0x45C, block E +0x45D. No map units. | records | likely |
| cartridge SRAM | +0x7FE (turn 0 files) | 0x2 | between-stage check value | CRC-16/X-25 over +0x002..+0x7FD of the short copy. The short copy is written twice, at +0x000 and +0x800; loading uses the second copy if the first fails its check. | u16le | likely |
| built-in EEPROM | 0x0000 | 0x80 | not used | The game does not save to the console's internal memory. | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x15000-15fff | 4096 | save_file_1 | code 8000:bd26/8000:c00c/8000:c29b; diff a test save vs blank; CRC recomputed test saves | 8000:bd26,8000:c00c |
| 0x15ffe | 2 | save_crc16 | recomputed test saves; boot read 8ae8:1621 | 8000:bd26,8000:c00c |

## Game code that changes saved values (20)

| Address | Name | Updates |
|---|---|---|
| 8000:b19a | save_menu | picks a file,  then calls save_file_write |
| 8000:b0cc | save_menu_entry | work 0x1ae8=1,  runs save_menu |
| 8000:bcdd | save_file_write | chooses layout by battle_turn; between-stage writes two copies (+0, +0x800) |
| 8000:bd26 | save_write_battle | save file 0x1000: clear,  magic ST,  header,  all blocks,  CRC,  magic GV |
| 8000:c00c | save_write_between_stages | 0x800 short copy + CRC at +0x7fe |
| 7000:1b52 | crc16_x25 | returns CRC-16/X-25 of AX..AX+CX (table ROM 0x371b98) |
| 8000:b76e | load_file | dispatch by turn byte; between-stage falls back to +0x800 copy |
| 8000:b7c3 | load_battle | restores all battle-layout fields,  converts unit pointers back |
| 8000:bab6 | load_between_stages | restores short layout |
| 8000:c2d8 | file_summary | reads stage/turn/supply/mode/mark per file for the list |
| 8000:b4dd | file_list_draw | prints stage name,  補給ポイント value,  turn |
| 8000:ae80 | load_menu | file select for continue / link |
| 8000:c41c | file_valid | magic + CRC check by layout |
| 8000:c61b | copy_file_for_link | copies a valid file to SRAM 0x3000 (link-cable menu 7000:60c5) |
| 7000:041c | new_game_init | clears counts,  supply points,  turn; stage=1; first group |
| 7000:0a0f | turn_advance | battle_turn +1 (cap 99); also 7000:0b71,  7000:0c68 |
| a000:3ba3 | shop_supply | supply_points +/- price,  cap 999999 |
| 7000:bb5d | owned_unit_add | owned_unit_count +1,  returns next 0x10f3a entry |
| 7000:4b5e | group_add | group_count +1 (max 4),  fills 0x12c58 entry |
| 7000:de21 | character_add | character_count +1,  fills 0x11b1a entry from ROM table |

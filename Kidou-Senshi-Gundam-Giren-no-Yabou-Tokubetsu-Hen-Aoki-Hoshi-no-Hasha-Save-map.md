# Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha: save map

Part of [Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha](Kidou-Senshi-Gundam-Giren-no-Yabou-Tokubetsu-Hen-Aoki-Hoshi-no-Hasha#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (47 fields, 13 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 2860 | live game tables (not the save itself) | Working tables the game keeps directly in cartridge memory during play (records of 0x82 bytes). Saving copies this whole area into the slot; loading copies it back | bytes | confirmed |
| cartridge SRAM | 0b2c | 2 | settings signature | Letters WV marking the settings block as set up; written at first power-on if missing | ascii | confirmed |
| cartridge SRAM | 0b2e | 1 | setting 1 | Option setting; when not 0 the game offers to save at the start of each turn (default 1) | u8 | likely |
| cartridge SRAM | 0b2f | 1 | setting 2 | Option setting (default 0); meaning not identified | u8 | guessed |
| cartridge SRAM | 0b30 | 1 | setting 3 | Option setting (default 2); meaning not identified | u8 | guessed |
| cartridge SRAM | 0b31 | 1231 | unused | Never written in any observed state | - | likely |
| cartridge SRAM | 1000 | 2 | slot signature | Letters WV; a slot without them counts as empty (NO DATA) | ascii | confirmed |
| cartridge SRAM | 1002 | 2 | slot version | Always 0; any other value makes the slot count as empty | u16le | confirmed |
| cartridge SRAM | 1004 | 4 | play time | Total play time in frames (75 per second), shown as hours:minutes on the file list; stops at 100 hours | u32le | confirmed |
| cartridge SRAM | 1008 | 4 | AP | Current action points (money), 0-999999; shown on the file list | u32le | confirmed |
| cartridge SRAM | 100c | 4 | total AP earned (low part) | Running total of AP gained, kept below 1000000; overflow carries into the next field | u32le | likely |
| cartridge SRAM | 1010 | 4 | total AP earned (millions) | Millions part of the running AP total, capped at 99999 | u32le | likely |
| cartridge SRAM | 1014 | 2 | turn | Current turn number, starts at 1; shown on the file list | u16le | confirmed |
| cartridge SRAM | 1016 | 2 | battle turn | Turn counter inside a tactical battle (set to 1 when a battle starts) | u16le | likely |
| cartridge SRAM | 1018 | 1 | commander | Chosen commander: 1 = Garma Zabi, 2 = M'Quve; selects the name and portrait on the file list | u8 | confirmed |
| cartridge SRAM | 1019 | 1 | state flag A | Byte set to 2 by an event table entry (c000:3c43); value 1 at new game start | u8 | guessed |
| cartridge SRAM | 101a | 1 | player force | Player force number (also kept at work byte 076e) | u8 | guessed |
| cartridge SRAM | 101b | 1 | phase step | Step counter within the turn; reset each turn, at steps 2/4/6 the development level may rise | u8 | likely |
| cartridge SRAM | 101c | 1 | turn-start flag | 1 at new game; cleared the first time it is read (one-shot) | u8 | likely |
| cartridge SRAM | 101d | 1 | development level | Starts at 1; rises with completed projects (counts entries of the 16-entry table at slot+17c3) | u8 | likely |
| cartridge SRAM | 101e | 4 | scenario bytes | Four single-byte state values set from the main turn loop and the title (meanings not identified) | u8 x4 | guessed |
| cartridge SRAM | 1022 | 6 | misc state | Last six bytes of the same block (work 29e0-29e5): slot+25 is drawn as an icon on the file list, slot+26 is a per-turn counter, slot+27 is a battle flag | u8 x6 | guessed |
| cartridge SRAM | 1028 | 55 | area owners | One byte per map area (areas 1-54; byte 0 unused): which force holds it. Initial values come from a per-commander table in ROM | u8 x55 | likely |
| cartridge SRAM | 105f | 48 | area values | 48 per-area values, initial values copied from ROM at new game (seen 30-70) | u8 x48 | guessed |
| cartridge SRAM | 108f | 2048 | personnel table | 256 records of 8 bytes, one per character; byte 3 of the commander record is the rank shown on the file list | 8-byte records | likely |
| cartridge SRAM | 188f | 482 | development list | 241 two-byte entries rebuilt at new game from a ROM list; byte 0 used as a state per entry | u16 x241 | guessed |
| cartridge SRAM | 1a71 | 422 | item flags | 211 two-byte entries with bit flags 1/2/4 | u16 x211 | guessed |
| cartridge SRAM | 1c17 | 2860 | copy of live game tables | Copy of cartridge memory 0000-0b2b (see first row) | bytes | confirmed |
| cartridge SRAM | 2743 | 128 | event flags | 128 one-byte flags read and set by number | u8 x128 | likely |
| cartridge SRAM | 27c3 | 16 | project states | 16 one-byte states; the count of non-zero entries drives the development level | u8 x16 | likely |
| cartridge SRAM | 27d3 | 1 | battle pending | Non-zero when a tactical battle is to be entered from the turn loop | u8 | likely |
| cartridge SRAM | 27d4 | 40 | unknown block (work 16da) | 40 bytes of work memory 16da-1701 | bytes | guessed |
| cartridge SRAM | 27fc | 128 | flag bits A | 1024 one-bit flags; the first 199 are cleared at the start of each turn | bitflags | likely |
| cartridge SRAM | 287c | 12 | unused gap | Never written by the save routine (stays 0) | - | confirmed |
| cartridge SRAM | 2888 | 64 | flag bits B | 512 more one-bit flags (numbers 1024-1535) | bitflags | likely |
| cartridge SRAM | 28c8 | 4 | unknown (work 2a0c) | 4 bytes of work memory 2a0c | bytes | guessed |
| cartridge SRAM | 28cc | 12 | unknown (work 2a49) | 12 bytes of work memory 2a49 | bytes | guessed |
| cartridge SRAM | 28d8 | 156 | unknown table (work 1702) | 156 bytes of work memory 1702-179d, used by tactical-map code | bytes | guessed |
| cartridge SRAM | 2974 | 6 | battle bytes | 6 bytes cleared and set by battle code | u8 x6 | guessed |
| cartridge SRAM | 297a | 1 | player force copy | Copy of work byte 076e (player force, see slot+1a) | u8 | guessed |
| cartridge SRAM | 297b | 1 | battle resume flag | Set when the game was suspended inside a tactical battle; checked when the battle restarts | u8 | likely |
| cartridge SRAM | 297c | 630 | unused | Not written by the save routine (stays 0) | - | confirmed |
| cartridge SRAM | 2bf2 | 2 | checksum | CRC-16 (reflected polynomial 0x8408, start 0xFFFF, result inverted; same as CRC-16/X-25) over slot bytes 0000-1bf1 | u16le | confirmed |
| cartridge SRAM | 2bf4 | 7156 | file 2 | Same layout as file 1, at 2bf4 | slot | confirmed |
| cartridge SRAM | 47e8 | 7156 | file 3 | Same layout, at 47e8 | slot | likely |
| cartridge SRAM | 63dc | 7156 | suspend slot | Same layout; written when suspending a tactical battle, resumed by CONTINUE on the title | slot | likely |
| cartridge SRAM | 7fd0 | 48 | unused | Past the last slot | - | likely |

## Saved fields (1)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10b2c-10b30 | 5 | settings_block | WV + 3 option bytes; c000:3c56 init | c000:3c56,c000:3c9c,c000:3cb0,c000:3cc4 |

## Game code that changes saved values (23)

| Address | Name | Updates |
|---|---|---|
| 9000:83b6 | save_slot | slot n (1100:n*1bf4): clear 1bf4,  sign,  version,  16d6,  21 blocks |
| 9000:8810 | load_slot | RAM blocks (mirror of 83b6) |
| 9000:11d4 | crc16_x25 | - |
| 9000:8312 | slot_has_sign | - |
| 9000:8344 | slot_version_zero | - |
| 9000:8376 | slot_crc_ok | - |
| 9000:acfa | slot_valid | - |
| 9000:ad2f | any_file_valid | - |
| 9000:ad4e | suspend_valid | - |
| 9000:b254 | file_screen | calls 83b6 (AX=1) or 8810 (AX=2) |
| 9000:b857 | suspend_save | calls 83b6 with slot 3 |
| 9000:3ece | play_time_tick | 16d6 |
| 9000:3ea4 | play_time_reset | 16d6 |
| c000:37a0 | campaign_block_init | 29c6-29e5, 076e |
| c000:3845 | ap_add | 29c6, 29ca, 29ce |
| c000:3889 | ap_sub | 29c6 |
| c000:38c1 | ap_total_add | 29ca, 29ce |
| c000:37ed | turn_inc | 29d2 |
| c000:3cce | area_owner_init | 0100 |
| c000:3e04 | area_values_init | 06cc |
| c000:402e | personnel_init | 0ed6 |
| c000:4a0f | development_list_init | 02de |
| c000:3c56 | settings_init | SRAM 0b2c-0b30 |

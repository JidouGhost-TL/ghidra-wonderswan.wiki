# One Piece: Chopper no Daibouken: save map

Part of [One Piece: Chopper no Daibouken](One-Piece-Chopper-no-Daibouken#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (46 fields, 20 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x6b7 | slots 0 2 | Three player save files (shown as files 1-3 on the load screen), 0x23D bytes each at 0x0010, 0x024D, 0x048A; same record layout as below. Empty (all zero) in the verified save | struct[3] | confirmed |
| cartridge SRAM | 0x06c7 | 0x23d | slot 3 suspend | Suspend file (中断). The rows below give the record layout using this copy | struct | confirmed |
| cartridge SRAM | 0x0904 | 0x23d | slot 4 checkpoint | Automatic checkpoint record, rewritten by the game itself at story events / area changes. Never shown to the player; the suspend command copies it into slot 3 | struct | confirmed |
| cartridge SRAM | 0x0b41 | 0xb31 | backups | Backup copy of slots 0-4 (slot n at 0x0B41 + n*0x23D). Written right after the main copy; read only if the main copy fails its check | struct[5] | confirmed |
| cartridge SRAM | 0x1672 | 0x2 | last slot | Number of the slot written most recently (0-4). Used at power-on to preload the last file when files 1-3 exist | u16le | confirmed |
| cartridge SRAM | 0x1674 | 0x698c | unused tail | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x06c7 | 0x20 | rec+0x000 magic | Text "WscActRpgChopperAdventure2003^^;" marks a valid record; written last, so an interrupted save stays invalid | ascii | confirmed |
| cartridge SRAM | 0x06e7 | 0x2 | rec+0x020 checksum | 16-bit sum of the record bytes from rec+0x22 to rec+0x23C (0x21B bytes) | u16le | confirmed |
| cartridge SRAM | 0x06e9 | 0x4 | rec+0x022 play time | Play time in frames (75 per second), capped at 99:59:59; 14952 frames = 3 min 19 s | u32le | confirmed |
| cartridge SRAM | 0x06ed | 0x1 | rec+0x026 file icons | Six on/off marks shown on the file screen, derived from the story chapter and one event flag (exact pictures not identified) | bitflags | guessed |
| cartridge SRAM | 0x06ee | 0x1 | rec+0x027 level copy | Chopper level, copy for the file screen | u8 | confirmed |
| cartridge SRAM | 0x06ef | 0x2 | rec+0x028 hp copy | Current HP, copy for the file screen | u16le | confirmed |
| cartridge SRAM | 0x06f1 | 0x2 | rec+0x02a max hp copy | Maximum HP, copy for the file screen | u16le | confirmed |
| cartridge SRAM | 0x06f3 | 0x4 | rec+0x02c money copy | Money (berries), copy for the file screen | u32le | confirmed |
| cartridge SRAM | 0x06f7 | 0x2 | rec+0x030 stat 430 | Value 50 at new game; not changed in the recorded play (perhaps a base HP) | u16le | guessed |
| cartridge SRAM | 0x06f9 | 0x1 | rec+0x032 level | Chopper level | u8 | confirmed |
| cartridge SRAM | 0x06fa | 0x3 | rec+0x033 stats | Current stamina, strength, speed (体力, 筋力, 速さ) | u8 x3 | likely |
| cartridge SRAM | 0x06fd | 0x2 | rec+0x036 status flags | Status bits; bit 0 set/cleared by one routine | bitflags | guessed |
| cartridge SRAM | 0x06ff | 0x2 | rec+0x038 hp | Current HP | u16le | confirmed |
| cartridge SRAM | 0x0701 | 0xc | rec+0x03a counters 43a | Four bytes and four words cleared at new game (likely experience and related counters) | bytes | guessed |
| cartridge SRAM | 0x070d | 0x2 | rec+0x046 max hp | Maximum HP | u16le | confirmed |
| cartridge SRAM | 0x070f | 0x3 | rec+0x048 base stats | Base stamina, strength, speed | u8 x3 | guessed |
| cartridge SRAM | 0x0712 | 0x1 | rec+0x04b rp | Value 90 at new game; probably the RP gauge (shown as a bar) | u8 | guessed |
| cartridge SRAM | 0x0713 | 0x2 | rec+0x04c word 44c | Cleared at new game; meaning not identified | u16le | guessed |
| cartridge SRAM | 0x0715 | 0x4 | rec+0x04e money | Money (berries) | u32le | confirmed |
| cartridge SRAM | 0x0719 | 0x4 | rec+0x052 words 452 | Two words cleared at new game; meaning not identified | u16le x2 | guessed |
| cartridge SRAM | 0x071d | 0x60 | rec+0x056 items | 32 item entries of 3 bytes: item id (0xFF = empty), count, 1 byte not set by the game | struct[32] | likely |
| cartridge SRAM | 0x077d | 0x2 | rec+0x0b6 item count | Cleared at new game; probably the number of items held | u16le | guessed |
| cartridge SRAM | 0x077f | 0xc | rec+0x0b8 equipment | Twelve bytes set to 0xFF (empty) at new game, in groups of 4,4,4; probably equipped items | u8 x12 | guessed |
| cartridge SRAM | 0x078b | 0x29 | rec+0x0c4 block 4c4 | 41 bytes cleared at new game; meaning not identified | bytes | guessed |
| cartridge SRAM | 0x07b4 | 0x1 | rec+0x0ed byte 4ed | 0xFF at new game; on resuming a suspend file it is copied (FF->0) into a work variable | u8 | guessed |
| cartridge SRAM | 0x07b5 | 0x1 | rec+0x0ee pad 4ee | Not set by the game (left-over memory value) | - | guessed |
| cartridge SRAM | 0x07b6 | 0x2 | rec+0x0ef area | Current area number (0 = サンジュ草原) | u16le | likely |
| cartridge SRAM | 0x07b8 | 0x2 | rec+0x0f1 floor | Current floor number (2 = 2階) | u16le | likely |
| cartridge SRAM | 0x07ba | 0x8 | rec+0x0f3 pos 4f3 | Byte cleared, three bytes set to 0xFF, two words cleared at new game; meaning not identified | bytes | guessed |
| cartridge SRAM | 0x07c2 | 0x2c | rec+0x0fb block 4fb | 44 bytes cleared at new game; meaning not identified | bytes | guessed |
| cartridge SRAM | 0x07ee | 0x4 | rec+0x127 play time | Play time in frames (same value as the header copy) | u32le | confirmed |
| cartridge SRAM | 0x07f2 | 0xc8 | rec+0x12b storage | 100 entries of 2 bytes (id 0xFF = empty, count); probably item storage | struct[100] | guessed |
| cartridge SRAM | 0x08ba | 0x4 | rec+0x1f3 words 5f3 | Two words cleared at new game; meaning not identified | u16le x2 | guessed |
| cartridge SRAM | 0x08be | 0x4 | rec+0x1f7 pad 5f7 | Not set by the game (left-over memory value 0xAD) | - | guessed |
| cartridge SRAM | 0x08c2 | 0x20 | rec+0x1fb event flags | 256 story event flags, one bit each | bitflags | likely |
| cartridge SRAM | 0x08e2 | 0x2 | rec+0x21b story word 400 | Story progress word; 1 in a test save | u16le | guessed |
| cartridge SRAM | 0x08e4 | 0x2 | rec+0x21d chapter | Story chapter number, used to pick the file-screen marks | u16le | likely |
| cartridge SRAM | 0x08e6 | 0x1c | rec+0x21f story vars | Other story variables (rec+0x229 = 1 after the a test save story scene) | bytes | guessed |
| cartridge SRAM | 0x0902 | 0x2 | rec+0x23b text speed | Message speed setting (0 slow, 1 normal, 2 fast; 表示速度) | u16le | confirmed |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010-106c6 | 0x6b7 | sram_slots_0_2 | code a000:0088 via slot table a000:0020; empty in a test save | a000:00c0 |
| 0x106c7-10903 | 0x23d | sram_slot3_suspend | code a000:4740; diff test saves; recomputed sum 0xb0b3 | a000:00c0 |
| 0x10904-10b40 | 0x23d | sram_slot4_checkpoint | code 9000:0a02,f000:5077; diff test saves; recomputed sum | a000:00c0 |
| 0x10b41-11671 | 0xb31 | sram_slot_backups | code a000:0088 (second call); identical in a test save | a000:00c0 |
| 0x11672 | 2 | sram_last_slot | code a000:031f writes, a000:0337 reads; test save: 4,test save: 3 | a000:031f |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| a000:0088 | save_slot | sram_slots_*, sram_slot_backups, sram_last_slot |
| a000:00c0 | pack_record | one SRAM record |
| a000:0138 | pack_file_header | rec+0x22..0x2f |
| a000:0230 | record_sum16 | - |
| a000:0244 | check_magic | - |
| a000:0176 | load_slot | RAM blocks |
| a000:01ba | unpack_record | ram 0430-05fa, 03e0-041f, 03dc |
| a000:0260 | read_file_header | caller buffer (14 bytes) |
| a000:02e6 | list_files | file-screen info for slots 0-2 |
| a000:031f | store_last_slot | sram_last_slot |
| a000:0337 | read_last_slot | - |
| a000:0346 | clear_slot | rec+0x0f of main and backup |
| a000:472f | suspend_command | sram_slot3_suspend |
| a000:4789 | save_menu_command | sram_slots_0_2 |
| 9000:0a00 | checkpoint_on_map_change_a | sram_slot4_checkpoint |
| f000:5075 | checkpoint_on_map_change_b | sram_slot4_checkpoint |
| f000:8714 | title_save_probe | menu flags (1 files,  2 suspend) |
| f000:5cf0 | new_game_init | ram 03dc, 03e0-042f, 04ed-0526, 0527, 052b, 05f3 |
| a000:8ad0 | new_player_init | ram 0430-04ec |
| f000:8bfb | play_timer_tick | ram_play_frames |
| f000:6556 | file_icon_bits | header rec+0x26 |

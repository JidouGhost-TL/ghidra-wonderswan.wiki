# One Piece: Niji no Shima Densetsu: save map

Part of [One Piece: Niji no Shima Densetsu](One-Piece-Niji-no-Shima-Densetsu#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (36 fields, 26 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x100 | unused head | Not used for game data. On first power-on the game's format step clears blocks counted from 0x0000 instead of 0x0100, so it briefly writes FF FF FF FF at 0x01E6/0x03E6/.../0x11E6; the first slot scan then rewrites the real slot copies and those bytes end up inside them | - | confirmed |
| cartridge SRAM | 0x0100 | 0x1200 | slots | Three save logs (航海日誌 1-3). Log n (n=0..2) starts at 0x0100 + n*0x600 and is stored three times: copy A at +0x000, copy B at +0x200, copy C at +0x400. Each copy is a 0x200-byte block: 0x1E6 bytes of game state, 4 check bytes, then 0x16 unused bytes. Rows below give the layout of log 1 copy A (0x0100); the same layout applies to every log and copy | struct[3][3] | confirmed |
| cartridge SRAM | 0x0100 | 0x1 | story counter | Story progress value raised by event scripts and compared by them (0 at new game, 1 in the verified save) | u8 | likely |
| cartridge SRAM | 0x0101 | 0x1 | chapter | Current chapter/area number, 1-9. The save list shows it as the number on the second line and picks the place name from it (1 = ローグタウン Loguetown; 8 and 9 share a name) | u8 | confirmed |
| cartridge SRAM | 0x0102 | 0x1 | map id | Current map (room) number, 0x00-0x59; set from the chapter start table and changed when walking through doors | u8 | confirmed |
| cartridge SRAM | 0x0103 | 0x8 | hero name | Player character's name, 4 characters of 2 bytes each in the game's own text code (ア = 0x5A, イ = 0x5B; 0xAC = blank) | u16le[4] | confirmed |
| cartridge SRAM | 0x010B | 0x7 | rank | 海賊ランク (pirate rank) for each of 7 characters: index 0 = hero, 1-6 = crew members. The save list shows the hero's rank | u8[7] | confirmed |
| cartridge SRAM | 0x0112 | 0xE | fame | 名声値 (fame points) for each of 7 characters, capped at 9999; rank goes up when fame passes a threshold | u16le[7] | confirmed |
| cartridge SRAM | 0x0120 | 0xE | stamina | 体力 (stamina/HP) for each of 7 characters | u16le[7] | confirmed |
| cartridge SRAM | 0x012E | 0xE | attack | 攻撃力 (attack) for each of 7 characters | u16le[7] | confirmed |
| cartridge SRAM | 0x013C | 0xE | defense | 防御力 (defense) for each of 7 characters | u16le[7] | confirmed |
| cartridge SRAM | 0x014A | 0xE | knockback | ふっとばし力 (knock-back power) for each of 7 characters | u16le[7] | confirmed |
| cartridge SRAM | 0x0158 | 0xE | endurance | ふんばり力 (holding power) for each of 7 characters | u16le[7] | confirmed |
| cartridge SRAM | 0x0166 | 0xE | speed | すばやさ (speed) for each of 7 characters | u16le[7] | confirmed |
| cartridge SRAM | 0x0174 | 0x2A | techniques | 技 (techniques) known: 6 tables of 7 bytes (0x0174, 0x017B, 0x0182, 0x0189, 0x0190, 0x0197), technique slot k of character i at 0x0174 + 7k + i; technique number or 0xFF = none; refreshed from the character's rank table | u8[6][7] | confirmed |
| cartridge SRAM | 0x019E | 0x8 | flags 19e | Eight on/off flags set and cleared by event scripts (meaning not identified) | u8[8] (0/1) | likely |
| cartridge SRAM | 0x01A6 | 0x2 | player pos | Player's tile position on the current map, kept as a RAM pointer into the map buffer (0x3900 + x + 16*y) | u16le | confirmed |
| cartridge SRAM | 0x01A8 | 0x10 | table 1a8 | 16 bytes; first byte set from the chapter start table (0x15 in chapter 1), rest 0xFF here (meaning not identified; likely per-object map data) | u8[16] | guessed |
| cartridge SRAM | 0x01B8 | 0x10 | table 1b8 | 16 bytes; first byte set from the chapter start table (0x0D in chapter 1), rest 0xFF here (meaning not identified) | u8[16] | guessed |
| cartridge SRAM | 0x01C8 | 0x6 | crew event state | State bits for 6 crew members (bit 0 = event pending, bit 1 = done) used by a timed crew event, linked to the joined flags at 0x01D3 | u8[6] bitflags | likely |
| cartridge SRAM | 0x01CE | 0x1 | crew event timer | Frame countdown (reloaded with 16) for the timed crew event check; just a running counter | u8 | confirmed |
| cartridge SRAM | 0x01CF | 0x1 | crew event delay | Second countdown (10) for the timed crew event | u8 | confirmed |
| cartridge SRAM | 0x01D0 | 0x1 | crew event index | Which crew member the timed crew event refers to | u8 | confirmed |
| cartridge SRAM | 0x01D1 | 0x2 | chart cursor | Saved screen position (x, y) restored by a map/menu screen; 0x2048 at chapter 1 start (from a per-chapter table) | u16le (x,y) | likely |
| cartridge SRAM | 0x01D3 | 0x6 | crew joined | Crew member 1-6 has joined (1) or not (0); all 0 in the verified save (status screen shows only the hero) | u8[6] (0/1) | confirmed |
| cartridge SRAM | 0x01D9 | 0x1 | flag 1d9 | One on/off flag set by event scripts (meaning not identified) | u8 (0/1) | likely |
| cartridge SRAM | 0x01DA | 0x6 | counters 1da | Six counters raised by event scripts, capped at 255 (meaning not identified) | u8[6] | likely |
| cartridge SRAM | 0x01E0 | 0x3 | counters 1e0 | Three counters raised by event scripts, capped at 255 (meaning not identified) | u8[3] | likely |
| cartridge SRAM | 0x01E3 | 0x3 | counters 1e3 | Three counters stepped by event scripts and wrapped to 0-3 (meaning not identified) | u8[3] | likely |
| cartridge SRAM | 0x01E6 | 0x100 | event flags | 256 event flag bytes (bit 0 set by event scripts); all zero in the verified save | u8[256] bitflags | confirmed |
| cartridge SRAM | 0x02E6 | 0x2 | check hi | Check, high part: bitwise NOT of the carry count of the 32-bit sum of the 243 little-endian words at +0x000..+0x1E5 | u16le | confirmed |
| cartridge SRAM | 0x02E8 | 0x2 | check lo | Check, low part: bitwise NOT of the low 16 bits of that sum. FF FF FF FF in both check words marks an empty log (白紙の航海日誌) | u16le | confirmed |
| cartridge SRAM | 0x02EA | 0x16 | block pad | Unused end of the 0x200-byte block (not written, stays zero) | - | confirmed |
| cartridge SRAM | 0x1300 | 0x5D00 | unused mid | Not used | - | confirmed |
| cartridge SRAM | 0x7000 | 0x15 | signature | Text 'TOMCATSYSTEM ONEPIECE'. Checked at power-on; if 4 or more bytes differ, all logs are cleared and the text is rewritten | ascii | confirmed |
| cartridge SRAM | 0x7015 | 0xFEB | unused tail | Not used | - | confirmed |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10100-112ff | 0x1200 | sram_logs | code 2000:32b7 writes, 2000:2ed0/2e2d/2ceb read; diff test saves; recomputed check | 2000:32b7,2000:2ed0(repair),2000:2ea5(clear) |
| 0x17000-17014 | 0x15 | sram_signature | code 2000:046d; boot-time reads pc 2000:0485 | 2000:04a8 |

## Game code that changes saved values (16)

| Address | Name | Updates |
|---|---|---|
| 2000:32b7 - | save_log | sram_logs(selected log copy A, B, C) |
| 2000:2e16 - | log_checksum | - |
| 2000:2e2d - | log_verify | si (0 ok / ffff bad) |
| 2000:2ed0 - | scan_logs | sram_logs (repair),  38f4..38f6 (empty marks),  log list text |
| 2000:2ea5 - | clear_log | sram_logs |
| 2000:2ceb - | load_log | RAM 0100-02e5,  02f0 |
| 2000:046d - | check_signature | sram 7000-7014,  sram_logs (format) |
| 2000:3115 - | save_menu | 06ee,  38f4 test |
| 2000:89ff - | new_game_init | 0101, 019e-01a5, 01d3-02e5 |
| 2000:8a42 - | chapter_start | 0102, 01b8, 01a8, 01a6 |
| 2000:9093 - | door_transition | 0102 |
| 2000:a663 - | set_char_stats_from_rank | 010b, 0112, 0120, 012e, 013c, 014a, 0158, 0166, 0174..019d |
| 2000:c650 - | add_fame_rank_up | 0112, 010b, 0120, 012e, 013c, 0166 |
| 2000:c87b - | refresh_techniques | 0174..019d |
| 2000:1928 - | script_ops_save_vars | 0100, 01da, 01e6, 01e3-01e5, 01e0-01e2, 019e, 01d3, 01d9 |
| 2000:92db - | crew_event_tick | 01c8-01d0 |

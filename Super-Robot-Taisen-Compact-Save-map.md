# Super Robot Taisen Compact: save map

Part of [Super Robot Taisen Compact](Super-Robot-Taisen-Compact#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (39 fields, 23 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x3CC9 | live work area | The game's live working memory kept in cartridge RAM while playing (map units, robot and pilot tables, map data). Not a save and not checked. Saving copies parts of it into the save area below and loading copies them back | mixed | confirmed |
| cartridge SRAM | 0x3CC9 | 2 | format mark | Format mark 0x007B. Checked at every power-on together with its copy at 0x7FE7; if either is wrong the save area is formatted and all saves are lost. Each slot mark must also equal this value | u16le | confirmed |
| cartridge SRAM | 0x3CCB | 2 | global checksum | 16-bit sum of the little-endian words 0x3CCD-0x7FDC (all four slots, but not the last 10 bytes before 0x7FE7); its copy at 0x7FE9 must match too. Checked at power-on | u16le | confirmed |
| cartridge SRAM | 0x3CCD | 4 | slot 0: funds | Money (資金). Slot 0 is the map (mid-battle) save | u32le | likely |
| cartridge SRAM | 0x3CD1 | 2 | slot 0: var 248 | Map word, meaning unknown (0 in both natural saves) | u16le | guessed |
| cartridge SRAM | 0x3CD3 | 2 | slot 0: map state | Map state bits (0x1000 in both natural saves); loading sets bit 0x0400 in addition | u16le | guessed |
| cartridge SRAM | 0x3CD5 | 2 | slot 0: map turn | Turn number of the current map, counted from 0 (2 in a test save where the screen shows ターン数 3; 3 in a test save where it shows 4) | u16le | likely |
| cartridge SRAM | 0x3CD7 | 0x20 | slot 0: map flags | 32 bytes of flags for the current map (map save only); cleared at power-on | bytes | guessed |
| cartridge SRAM | 0x3CF7 | 1 | slot 0: cursor b | Map cursor coordinate (0x1D in a test save, 0x1A in a test save) | u8 | likely |
| cartridge SRAM | 0x3CF8 | 1 | slot 0: cursor a | Map cursor coordinate (0x1A in both saves) | u8 | likely |
| cartridge SRAM | 0x3CF9 | 6 | slot 0: map vars 912 | Three map words, meaning unknown (all 0 in both saves) | u16le[3] | guessed |
| cartridge SRAM | 0x3CFF | 2 | slot 0: total turns | Turns played over the whole game (set to 0 at new game, kept in every slot; 2 in a test save, 3 in a test save on the first map) | u16le | likely |
| cartridge SRAM | 0x3D01 | 0x20 | slot 0: story flags | 32 bytes of story/scenario progress flags (all 0 on the first map); saved in every slot | bytes | guessed |
| cartridge SRAM | 0x3D21 | 2 | slot 0: owner birth year | Birth year of the console owner, taken from the console's own profile when a new game starts (0 when no profile is set) | u16le | confirmed |
| cartridge SRAM | 0x3D23 | 1 | slot 0: owner birth month | Birth month of the console owner, from the console profile | u8 | confirmed |
| cartridge SRAM | 0x3D24 | 1 | slot 0: owner birth day | Birth day of the console owner, from the console profile | u8 | confirmed |
| cartridge SRAM | 0x3D25 | 1 | slot 0: owner sex | Sex of the console owner from the console profile (0-2) | u8 | confirmed |
| cartridge SRAM | 0x3D26 | 1 | slot 0: owner blood type | Blood type of the console owner from the console profile (0-4) | u8 | confirmed |
| cartridge SRAM | 0x3D27 | 0xC72 | slot 0: map units | 54 records of 59 bytes: every unit on the current map, both sides (+0x00 side/status bits, +0x12/+0x13 map position, +0x14 HP, +0x16 EN, +0x18 max HP, +0x1A max EN). Bytes +0x0B and +0x0C of each record are not saved (left as they were). Map save only | struct[54] | confirmed |
| cartridge SRAM | 0x4999 | 0x32A | slot 0: map pilots | 54 records of 15 bytes: pilot state for the map units (+0x02 pilot number, +0x05 experience u16, +0x09 morale, starts at 100). Map save only | struct[54] | likely |
| cartridge SRAM | 0x4CC3 | 0x5A0 | slot 0: robot roster | 96 records of 15 bytes: the robot list (+0x00 flags, +0x01 robot number, +0x02 current form, +0x0A..+0x0E linked robots, 0xFF = none) | struct[96] | likely |
| cartridge SRAM | 0x5263 | 0x300 | slot 0: pilot roster | 96 records of 8 bytes: the pilot list (+0x00 flags, +0x01 robot the pilot is in, 0xFF = none, +0x02 pilot number, +0x03 experience u16, +0x05..+0x07 unknown) | struct[96] | likely |
| cartridge SRAM | 0x5563 | 0x3F0 | slot 0: table 38c5 | 336 records of 3 bytes (152 non-zero in a test save, third byte 1-10); probably per-robot weapon or upgrade levels; not traced | struct[336] | guessed |
| cartridge SRAM | 0x5953 | 0x14 | slot 0: table 3cb5 | 20 bytes, meaning unknown (all 0 in a test save). The last 10 of them (0x595D-0x5966) are outside the slot checksum | bytes | guessed |
| cartridge SRAM | 0x5967 | 2 | slot 0: valid | Slot 0 mark: 0x007B = holds a save, 0xFFFF = empty | u16le | confirmed |
| cartridge SRAM | 0x5969 | 2 | slot 0: checksum | 16-bit sum of the little-endian words 0x3CCD-0x595C (whole 16-byte blocks; the last 10 data bytes are not included) | u16le | confirmed |
| cartridge SRAM | 0x596B | 0xCD0 | slot 1: data | Save slot 1 (between-map save). Same fields as slot 0 without the map-only parts: funds +0x000, total turns +0x004, story flags +0x006, owner profile +0x026..+0x02B, robots +0x02C, pilots +0x5CC, table_38c5 +0x8CC, table_3cb5 +0xCBC. Empty in the verified save | struct | confirmed |
| cartridge SRAM | 0x663B | 2 | slot 1: valid | Slot 1 mark (0x007B used, 0xFFFF empty) | u16le | confirmed |
| cartridge SRAM | 0x663D | 2 | slot 1: checksum | Sum of words 0x596B-0x662A (the last 16 data bytes are not included) | u16le | confirmed |
| cartridge SRAM | 0x663F | 0xCD0 | slot 2: data | Save slot 2, same layout as slot 1 | struct | confirmed |
| cartridge SRAM | 0x730F | 2 | slot 2: valid | Slot 2 mark | u16le | confirmed |
| cartridge SRAM | 0x7311 | 2 | slot 2: checksum | Sum of words 0x663F-0x72FE | u16le | confirmed |
| cartridge SRAM | 0x7313 | 0xCD0 | slot 3: data | Save slot 3, same layout as slot 1 | struct | confirmed |
| cartridge SRAM | 0x7FE3 | 2 | slot 3: valid | Slot 3 mark (outside the global checksum) | u16le | confirmed |
| cartridge SRAM | 0x7FE5 | 2 | slot 3: checksum | Sum of words 0x7313-0x7FD2 | u16le | confirmed |
| cartridge SRAM | 0x7FE7 | 2 | format mark copy | Copy of the format mark 0x007B | u16le | confirmed |
| cartridge SRAM | 0x7FE9 | 2 | global checksum copy | Copy of the global checksum | u16le | confirmed |
| cartridge SRAM | 0x7FEB | 0x15 | unused | Never written (zero) | unknown | likely |
| built-in EEPROM | 0x0000 | 0x80 | not used for saves | The console's own memory is not written by the game; at new game it only reads the owner profile (birthday, sex, blood type) from it | - | confirmed |

## Saved fields (0)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|

## Game code that changes saved values (9)

| Address | Name | Updates |
|---|---|---|
| d000:9658 | save_map_slot0 | sram 3ccd-5968 (slot 0 map-only part 3cd1-3cfe,  3d27-4cc2) then calls d000:98a8 with slot 0 |
| d000:98a8 | save_slot_common | slot n: funds,  total turns,  story flags,  owner profile,  robots,  pilots,  two tables; then slot checksum,  mark 0x7B,  global checksum + copy |
| d000:a0ce | checksum | returns 16-bit word sum: AX<4 slot AX,  AX=0xFF global 0x3ccd-0x7fdc |
| d000:9f96 | check_or_format | at power-on: checks marks 0x3cc9/0x7fe7 = 0x7B and global checksum; on failure writes all slots from live memory,  marks them empty (0xFFFF),  sets marks and global checksum |
| d000:a06e | slot_valid | returns 0 when slot mark equals format mark and slot checksum matches,  else 0xFFFF |
| d000:9b0c | load_map_slot0 | restores the map-only part of slot 0 (OR 0x400 into map state) then calls d000:9d6c |
| d000:9d6c | load_slot_common | restores slot common part into ram 0244/0246/0240/08ce/090c-0911 and sram tables |
| d000:93b4 | new_game_profile | ram 090c-0911 from console profile; clears 0240,  0244,  0246 |
| e000:bdec | power_on_init | clears 08ae/08ce,  cursor,  0248,  masks 024a; calls f000:31aa,  d000:890e,  d000:9f96 |

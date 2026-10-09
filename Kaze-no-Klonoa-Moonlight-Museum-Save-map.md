# Kaze no Klonoa: Moonlight Museum: save map

Part of [Kaze no Klonoa: Moonlight Museum](Kaze-no-Klonoa-Moonlight-Museum#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (48 fields, 17 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 8 | signature | Text 'KLONOA ' (KLONOA plus two spaces). Checked at power-on; if it does not match, the game writes it and wipes 0008-01FF (all saves) | ascii | confirmed |
| cartridge SRAM | 0008 | 38 | unused | Never written by the save code; wiped to zero with the rest of 0008-01FF when the signature is missing | zero | confirmed |
| cartridge SRAM | 0040 | 2 | mid-vision marker | FE FE = a vision in progress can be resumed: the title menu then offers 'continue from the middle of the vision'. Set to 00 00 on game over (lives below zero) and after saving to a file slot; the rest of the record is left in place | u16le magic | confirmed |
| cartridge SRAM | 0042 | 1 | hearts | Health (hearts) for the resumed vision; reset to 3 at vision start and after each lost life | u8 | likely |
| cartridge SRAM | 0043 | 1 | lives | Lives left in the vision in progress. Taken from the file record (0161) at vision start, minus one per lost life; when it goes below zero the marker at 0040 is cleared (game over) | u8 signed | confirmed |
| cartridge SRAM | 0044 | 1 | unknown 0044 | Not written by any instruction found; always 0 | u8 | guessed |
| cartridge SRAM | 0045 | 1 | vision flags | Bit flags for the vision in progress: bit 0 and bit 7 come from per-vision tables in the ROM, bits 1-2 copy two settings bits from the file record (017A) | bitflags | likely |
| cartridge SRAM | 0046 | 2 | restart X | Horizontal position where Klonoa restarts (checkpoint), in pixels x16 of a map table entry | u16le | likely |
| cartridge SRAM | 0048 | 2 | restart Y | Vertical position where Klonoa restarts (checkpoint) | u16le | likely |
| cartridge SRAM | 004a | 2 | taken-object flags | Two bytes of bit flags for objects already used up in this vision (set as objects are taken; zeroed at vision start) | bitflags | guessed |
| cartridge SRAM | 004c | a | checkpoint scroll state | Copy of the screen scroll/camera state at the last checkpoint, restored when the vision resumes (default 00..00, 02 00, FF FF) | bytes/u16le | likely |
| cartridge SRAM | 0056 | 1 | unknown 0056 | Zeroed at vision start; no other use found | u8 | guessed |
| cartridge SRAM | 0057 | 1 | objects at last life | Copy of the second taken-object byte (004B) made when a life is lost | u8 | likely |
| cartridge SRAM | 0058 | 1 | hearts at last life | Hearts value copied when a life is lost (always 3) | u8 | likely |
| cartridge SRAM | 0059 | 1 | lives copy | Second copy of the lives count (0043), refreshed at vision start and on each lost life | u8 signed | confirmed |
| cartridge SRAM | 005a | 5 | unknown 005A-005E | Zeroed at vision start; no other use found | bytes | guessed |
| cartridge SRAM | 005f | 1 | unknown 005F | A flag zeroed at vision start and tested by the in-vision code | u8 | guessed |
| cartridge SRAM | 0060 | 1 | entry point | Which entry of the vision to start from (01 = vision start) | u8 | likely |
| cartridge SRAM | 0061 | 1 | vision number | The vision in progress: high digit = world, low digit = vision (11 = VISION 1-1). 61 and 62 are two special visions that never keep a mid-vision record | u8 (two hex digits) | confirmed |
| cartridge SRAM | 0062 | 1e | unused | Past the end of the 32-byte mid-vision record; never written | zero | confirmed |
| cartridge SRAM | 0080 | 40 | file slot 1 | Saved game file 1: marker FE FE then a 60-byte progress record with the same layout as the current-game record at 0140 (fields below). Written by the file-save screen; empty (zero) in all states made so far | record | confirmed |
| cartridge SRAM | 00c0 | 40 | file slot 2 | Saved game file 2, same layout as file slot 1 | record | confirmed |
| cartridge SRAM | 0100 | 40 | file slot 3 | Saved game file 3, same layout as file slot 1 | record | confirmed |
| cartridge SRAM | 0140 | 2 | current-game marker | FE FE = the current-game progress record below is valid | u16le magic | confirmed |
| cartridge SRAM | 0142 | 6 | world 1 best dream stones | Best number of dream stones collected in each of visions 1-1 to 1-6 (one byte each, 0-30) | u8 x6 | likely |
| cartridge SRAM | 0148 | 1 | world 1 stone total | Best total of dream stones over world 1 (180 = all) | u8 | likely |
| cartridge SRAM | 0149 | 1 | file number | Which file slot (0-2) this record was last saved to or loaded from | u8 | confirmed |
| cartridge SRAM | 014a | 7 | world 2 stones | Best dream stones for visions 2-1..2-6 (6 bytes) and world 2 total (1 byte) | u8 x7 | likely |
| cartridge SRAM | 0151 | 1 | progress | Furthest vision unlocked: high digit world, low digit vision (11 = 1-1 at a new game); FF = all main visions cleared. Shown on the file screen | u8 (two hex digits) | confirmed |
| cartridge SRAM | 0152 | 7 | world 3 stones | Best dream stones for visions 3-1..3-6 and world 3 total | u8 x7 | likely |
| cartridge SRAM | 0159 | 1 | completion flags | Bits 0-4: world 1-5 has all 180 dream stones; bit 5: set once all extra visions are cleared | bitflags | likely |
| cartridge SRAM | 015a | 7 | world 4 stones | Best dream stones for visions 4-1..4-6 and world 4 total | u8 x7 | likely |
| cartridge SRAM | 0161 | 1 | lives carried | Lives carried between visions; becomes the lives count at the next vision start. 3 at a new game. Shown on the file screen | u8 | confirmed |
| cartridge SRAM | 0162 | 7 | world 5 stones | Best dream stones for visions 5-1..5-6 and world 5 total | u8 x7 | likely |
| cartridge SRAM | 0169 | 1 | extra visions cleared | Bit n set = extra vision 6-(n+1) cleared; the file screen shows how many of the six are set | bitflags | likely |
| cartridge SRAM | 016a | 7 | extra-vision stones | Best dream stones for the extra visions (6 bytes) and their total | u8 x7 | likely |
| cartridge SRAM | 0171 | 1 | last vision played | Number of the vision played last (same coding as 0061) | u8 (two hex digits) | likely |
| cartridge SRAM | 0172 | 4 | best time, vision 61 | Best clear time of special vision 61, in frames (75 per second) as a 32-bit value stored high word first; new game value 270000 = 60:00 | u16le hi, u16le lo | likely |
| cartridge SRAM | 0176 | 4 | best time, vision 62 | Best clear time of special vision 62, same coding as 0172 | u16le hi, u16le lo | likely |
| cartridge SRAM | 017a | 1 | settings bits | Bits 0-2: game setting bits saved with the file (bits 1-2 are copied into the vision flags at 0045) | bitflags | guessed |
| cartridge SRAM | 017b | 3 | unknown 017B-017D | Part of the 60-byte record; no use found | bytes | guessed |
| cartridge SRAM | 017e | 2 | unused | Past the end of the record (marker + 60 bytes); never written | zero | confirmed |
| cartridge SRAM | 0180 | 80 | unused | Inside the wiped area but never written | zero | confirmed |
| cartridge SRAM | 0200 | 7e00 | unused | Never touched by the game (the cartridge has 8 KB; the rest of this dump is mirror/padding) | zero | likely |
| built-in EEPROM | 0000 | 7 | shared-table ages | Age of each of the seven entries in a table that several games share in the console's built-in memory: 0 = just used, rising to 6. Written on every power-on | u8 x7 | likely |
| built-in EEPROM | 0007 | 5 | shared-table header rest | Rest of the table header; not changed by this game | bytes | guessed |
| built-in EEPROM | 000c | 2 | game key | Key of this game's entry in the shared table (0001) | u16le | confirmed |
| built-in EEPROM | 000e | a | game entry data | Ten fixed bytes copied from the ROM (03 BE FC DD B1 00 00 00 00 00) the first time; on later boots the game reads them back. Purpose not found | bytes | likely |

## Saved fields (7)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-10007 | 8 | sram_signature | code 4000:F2BE; diff boot->a test save; boot-time reads pc 4000:F2D7 | 4000:F2BE |
| 0x10040-10041 | 2 | sram_midvision_marker | code 4000:F34F/F3DF/F3FC; diff test saves, test saves | 4000:F332,4000:F3FC |
| 0x10042-10061 | 32 | sram_midvision_record | code 4000:F332 ax=0 si=13e0 cx=10h; boot-time reads pc 4000:F32A (load) | 4000:F332 |
| 0x10080-100bf | 64 | sram_file_slot1 | code 4000:F332/F302 ax=1 | 4000:F332 |
| 0x100c0-100ff | 64 | sram_file_slot2 | code ax=2 | 4000:F332 |
| 0x10100-1013f | 64 | sram_file_slot3 | code ax=3 | 4000:F332 |
| 0x10140-1017f | 64 | sram_current_game | code ax=4 (4000:24AA save; 4000:101B, 265B, 294B load); diff test saves | 4000:F332 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 4000:F2BE | sram_check_signature | sram_signature,  wipe 10008-101ff |
| 4000:F302 | sram_load_block | RAM 13e0.. (ax=0,  caller di/cx) or 01480-014bb (ax=1..4) |
| 4000:F332 | sram_save_block | sram 10040+ax*40h: FEFE + 60 bytes (ax=1..4) or caller si/cx (ax=0) |
| 4000:F360 | sram_scan_file_slots | RAM 1316-1319 (slot used),  131a (count),  1332+ (file screen: vision,  lives,  extra count) |
| 4000:F3DF | sram_midvision_valid | returns 1 when 10040 = FEFE |
| 4000:F3FC | sram_clear_midvision | sram_midvision_marker = 0 |
| 4000:F940 | file_save_to_slot | 01487,  file slot [131c]+1 |
| 4000:F77F | file_load_from_slot | 01480 record,  012d8 |
| 4000:AD25 | new_game_init_record | 01480-014bb (zero,  times 270000,  lives 3,  progress 11) |
| 4000:AD5F | vision_clear_update | 148f,  149f,  1480 stone table,  1497,  14a7,  14af,  14b0-14b8 |
| 4000:AF67 | vision_start_init | 13e0-13ff (hearts 3,  lives from 149f,  restart position,  defaults) |
| 4000:2409 | vision_start_and_save | 13fe (from 12d8),  13e3; saves mid-vision record and current-game record |
| 4000:2762 | lose_life | 13e1 dec,  13e0=3,  13f5-13f7; saves mid-vision record or clears marker on game over |
| 4000:B0BB | checkpoint_copy_scroll | 13ea-13f3 |
| 4000:AC60 | ieep_register_game | internal EEPROM entry key 1 (bytes 0c-17),  ages 00-06 |
| 4000:EB54 | ieep_write_entry | internal EEPROM words 6*n..6*n+5 |
| 4000:EB82 | ieep_read_word | DX |

# Front Mission: save map

Part of [Front Mission](Front-Mission#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (34 fields, 19 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 16674 | work memory | Game working memory used while playing (mech records, name list, inventory, map and battle buffers). Not save data: it is wiped when the game returns to the title after a suspend, and the save routines copy the parts they need out of it | - | confirmed |
| cartridge SRAM | 4122 | 3016 | unused gap | Not written by any save routine; zero in every natural save | - | likely |
| cartridge SRAM | 4cea | 3008 | suspend: battle units | Battle unit table of the suspended battle: 32 units of 94 bytes each (player and enemy mechs on the map). Copied as a whole from the in-battle unit table and copied back on CONTINUE. Not covered by the checksum | raw 32 x 94-byte records | confirmed |
| cartridge SRAM | 4cea+n*5e+01 | 3 | suspend: unit map position (per unit) | Bytes that change when a unit moves on the map; most likely its map position | u8 x3 | guessed |
| cartridge SRAM | 58aa | 2 | suspend: turn number | Current turn number of the suspended battle | u16le | confirmed |
| cartridge SRAM | 58ac | 4 | suspend: battle view state | Four battle state bytes (RAM 15d1-15d4); the last two are set to 5 and 6 at the start of a battle | u8 x4 | guessed |
| cartridge SRAM | 58b0 | 2 | suspend: map cursor | Map cursor column and row; on CONTINUE the screen position is derived from them (2*col-26, 2*row-17) | u8 x2 | likely |
| cartridge SRAM | 58b2 | 64 | suspend: extra table copy | Copy of the 64-byte table kept at 7e4e (see below); all zero in the natural saves | raw | confirmed |
| cartridge SRAM | 58f2 | 7424 | LOAD GAME slots 1-4 | Four normal save slots of 0x740 bytes at 58f2, 6032, 6772, 6eb2, same layout as the suspend record at 75f2. Empty (all zero) in the natural save, which only holds a suspend | 4 x record | confirmed |
| cartridge SRAM | 75f2 | 2 | record checksum | Checksum of the record: 16-bit sum of the 0x39f little-endian words that follow (record bytes +2..+0x73f). Checked for each used slot at power-on; a bad sum marks the slot empty | u16le sum16 | confirmed |
| cartridge SRAM | 75f4 | 4 | money | Money (credits), capped at 0xFFFFFF | u32le | confirmed |
| cartridge SRAM | 75f8 | 16 | hero name | Name of the main character as entered on the pilot name screen , zero padded. Shown in the LOAD GAME list | ascii, zero padded | confirmed |
| cartridge SRAM | 7608 | 12 | progress flags | Six 16-bit story/progress flag words. A new game sets the first word to 0x20; bits 0-1 are cleared at mission end, bit 1 is cleared on load | u16le x6 bitflags | likely |
| cartridge SRAM | 7614 | 30 | turns per mission | Number of turns each finished mission took (one byte per mission, 0xff if 256 or more) | u8 x30 | likely |
| cartridge SRAM | 7632 | 1 | mission number | Current mission number, counting from 0. Its value plus 1 also forms the high byte of the slot-used word | u8 | confirmed |
| cartridge SRAM | 7633 | 1 | mission part | Sub-stage index within the mission; it selects the area value kept at record +0x3f8 and in the slot-used word | u8 | likely |
| cartridge SRAM | 7634 | 17 | unknown block 1602 | 17 bytes copied from RAM 1602 | raw | guessed |
| cartridge SRAM | 7645 | 456 | mech records | 19 mech (wanzer) records of 24 bytes, packed from the 26-byte mech table: word +0, byte +2 (slot number 1-19), word +3, bytes +0f..+19, bytes +05..+0c. Two mechs are filled at the first battle | packed records | confirmed |
| cartridge SRAM | 780d | 171 | mech names | 19 mech names of 9 bytes each, ended with @ and zero padded | ascii, @ terminated, 9-byte slots | confirmed |
| cartridge SRAM | 78b8 | 306 | pilot records | 18 pilot records of 17 bytes (pilots 1-18): pilot id word (0 = not in the party), a second word, 5 attribute bytes, then four experience words; the rest of each pilot comes from ROM on load | u16le,u16le,u8 x5,u16le x4 | confirmed |
| cartridge SRAM | 79ea | variable | parts inventory (variable length) | Inventory counts: one byte per item number 0-861, but only for items whose ROM item entry has attribute bit 1 clear, so the length is fixed per ROM but not stored. All zero in the natural save | u8 per item | confirmed |
| cartridge SRAM | after inventory | 1 | area value | Area value for the current mission part (RAM 15d5); also the low byte of the slot-used word | u8 | likely |
| cartridge SRAM | after area | 84 | three-word table | 14 entries of three 16-bit words, purpose unknown (RAM 1941, 195f, 197d arrays); on load the 195f/197d pair feeds a pilot record | u16le x3 x14 | guessed |
| cartridge SRAM | rest of record | variable | padding | Rest of the 0x740-byte record is zero | - | confirmed |
| cartridge SRAM | 7d32 | 8 | format signature | Signature 22 22 55 55 88 88 aa aa. If it is missing when the game first saves, the whole save area 58f2-7d31 is cleared and the slot table reset | u16le x4 | confirmed |
| cartridge SRAM | 7d3a | 10 | slot-used words | One word per record (LOAD GAME slots 1-4, then the suspend at 7d42): 0 = empty, else (mission number+1)*256 + area value. The suspend word is cleared as soon as the suspend is resumed, so a suspend can be continued once | u16le x5 | confirmed |
| cartridge SRAM | 7d44 | 4 | slot level | Level shown in the LOAD GAME list for slots 1-4 (copy of 7d48 at save time) | u8 x4 | likely |
| cartridge SRAM | 7d48 | 1 | last computed level | Level computed from the four experience words of the last pilot record at save time | u8 | likely |
| cartridge SRAM | 7d49 | 259 | unused gap | Not written by the save routines; zero | - | likely |
| cartridge SRAM | 7e4c | 1 | title menu mode | 0 = no save, 1 = LOAD GAME slots exist, 2 = suspend data exists (CONTINUE offered) | u8 | confirmed |
| cartridge SRAM | 7e4d | 1 | last slot | Last used LOAD GAME slot (0-3), for the menu cursor | u8 | confirmed |
| cartridge SRAM | 7e4e | 64 | extra table | 64-byte table copied into the suspend data at 58b2; zero in all natural saves; no other writer found | raw | guessed |
| cartridge SRAM | 7e8e | 370 | unused | Zero | - | likely |
| console EEPROM | 0000 | 2048 | not used | The game does not write the console EEPROM (identical to the blank one) | - | confirmed |

## Saved fields (10)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x175f2-17d31 | 1856 | sram_suspend_record | code f000:acfe/f000:b03d; recomputed checksum s87,s90,s101 | f000:acfe |
| 0x175f2-175f3 | 2 | sram_record_sum | code f000:ad61; recomputed | f000:acfe |
| 0x14cea-158a9 | 3008 | sram_suspend_units | code f000:b2f5/f000:b37e; diff s87->s101 | f000:b2f5 |
| 0x158aa-158b1 | 8 | sram_suspend_state | code f000:b2f5/f000:b37e; diff turn 4->5 | f000:b2f5 |
| 0x158b2-158f1 | 64 | sram_suspend_extra | code f000:b2f5 | f000:b2f5 |
| 0x17d32-17d39 | 8 | sram_signature | code f000:ad94 | f000:ad94 |
| 0x17d3a-17d43 | 10 | sram_slot_used | code f000:acfe,f000:ab30,f000:b415 | f000:acfe,f000:ad94,f000:ab30,f000:b415 |
| 0x17d44-17d48 | 5 | sram_slot_level | code f000:af14,f000:acfe | f000:af14,f000:acfe |
| 0x17e4c | 1 | sram_menu_mode | code f000:ab30 | f000:ab30,f000:acfe,f000:ad94 |
| 0x17e4d | 1 | sram_last_slot | code f000:acfe | f000:acfe,f000:ab30,f000:ad94 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| f000:acfe | save_record(slot AL 0-3, 4=suspend) | sram_slot_used, sram_menu_mode, sram_last_slot, record 158f2+0x740*slot, sram_record_sum, sram_slot_level |
| f000:ad94 | format_save_area_if_unsigned | sram_signature, 158f2-17d31 cleared, sram_slot_used, sram_menu_mode, sram_last_slot |
| f000:afb3 | ser_money_and_name | record +02..+15 |
| f000:ae28 | ser_progress | record +16..+52 |
| f000:ae73 | ser_mechs | record +53..+2c5 |
| f000:af14 | ser_pilots | record +2c6..+3f7,  sram 7d48 |
| f000:af86 | ser_inventory | record +3f8.. (variable) |
| f000:afe6 | ser_area_and_table | record tail |
| f000:b2f5 | save_suspend | record 4 via acfe,  14cea-158f1 |
| f000:b37e | load_suspend | RAM 0a00,  15c0,  15d1-15d4,  1613-1616,  SRAM 7e4e; then b03d(4) |
| f000:b03d | load_record(slot) | RAM via b24b, b0c2, b10d, b1ae, b215, b27e |
| f000:ab30 | check_slots_at_boot | sram_slot_used (cleared if bad sum),  sram_menu_mode,  sram_last_slot |
| f000:acc9 | verify_record_sum | - |
| f000:ac4e | build_load_list | RAM 0a00 list (used word,  level,  16-byte name per slot) |
| f000:b415 | after_load_fixup | clears sram 7d42 after suspend resume; 15ca,  15d8 bit1 |
| f000:9bf1 | mission_end | 15e4[mission]=turn,  15d8&=~3,  15c7++ |
| f000:4b03 | money_add | money 1929 (cap 0xffffff) |
| f000:4b2f | money_sub | money 1929 (floor 0) |
| f000:53b7 | pilot_level | - |
| f000:5513 | set_area_value | 15d5 |
| f000:5cb5 | new_game_progress_init | 15c7=0, 15c8=0, 15e4[]=0, 15d8=0x20 |

# Kidou Senshi Gundam Vol. 2: Jaburo: save map

Part of [Kidou Senshi Gundam Vol. 2: Jaburo](Kidou-Senshi-Gundam-Vol-2-Jaburo#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (23 fields, 8 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 32 | unused | Kept across power-on but never written or read by the game; always zero | - | confirmed |
| cartridge SRAM | 0020 | 16 | signature | Save signature, the text Gundam2_0716_00 plus a zero byte. Checked at every power-on; if any of the first 15 bytes differ, the whole save area is wiped and the signature rewritten | ascii | confirmed |
| cartridge SRAM | 0030 | 1 | record in use | 1 when the main save record holds a game; the title menu then starts with the cursor on Load | u8 bool | confirmed |
| cartridge SRAM | 0031 | 1 | current episode | Episode number the game resumes at (16 at the start of this volume, at most 30); load rejects values outside 13-30 | u8 | confirmed |
| cartridge SRAM | 0032 | 1 | furthest episode | Furthest episode reached (12 = none yet, 31 = final episode finished); load accepts 12 or 16-31 | u8 | confirmed |
| cartridge SRAM | 0033 | 1 | last mission result | Number of the last mission-ending branch taken (0-15), read by the story scripts | u8 | likely |
| cartridge SRAM | 0034 | 1 | Vol  1 bonus flag | 1 when clear data from Vol. 1 (Side 7) was found in the console's shared memory at the start, and also set when this volume is finished | u8 bool | likely |
| cartridge SRAM | 0035 | 1 | menu selection | Copy of a value chosen in the episode menu, kept with the episode number | u8 | guessed |
| cartridge SRAM | 0036 | 1 | game cleared | 1 once the final episode has been finished (written directly at the clear save, never from play state); read back by the story scripts | u8 bool | likely |
| cartridge SRAM | 0037 | 1 | clear data exported | 1 when the clear record was written successfully to the console's shared memory for the next volume | u8 bool | likely |
| cartridge SRAM | 0038 | 2 | points A this episode | Points of the first kind earned in the current episode (added from defeated enemies, with a bonus when behind kind B), capped at 9999 | u16le | likely |
| cartridge SRAM | 003a | 2 | points A total | Running total of points A, added at each episode end, capped at 9999; used in battle and passed to the next volume as total/100 | u16le | likely |
| cartridge SRAM | 003c | 2 | points B this episode | Points of the second kind earned in the current episode (bonus when behind kind A), capped at 9999 | u16le | likely |
| cartridge SRAM | 003e | 2 | points B total | Running total of points B, capped at 9999; used in battle and passed to the next volume as total/100 | u16le | likely |
| cartridge SRAM | 0040 | 2 | points C this episode | Points of the third kind earned in the current episode, capped at 9999 | u16le | likely |
| cartridge SRAM | 0042 | 2 | points C total | Running total of points C, capped at 9999; used in battle and passed to the next volume as total/100 | u16le | likely |
| cartridge SRAM | 0044 | 2 | crew trust | Crew trust gauge 0-100: starts at 50, raised by battle and story events; 80 or more at a mission end sets a bonus story flag | u16le | likely |
| cartridge SRAM | 0046 | 185 | story flags | One byte per story event flag (0 or 1), flag n at 0046+n; set at mission ends and story events | u8 x185 | confirmed |
| cartridge SRAM | 00ff | 207 | backup record | Exact copy of the main record 0030-00fe, made after every save; if the main record fails the load checks it is restored from here, else both are cleared | same as 0030 | confirmed |
| cartridge SRAM | 01ce | 207 | second record | A second record area with the same layout; the load and save routines accept it, but no caller that uses it was found and it stayed empty in all play | same as 0030 | likely |
| cartridge SRAM | 029d | 16 | unused | Kept across power-on but never written; always zero | - | likely |
| cartridge SRAM | 02ad | 32083 | work memory | The game's working memory (it runs with its data segment in the cartridge memory). Cleared at every power-on, so not part of the save | - | confirmed |
| built-in EEPROM | shared area | 8 | cross-volume record | Record kept in the console's shared memory for the Gundam series: bytes 0-3 come from Vol. 1 (any nonzero first byte gives the Vol. 1 bonus); at the final clear this game writes bytes 4-7: points A, B and C totals divided by 100 (at least 1) and an all-episodes flag | u8 x8 | guessed |

## Saved fields (4)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10020 | 16 | sram_signature | code b63c:01ca; boot-time reads a test save | b63c:01ca (copy from ROM 4000:0000) |
| 0x10030 | 0xcf | sram_record_main | code faad:0059; diff test saves; boot-time reads a test save | faad:0059,faad:030e |
| 0x100ff | 0xcf | sram_record_backup | code faad:0204 / faad:030e; a test save equal | faad:0204 |
| 0x101ce | 0xcf | sram_record_second | code faad:0074/022e | faad:0059 (arg 1) |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| faad:0059 | save_record | sram_record_main(or second), sram_record_backup, shared_record_buf |
| faad:0204 | backup_main_record | sram_record_backup |
| faad:021c | load_record_and_check | work 1105-1109, 110f, 0cf4+e, 14bb+b9 |
| faad:030e | load_with_repair | sram_record_main |
| faad:0006 | read_shared_record | shared_record_buf, vol1_bonus(1108), 1110 |
| b63c:01ca | check_signature_or_wipe | sram 0000-7fff |
| fa57:0490 | title_menu_init | menu cursor 51d7 |
| b6a38 | update_furthest_episode | furthest_episode, 1112, 1114 |
| c08ee | add_points | points_a/b/c_episode |
| b6f8d | episode_end_totals | points_a/b/c_total |
| b6876 | episode_start_reset | points_*_episode, 1400+b9 |
| b67fe | set_story_flag | story_flags |
| b5f7:0431 | far_copy | any |
| fd20:0004 | far_memcpy | any |
| fd24:000e | far_memset | any |
| b400:19b6 | shared_memory_read | buffer |
| b400:19da | shared_memory_write | console shared memory (service 0b) |

# Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!: save map

Part of [Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (34 fields, 14 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | da0 | work area | Scratch memory the game uses while running (map and screen buffers); rewritten constantly during play, not part of any save file | bytes | likely |
| cartridge SRAM | da0 | 260 | unused 0da0 | Never written in any observed state | - | likely |
| cartridge SRAM | 1000 | 20 | signature 1 | Format signature text '01-11-27 V1.50 BANDAI / STING '. If it (or the second copy) does not match, the whole save area 1000-792C is erased and the signatures rewritten | ascii | confirmed |
| cartridge SRAM | 1020 | 1 | last slot | Number of the slot used for the last save or load (0 = file 1 .. 4 = file 5); the file list opens on this slot | u8 | confirmed |
| cartridge SRAM | 1021 | a | slot checksums | One checksum per file (5 x 16-bit): sum of all 0xA80 bytes of that file's block | u16le x5 | confirmed |
| cartridge SRAM | 102b | 1 | slot status | File status byte. Low 4 bits non-zero = file in use (the save writes 2); bit 0x10 is set at power-on if both copies of the file fail the checksum (damaged) | u8 bitflags | confirmed |
| cartridge SRAM | 102c | 1 | scenario | Scenario (chapter) number counted from 0; 0 shows as 'chapter 1' (だい1わ) in the file list | u8 | likely |
| cartridge SRAM | 102d | 1 | unknown cc4f | Unknown campaign byte (compared with 3 by 4000:44e5) | u8 | guessed |
| cartridge SRAM | 102e | 1 | year | Year of the campaign (1 = year 1) | u8 | confirmed |
| cartridge SRAM | 102f | 1 | month | Month counted from 0 (3 = 4th month) | u8 | confirmed |
| cartridge SRAM | 1030 | 2b | campaign state a | Other campaign values (counters that change every month, a copy of year/month kept for a later restore at +0x2A..+0x2C, restored by 4000:bf40) | bytes | guessed |
| cartridge SRAM | 105b | 10 | player name | Player (lord) name, 8 full-width characters | sjis x8 | confirmed |
| cartridge SRAM | 106b | 2 | gold | Money (G) | u16le | confirmed |
| cartridge SRAM | 106d | 2 | unknown cc9a | Unknown 16-bit value; new game sets 50, saved value 38 | u16le | guessed |
| cartridge SRAM | 106f | 2 | unknown cc9c | Unknown 16-bit value; new game sets 0, became 1 after one month | u16le | guessed |
| cartridge SRAM | 1071 | fa | campaign state b | Rest of the campaign block (lists with 0xFF = empty, chapter-restart copies) | bytes | unknown |
| cartridge SRAM | 116b | 400 | table d000 | Table of 32 records of 32 bytes (first byte 0xFF = empty record). Filled records hold map coordinates (16-bit X at +8, Y at +10); likely units or armies on the map | records 32x0x20 | guessed |
| cartridge SRAM | 156b | 440 | table d400 | Table of 34 records of 32 bytes (first byte = id, 0xFF = empty). Records change position and values month to month and a new record appeared after a month; likely the generals (しょうぐん) and their troops | records 34x0x20 | guessed |
| cartridge SRAM | 19ab | 100 | table d840 | Table of 16 records of 16 bytes; byte +0xD of every record drops by 1 each month; likely the castles (しろ) with owner and a monthly counter | records 16x0x10 | guessed |
| cartridge SRAM | 1aab | a80 | file 2 | File 2, same layout as file 1 (102B-1AAA) | as file 1 | confirmed |
| cartridge SRAM | 252b | a80 | file 3 | File 3, same layout | as file 1 | confirmed |
| cartridge SRAM | 2fab | a80 | file 4 | File 4, same layout | as file 1 | confirmed |
| cartridge SRAM | 3a2b | a80 | file 5 | File 5, same layout | as file 1 | confirmed |
| cartridge SRAM | 44a0 | b | backup header gap | Gap in front of the backup copy (the header is not backed up); never written | - | likely |
| cartridge SRAM | 44ab | 3480 | backup files | Backup copy of all five files (each file's copy sits 0x3480 bytes after it). It has no checksums of its own: at power-on a file whose checksum fails is restored from this copy and checked again | as files 1-5 | confirmed |
| cartridge SRAM | 7920 | b | unused 7920 | Never written in any observed state | - | likely |
| cartridge SRAM | 792b | 1 | resume flag | Flag tested on the title screen; cleared when no file is in use | u8 | guessed |
| cartridge SRAM | 792c | 1 | unknown 792c | Unknown; only cleared by the format wipe | u8 | unknown |
| cartridge SRAM | 792d | 2 | live flags | Running flag word (0x8000 set at start-up, other bits set and cleared during play); not part of a file | u16le bitflags | likely |
| cartridge SRAM | 792f | 2 | live counters | Two running counters (start values set at start-up, added to during play); the month routine reads the second one | u8 x2 | guessed |
| cartridge SRAM | 7931 | 2 | carried value | A 16-bit value copied from work memory (014C) and read back at power-on | u16le | likely |
| cartridge SRAM | 7933 | 69d | unused 7933 | Never written in any observed state | - | likely |
| cartridge SRAM | 7fd0 | 20 | signature 2 | Second copy of the format signature | ascii | confirmed |
| cartridge SRAM | 7ff0 | 10 | unused 7ff0 | Never written | - | likely |

## Saved fields (19)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-1003f | 64 | sram_0000 | - | 3 |
| 0x10040-10041 | 2 | sram_0040 | - | 3 |
| 0x10042-10a3f | 2558 | sram_0042 | - | 4 |
| 0x11000-1101f | 32 | sram_1000 | - | 2 |
| 0x1792b | 1 | sram_792b | - | 2 |
| 0x1792c | 1 | sram_792c | - | 1 |
| 0x1792d-1792e | 2 | sram_792d | - | 6 |
| 0x1792f | 1 | sram_792f | - | 2 |
| 0x17930 | 1 | sram_7930 | - | 3 |
| 0x17931-17932 | 2 | sram_7931 | - | 1 |
| 0x17fd0-17fef | 32 | sram_7fd0 | - | 1 |
| 0x11020 | 1 | sram_last_file | code 4000:c148, 4000:c1c8 write; 2000:d6ba reads; diff test saves | 4000:c13a,4000:c1bd |
| 0x11021-1102a | 10 | sram_file_checksums | recomputed on test saves; code 4000:c1a4 | 4000:c13a |
| 0x1102b+a80*n | 1 | sram_file_status | code 4000:c153, c108; c261 test | 4000:c13a,4000:c0c0 |
| 0x1102c-1105a | 47 | sram_file_campaign_a | code 4000:c160 MOVSB from cc4e | 4000:c13a |
| 0x1105b-1116a | 272 | sram_file_campaign_b | code 4000:c16d MOVSB from cc88 | 4000:c13a |
| 0x1116b-119aa | 2112 | sram_file_tables | code 4000:c17b MOVSB from d000 | 4000:c13a |
| 0x119ab-11aaa | 256 | sram_file_castles | code 4000:c189 MOVSB from d840 | 4000:c13a |
| 0x144ab-1791f | 13428 | sram_backup_files | code 4000:c1b6 (save), 4000:c0fa (restore) | 4000:c13a |

## Game code that changes saved values (25)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_0000_etc *(guessed)* | sram_0000, sram_0040, sram_0042 |
| 4000:1ec0 | set_sram_792d_etc_const *(guessed)* | sram_792d, sram_792f, sram_7930 |
| 4000:1edd | copy_into_sram_7931 *(guessed)* | sram_7931 |
| 4000:1eee | copy_into_sram_7931_work *(guessed)* | sram_7931_work |
| 4000:1f13 | set_clear_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f29 | clear_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f3a | set_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f49 | clear_bits_sram_792d *(guessed)* | sram_792d |
| 4000:1f5b | add_to_sram_792f_etc *(guessed)* | sram_792f, sram_7930 |
| 4000:c040 | load_sram_1000_etc_from_rom *(guessed)* | sram_1000, sram_792b, sram_792c, sram_7fd0 |
| 4000:c250 | set_sram_792b_const *(guessed)* | sram_792b |
| 4000:c13a | save_file | sram 1020,  1021+2n,  file n (102b+a80n) and backup (+3480) |
| 4000:c1bd (no function in project) | load_file | RAM cc4e,  cc88,  d000,  d840; sram 1020 |
| 4000:c0c0 | check_files_restore_backup | file bytes (restore from +3480),  status bit 0x10 |
| 4000:c114 | file_sum | - |
| 4000:c128 | file_address | - |
| 4000:c250 | any_file_used | sram 792b (cleared when none) |
| 4000:c22a | title_gold_preview | RAM cc98 |
| 4000:c040 | signature_check_or_wipe | sram 1000-792c (wipe),  1000,  7fd0 |
| 2000:d1d0 | new_game_init_money_date | RAM cc50=1,  cc51=3,  cc98=100,  cc9a=50,  cc9c=0,  cca5=0 |
| 4000:1f85 | set_month | RAM cc51,  f2c5 |
| 4000:beef | checkpoint_store | RAM cc77-cc79,  cd2e,  cd64-cd6a,  cd6b |
| 4000:bf40 | checkpoint_restore | RAM cc50,  cc51,  cc54,  cc98,  cc9a,  cc9c,  cca5,  ccab,  cd0e |
| 4000:b9fc | default_player_name | RAM cc88 |
| 2000:d694 | continue_entry | RAM f24e,  ceed,  e018 |

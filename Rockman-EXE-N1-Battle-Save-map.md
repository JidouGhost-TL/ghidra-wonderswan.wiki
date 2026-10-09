# Rockman EXE N1 Battle: save map

Part of [Rockman EXE N1 Battle](Rockman-EXE-N1-Battle#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (58 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 4096 | unused | Never written by the game; zero in every state | - | confirmed |
| cartridge SRAM | 1000 | 1138 | game save, copy B | Second copy of the game save block (same layout as 2000-2471); written right after copy A and read only when copy A fails its check | block | confirmed |
| cartridge SRAM | 1472 | 2958 | unused | Never written; zero | - | confirmed |
| cartridge SRAM | 2000 | 4 | game save: signature | Letters INTI marking a valid block | ascii | confirmed |
| cartridge SRAM | 2004 | 2 | game save: checksum | 16-bit sum of all payload bytes (200c-2471) | u16le | confirmed |
| cartridge SRAM | 2006 | 2 | game save: payload length | Payload size in bytes, 0x0466; must equal the size the game asks for | u16le | confirmed |
| cartridge SRAM | 2008 | 1 | game save: format byte 1 | Always 01; checked on load | u8 | confirmed |
| cartridge SRAM | 2009 | 1 | game save: format byte 2 | Always 02; written but not checked | u8 | confirmed |
| cartridge SRAM | 200a | 1 | game save: block number | Which save block this is: 00 = game save, 01 = system data block | u8 | confirmed |
| cartridge SRAM | 200b | 1 | game save: valid flag | Always 01; checked on load | u8 | confirmed |
| cartridge SRAM | 200c | 1 | navi value | Value stored with the navi id below; 50 (0x32) in the natural save, same default as a navi record built at game start | u8 | guessed |
| cartridge SRAM | 200d | 1 | navi id | Id of the navi in use; ids 200 and up are navis (200 = default) | u8 | likely |
| cartridge SRAM | 200e | 12 | program deck slots | 12 deck slots; each holds the number of the folder entry placed there, FF = empty. Slot 0 is FF; slots 1 and 2 hold the two chips shown on the program deck screen | u8 x12 (FF empty) | confirmed |
| cartridge SRAM | 201a | 60 | chip folder | 30 entries of 2 bytes: chip id, then the deck slot that entry is placed in (FF = none). Empty entries are 00 FF. test save: cannon, shotgun, cannon, shotgun, mini bomb, sword, recovery 50 (7 chips, as on screen) | u8 pairs x30 | confirmed |
| cartridge SRAM | 2056 | 2 | folder bytes | Cleared to 0 with the folder; 0 in all states | u8 x2 | unknown |
| cartridge SRAM | 2058 | 1 | unknown | Cleared to 0 at new game | u8 | unknown |
| cartridge SRAM | 2059 | 1 | unknown | Zero in all states | - | unknown |
| cartridge SRAM | 205a | 249 | chip collection | One byte per chip id 0-248: bit 7 = chip seen (counts toward the Data Library), bits 0-6 = number owned (max 9, max 1 for ids 200 and up). test save: cannon(1) and shotgun(4) 82, mini bomb(16), sword(23), recovery 50(119) 81 | bitflags + u7 count | confirmed |
| cartridge SRAM | 2153 | 249 | pack list | Chip ids that have chips in the pack (not in the folder), in id order, rest FF; rebuilt from the pack counts. All FF in a test save (all 7 chips are in the folder) | u8 list (FF end) | likely |
| cartridge SRAM | 224c | 249 | pack counts | Number of each chip id held in the pack | u8 x249 | likely |
| cartridge SRAM | 2345 | 14 | unknown | Zero in all states; start of a record handled by the routines at 6264:1573-16c7 | - | unknown |
| cartridge SRAM | 2353 | 8 | navi stats record A | Four 16-bit values copied from a record when the game starts; test save: 39, 0, 0, 0 | u16le x4 | guessed |
| cartridge SRAM | 235b | 2 | record A end marker | 0x8000 = not set | u16le | likely |
| cartridge SRAM | 235d | 1 | unknown | Set to 0 at game start | u8 | unknown |
| cartridge SRAM | 235e | 1 | unknown | Set to 1 at game start | u8 | unknown |
| cartridge SRAM | 235f | 78 | unknown | Zero in all states | - | unknown |
| cartridge SRAM | 23ad | 6 | list 1 | Six-entry list, FF = empty; game start puts 00 01 02 03 | u8 list (FF end) | guessed |
| cartridge SRAM | 23b3 | 6 | list 2 | Six-entry list, FF = empty; game start puts 00 | u8 list (FF end) | guessed |
| cartridge SRAM | 23b9 | 10 | navi stats record B | Five 16-bit values, 0x8000 = not set; test save: 39, 0, 0, 0, not set (same shape as record A) | u16le x5 | guessed |
| cartridge SRAM | 23c3 | 111 | unknown | Zero in all states; RAM 3733 is used as a structure pointer by 2000:c071 | - | unknown |
| cartridge SRAM | 2432 | 2 | unknown pair | Compared and stored together; second byte compared with 29 | u8 x2 | unknown |
| cartridge SRAM | 2434 | 1 | record counter | Counter, capped at 99 | u8 | likely |
| cartridge SRAM | 2435 | 1 | unknown | Zero in all states | - | unknown |
| cartridge SRAM | 2436 | 4 | record counters | Two counters capped at 999 | u16le x2 | likely |
| cartridge SRAM | 243a | 4 | unknown bytes | Four bytes read by the code at 3000:2b0f-2d1a and 3000:64ea-65cd | u8 x4 | unknown |
| cartridge SRAM | 243e | 4 | record counters | Four counters capped at 99 | u8 x4 | likely |
| cartridge SRAM | 2442 | 4 | record counters | Four counters capped at 99 | u8 x4 | likely |
| cartridge SRAM | 2446 | 16 | record counters | Eight counters capped at 999, added up at 3000:349b | u16le x8 | likely |
| cartridge SRAM | 2456 | 8 | record totals | Four running totals capped at 9999 | u16le x4 | likely |
| cartridge SRAM | 245e | 2 | money | Money in hundreds of zenny: 30 = 3000z shown on the PET and save screens | u16le (x100 zenny) | confirmed |
| cartridge SRAM | 2460 | 2 | unknown | test save: 39 (0x27) | u16le | unknown |
| cartridge SRAM | 2462 | 8 | unknown | Zero in all states | - | unknown |
| cartridge SRAM | 246a | 2 | play time ticks | Play-time tick counter; at 2100 it resets and adds one minute | u16le | confirmed |
| cartridge SRAM | 246c | 2 | play time minutes | Play time in minutes, stops at 5999 (99:59) | u16le | likely |
| cartridge SRAM | 246e | 1 | message seen flag | Set to 1 after a one-time message (text 0x418) is shown | u8 bool | likely |
| cartridge SRAM | 246f | 3 | unknown | Zero in all states | - | unknown |
| cartridge SRAM | 2472 | 9102 | unused | Never written; zero | - | confirmed |
| cartridge SRAM | 4800 | 3836 | system data, copy B | Second copy of the system data block (same layout as 5800-66fb) | block | confirmed |
| cartridge SRAM | 56fc | 260 | unused | Never written; zero | - | confirmed |
| cartridge SRAM | 5800 | 12 | system data: header | Same 12-byte header as the game save: INTI, checksum, length 0x0ef0, 01 02, block number 01, valid flag 01 | ascii+u16le+u8 | confirmed |
| cartridge SRAM | 580c | 128 | system data: records in use | Record numbers in use, in order (28 at first power-on: 7f down to 64), rest 00 | u8 x128 | likely |
| cartridge SRAM | 588c | 128 | system data: record pool | Pool of record numbers 00-7f; free numbers are taken from its end | u8 x128 | likely |
| cartridge SRAM | 590c | 1 | system data: records used | Number of records in use (0x1c = 28) | u8 | likely |
| cartridge SRAM | 590d | 1 | system data: pool size | Free record numbers left (0x64 = 100) | u8 | likely |
| cartridge SRAM | 590e | 3328 | system data: records | 128 records of 26 bytes; 28 default records are made at first power-on. Contents not yet decoded (possibly the net navi list) | record x128 | guessed |
| cartridge SRAM | 660e | 238 | system data: tail | Mostly FF with a few values near the end; not decoded | - | unknown |
| cartridge SRAM | 66fc | 6404 | unused | Never written; zero | - | confirmed |
| built-in EEPROM | 0000 | 2048 | internal EEPROM | Not used for game data: identical at power-on and after both saves | - | confirmed |

## Saved fields (23)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0842-1730 | 3823 | sram_580c | earlier round (static reset init; kept); = system data block payload, see sys_records_* | 5 |
| 0x0842-08c1 | 128 | sys_records_in_use | code 3000:0c4f; a test save | 3000:0c4f |
| 0x08c2-0941 | 128 | sys_record_pool | code 3000:0c15 | 3000:0c15 |
| 0x0942 | 1 | sys_records_used | code 3000:0bf6 | 3000:0bf6 |
| 0x0943 | 1 | sys_pool_size | code 3000:0bff,0c27 | 3000:0bff,3000:0c27 |
| 0x0944-1643 | 3328 | sys_records | code 3000:0c66 | 3000:0c6e,3000:0c8f |
| 0xf37c | 1 | navi_value | code 6264:07a3; default 60f8:0109 | 6264:07a6 |
| 0xf37d | 1 | navi_id | code 6264:0819; RAMWATCH a test save writer 6264:06e8 | 6264:06e8,6264:0828 |
| 0xf37e-f389 | 12 | deck_slots | code 6264:071a; RAMWATCH a test save writer 6264:0738 (swap) | 6264:06fa,6264:070b,6264:0713,6264:0738 |
| 0xf38a-f3c5 | 60 | chip_folder | code 6264:07c8; RAMWATCH a test save writers 6264:0ab5/0ac6 (swap) | 6264:07ea,6264:07f9,6264:0aa0 area |
| 0xf3c6-f3c7 | 2 | folder_bytes | code 6264:080a/0812 | 6264:080a,6264:0812 |
| 0xf3c8 | 1 | unk_f3c8 | code 6264:14f8 | 6264:14f8 |
| 0xf3ca-f4c2 | 249 | chip_collection | code 6264:016a/01da; RAMWATCH a test save clear 6264:01ac | 6264:01ac,6264:0184 |
| 0xf4c3-f5bb | 249 | pack_list | code 6264:02ab; RAMWATCH a test save fill 6264:0036 | 6264:0036,6264:00c4,6264:0128 |
| 0xf5bc-f6b4 | 249 | pack_counts | code 6264:0267; RAMWATCH a test save clear 6264:027c | 6264:027c |
| 0xf6c3-f6ce | 12 | navi_record_a | code 6264:15f3-165c | 6264:1602-165c |
| 0xf71d-f728 | 12 | lists_1_2 | code 6264:1599 | 6264:0004 via 1599 |
| 0xf729-f732 | 10 | navi_record_b | code 60f8:00c1-0100 (pointer RAM 2802); RAMWATCH a test save | 60f8:00c1-0100 |
| 0xf7a2-f7cd | 44 | record_counters | code 3000:0761,4b12,5a60,650f,684e; 2000:fe8a | see routines |
| 0xf7ce | 2 | money_x100 | code 2000:960e (x100 display) | - |
| 0xf7da | 2 | playtime_ticks | code 2000:99ba; RAMWATCH a test save-a test save writer 2997:004f | 2000:99ba |
| 0xf7dc | 2 | playtime_minutes | code 2000:99de | 2000:99de,2000:9a02 |
| 0xf7de | 1 | msg_seen_flag | code 2000:cae7 | 2000:cae7 |

## Game code that changes saved values (19)

| Address | Name | Updates |
|---|---|---|
| - | write_sram_580c *(guessed)* | sram_580c |
| f000:f800 reset | reset | sram_580c |
| f000:f8a9 | set_sram_580c_const *(guessed)* | sram_580c |
| 2000:0ea2 (20cd:01d2) | save_block_start | save_job (0e5c..) |
| 2000:10dd (20cd:040d) | save_block_write_step | SRAM header+payload copy A then copy B |
| 2000:0cf3 (20cd:0023) | save_block_check | returns 1 if a copy is valid |
| 2000:0fb6 (20cd:02e6) | save_block_load_start | save_job |
| 2000:0e22 (20cd:0152) | save_block_erase | SRAM header words of both copies set 0 |
| 3000:a9c4 site | save_menu_save | game save block 0 |
| 3000:0bb9 area | system_data_boot | RAM 0842-1730,  SRAM block 1 |
| 60f8:0014 | new_game_init | save_struct_ptr,  deck/folder/collection/pack/navi records |
| 6264:0004 | list_init_ff | list buffers |
| 6264:016a | chip_count_inc | chip_collection byte |
| 6264:01da | chip_add | chip_collection |
| 6264:02ab | pack_list_rebuild | pack_list |
| 6264:071a | deck_slot_set | deck_slots |
| 6264:07c8 | folder_init | chip_folder,  folder_bytes |
| 6264:1599 | navi_record_init | navi_record_a,  lists_1_2 |
| 2000:99b5 area | playtime_tick | playtime_ticks,  playtime_minutes |

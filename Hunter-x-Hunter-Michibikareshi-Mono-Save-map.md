# Hunter × Hunter: Michibikareshi Mono: save map

Part of [Hunter × Hunter: Michibikareshi Mono](Hunter-x-Hunter-Michibikareshi-Mono#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (44 fields, 16 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge EEPROM | 0x000 | 0x13E | slot AUTO SAVE | automatic save record; rewritten every time the game returns to the map and at event save points | record (see +rows) | confirmed |
| cartridge EEPROM | 0x13E | 0x13E | slot FILE I | manual save file I (START on the map, pick a file) | record (see +rows) | confirmed |
| cartridge EEPROM | 0x27C | 0x13E | slot FILE II | manual save file II | record (see +rows) | confirmed |
| cartridge EEPROM | 0x3BA | 0x13E | slot FILE III | manual save file III | record (see +rows) | confirmed |
| cartridge EEPROM | 0x4F8 | 0x308 | unused | never addressed by the save code; zero in every state | - | confirmed |
| cartridge EEPROM | +0x000 | 1 | slot marker | slot number + 1 (1 = AUTO SAVE, 2-4 = FILE I-III); the file counts as present only if this matches its slot; 0 = erased | u8 | confirmed |
| cartridge EEPROM | +0x001 | 1 | game state at save time | the running game state when the save was made (3 = map, 0x0A = save menu); overwritten on load | u8 | confirmed |
| cartridge EEPROM | +0x002 | 1 | resume state | game state the game continues in after loading (3 = map / story loop) | u8 | likely |
| cartridge EEPROM | +0x003 | 1 | month | in-game month (8 or 9) | u8 | confirmed |
| cartridge EEPROM | +0x004 | 1 | day | in-game day of month (31, then 1-4) | u8 | confirmed |
| cartridge EEPROM | +0x005 | 1 | hour | current in-game hour | u8 | confirmed |
| cartridge EEPROM | +0x006 | 1 | event start hour | hour at the start of the last event (time is never set earlier than this) | u8 | likely |
| cartridge EEPROM | +0x007 | 1 | minute | current in-game minute | u8 | confirmed |
| cartridge EEPROM | +0x008 | 1 | event start minute | minute at the start of the last event | u8 | likely |
| cartridge EEPROM | +0x009 | 1 | time points left | points left in the current day; each event subtracts its cost; the day ends at 0 | u8 | confirmed |
| cartridge EEPROM | +0x00A | 1 | Hunter points | Hunter route points 0-100 | u8 | likely |
| cartridge EEPROM | +0x00B | 1 | Spider points | Spider (Genei Ryodan) route points 0-100 | u8 | likely |
| cartridge EEPROM | +0x00C | 1 | Jenny points | Jenny route points 0-100 (not shown on screen) | u8 | likely |
| cartridge EEPROM | +0x00D | 1 | location | current map location (8 = 郊外 outskirts, 9 = 下町 downtown); shown in the load list | u8 | confirmed |
| cartridge EEPROM | +0x00E | 1 | location menu state | state of the location / event selection menu | u8 | guessed |
| cartridge EEPROM | +0x00F | 1 | character | current character index | u8 | likely |
| cartridge EEPROM | +0x010 | 1 | story event | current story event index | u8 | likely |
| cartridge EEPROM | +0x011 | 1 | event time cost | time points the current event costs (subtracted from +0x009) | u8 | likely |
| cartridge EEPROM | +0x012 | 18 | levels | level of each of 18 characters | u8[18] | likely |
| cartridge EEPROM | +0x024 | 36 | HP | hit points of each of 18 characters | u16le[18] | likely |
| cartridge EEPROM | +0x048 | 72 | money | money of each of 18 characters | u32le[18] | likely |
| cartridge EEPROM | +0x090 | 100 | items | item / auction catalogue table, one byte per item | u8[100] | likely |
| cartridge EEPROM | +0x0F4 | 13 | flags B | event flag bank B | bitflags | likely |
| cartridge EEPROM | +0x101 | 32 | flags A | event flag bank A | bitflags | likely |
| cartridge EEPROM | +0x121 | 1 | unknown | no reader or writer except the block copy (0) | u8 | guessed |
| cartridge EEPROM | +0x122 | 2 | event script segment | script bank of the running event (FFFF = none) | u16le | likely |
| cartridge EEPROM | +0x124 | 2 | event script position | position in the running event; FFFF = saved on the map. AUTO SAVE with a position resumes inside the event | u16le | confirmed |
| cartridge EEPROM | +0x126 | 2 | event argument | event engine argument word | u16le | likely |
| cartridge EEPROM | +0x128 | 2 | text record | current text record | u16le | likely |
| cartridge EEPROM | +0x12A | 1 | condition result | last story condition / choice result | u8 | likely |
| cartridge EEPROM | +0x12B | 1 | condition value | value used by the last condition | u8 | guessed |
| cartridge EEPROM | +0x12C | 2 | unknown | only block copies | u16le | guessed |
| cartridge EEPROM | +0x12E | 10 | scene layers | background picture layers of the current scene (5 words) | u16le[5] | likely |
| cartridge EEPROM | +0x138 | 1 | state 064A | 0 or 0x0F, set at new game | u8 | guessed |
| cartridge EEPROM | +0x139 | 1 | option setting | value set in the options menu | u8 | likely |
| cartridge EEPROM | +0x13A | 1 | linked-game bits | cleared-route bits copied from the console registry left by Hunter x Hunter: Sorezore no Ketsui | u8 | likely |
| cartridge EEPROM | +0x13B | 1 | status flags | bit 0 = day-4 route check done; bit 7 = reset the catalogue on load (new game) | bitflags | likely |
| cartridge EEPROM | +0x13C | 2 | magic | 0x55AA (bytes AA 55): file valid; 0 = erased. No checksum | u16le | confirmed |
| built-in EEPROM | 0x060 | 0x10 | console owner data (not a save) | the console's owner name area; read, never written by the game | - | confirmed |

## Saved fields (40)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0512 | 1 | slotMarker | slot+1 (save routine; 4000:5381/8211/a651 write, 5000:01f2 reads) | 13 |
| 0x0513 | 1 | gameState | main state 0..2 (4000:3000/323a) | 35 |
| 0x0514 | 1 | mode | game mode / scene state (4000:323a/4594 write; 4000:7f26/8211 read) | 12 |
| 0x0515 | 1 | month | in-game month; day 32 rolls to month 9 day 1 (4000:7a71); saved at slot+0x03; shown in load list | 2 |
| 0x0516 | 1 | day | in-game day (4000:7a71 increments, 4000:a6e4 per-day start table 6000:0006); slot+0x04; load list shows it | 5 |
| 0x0517 | 1 | hour | clock hour (COND 9; 4000:a6e4 and the text VM 5000:09b6 advance it) | 6 |
| 0x0518 | 1 | eventStartHour | hour at start of last event; 4000:5381 copies hour here after events and clamps hour to it | 6 |
| 0x0519 | 1 | minute | clock minute (COND 9) | 6 |
| 0x051a | 1 | eventStartMinute | minute at start of last event; pairs with 0518 (4000:5381) | 6 |
| 0x051b | 1 | timePoints | time points, start 100 (COND 8; each story event subtracts 10) | 8 |
| 0x051c | 1 | hunterPoints | Hunter points 0-100 (COND 5; written by the text VM 5000:09b6) | 7 |
| 0x051d | 1 | spiderPoints | Spider points 0-100 (COND 6) | 4 |
| 0x051e | 1 | jennyPoints | Jenny points 0-100 (COND 7; not shown) | 7 |
| 0x051f | 1 | location | current map location (8=outskirts,9=downtown); diff test saves; load list 4000:8772 draws from 08dd | 6 |
| 0x0520 | 1 | state0520 | 4000:6230/6450 read-modify-write | 8 |
| 0x0521 | 1 | character | current character index (4000:659c; read by the COND handler 5000:0683) | 2 |
| 0x0522 | 1 | storyEvent | story event index (4000:659c: = byte [065D+n], index into 6000:00D4) | 5 |
| 0x0523 | 1 | eventTimeCost | time points cost of current event; 4000:5381 subtracts it from 051b | 3 |
| 0x0524-0535 | 18 | level[18] | level per character (COND 2, base 0524; next table base 0536 bounds it to 18 entries) | 6 |
| 0x0536-0559 | 36 | hp[18] | HP per character, words (COND 3, base 0536; next base 055a: 18 entries) | 6 |
| 0x055a-05a1 | 72 | money[18] | money per character, 32-bit (COND 4, base 055a; next base 05a2: 18 entries) | 12 |
| 0x05a2-0605 | 100 | items[100] | catalogue / item table (base 05a2 4000:8211/9b24; FF reset on a new game 4000:8211); sub-ranges 05c8 (7000:3ce0), 05ee (4000:3363), 05fc (4000:910b) are taken separately | 8 |
| 0x0606-0612 | 13 | flagsB | event flag bank B, 104 bits (COND 1, base 0606; events use indices <= 99) | 4 |
| 0x0613-0632 | 32 | flagsA | event flag bank A, 256 bits (COND 0, base 0613; events use indices <= 249, so the bank is 32 bytes, not 57) | 5 |
| 0x0633 | 1 | unused0633 | only block copies (between flag bank A and the VM state) | 0 |
| 0x0634-0635 | 2 | eventSeg | event VM segment (5000:01f2/0523) | 8 |
| 0x0636-0637 | 2 | eventNode | event VM node pointer (5000:01f2) | 19 |
| 0x0638-0639 | 2 | eventArg | 5000:01f2 | 4 |
| 0x063a-063b | 2 | textRecord | current text record (5000:01f2 writes, 5000:0523/0539 read) | 4 |
| 0x063c | 1 | condResult | 5000:0539/0683 | 33 |
| 0x063d | 1 | condValue | 5000:0683 | 1 |
| 0x063e-063f | 2 | unused063e | only block copies | 4 |
| 0x0640-0648 | 9 | sceneLayers | scene layer state words 0640/0642/0644/0646/0648 (+0649), written by 4000:9295 and 5000:01f2, read by the redraw 5000:90f6 | 48 |
| 0x064a | 1 | state064a | 4000:a621/a651 (0 or 0F) | 5 |
| 0x064b | 1 | state064b | 4000:8fd7/a621; read by 4000:9a33 | 2 |
| 0x064c | 1 | linkBits | sorezore cleared-route bits from the console registry (4000:a738; COND 10) | 5 |
| 0x064d | 1 | flags64d | status bits; bit 7 = new-game catalogue reset (4000:5381/7b93/8211) | 3 |
| 0x064e | 1 | saveMagic | low byte of the 55AA magic word: 4000:8c39 writes word [064e]=55AA, 4000:8bde checks [08d0+13c]=55AA; slot+0x13C | 6 |
| 0x064f | 1 | saveMagicHi | high byte of the 55AA magic word (slot+0x13D) | 3 |
| 0x0650 | 1 | magic0650 | NOT saved: the record is 0512..064F (0x9F words); earlier rows put the magic here, disproven by 4000:8c39 | 2 |

## Game code that changes saved values (259)

| Address | Name | Updates |
|---|---|---|
| - | writes_8_vars_res_param_src_off_etc *(guessed)* | block_07a1(contains battle_nen_level_records), gfx_mod_first_sprite, gfx_mod_y, res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, scratch_0474 |
| 4000:0000 reset | reset | gameState, sys_frame_counter |
| 4000:0047 | set_gfx_sprite_table_addr_etc_const *(guessed)* | -, gfx_palette_addr, gfx_shade_lut_shadow, gfx_sprite_table_addr |
| 4000:0161 | writes_55_vars_slotMarker_etc *(guessed)* | -, battle_actor, battle_result, battle_slot_ids, block_07a1(contains battle_nen_level_records), clock0518, clock051a, condResult, dayIndex, eventArg, eventNode, eventNode_work, eventSeg, flagsA, flagsA_work, flagsB,  |
| 4000:0213 | set_snd_current_music_const *(guessed)* | snd_current_music |
| 4000:02e1 | set_gfx_scr1_map_addr_etc_const *(guessed)* | gfx_scr1_map_addr, gfx_scr2_map_addr |
| 4000:0420 | write_lib_scratch *(guessed)* | lib_scratch |
| 4000:0443 | write_lib_scratch *(guessed)* | lib_scratch |
| 4000:0451 | write_lib_scratch *(guessed)* | lib_scratch |
| 4000:0462 | io_lcd_scr2_window_on | lib_scratch |
| 4000:054d | writes_26_vars_slotMarker_etc *(guessed)* | clock0518, clock051a, condResult, dayIndex, eventArg, eventNode, eventSeg, flagsA, flagsB, hp[18], hunterPoints, items[100], jennyPoints, level[18], lib_scratch, linkBits, mode, money[18], saveState064e, sceneLayers, slo |
| 4000:0594 | res_ram_load | -, character, character_work, clock0518, clock051a, dayIndex, evt_story_order, flagsB, hour, hp[18], hunterPoints, items[100], jennyPoints, level[18], magic, menuIndex, minute, money[18], spiderPoints, state051f, state05 |
| 4000:0642 | add_sub_flagsA_etc *(guessed)* | -, flagsA, flagsA_work, lib_scratch, res_ram_param_dest |
| 4000:0730 | sys_number_to_digits | -, res_ram_param_dest, scratch_07b1, sys_number_value |
| 4000:0838 | sys_divide_multibyte | -, sys_number_value |
| 4000:0ab5 | writes_6_vars_gfx_scr1_map_addr_etc *(guessed)* | -, gfx_palette_addr, gfx_scr1_map_addr, gfx_scr2_map_addr, gfx_shade_lut_shadow, gfx_sprite_table_addr |
| 4000:0b2d | res_vram_load | -, flagsA_work, lib_scratch, res_param_src_off, res_ram_param_dest, res_ram_param_src_off |
| 4000:0de8 | gfx_spr_rect_modify | -, flagsA_work, gfx_mod_entry, lib_scratch |
| 4000:1112 | gfx_map_rect_modify | -, flagsA_work, gfx_mod_entry, lib_scratch |
| 4000:13fe | gfx_spr_map_cells_convert | -, flagsA_work, gfx_mod_entry, lib_scratch |
| 4000:15da | add_sub_lcd_scroll_scr1_etc *(guessed)* | lcd_scroll_scr1, lcd_scroll_scr2 |
| 4000:1608 | set_lib_scratch_const *(guessed)* | lib_scratch |
| 4000:1679 | add_to_lib_scratch_etc *(guessed)* | -, flagsA_work, lib_scratch |
| 4000:16bf | clear_bits_lib_scratch_etc *(guessed)* | -, flagsA_work, lib_scratch |
| 4000:1918 | gfx_pal_shadow_copy | -, flagsA_work, lib_scratch |
| 4000:1a0e | sub_from_lib_scratch_etc *(guessed)* | -, flagsA_work, lib_scratch |
| 4000:1b23 | set_clear_bits_lib_scratch_etc *(guessed)* | lib_scratch, sys_frame_counter |
| 4000:1b5c | save_copy_ram_to_eeprom | - |
| 4000:1bc6 | save_copy_eeprom_to_ram | -, scratch_08d0 |
| 4000:1c6e | irq_vblank | irq_scratch_save |
| 4000:1cc9 | writes_14_vars_lib_scratch_etc *(guessed)* | -, flagsA_work, gfx_mod_entry, gfx_mod_first_sprite, gfx_mod_palette, gfx_mod_tile, lib_scratch, res_param_count, res_param_src_off, res_ram_param_dest, res_ram_param_src_off, scratch_0474, sys_frame_counter, sys_ |
| 4000:1d94 | snd_request_play | snd_current_music |
| 4000:1dfd | snd_request_stop | snd_current_music |
| 4000:1eb4 | save_ieep_get_owner_name | scratch_08d0 |
| 4000:323a | sys_state_intro | gameState, mode |
| 4000:3291 | gfx_credits_scene | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:3363 | gfx_text_picture_scene_3363 | block_07a1(contains battle_nen_level_records), res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:351c | gfx_text_picture_scene_3363_anim | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:4522 | gfx_copy_scr1_map_to_scr2 | res_ram_param_src_off |
| 4000:455b | gfx_copy_scr2_map_to_scr1 | res_ram_param_src_off |
| 4000:4594 | sys_state_title | block_07a1(contains battle_nen_level_records), gameState, gfx_mod_first_sprite, gfx_mod_y, mode, res_param_count, res_param_dest, res_param_src_off, save_slot, scratch_0474 |
| 4000:4f98 | writes_6_vars_res_param_src_off_etc *(guessed)* | gfx_mod_first_sprite, gfx_mod_y, res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:50a8 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:5357 | evt_run_opening | eventNode, eventSeg, gameState, mode |
| 4000:5381 | sys_state_story_loop | block_07a1(contains battle_nen_level_records), clock0518, clock051a, eventNode, eventSeg, flags64d, gameState, hour, minute, mode, save_slot, slotMarker, state0523, timePoints |
| 4000:555a | evt_location_events_lookup | res_ram_param_dest, res_ram_param_src_off |
| 4000:5602 | menu_location_screen_draw | -, gfx_mod_first_sprite, gfx_mod_y, res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, scratch_0474, scratch_07b1, sys_number_value |
| 4000:5df0 | menu_location_events_draw | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:6230 | menu_location_select | block_07a1(contains battle_nen_level_records), save_slot, state051f, state0520 |
| 4000:6450 | menu_event_select | gfx_mod_first_sprite, gfx_mod_y, res_param_count, res_param_dest, res_param_src_off, scratch_0474, state0520 |
| 4000:659c | evt_start_story_event | character, eventNode, eventSeg, state0523, storyEvent |
| 4000:65f0 | menu_location_slide_step | block_07a1(contains battle_nen_level_records), gfx_mod_first_sprite, gfx_mod_y, res_param_count |
| 4000:66d0 | menu_location_anim_step | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:684d | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:7a71 | evt_start_table_0494 | dayIndex, eventNode, eventSeg, gameState, menuIndex, mode |
| 4000:7b93 | sys_state_ending_credits | flags64d, gameState, mode, scratch_07b1 |
| 4000:7f26 | evt_run_omake | eventNode, eventSeg, gameState |
| 4000:7f4b | update_gameState_etc *(guessed)* | gameState, mode |
| 4000:8211 | save_file_menu | clock0518, clock051a, condResult, dayIndex, eventArg, eventNode, eventSeg, flagsA, flagsB, gameState, hp[18], hunterPoints, items[100], jennyPoints, level[18], linkBits, mode, money[18], res_param_count, res_param_dest,  |
| 4000:83d1 | save_menu_save | gameState, res_param_count, res_param_dest, res_param_src_off, save_slot, scratch_0474 |
| 4000:8480 | save_file_screen_load_gfx | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:8539 | save_slot_select | save_slot |
| 4000:860a | save_slot_draw_panel | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:8772 | save_slot_info_draw_details | -, res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, scratch_0474, sys_number_value |
| 4000:8b2f | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:8c39 | save_write_slot | res_param_count, res_param_dest, res_param_src_off, saveState064e, scratch_0474, slotMarker, unused064f |
| 4000:8d45 | sys_state_options | gameState |
| 4000:8ee9 | add_sub_v0502 *(guessed)* | - |
| 4000:8fd7 | menu_options | state064b |
| 4000:9027 | add_sub_v0465 *(guessed)* | - |
| 4000:910b | add_sub_v0465 *(guessed)* | - |
| 4000:9295 | menu_debug_scene_viewer_loop | -, battle_slot_ids, hp18_work, level18_work, sceneLayers, scratch_07b1 |
| 4000:9627 | menu_options_cursor_draw | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:96d5 | menu_options_cursor_clear | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:9783 | menu_options_open_value | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:9828 | menu_options_close_value | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:98cd | menu_options_draw | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:9993 | menu_sound_test_draw_bgm | res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, scratch_0474, sys_number_value |
| 4000:99e2 | writes_6_vars_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, scratch_0474, sys_number_value |
| 4000:9a33 | menu_options_draw_toggle | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:9a73 | menu_options_draw_omake | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:9b24 | menu_debug_flags_b_draw | -, scratch_08d0, sys_number_value |
| 4000:9c55 | menu_debug_flags_a_draw | -, sys_number_value |
| 4000:9cf5 | menu_debug_draw_jenny_points | sys_number_value |
| 4000:9d44 | menu_debug_draw_spider_points | sys_number_value |
| 4000:9d93 | menu_debug_draw_hunter_points | sys_number_value |
| 4000:9de2 | update_scratch_08d0 *(guessed)* | -, scratch_08d0 |
| 4000:9ed7 | write_res_param_count_etc *(guessed)* | res_param_count, res_param_dest, scratch_0474 |
| 4000:9fae | mini_coin_toss | -, block_07a1(contains battle_nen_level_records), gameState, res_param_count, res_param_dest, res_param_src_off, save_slot, scratch_0474 |
| 4000:a3c0 | mini_coin_toss_caption | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:a47b | mini_coin_toss_spin_step | -, save_slot |
| 4000:a4e7 | mini_coin_toss_frame_switch | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:a532 | mini_coin_toss_palette_step | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 4000:a621 | set_state064a_etc_const *(guessed)* | -, state064a, state064b |
| 4000:a651 | sys_new_game_init | flags64d, res_ram_param_dest, res_ram_param_src_off, sceneLayers_work, slotMarker, state064a |
| 4000:a6e4 | evt_clock_advance | clock0518, clock051a, hour, minute, state051f, timePoints |
| 4000:a738 | save_read_link_registry | linkBits |
| 5000:0000 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:01f2 | evt_vm_run | block_07a1(contains battle_nen_level_records), eventArg, eventNode, save_slot, sceneLayers, slotMarker, textRecord |
| 5000:0417 | save_autosave_icon_show | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:04b4 | save_autosave_icon_hide | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:0539 | evt_op_choice | condResult, eventNode |
| 5000:0594 | evt_choice_menu | -, save_slot |
| 5000:0642 | write_res_param_count_etc *(guessed)* | gfx_mod_first_sprite, res_param_count |
| 5000:0683 | evt_op_cond | -, condResult, condValue, eventNode, res_ram_param_dest, unused063e |
| 5000:09b6 | txt_interpreter | -, eventNode_work, hour, hunterPoints, jennyPoints, minute, money[18], res_ram_param_dest, res_ram_param_src_off, spiderPoints, sys_number_value, timePoints |
| 5000:159d | txt_window_open | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:16d8 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:1717 | writes_6_vars_res_ram_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, res_ram_param_src_off, scratch_0474 |
| 5000:17fc | txt_fetch_word | -, res_ram_param_dest, res_ram_param_src_off |
| 5000:1831 | txt_put_glyph | res_ram_param_dest, res_ram_param_src_off |
| 5000:18ff | txt_glyph_fetch | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:1970 | txt_glyph_map_write | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:1a7c | evt_op_scene | -, battle_slot_ids, condResult, eventNode, sceneLayers |
| 5000:1b87 | battle_run | -, battle_actor, battle_target |
| 5000:1d1a | battle_reset_state | battle_result |
| 5000:1db1 | battle_setup_fighters | -, hp18_work, level18_work |
| 5000:1ef9 | battle_load_fighter_record | res_ram_param_src_off |
| 5000:1fec | battle_store_player_stats | hp[18], level[18] |
| 5000:2057 | battle_player_command | -, battle_target, res_ram_table_06b0, save_slot |
| 5000:277f | battle_enemy_command | - |
| 5000:30a3 | battle_apply_forced_zetsu | -, battle_actor, res_ram_table_06b0 |
| 5000:3150 | battle_ai_gauge_alloc_3150 | - |
| 5000:31cd | battle_ai_gauge_alloc_31cd | - |
| 5000:325e | battle_ai_gauge_alloc_325e | - |
| 5000:3402 | battle_technique_value | - |
| 5000:34ff | battle_technique_find | - |
| 5000:3575 | battle_execute_turn | -, battle_actor, battle_target, res_ram_table_06b0 |
| 5000:36e0 | battle_status_tick | battle_actor, scratch_08d0 |
| 5000:3c49 | battle_gauge_regen | - |
| 5000:3cf2 | battle_turn_order | -, scratch_08d0 |
| 5000:3dfd | battle_do_command | battle_target |
| 5000:4177 | battle_cmd_ren | - |
| 5000:4d7d | battle_effect_dispatch_post | battle_actor, battle_target |
| 5000:4da6 | battle_attack_resolve | -, battle_actor, battle_target |
| 5000:4fb9 | battle_hit_animation | -, battle_slot_ids, hp18_work |
| 5000:5213 | battle_check_knockout | -, battle_result, battle_slot_ids |
| 5000:52ef | battle_check_dead_zone | -, battle_result, battle_slot_ids |
| 5000:543d | battle_attack_nen | -, hp18_work |
| 5000:586e | battle_show_fighters | -, battle_slot_ids |
| 5000:5afd | battle_fighter_pose | - |
| 5000:5bcc | battle_pick_effect | res_ram_param_src_off |
| 5000:616d | battle_damage_calc | - |
| 5000:67cb | battle_sprite_shake | - |
| 5000:7927 | add_sub_v07c1 *(guessed)* | - |
| 5000:799e | update_scratch_08d0_etc *(guessed)* | scratch_08d0, sys_number_value |
| 5000:7ace | battle_aura_gauge_animate | - |
| 5000:7b0c | set_scratch_08d0_const *(guessed)* | scratch_08d0 |
| 5000:7b69 | battle_level_gauge_animate | - |
| 5000:7ba7 | set_scratch_08d0_const *(guessed)* | scratch_08d0 |
| 5000:7c12 | battle_command_cursor_draw | scratch_08d0 |
| 5000:7d68 | evt_op_nen_training | condResult, eventNode, items100_work, sceneLayers |
| 5000:7e44 | evt_op_armwrestle | -, battle_slot_ids, condResult, eventNode, sceneLayers |
| 5000:7f2d | evt_op_slot | condResult, eventNode, items100_work, sceneLayers |
| 5000:7fff | evt_op_tailing | condResult, eventNode, sceneLayers |
| 5000:80ef | evt_op_auction | condResult, eventNode, items100_work, sceneLayers |
| 5000:81c1 | evt_op9 | -, block_07a1(contains battle_nen_level_records), condResult, eventNode, sceneLayers |
| 5000:829a | mini_password_entry | block_07a1(contains battle_nen_level_records), res_param_count, res_param_dest, res_param_src_off, save_slot, scratch_0474 |
| 5000:85cf | add_sub_save_slot *(guessed)* | save_slot |
| 5000:8931 | mini_password_check | -, eventNode_work |
| 5000:89a5 | mini_password_cursor_draw | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 5000:89d7 | mini_password_cursor_clear | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 5000:8a09 | mini_password_cursor_store | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 5000:8a3b | write_res_param_count_etc *(guessed)* | gfx_mod_first_sprite, gfx_mod_y, res_param_count |
| 5000:8a6b | write_res_param_count_etc *(guessed)* | gfx_mod_first_sprite, gfx_mod_y, res_param_count |
| 5000:8be8 | mini_password_button_select | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:8d86 | mini_password_button_deselect | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:8ef4 | write_res_param_src_off_etc *(guessed)* | block_07a1(contains battle_nen_level_records), res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:900c | write_res_param_src_off_etc *(guessed)* | block_07a1(contains battle_nen_level_records), res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:9082 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:91c4 | gfx_scene_clear | block_07a1(contains battle_nen_level_records) |
| 5000:9228 | set_sceneLayers_work_const *(guessed)* | sceneLayers_work |
| 5000:9258 | set_sceneLayers_work_const *(guessed)* | sceneLayers_work |
| 5000:9296 | gfx_scene_strip_load | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:936a | gfx_clock_draw | -, res_param_count, res_param_dest, res_param_src_off, res_ram_param_dest, scratch_0474, sys_number_value |
| 5000:9406 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:9466 | update_sceneLayers_work_etc *(guessed)* | block_07a1(contains battle_nen_level_records), sceneLayers_work |
| 5000:9584 | write_sceneLayers_work_etc *(guessed)* | block_07a1(contains battle_nen_level_records), sceneLayers_work |
| 5000:9673 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:97c5 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:98b1 | write_res_param_count_etc *(guessed)* | res_param_count, res_param_dest, scratch_0474 |
| 5000:999f | writes_6_vars_res_ram_param_src_off_etc *(guessed)* | -, gfx_mod_first_sprite, res_param_count, res_ram_param_dest, res_ram_param_src_off, sceneLayers_work |
| 5000:9f4b | writes_6_vars_res_ram_param_src_off_etc *(guessed)* | -, gfx_mod_first_sprite, res_param_count, res_ram_param_dest, res_ram_param_src_off, sceneLayers_work |
| 5000:a3d8 | writes_6_vars_res_param_src_off_etc *(guessed)* | gfx_mod_palette, gfx_mod_tile, res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:a537 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:a664 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:a67a | gfx_spr_clear_portrait_sprites | res_param_count, res_param_dest, scratch_0474 |
| 5000:a6a9 | write_res_param_count_etc *(guessed)* | gfx_mod_first_sprite, res_param_count, res_param_dest, scratch_0474 |
| 5000:a79e | set_v07c1_const *(guessed)* | - |
| 5000:a8f8 | set_res_ram_param_src_off_const *(guessed)* | -, res_ram_param_src_off |
| 5000:acef | battle_show_attack_effect | - |
| 5000:b090 | gfx_icon_6x6_draw | -, gfx_mod_palette, gfx_mod_tile, res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:b248 | gfx_icon_6x6_clear | -, res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 5000:b301 | gfx_text_picture_scene_b301 | gfx_mod_tile, res_param_count, res_param_dest, scratch_0474 |
| 7000:0000 | menu_item_list | -, block_07a1(contains battle_nen_level_records), gameState, res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:0227 | menu_item_list_loop | -, res_param_count, res_param_dest, save_slot, scratch_0474, scratch_07b1 |
| 7000:0627 | menu_item_list_collect | -, res_ram_param_dest, scratch_07b1, scratch_08d0 |
| 7000:069a | menu_vlist_tab_select | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 7000:06ca | menu_vlist_tab_deselect | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 7000:0758 | menu_vlist_cursor_show | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:0787 | menu_vlist_cursor_hide | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:07b6 | menu_vlist_cursor_place | gfx_mod_first_sprite, gfx_mod_y, res_param_count |
| 7000:07e5 | menu_vlist_column_select | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 7000:0815 | menu_vlist_column_deselect | gfx_mod_palette, res_param_count, res_param_dest, scratch_0474 |
| 7000:0845 | menu_catalogue_browse | -, res_param_count, res_param_dest, scratch_0474 |
| 7000:0b33 | set_v07b5_const *(guessed)* | - |
| 7000:0b53 | menu_catalogue_draw_item | -, res_param_count, res_param_dest, scratch_0474 |
| 7000:0c2a | menu_catalogue_draw_badge | -, res_param_count, res_param_dest, scratch_0474 |
| 7000:0caa | menu_catalogue_draw_price | -, res_param_count, res_param_dest, scratch_0474, sys_number_value |
| 7000:0f54 | menu_list_button_draw_on | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:103e | menu_list_button_draw_off | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:109a | write_res_param_src_off_etc *(guessed)* | block_07a1(contains battle_nen_level_records), res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:11d0 | write_res_param_src_off_etc *(guessed)* | res_param_count, res_param_dest, res_param_src_off, scratch_0474 |
| 7000:135b | mini_nen_training | - |
| 7000:1d39 | sub_from_v0766 *(guessed)* | - |
| 7000:1d64 | add_to_sys_number_value *(guessed)* | -, sys_number_value |
| 7000:2a4a | copy_into_v0764 *(guessed)* | - |
| 7000:2af7 | mini_tailing | -, save_slot |
| 7000:2b93 | mini_tailing_loop | - |
| 7000:2e85 | mini_tailing_init_speed | - |
| 7000:3349 | mini_tailing_switch_player | save_slot |
| 7000:3417 | mini_tailing_draw_gauges | scratch_08d0 |
| 7000:39a7 | mini_auction | money18_work, money[18] |
| 7000:3a35 | mini_auction_main | - |
| 7000:3aba | mini_auction_site_setup | - |
| 7000:3ce0 | mini_auction_site_select | -, save_slot |
| 7000:497c | mini_auction_goods | - |
| 7000:4b2e | mini_auction_goods_loop | -, save_slot, scratch_07b1 |
| 7000:5083 | mini_auction_own_items | - |
| 7000:5235 | mini_auction_own_items_loop | -, save_slot, scratch_07b1 |
| 7000:59c1 | mini_auction_collect_lots | -, scratch_07b1, scratch_08d0 |
| 7000:5a18 | mini_auction_deal | - |
| 7000:5a94 | mini_auction_deal_setup | - |
| 7000:5da6 | mini_auction_deal_loop | - |
| 7000:609f | mini_auction_deal_commit | items[100], money18_work |
| 7000:6124 | mini_auction_deal_fail | items[100] |
| 7000:613a | mini_auction_deal_set_bar_speed | -, sys_number_value |
| 7000:638a | mini_auction_deal_blink | - |
| 7000:6782 | mini_auction_draw_badge | - |
| 7000:6802 | mini_auction_deal_draw_lot | -, sys_number_value |
| 7000:6999 | mini_auction_draw_lot_count | -, save_slot, sys_number_value |
| 7000:6a85 | mini_auction_format_money | -, sys_number_value |
| 7000:6c4a | mini_auction_pay_fee | money18_work |
| 7000:6c96 | mini_slot | money18_work, money[18] |
| 7000:6db7 | mini_slot_loop | money18_work |
| 7000:786b | mini_slot_spin_reels | -, lcd_scroll_scr2 |
| 7000:7e7c | mini_slot_payout | -, money18_work |
| 7000:7f29 | mini_slot_draw_bonus_spins | -, sys_number_value |
| 7000:7f92 | mini_slot_draw_money | -, sys_number_value |
| 7000:80b4 | mini_slot_draw_bet | -, sys_number_value |
| 7000:835a | mini_slot_draw_bonus_lamps | -, sys_number_value |
| 7000:85ae | mini_armwrestle | - |
| 7000:85d3 | mini_armwrestle_loop | - |
| 7000:880d | mini_armwrestle_tick | - |
| 7000:8bcc | mini_armwrestle_draw_gauge | scratch_08d0 |
| 7000:8c3a | mini_armwrestle_draw_balance_bar | scratch_08d0 |
| 4000:8bde | save_slot_check | save_slot_invalid(0825), load_buffer(08d0) |
| 4000:2295 | eeprom_write_word | cart EEPROM |
| 4000:21ef | eeprom_read_word | DX/out |

# Langrisser Millennium WS: The Last Century: save map

Part of [Langrisser Millennium WS: The Last Century](Langrisser-Millennium-WS-The-Last-Century#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (29 fields, 13 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 3314 | live game state | The game keeps its whole current state here while playing (the chip doubles as main memory). Saving copies these bytes as they are into a save slot; loading copies them back. Same layout as the slot rows below (offset 0000 here = offset 4004 in slot 1) | record (see 4004.. rows) | confirmed |
| cartridge SRAM | 0cf2 | 13070 | work memory | Scratch memory, random numbers and stack used while playing; never saved | - | confirmed |
| cartridge SRAM | 4000 | 4 | slot 1 signature | Text LANG. A slot without it is shown as empty (no data) | ASCII | confirmed |
| cartridge SRAM | 4004 | 1 | scenario number | Scenario the save belongs to; the load list shows it as Scenario N continued. 1 on a new game | u8 | confirmed |
| cartridge SRAM | 4005 | 2 | turn counter | Battle turn number. Set to 0 when a scenario's battle is set up, +1 each turn (2000 wraps to 1000). ffff = not set yet. On load, a non-zero value goes back into the battle instead of the preparation menu | u16le | confirmed |
| cartridge SRAM | 4007 | 1 | option 1 | On/off setting from the options menu; changes a message/wait speed value (1 or 4) | u8 0/1 | likely |
| cartridge SRAM | 4008 | 1 | option 2 | On/off setting from the options menu; skips a display step when set (exact meaning not checked) | u8 0/1 | guessed |
| cartridge SRAM | 4009 | 1 | music off | Options menu: 1 = background music off | u8 bit0 | likely |
| cartridge SRAM | 400a | 2 | money | Money in units of 10 (100 = 1000P shown). Capped at 9999 | u16le x10 | confirmed |
| cartridge SRAM | 400c | 7 | hero creation result | Values set during the opening question sequence that decides the hero's class and stats | bytes | guessed |
| cartridge SRAM | 4013 | 1 | item count | Number of items held (max 64) | u8 | confirmed |
| cartridge SRAM | 4014 | 128 | item list | Items held, kept sorted; ff = empty. 64 entries (two bytes per entry likely: item and second byte not decoded) | bytes, ff = empty | likely |
| cartridge SRAM | 4094 | 128 | event flags | 1024 story/event flags, one bit each | bitflags | confirmed |
| cartridge SRAM | 4114 | 224 | battle tally list | Up to 32 entries of 7 bytes, one per commander who took part: flags, character, defeat counter (bit 7 = special case), mercenary type, mercenary count, two unit details | 7-byte entries | likely |
| cartridge SRAM | 41f4 | 1 | battle tally count | Number of entries in the battle tally list | u8 | confirmed |
| cartridge SRAM | 41f5 | 1276 | character roster | 22 character records of 58 bytes (character id first; 41f5 = Shion). Same record layout as the sortie table below; records move between the two when commanders are placed | 22 x 58-byte records | likely |
| cartridge SRAM | 46f1 | 1 | sortie table: character id | First of 12 sortie records of 58 bytes (46f1 + 58n): the commanders and guest units of the current scenario. Byte 0 = character id (1 Shion, 2 Tiana, 3 Rukman in a test save) | u8 | likely |
| cartridge SRAM | 4701 | 1 | sortie record: mercenary type | Type of mercenary hired for this commander (record +16) | u8 | confirmed |
| cartridge SRAM | 4702 | 1 | sortie record: mercenary count | Number of mercenaries hired for this commander (record +17) | u8 | confirmed |
| cartridge SRAM | 4703 | 2 | sortie record: unit pointer | Address of this commander's map unit in the unit table (record +18) | u16le | likely |
| cartridge SRAM | 470d | 1 | sortie record: status flags | Record +28: bit 7 = record in use / takes part | bitflags | likely |
| cartridge SRAM | 46f2 | 57 | sortie record: other fields | Rest of each 58-byte record (class, level, stats, equipment) not decoded; +24/+37 changed when the first item was given | bytes | guessed |
| cartridge SRAM | 49a9 | 845 | map unit table | Map units of 13 bytes each (commander and mercenary pieces: graphic, owner record address, position-like values); used to resume a battle | 13-byte entries | likely |
| cartridge SRAM | 4cf6 | 2 | slot 1 checksum | 16-bit sum of the 3314 data bytes 4004-4cf5 (signature not included) | u16le | confirmed |
| cartridge SRAM | 4cf8 | 1779 | slot 2 | Second save slot: LANG + first 1773 bytes of the game state (0000-06ec: header, items, flags, tally, roster; no sortie or map units) + 16-bit sum. Written by a separate save routine that picks slot 2 or 3; when the game offers it was not seen (empty in all saves here) | record | likely |
| cartridge SRAM | 53eb | 1779 | slot 3 | Third save slot, same layout as slot 2 | record | likely |
| cartridge SRAM | 5ade | 6878 | backup copy | Second copy of 4000-5add (all three slots), written right after the first. At load, a slot whose sum fails is repaired from the other copy | copy | confirmed |
| cartridge SRAM | 75bc | 2628 | unused | Zero in every save seen | - | likely |
| built-in EEPROM | 0000 | 128 | unused | Not used by this game | - | likely |

## Saved fields (6)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x14000-14003 | 4 | sram_slot1_magic | code 4000:0095/0100; power-on read trace a test save pc 4000:010a | 4000:006f |
| 0x14004-14cf5 | 3314 | sram_slot1_record | recomputed equal to 10000-10cf1 at test saves | 4000:006f |
| 0x14cf6-14cf7 | 2 | sram_slot1_sum | recomputed a test save ed0a, a test save ed02 | 4000:006f |
| 0x14cf8-155ea | 1779 | sram_slot2 | code 4000:025b, e000:aeb6 | 4000:006f via e000:aeb6 |
| 0x155eb-15add | 1779 | sram_slot3 | code 4000:026d, e000:aec0 | 4000:006f via e000:aeb6 |
| 0x15ade-175bb | 6878 | sram_slots_mirror | code 4000:008c, 4000:00b4 | 4000:006f |

## Game code that changes saved values (20)

| Address | Name | Updates |
|---|---|---|
| 4000:006f | save_slot(di = slot offset 0/0cf8/13eb) | sram_slot1/2/3 + sram_slots_mirror (LANG,  data,  u16 sum) |
| 4000:0095 | write_one_copy | LANG + data + sum at 14000+di |
| 4000:00b4 | check_and_repair_slot | copies the good copy over the bad one (primary <-> mirror) |
| 4000:0100 | check_copy | al = 0 valid / 1 invalid |
| 4000:0128 | load_slot(si = slot offset + 4) | game state 10000.. (cf2 or 6ed bytes) |
| 4000:025b | scan_slots | g_slot_invalid 18f3-18f5 |
| e000:b0fb | prep_menu_save | slot 1 via 4000:006f di=0; g_save_result |
| e000:aeb6 | small_save | slot 2 (cursor 1) or slot 3 via 4000:006f; then [0dad] from table |
| e000:b0be | load_selected | game state via 4000:0128; g_save_result |
| 4000:01ee | after_load_resume | chooses scene: battle if g_turn != 0 else prep menu |
| 4000:48f1 | new_game_init | item list ff,  item count 0,  scenario 1,  money 100 |
| 4000:25ba | money_add | g_money (cap 9999) |
| 4000:25cd | money_spend | g_money (floor 0) |
| 4000:3615 | turn_advance | g_turn +1 |
| 4000:6d1c | item_add_sorted | g_item_list,  g_item_count |
| 4000:2601 | flag_set | g_event_flags |
| 4000:6475 | build_battle_tally | g_battle_tally,  g_battle_tally_count |
| 4000:0cc7 | set_merc_count (script op) | g_sortie +11 |
| 4000:72cc | place_commander | g_sortie record (58-byte copy from roster) |
| 4000:08bf | set_scenario (script op) | g_scenario_no |

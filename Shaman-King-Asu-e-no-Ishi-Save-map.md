# Shaman King: Asu e no Ishi: save map

Part of [Shaman King: Asu e no Ishi](Shaman-King-Asu-e-no-Ishi#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (50 fields, 22 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x10 | signature | Text '- Shaman King !-' (copied from the start of the game program); checked at power-on, the whole save area is wiped and re-formatted if it does not match | ascii | confirmed |
| cartridge SRAM | 0x0020 | 0x99c | slots | Two save slots (記録1, 記録2) of 0x99C bytes: slot 1 at 0x0020, slot 2 at 0x09BC. Each is 0x99A bytes of data followed by its 16-bit check value. Rows below give slot 1 offsets; add 0x099C for slot 2 | struct[2] | confirmed |
| cartridge SRAM | 0x0020 | 0x1 | save count | Save number shown as the small digit at the lower right of the slot in the save/load list; taken from the running save counter (0x1422) each time you save | u8 | confirmed |
| cartridge SRAM | 0x0021 | 0x1 | chapter | Chapter (廻) number shown in the slot list, e.g. 1 = 第1廻 初めてのバトル; set by the story script | u8 | likely |
| cartridge SRAM | 0x0022 | 0x4 | unknown hdr 02 | Unknown; zero in every save seen | - | guessed |
| cartridge SRAM | 0x0026 | 0x2 | carryover flag | Set to FFFF when the game is finished; then loading the slot offers to start a new game keeping every ability except special moves (必殺技以外の能力がこのままで最初からゲームを始められます). Reset to 0 when the slot is loaded (4000:b4be, 4000:b650). Blank and normal saves hold 0 | u16le | likely |
| cartridge SRAM | 0x0028 | 0x6 | members | List of characters who have joined, by character number (1 = 葉 Yoh), kept sorted; FF = free entry | u8[6] | likely |
| cartridge SRAM | 0x002e | 0x4 | members pad | Rest of the member list area; FF at new game | u8[4] | likely |
| cartridge SRAM | 0x0032 | 0x4 | unknown hdr 12 | Unknown; zero in every save seen | - | guessed |
| cartridge SRAM | 0x0036 | 0x2 | unknown hdr 16 | Unknown word; set to 0 at new game | u16le | guessed |
| cartridge SRAM | 0x0038 | 0x2c | list22 | A list of 22 word entries, each 00FF (empty) at new game; meaning unknown (nothing collected yet in the saves seen) | u16le[22] | guessed |
| cartridge SRAM | 0x0064 | 0x170 | party | Four party positions of 0x5C bytes, each a copy of a character record (layout as in the roster rows below). Byte 1 of a position is FF when empty; a slot counts as used when byte 1 of any of the first three positions is not FF. In the save seen, position 1 holds 葉 (Yoh), the others are empty | struct[4] | confirmed |
| cartridge SRAM | 0x01d4 | 0x284 | roster | Seven character records of 0x5C bytes (characters 1-7, 葉 Yoh first). At chapter 1 they are still the starting values from the game's built-in table | struct[7] | confirmed |
| cartridge SRAM | 0x01d4 | 0x1 | roster[n] number | Character number 1-7 (record n at slot+0x1B4+n*0x5C) | u8 | confirmed |
| cartridge SRAM | 0x01d5 | 0x1 | roster[n] id | Character id used by the member list and the slot list (葉 = 1; others 3,5,7,9,0B,0C); FF marks an empty party position (record n at slot+0x1B4+n*0x5C) | u8 | likely |
| cartridge SRAM | 0x01d6 | 0x1 | roster[n] flags | Bit 0x80 = character is in the active party (the party positions are rebuilt from the records with this bit); 葉 0x80, others 0. Other bits unknown (record n at slot+0x1B4+n*0x5C) | bitflags | likely |
| cartridge SRAM | 0x01d7 | 0x1 | roster[n] element | Main element: 0 木 wood, 1 火 fire, 2 土 earth, 3 金 metal, 4 水 water (葉 = 0, shown 木 on the status screen) (record n at slot+0x1B4+n*0x5C) | u8 | likely |
| cartridge SRAM | 0x01d8 | 0x2 | roster[n] smp | SMP (shaman power points) shown on map and menu; 葉 = 270 (record n at slot+0x1B4+n*0x5C) | u16le | confirmed |
| cartridge SRAM | 0x01da | 0x2 | roster[n] unknown 06 | Unknown; 0 for all characters (record n at slot+0x1B4+n*0x5C) | u16le | guessed |
| cartridge SRAM | 0x01dc | 0x2 | roster[n] waza | 技 (technique) stat; 葉 = 70 (record n at slot+0x1B4+n*0x5C) | u16le | confirmed |
| cartridge SRAM | 0x01de | 0x2 | roster[n] tai | 体 (body) stat; 葉 = 60 (record n at slot+0x1B4+n*0x5C) | u16le | confirmed |
| cartridge SRAM | 0x01e0 | 0x2 | roster[n] kokoro | 心 (mind) stat; 葉 = 85 (record n at slot+0x1B4+n*0x5C) | u16le | confirmed |
| cartridge SRAM | 0x01e2 | 0x2 | roster[n] gp | GP of the guardian spirit (持霊; 葉: 阿弥陀丸); 葉 = 410 (record n at slot+0x1B4+n*0x5C) | u16le | confirmed |
| cartridge SRAM | 0x01e4 | 0x2 | roster[n] class | Shaman class (クラス); 葉 = 9 shown as 八位, others 8 (record n at slot+0x1B4+n*0x5C) | u16le | likely |
| cartridge SRAM | 0x01e6 | 0xa | roster[n] element levels | Element levels 木 火 土 金 水 (signed); 葉 = 1, -3, 0, -3, -3 (record n at slot+0x1B4+n*0x5C) | s16le[5] | confirmed |
| cartridge SRAM | 0x01f0 | 0x18 | roster[n] base copy | Second copy of +0x04..+0x1B (SMP, stats, GP, class, element levels); equal to the first copy in every record seen, probably the base values before equipment or effects (record n at slot+0x1B4+n*0x5C) | struct | likely |
| cartridge SRAM | 0x0208 | 0x1 | roster[n] skills mark | Always FF before the special-move list (record n at slot+0x1B4+n*0x5C) | u8 | guessed |
| cartridge SRAM | 0x0209 | 0x1 | roster[n] skill count | Number of special moves (必殺) in the list below (5 or 6) (record n at slot+0x1B4+n*0x5C) | u8 | likely |
| cartridge SRAM | 0x020a | 0x20 | roster[n] skills | Special move ids (word each), FFFF = empty; not carried over into a new game (record n at slot+0x1B4+n*0x5C) | u16le[16] | likely |
| cartridge SRAM | 0x022a | 0x1 | roster[n] unknown 56 | Unknown; 5 for every character (record n at slot+0x1B4+n*0x5C) | u8 | guessed |
| cartridge SRAM | 0x022b | 0x5 | roster[n] unknown 57 | Unknown; zero (record n at slot+0x1B4+n*0x5C) | - | guessed |
| cartridge SRAM | 0x0458 | 0x70 | world state | Copy of RAM 0E80-0EEF: game state other than characters; mostly zero at chapter 1 (nonzero bytes at +0x02..+0x06, +0x15..+0x19, +0x1E, +0x3C..+0x41, +0x52..+0x58). Meaning not established; not restored by the carry-over load | bytes | guessed |
| cartridge SRAM | 0x04c8 | 0x18 | hdr copy | Second copy of slot bytes +0x00..+0x17 (the RAM block saved at +0x438 runs on into the header area); always equal to them | bytes | confirmed |
| cartridge SRAM | 0x04e0 | 0x2 | map | Current map/area number (1 in the saves seen); set by the story script | u16le | likely |
| cartridge SRAM | 0x04e2 | 0x2 | unknown 4c2 | Unknown map-related value (1 in the saves seen) | u16le | guessed |
| cartridge SRAM | 0x04e4 | 0x2 | pos x | Player position on the map, horizontal (screen units, range 0x18-0xE8) | u16le | confirmed |
| cartridge SRAM | 0x04e6 | 0x2 | pos y | Player position on the map, vertical (range 0x18-0x5C) | u16le | confirmed |
| cartridge SRAM | 0x04e8 | 0x4 | unknown 4c8 | Unknown; zero (bytes 0-1 set to 0 at new game) | - | guessed |
| cartridge SRAM | 0x04ec | 0x2 | place flags | Bit flags (up to 14 bits), one per place/event; carried over into a new game | bitflags16 | guessed |
| cartridge SRAM | 0x04ee | 0x2 | unknown 4ce | Unknown; 0x0080 from new game | u16le | guessed |
| cartridge SRAM | 0x04f0 | 0x4c8 | flags area | Copy of RAM 054A-0A11; all zero at chapter 1 (probably story/event flags filled in later). Carried over into a new game | bytes | guessed |
| cartridge SRAM | 0x09b8 | 0x2 | slot pad | Not written by the save routine; stays FF | - | confirmed |
| cartridge SRAM | 0x09ba | 0x2 | slot check | Check value of the slot: for the 0x4CD little-endian words w[i] of the slot data, sum of (w[i] + i) mod 0x10000. A slot whose check fails is erased at power-on | u16le | confirmed |
| cartridge SRAM | 0x1358 | 0x2 | total check | Check value over both slots including their check values (0x0020-0x1357, 0x99C words), same algorithm; mismatch at power-on is detected (5000:0c2c) | u16le | confirmed |
| cartridge SRAM | 0x135a | 0xc8 | counters | 200 one-byte counters kept outside the save slots (saved immediately, shared by both slots, not covered by any check value): a script call adds 1 to counter n and writes the block back at once. All zero in the saves seen; meaning unknown | u8[200] | likely |
| cartridge SRAM | 0x1422 | 0x2 | save counter | Running count of saves made on this cartridge (both slots); its low byte becomes the slot's save number | u16le | confirmed |
| cartridge SRAM | 0x1424 | 0x8d0 | unused ff | Filled with FF when the cartridge memory is formatted; no other use found | - | likely |
| cartridge SRAM | 0x1cf4 | 0x630c | unused tail | Not used; stays zero | - | confirmed |
| built-in EEPROM | 0x0000 | 0x800 | not used | The console's internal EEPROM is not used by this game | - | confirmed |

## Saved fields (20)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0ef0 | 1 | save_number | code 4000:01da (from save_counter low byte); diff test saves | 4000:01da;4000:02cd(load) |
| 0x0ef1 | 1 | chapter | code 4000:8390 (script setter, from DL); screen 第1廻 | 4000:8390;4000:02cd(load) |
| 0x0ef2-0ef5 | 4 | - | diff | 4000:02cd(load) |
| 0x0ef6 | 2 | carryover_flag | code 5000:a914, 4000:b4be, 4000:b650; text 4000:be7e | 5000:a914(FFFF);4000:b4be(0);4000:b650(0);4000:060c(direct to SRAM slot+6) |
| 0x0ef8-0efd | 6 | member_list | code 4000:7856/788c, 4000:7ccc, 4000:8852 | 4000:788c;4000:7ce0;4000:7ce2;4000:8852-8862 |
| 0x0efe-0f01 | 4 | member_list_pad | code 4000:885e/8862 | 4000:885e;4000:8862 |
| 0x0f06 | 2 | - | code 4000:8828 | 4000:8828 |
| 0x0f08-0f33 | 44 | list22 | code 4000:8832 | 4000:8832 |
| 0x0f34-10a3 | 368 | party_positions | code 4000:ca9a/cac3 (from roster), 4000:771f/8b84 (byte1=FF) | 4000:cac3;4000:771f;4000:8b84 |
| 0x10a4-1327 | 644 | roster | code 4000:880b (new game from ROM b000:6dde); screen a test save | 4000:8815(ROM table);4000:02cd(load);4000:0306(carry-over) |
| 0x0e80-0eef | 112 | world_state | code 4000:0255/02cf | 4000:02cf(load);4000:3ff0(0e99=0) |
| 0x053a | 2 | map_number | code 5000:992d (script), 4000:3fbf (start 1) | 5000:992d;4000:3fbf |
| 0x053c | 2 | - | code 4000:3fc4 | 4000:3fc4 |
| 0x053e | 2 | map_x | diff test saves; code 4000:4373/4391 (d-pad), 5000:9943 (script) | 4000:3fc9;4000:4373;4000:4391;5000:9943 |
| 0x0540 | 2 | map_y | diff test saves; code 4000:43ae/43cb, 5000:9946 | 4000:3fcf;4000:43ae;4000:43cb;5000:9946 |
| 0x0542-0545 | 4 | - | code 4000:3fda/3fdf | 4000:3fda;4000:3fdf |
| 0x0546 | 2 | place_flags | code 4000:50ac, 4000:3fe4, 4000:046a | 4000:50ac;4000:3fe4 |
| 0x0548 | 2 | - | code 4000:3fea | 4000:3fea |
| 0x054a-0a11 | 1224 | flags_area | code 4000:026d/02e7/045e | 4000:02e7(load);4000:045e(carry-over) |
| 0x0a20-0ae7 | 200 | counters | code 4000:8396/83a2, 4000:0482/04a4, 4000:8823 (new game zero) | 4000:83a2;4000:8823;4000:04bc(load) |

## Game code that changes saved values (28)

| Address | Name | Updates |
|---|---|---|
| 4000:0010 | check_signature | - |
| 4000:003e | format_or_erase_slot | SRAM 0x20-0x1cf3 (FF),  0x135a-0x1421 (0),  signature,  save_counter=0; AL=1/2 erase one slot (FF,  slot+6=0) |
| 4000:00e2 | verify_checks | - |
| 4000:012e | store_checks | SRAM 0x9ba,  0x1356,  0x1358 |
| 4000:01a2 | check_sum | - |
| 4000:01c1 | save_game | save_number(0ef0),  save_counter(SRAM 1422) |
| 4000:01ea | copy_ram_to_slot | SRAM slot (0x998 bytes) |
| 4000:0286 | load_slot | RAM 0ef0,  0e80,  053a,  0542,  054a |
| 4000:0305 | load_slot_carryover | RAM 0ef0 header,  party byte1,  7 roster records except GP/class/specials,  0542,  054a,  0eda<-0546 |
| 4000:0482 | save_counters | SRAM 0x135a-0x1421 |
| 4000:04a4 | load_counters | RAM 0a20-0ae7 |
| 4000:04c6 | slot_summary | caller buffer (ES:DI) |
| 4000:0512 | slot_used | - |
| 4000:05d0 | get_carryover_flag | - |
| 4000:060c | set_carryover_flag | SRAM slot+6,  checks |
| 4000:06a0 | reset_clear_ram | RAM 0100-2dff = 0 |
| 5000:0018 | clear_ram_from_052c | RAM 052c-2dff = 0 |
| 4000:7712 | clear_party_positions | party byte1 = FF (4 positions),  roster loop |
| 4000:7856 | add_member | member_list (0ef8-0efd) |
| 4000:7ccc | sort_bytes | member_list |
| 4000:87f0 | new_game_init | roster(ROM b000:6dde),  counters=0,  0f06=0,  list22=00FF,  member_list=FF |
| 4000:8396 | bump_counter | counters[DL] |
| 4000:838e | set_chapter | chapter (0ef1) |
| 4000:8b76 | empty_party_positions | party byte1 = FF |
| 4000:ca9a | build_party | party_positions (0f34+) |
| 4000:3fb5 | new_game_map_init | map_number=1,  053c=1,  map_x=0x80,  map_y=0x48,  0542/0543=0,  place_flags=0,  0548=0x80 |
| 5000:9923 | script_set_map / set_pos | map_number,  map_x,  map_y |
| 5000:a90b | game_clear_mark | carryover_flag=FFFF (RAM and SRAM) |

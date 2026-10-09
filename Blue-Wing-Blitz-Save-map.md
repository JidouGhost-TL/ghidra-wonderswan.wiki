# Blue Wing Blitz: save map

Part of [Blue Wing Blitz](Blue-Wing-Blitz#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (35 fields, 10 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x5ff0 | work area (not save data) | The game keeps its live working data in the battery memory too; this area is scratch and is not part of the save (the save routine copies parts of it into the save area below) | mixed | confirmed |
| cartridge SRAM | 0x5FF0 | 2 | last save kind | Which kind of save was made last: 0 = none, 1 = short save (0x7600 area), 2 = full in-mission save (0x6000 area); the title menu uses it to put the cursor on CONTINUE | u16le | confirmed |
| cartridge SRAM | 0x5FF2 | 0x0E | unused | Not written by the save routine | - | confirmed |
| cartridge SRAM | 0x6000 | 0x400 | unit table (64 records of 16 bytes) | Copy of the mission's object/unit list (work 0x0200-0x05FF); record n at 0x6000+16n, byte 15 of each record holds its own index n; unused records are FF-filled | records | confirmed (layout); field meanings below |
| cartridge SRAM | 0x6000 | 1 | unit 0 status flags | Player aircraft record: state/flag byte (0x20 seen throughout) | u8 bitflags | guessed |
| cartridge SRAM | 0x6001 | 1 | unit 0 side/owner | 2 for the player aircraft record, 1 for record 8 (enemy), FF for empty slots | u8 | guessed |
| cartridge SRAM | 0x6007 | 1 | unit 0 fuel-like counter | Counts down every turn (48 at mission start, 44, 38, 36, 28, 22 at the five saves), lowered by the script subtract opcode | u8 | likely (decreasing per turn); "fuel" is guessed |
| cartridge SRAM | 0x6008 | 4 | unit 0 part condition (4 parts) | Four per-part condition values, 100 when undamaged, lowered after battles | 4 x u8 (percent) | likely |
| cartridge SRAM | 0x600C | 1 | unit 0 hit points | Overall condition, 200 at start, 188 / 167 / 149 after battles | u8 | likely |
| cartridge SRAM | 0x600D | 2 | unit 0 constants | 60 and 20, unchanged during the stage (maximum or base stats) | 2 x u8 | guessed |
| cartridge SRAM | 0x6010 | 0x70 | units 1-7 and 9 | Other objects of the stage (aircraft slots, the target building and so on); same 16-byte layout | record | guessed |
| cartridge SRAM | 0x6080 | 16 | unit 8 (enemy aircraft) | Same layout as unit 0: flags byte toggles 0x11/0x20 by turn, byte 7 counts down, bytes 8-12 condition values fall after battles | record | likely |
| cartridge SRAM | 0x6400 | 0x40 | map terrain bytes | Small table of F0-F5 / 08-19 values set at mission start; looks like terrain types of the stage map | u8 array | guessed |
| cartridge SRAM | 0x6440 | 0x1C0 | mission work variables A | Script variables of the running mission (work 0x0640-0x07FF): counters and flags, mostly zero | u8 / u16 | confirmed (copied); meaning unknown |
| cartridge SRAM | 0x6482 | 1 | mission counter | Set by the scripts during a battle (0,2,4,7 seen) and cleared later | u8 | guessed |
| cartridge SRAM | 0x64B4 | 1 | progress counter (+8 steps) | Grows by 8 after each battle/event: 0, 8, 16, 24 at the saves; possibly experience or score | u8 | guessed |
| cartridge SRAM | 0x6532 | 3 | event counters/flags | 0x6532 counts 0->1->2, 0x6533/0x6534 go 0->1 when stage events happen | u8 | guessed |
| cartridge SRAM | 0x65F6 | 1 | turn number | Current turn shown on the TURN nn/99 banner (8 in the verified save) | u8 | confirmed |
| cartridge SRAM | 0x6600 | 0x300 | campaign work variables B | Copy of work 0x0800-0x0AFF: roster and campaign data (also the only part kept by the short save) | mixed | confirmed (copied) |
| cartridge SRAM | 0x6670 | 8 | per-unit battle values | Eight small values (4,4,2,4,2,3,4,4) filled at the first battle; cleared and refilled by the scripts | 8 x u8 | guessed |
| cartridge SRAM | 0x6700 | 0x100 | aircraft roster (8 records of 32 bytes) | Record n at 0x6700+32n, first byte = n; holds aircraft numbers and 16-bit values like 300/2000, 1300/1300, 1000/1650 (prices or stats) | record, u16le inside | guessed |
| cartridge SRAM | 0x6900 | 0x10 | player name | Name entered at new game: 2-byte character codes (first byte 0x20), ended by 0x01, 16-byte slot | 2-byte chars, 0x01 end | confirmed |
| cartridge SRAM | 0x6910 | 0x10 | second name slot | Name written at the aircraft naming step ; same encoding | 2-byte chars, 0x01 end | likely |
| cartridge SRAM | 0x6920 | 0x60 | preset name list A | Six 16-byte name slots filled at new game (default names) | 2-byte / 1-byte chars, 0x01 end | guessed |
| cartridge SRAM | 0x6980 | 0x10 | first aircraft name | Name given to the first aircraft | 2-byte chars, 0x01 end | likely |
| cartridge SRAM | 0x6990 | 0x10 | second aircraft name | Name given to the second aircraft | 2-byte chars, 0x01 end | likely |
| cartridge SRAM | 0x69A0 | 0x60 | preset name list B | Six more 16-byte name slots filled at new game | chars, 0x01 end | guessed |
| cartridge SRAM | 0x6A00 | 0x200 | event flags / map state | Copy of work 0x0F00-0x10FF; 0x6A04 goes 0->1 after the destroy-the-building event; 0x6B00-0x6B3F holds bit masks (possibly map visibility) | u8 / bitflags | confirmed (copied); meaning guessed |
| cartridge SRAM | 0x6C00 | 1 | save marker | Always 0x49 when the full save is valid; cleared to 0 while the save is being written | u8 const 0x49 | confirmed |
| cartridge SRAM | 0x6C01 | 1 | checksum | 8-bit sum of the 0xC01 bytes 0x6000-0x6C00 (includes the 0x49 marker); a load fails if it does not match | u8 sum8 | confirmed |
| cartridge SRAM | 0x6C02 | 0x9FE | unused | Not written by the save routine; zero | - | confirmed |
| cartridge SRAM | 0x7600 | 0x400 | short save data | Second save kind: copy of work 0x0800-0x0BFF only (roster and names, no map state); empty in all states of this play | bytes | confirmed (code); never seen filled |
| cartridge SRAM | 0x7A00 | 1 | short save marker | 0x49 when the short save is valid | u8 const 0x49 | confirmed |
| cartridge SRAM | 0x7A01 | 1 | short save checksum | 8-bit sum of 0x7600-0x7A00 (0x401 bytes, marker included) | u8 sum8 | confirmed (code only) |
| built-in EEPROM | 0x000 | 0x800 | not used | The game never changed the console's internal memory in any state | - | confirmed |

## Saved fields (9)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x15ff0 | 2 | sram_save_kind | code f000:7e6b, f000:7f6f, f000:a93b, f000:a948; diff | f000:7df2,f000:a948 |
| 0x16000 | 600 | sram_save_full_units | code f000:7e87..7ebe; run w107 pairs (write-read delta 0x5e00) | f000:7df2 |
| 0x16600 | 400 | sram_save_full_campaign | code f000:7ec6..7f03; run w107 pairs | f000:7df2 |
| 0x16a00 | 200 | sram_save_full_flags | code f000:7f0b..7f48; run w107 pairs (delta 0x5b00) | f000:7df2 |
| 0x16c00 | 1 | sram_save_full_marker | code f000:7e75, f000:7f50, f000:801f, f000:8183 | f000:7df2 |
| 0x16c01 | 1 | sram_save_full_sum8 | code f000:7f56..7f6b; recomputed 68/68 | f000:7df2 |
| 0x17600 | 400 | sram_save_short | code f000:7e0d..7e44 | f000:7df2 |
| 0x17a00 | 1 | sram_save_short_marker | code f000:7e4c, f000:7f8f, f000:813c | f000:7df2 |
| 0x17a01 | 1 | sram_save_short_sum8 | code f000:7e52..7e67 | f000:7df2 |

## Game code that changes saved values (10)

| Address | Name | Updates |
|---|---|---|
| f000:7df2 | script_op_save_game | sram_save_full_*, sram_save_short_*, sram_save_kind, script_result |
| f000:7f83 | script_op_load_or_check_save | work 10200-10bff, 10f00-110ff; script_result |
| f000:a93b | script_op_get_save_kind | script_result |
| f000:a948 | script_op_set_save_kind | sram_save_kind |
| f000:a9a3 | script_vm_dispatch | - |
| f000:44a9 (inside script set opcode) | script_op_store_var | work vars (unit index bytes,  flags) |
| f000:5414 (inside FUN at f000:53f1) | script_op_add_var | work_turn,  work_progress8,  work_mission_vars |
| f000:544b (inside FUN at f000:5428) | script_op_sub_var | work_unit0_fuel |
| f000:824a (inside FUN ending f000:8252) | script_op_copy_block | work_unit0_condition,  work_battle_values |
| f000:8297 (inside FUN at f000:825a) | script_op_fill_block | work_battle_values |

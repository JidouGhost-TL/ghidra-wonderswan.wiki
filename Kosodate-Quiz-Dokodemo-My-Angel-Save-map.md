# Kosodate Quiz: Dokodemo My Angel: save map

Part of [Kosodate Quiz: Dokodemo My Angel](Kosodate-Quiz-Dokodemo-My-Angel#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (44 fields, 15 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x384 | slots main | Three save slots for the normal (at-home) game, 300 (0x12C) bytes each: slot n (n=0..2, shown as 1-3) at n*0x12C. The rows below give the slot layout using slot 1 (0x0000); slot 2 starts at 0x012C, slot 3 at 0x0258 | struct[3] | confirmed |
| cartridge SRAM | 0x0000 | 0x0e | magic | Slot-in-use marker: the ASCII text 'namco myangel ' (with trailing space). Deleting a slot only zeroes its first two bytes | ascii[14] | confirmed |
| cartridge SRAM | 0x000e | 2 | checksum | 16-bit sum of the 142 little-endian words at slot+0x10..slot+0x12B (plus, in the second slot group, the 26 words of that slot's extra block) | u16le | confirmed |
| cartridge SRAM | 0x0010 | 4 | file id | Two random numbers drawn when the family is created (identifies the file); unchanged afterwards | u16le[2] | confirmed |
| cartridge SRAM | 0x0014 | 1 | age | Daughter's age in years (shown as N才 in the slot list and on screen) | u8 | confirmed |
| cartridge SRAM | 0x0015 | 1 | mode flags | Bit 0 selects the second group of slots (slots 4-6 at 0x0384) and the extra blocks at 0x0708; likely set by the link (通信子育て) mode. Other bits unseen (0) | bitflags | likely |
| cartridge SRAM | 0x0016 | 0x0a | family name | Family name (名字), 5 characters, one 16-bit game character code each (0 = あ; 0xFFFC = blank) | u16le[5] game text | confirmed |
| cartridge SRAM | 0x0020 | 0x0a | daughter name | Daughter's name (娘の名), 5 characters, same coding | u16le[5] game text | confirmed |
| cartridge SRAM | 0x002a | 0x0a | papa name | Father's name (パパの名), 5 characters, same coding | u16le[5] game text | likely |
| cartridge SRAM | 0x0034 | 0x0a | mama name | Mother's name (ママの名), 5 characters, same coding | u16le[5] game text | likely |
| cartridge SRAM | 0x003e | 1 | birth day | Daughter's birthday: day of month | u8 | confirmed |
| cartridge SRAM | 0x003f | 1 | birth month blood | Low 4 bits: birth month; high 4 bits: blood type (0 = A) | bitfields | likely |
| cartridge SRAM | 0x0040 | 1 | hearts | Hearts left (lives) in the current quiz round; one lost per wrong answer | u8 | likely |
| cartridge SRAM | 0x0041 | 1 | hearts max | Hearts at the start of a round | u8 | likely |
| cartridge SRAM | 0x0042 | 2 | personality type | Personality type shown under the daughter's portrait (e.g. 1 = セクシーなまじめ, 15 = ねっからわんぱく) | u16le | confirmed |
| cartridge SRAM | 0x0044 | 2 | last event | Last special event/scene number (event index minus 0x18; 0xFFFF = none); copied into album entries | u16le | guessed |
| cartridge SRAM | 0x0046 | 2 | stage count b | Counter increased once per stage (season); equals the stage counter at 0x64 in every save seen | u16le | likely |
| cartridge SRAM | 0x0048 | 2 | event flags | Event flags (bits 1-3 set by special events) | bitflags | guessed |
| cartridge SRAM | 0x004a | 2 | stat majime | Personality score まじめ (serious) | u16le | likely |
| cartridge SRAM | 0x004c | 2 | stat iroke | Personality score いろけ (charm) | u16le | likely |
| cartridge SRAM | 0x004e | 2 | stat otaku | Personality score おたく (geeky) | u16le | likely |
| cartridge SRAM | 0x0050 | 2 | stat wanpaku | Personality score わんぱく (naughty) | u16le | likely |
| cartridge SRAM | 0x0052 | 2 | stat humanities | Knowledge score 人文かがく (humanities) | u16le | likely |
| cartridge SRAM | 0x0054 | 2 | stat social | Knowledge score 社会かがく (social science) | u16le | likely |
| cartridge SRAM | 0x0056 | 2 | stat nature | Knowledge score しぜんかがく (natural science) | u16le | likely |
| cartridge SRAM | 0x0058 | 2 | unused 58 | Always 0; only the new-game routine writes it | u16le | guessed |
| cartridge SRAM | 0x005a | 2 | judgment | 判断力 (judgment) points; shown as stars | u16le | likely |
| cartridge SRAM | 0x005c | 2 | intelligence | 知力 (intelligence) points; shown as stars | u16le | likely |
| cartridge SRAM | 0x005e | 4 | money | 養育費 (child-rearing money) in yen, capped at 999999 | u32le | confirmed |
| cartridge SRAM | 0x0062 | 2 | power on flags | Small status flags (bits 0-1); cleared at every power-on | bitflags | guessed |
| cartridge SRAM | 0x0064 | 2 | stage | Stage (season) counter since birth; 27 (0x1B) is a special value (last stage) | u16le | likely |
| cartridge SRAM | 0x0066 | 2 | missed count | Number of entries in the missed-question list (max 35) | u16le | confirmed |
| cartridge SRAM | 0x0068 | 0x46 | missed questions | List of up to 35 quiz question numbers answered wrongly (first 'missed_count' entries valid; rest 0) | u16le[35] | likely |
| cartridge SRAM | 0x00ae | 2 | progress flags | Progress flags; bit 0 set at the first year end and gates the yearly age increase | bitflags | likely |
| cartridge SRAM | 0x00b0 | 0x7c | album | Album: 31 entries of 4 bytes, 0xFFFF FFFF = empty. Entry: byte 0 = personality type OR picture flags, byte 1 = last-event byte, bytes 2-3 = age when recorded | struct[31] | likely |
| cartridge SRAM | 0x0384 | 0x384 | slots link | Second group of three slots (4-6) at 0x0384 + n*0x12C, same layout; used when the mode bit at slot+0x15 is set | struct[3] | likely |
| cartridge SRAM | 0x0708 | 0x9c | link extra | Three extra blocks of 0x34 bytes (one per second-group slot) at 0x0708 + n*0x34; content not mapped | bytes | likely |
| cartridge SRAM | 0x07a4 | 0x34 | link work | Working copy of the extra block, kept directly in SRAM while playing (not a save by itself) | bytes | likely |
| cartridge SRAM | 0x07d8 | 0x7828 | unused | Not used by the game; stays zero | - | confirmed |
| built-in EEPROM | 0x0000 | 7 | console history order | Console-wide list of recently played cartridges (order numbers 0-6), updated at every power-on; not game progress | u8[7] | confirmed |
| built-in EEPROM | 0x0007 | 5 | unknown 07 | Not written by this game (zero) | - | guessed |
| built-in EEPROM | 0x000c | 0x0c | console history entry | This cartridge's entry (entry 1 of 7, 12 bytes each from 0x000C) in the console-wide history: word 1, then 10 bytes copied from ROM (01 ED B3 B7 FF C7 B6 FA 00 00); written at power-on if missing; not game progress | u16le + bytes[10] | confirmed |
| built-in EEPROM | 0x0018 | 0x48 | console history other | Room for the other six history entries (12 bytes each); empty here | struct[6] | likely |
| built-in EEPROM | 0x0060 | 0x20 | owner info | Console owner name/birthday area kept by the console; read only | - | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-10383 | 0x384 | sram_slots | code f000:c756; diff test saves; recomputed sum16 | f000:c756,f000:c670 |
| 0x10384-10707 | 0x384 | sram_slots_link | code f000:c756 (0x204&0x100) | f000:c756 |
| 0x10708-107a3 | 0x9c | sram_link_extra | code f000:c756/f000:c8b6 | f000:c756 |

## Game code that changes saved values (25)

| Address | Name | Updates |
|---|---|---|
| f000:b8d6 | save_load_menu | 0408 (menu state),  0584 |
| f000:c704 | save_checksum | 0588 |
| f000:c756 | save_write_slot | sram_slots (+3 group),  sram_link_extra,  0696/0698 |
| f000:c6b4 | slot_magic_check | - |
| f000:bfda | draw_slot_list | 058a,  058e.. (text buffer) |
| f000:c812 | load_verify_checksum | 0588,  03da |
| f000:c8b6 | load_copy_slot | RAM 0200-031b,  SRAM 07a4 |
| f000:c670 | delete_slot | sram slot word 0 |
| f000:57d0 | new_game_init | 0204, 0230-0256, 029e, 02a0-031b, 07a4 |
| 6000:7e34 | new_game_init_menu | same as 57d0 |
| c000:1916 - | clear_names | 0206-022d, 022e |
| c000:1d7c - | make_file_id | 0200, 0202 |
| 6000:0538 | rng_next | 0690 |
| e000:10ce - | season_end_apply | 023a-0246, 024a, 024c |
| e000:0000 - | quiz_answer_check | 0324, 0230 |
| e000:0052 - | log_missed_question | 0256, 0258+ |
| d000:08c0 - | quiz_reward | 024e, 0250 |
| f000:b768 - | spend_money | 024e, 0250 |
| f000:8108 - | year_end_age | 0204, 029e |
| e000:0f22 - | pick_personality_type | 0232 |
| f000:7b34 - | album_add_entry | 02a0+4n |
| e000:0d80 - | stage_advance | 0254 |
| f000:e800 - | console_history_register | internal EEPROM 0000-0006,  000c-0017 |
| f000:e5f7 - | ieep_write_word | internal EEPROM |
| f000:e5ca - | ieep_read_word | - |

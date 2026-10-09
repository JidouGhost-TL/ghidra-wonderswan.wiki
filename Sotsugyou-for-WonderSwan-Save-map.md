# Sotsugyou for WonderSwan: save map

Part of [Sotsugyou for WonderSwan](Sotsugyou-for-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (67 fields, 42 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x2 | live checksum | Checksum word of the live game state; written just before the state is copied to a slot (the slot copy at slot+0x000 is the one that matters) | u16le | confirmed |
| cartridge SRAM | 0x0002 | 0xA | signature | ASCII text "Graduation". Checked at every power-on: if it is missing the game erases the whole 32 KB save memory. Also written when a new game starts | ascii | confirmed |
| cartridge SRAM | 0x000C | 0x563 | live state | Live game state used while playing (same layout as a slot from +0x00C). Cleared when a new game starts and when a slot is loaded it is overwritten; it is not loaded by itself at power-on, so only the four slots are real saves | struct | confirmed |
| cartridge SRAM | 0x056F | 0x4 | unused gap | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x0573 | 0x56E | slot 1 | Save slot 1 of 4. Slot n (1-4) starts at 0x0573 + (n-1)*0x800 and is a byte-for-byte copy of live state 0x0000-0x056D. Rows below give offsets for slot 1; add 0x800 per further slot | struct[4] | confirmed |
| cartridge SRAM | 0x0AE1 | 0x292 | unused after slot 1 | Gap after each slot (slot end to next slot start); never written, stays zero. Same gap after slots 2-4 | - | confirmed |
| cartridge SRAM | 0x0D73 | 0x56E | slot 2 | Save slot 2 (same layout as slot 1) | struct | confirmed |
| cartridge SRAM | 0x1573 | 0x56E | slot 3 | Save slot 3 (same layout); empty in all observed states | struct | likely |
| cartridge SRAM | 0x1D73 | 0x56E | slot 4 | Save slot 4 (same layout); ends at 0x22E0 | struct | likely |
| cartridge SRAM | 0x0573 | 0x2 | slot checksum | Slot check value: 1 + the sum of the bytes from slot+0x002 up to slot+0x56E (0x56D bytes; the last byte lies just past the slot copy and is always 0), kept to 16 bits. A slot whose value does not match is listed as unused (未使用) | u16le | confirmed |
| cartridge SRAM | 0x0575 | 0xA | slot signature | Copy of the "Graduation" text (not checked on load) | ascii | confirmed |
| cartridge SRAM | 0x057F | 0x180 | slot people | Six person records of 0x40 bytes: record 0 = the teacher (player) at slot+0x00C, records 1-5 = the five students at slot+0x04C + (k-1)*0x40. Rows below give each field for record 0 offsets +field; same layout in every record | struct[6] | confirmed |
| cartridge SRAM | 0x057F | 0x2 | person flags | Status bit flags for this person (bits tested/cleared by the daily routines) (record r at slot+0x00C+r*0x40, field +0x00) | bitflags | likely |
| cartridge SRAM | 0x0581 | 0x2 | person basic | 基礎 (basic study) x10; screen shows value/10 (record r at slot+0x00C+r*0x40, field +0x02) | u16le | confirmed |
| cartridge SRAM | 0x0583 | 0x2 | person applied | 応用 (applied study) x10 (record r at slot+0x00C+r*0x40, field +0x04) | u16le | confirmed |
| cartridge SRAM | 0x0585 | 0x2 | person memory | 記憶 (memory) x10 (record r at slot+0x00C+r*0x40, field +0x06) | u16le | confirmed |
| cartridge SRAM | 0x0587 | 0x2 | person languages | 語学 (languages) x10 (record r at slot+0x00C+r*0x40, field +0x08) | u16le | confirmed |
| cartridge SRAM | 0x0589 | 0x2 | person popularity | 人気 (popularity) (record r at slot+0x00C+r*0x40, field +0x0A) | u16le | confirmed |
| cartridge SRAM | 0x058B | 0x2 | person refinement | 品位 (refinement) x10 (record r at slot+0x00C+r*0x40, field +0x0C) | u16le | confirmed |
| cartridge SRAM | 0x058D | 0x2 | person stamina | 体力 (stamina); students x10, teacher as shown (record r at slot+0x00C+r*0x40, field +0x0E) | u16le | confirmed |
| cartridge SRAM | 0x058F | 0x2 | person hp | HP (current strength left); goes down with activities (record r at slot+0x00C+r*0x40, field +0x10) | u16le | confirmed |
| cartridge SRAM | 0x0591 | 0x2 | person charm | 魅力 (charm); students x10, teacher as shown (record r at slot+0x00C+r*0x40, field +0x12) | u16le | confirmed |
| cartridge SRAM | 0x0593 | 0x2 | person unknown 14 | Unknown value (starts 20-90 per student, changes in play) (record r at slot+0x00C+r*0x40, field +0x14) | u16le | guessed |
| cartridge SRAM | 0x0595 | 0x2 | person unknown 16 | Unknown value (starts 20-60 per student, changes in play) (record r at slot+0x00C+r*0x40, field +0x16) | u16le | guessed |
| cartridge SRAM | 0x0597 | 0x2 | person unknown 18 | Per-student constant (4,1,2,5,3 for records 1-5) (record r at slot+0x00C+r*0x40, field +0x18) | u16le | guessed |
| cartridge SRAM | 0x0599 | 0x2 | person unknown 1a | Unknown; always 0 in observed states (record r at slot+0x00C+r*0x40, field +0x1A) | u16le | guessed |
| cartridge SRAM | 0x059B | 0x2 | person cycle strength | Per-student constant used by the 29-day cycle: subtracted from the condition value near the end of the cycle and added back twice at its start (record r at slot+0x00C+r*0x40, field +0x1C) | u16le | likely |
| cartridge SRAM | 0x059D | 0x2 | person student no | Student number 1-5 (0 for the teacher); never changes (record r at slot+0x00C+r*0x40, field +0x1E) | u16le | likely |
| cartridge SRAM | 0x059F | 0x2 | person cycle day | 29-day cycle countdown; reset to 29 when it reaches 0 (record r at slot+0x00C+r*0x40, field +0x20) | u16le | confirmed |
| cartridge SRAM | 0x05A1 | 0x2 | person rating | 評価 (rating). For the teacher record it is the class total: the sum of the five students ratings, capped at 999 (record r at slot+0x00C+r*0x40, field +0x22) | u16le | confirmed |
| cartridge SRAM | 0x05A3 | 0x2 | person unknown 24 | Unknown; 0 in observed states (record r at slot+0x00C+r*0x40, field +0x24) | u16le | guessed |
| cartridge SRAM | 0x05A5 | 0x2 | person condition | Condition value changed by the 29-day cycle and by events (for example +5 at f000:0552, set to 51 at f000:0d00); meaning on screen not identified (record r at slot+0x00C+r*0x40, field +0x26) | u16le | likely |
| cartridge SRAM | 0x05A7 | 0x10 | person unknown 28 37 | Counters and flags for this person (0x28-0x37); change during play, meaning not identified (record r at slot+0x00C+r*0x40, field +0x28) | u16le[8] | guessed |
| cartridge SRAM | 0x05B7 | 0x2 | person money | Teacher only: 残金 (money). On the 1st of every month 財力 is added to it (record r at slot+0x00C+r*0x40, field +0x38) | u16le | confirmed |
| cartridge SRAM | 0x05B9 | 0x2 | person intellect | Teacher only: 知力 (intellect) (record r at slot+0x00C+r*0x40, field +0x3A) | u16le | confirmed |
| cartridge SRAM | 0x05BB | 0x2 | person wealth | Teacher only: 財力 (financial power; monthly income) (record r at slot+0x00C+r*0x40, field +0x3C) | u16le | confirmed |
| cartridge SRAM | 0x05BD | 0x2 | person persuasion | Teacher only: 説得 (persuasion) (record r at slot+0x00C+r*0x40, field +0x3E) | u16le | confirmed |
| cartridge SRAM | 0x06FF | 0x180 | slot people before | Copy of the six person records taken at the start of the current period; the status panel compares current values against it to show how much each value changed | struct[6] | confirmed |
| cartridge SRAM | 0x087F | 0xC | slot record table | Six offsets of the person records (0x000C,0x004C,...,0x014C); constant | u16le[6] | confirmed |
| cartridge SRAM | 0x088B | 0x1 | slot day | Day of month of the current date | u8 | confirmed |
| cartridge SRAM | 0x088C | 0x1 | slot month | Month of the current date (game starts April 8) | u8 | confirmed |
| cartridge SRAM | 0x088D | 0x2 | slot weekday | Day of week, 0 = Sunday | u16le | confirmed |
| cartridge SRAM | 0x088F | 0x1 | slot event today | School event code for today from the calendar table (0 = ordinary day) | u8 | confirmed |
| cartridge SRAM | 0x0890 | 0x1 | slot event tomorrow | Event code for tomorrow | u8 | confirmed |
| cartridge SRAM | 0x0891 | 0x1 | slot event day after | Event code for the day after tomorrow | u8 | confirmed |
| cartridge SRAM | 0x0892 | 0x1 | slot menu cursor | Menu cursor position at the moment of saving | u8 | confirmed |
| cartridge SRAM | 0x0893 | 0x3 | slot menu state | Menu/selection state bytes | u8[3] | likely |
| cartridge SRAM | 0x0896 | 0x5 | slot unknown 323 | Unknown; zero in observed states | - | guessed |
| cartridge SRAM | 0x089B | 0x2 | slot day step | Counter of steps processed in the current schedule run; reset when a new schedule run starts | u16le | likely |
| cartridge SRAM | 0x089D | 0xF | slot schedule | Schedule codes being planned (15 bytes) | u8[15] | likely |
| cartridge SRAM | 0x08AC | 0x2 | slot schedule ptr | Pointer to the current entry in the schedule (0x032A-0x0338) | u16le | confirmed |
| cartridge SRAM | 0x08AE | 0xF | slot schedule copy | Second copy of the schedule codes (confirmed schedule) | u8[15] | guessed |
| cartridge SRAM | 0x08BD | 0x2 | slot music | Background music number to play for the main screen | u16le | likely |
| cartridge SRAM | 0x08BF | 0x1 | slot random index | Random-number position; advanced every frame and on every random draw | u8 | confirmed |
| cartridge SRAM | 0x08C0 | 0x2 | slot teacher type | Teacher type chosen at the start (1 = 金持ち型 rich type); shown on the save/load list | u16le | confirmed |
| cartridge SRAM | 0x08C2 | 0x4 | slot const 34f | Two words set to 5 and 4 at start; meaning unknown | u16le[2] | guessed |
| cartridge SRAM | 0x08C6 | 0x5 | slot student marks | One byte per student, cleared at the start of a run and copied to working memory | u8[5] | likely |
| cartridge SRAM | 0x08CB | 0x1 | slot unknown 358 | Unknown byte | u8 | guessed |
| cartridge SRAM | 0x08CC | 0x2 | slot scene | Current scene/mode number (compared with 3; saved and restored around events) | u16le | guessed |
| cartridge SRAM | 0x08CE | 0x2 | slot play number | Playthrough number shown as "N回目" on the save/load list; copied from the new-game counter when a game starts | u16le | confirmed |
| cartridge SRAM | 0x08D0 | 0x211 | slot unused tail | Rest of the slot; always zero (part of the copied block) | - | confirmed |
| cartridge SRAM | 0x22E1 | 0x292 | unused after slots | Not used (after slot 4 up to the collection flags); stays zero | - | confirmed |
| cartridge SRAM | 0x2573 | 0x1 | boot flags | Working flags, reset at every power-on; not save data | u8 | confirmed |
| cartridge SRAM | 0x2574 | 0x1F | gallery flags | Collection unlock flags kept across all games and slots (four pages: 0x2574 7 bytes, 0x257B 7, 0x2582 7, 0x2589 10). Bits are set during play and shown by a picture/collection screen | bitflags | likely |
| cartridge SRAM | 0x2593 | 0x2 | newgame counter | Number of games started; incremented at every new game and copied into the slot as the playthrough number | u16le | confirmed |
| cartridge SRAM | 0x2595 | 0x4 | unknown 2595 | Two words updated by a routine at f000:82a9-82c8; meaning unknown | u16le[2] | guessed |
| cartridge SRAM | 0x2599 | 0x5A67 | working memory | Working memory used while running (changes every frame, e.g. 0x2B61); not save data, though it is only cleared by the full erase | - | likely |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10573-12ae0 | 0x56e*4 | sram_slots | code f000:1832; diff a test save (slot 1), a test save (slot 2); recomputed checksum | f000:1832 |
| 0x12574 | 0x1f | collection_flags | code f000:40dc-414e (set), f000:3ab7-3b5b (show) | f000:40dc,f000:40fa,f000:4117,f000:4126 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| f000:1832 | save_slot | sram_slots, live_checksum |
| f000:185e | load_slot | live state 0x0000-0x056d |
| f000:188b | slot_sum16 | - |
| f000:4ae7 | slot_valid | - |
| f000:4971 | draw_slot_list | - |
| f000:10b8 | system_menu_save | sram_slots |
| f000:18a7 | new_game_init | live state 0x000c-0x056e,  0x0002 signature,  date,  record table |
| f000:1945 | boot_init | whole SRAM (erase),  0x2573 |
| f000:0638 | snapshot_records | person_records_before |
| f000:52eb | status_panel | teacher_rating |
| f000:11ff | monthly_income | teacher_money |
| f000:00a7 | start_new_game_counter | newgame_counter, play_number |
| f000:4d66 | set_teacher_type | teacher_type |
| f000:0611 | event_of_day | event_today |
| f000:116c | event_lookahead | event_tomorrow, event_day_after |
| f000:25a8 | rng | rng_index |
| f000:40dc | set_collection_flag | collection_flags |

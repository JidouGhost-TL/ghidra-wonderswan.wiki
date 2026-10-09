# Gransta Chronicle: save map

Part of [Gransta Chronicle](Gransta-Chronicle#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (59 fields, 12 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 20000 | live game memory (not save data) | The first 20000 bytes of the cartridge memory are the game's working memory while playing; the save is a copy of parts of it kept further up. Changes every frame; not read as a save at power-on | raw | confirmed |
| cartridge SRAM | 4e20 | 2 | save marker | 0x0100 when a save exists, 0 on blank memory. Checked at the title screen to decide whether CONTINUE can be chosen | u16le | confirmed |
| cartridge SRAM | 4e22 | 2 | field snapshot: header word | First word of the field snapshot (0 in tested saves) | u16le | guessed |
| cartridge SRAM | 4e24 | 2 | field snapshot: map data segment | Same value as the event-script data segment kept in the event block (0xAD63 in tested saves); the data area of the current map | u16le | guessed |
| cartridge SRAM | 4e26 | 4 | field snapshot: current field handler | Far code address of the routine that runs the current field screen (E000:2A84 in tested saves), resumed after loading | far ptr (off,seg) | likely |
| cartridge SRAM | 4e2a | 8 | field snapshot: unknown 0008 | Unknown words | u16le x4 | guessed |
| cartridge SRAM | 4e32 | 174 | field snapshot: field variables | Small variables of the field screen (mode, counters, timers). Event scripts can address this area. Word at +0x0A (offset 0x001a) counts frames; word at +0x10 (0x0020) is the field mode (set to 4 after saving) | u16le words | likely |
| cartridge SRAM | 4ee0 | 86 | field snapshot: player figure | First entry of the figure table: the player character on the map. Bytes +2..+9 hold the on-screen box (left, top, right, bottom as 16-bit numbers); they change when the player walks | record (u16le fields) | likely |
| cartridge SRAM | 4f36 | 2494 | field snapshot: other figures | Entries 2-30 of the figure table (people, effects and objects on the current map), 0x56 bytes each | 29 x 0x56-byte records | likely |
| cartridge SRAM | 58f4 | 2 | field snapshot: unknown 0ad2 | Unknown word between the figure table and the next table | u16le | guessed |
| cartridge SRAM | 58f6 | 1402 | field snapshot: table at 0ad4 | Field table addressed by event scripts (contents not decoded) | raw | guessed |
| cartridge SRAM | 5e70 | 1322 | field snapshot: table at 104e | Field table addressed by event scripts (contents not decoded) | raw | guessed |
| cartridge SRAM | 639a | 992 | field snapshot: table at 1578 | Field table addressed by event scripts (contents not decoded) | raw | guessed |
| cartridge SRAM | 677a | 882 | field snapshot: table at 1958 | Field table addressed by event scripts (contents not decoded) | raw | guessed |
| cartridge SRAM | 6aec | 294 | field snapshot: scroll and screen state | Map scroll position and screen layer state; changes when the player walks to another part of the town | u16le words | guessed |
| cartridge SRAM | 6c12 | 36 | field snapshot: overlap with event block | The last 36 bytes of the field snapshot are the first 36 bytes of the event block (same memory, saved twice). On loading the event block is copied after the field snapshot, so the event block copy wins | raw | confirmed |
| cartridge SRAM | 6c36 | 2 | field snapshot checksum | 16-bit sum of the 7700 snapshot bytes (4E22-6C35) plus 0xFF | u16le | confirmed |
| cartridge SRAM | 6c38 | 2 | event: script data segment | Segment of the event-script data of the current map (0xAD63 in tested saves) | u16le | confirmed |
| cartridge SRAM | 6c3a | 2 | event: script entry number | Word taken from the script header when a script starts (0x00C3 in tested saves) | u16le | likely |
| cartridge SRAM | 6c3c | 2 | event: script position | Offset of the running event script inside its data (0x07EE in tested saves) | u16le | likely |
| cartridge SRAM | 6c3e | 2 | event: script scratch value | Temporary value used by event-script commands (1 in tested saves) | u16le | likely |
| cartridge SRAM | 6c40 | 1024 | event flags and variables | 512 story variables (16-bit each) used by event scripts: what has happened in the story. All zero this early in the game | u16le x512 | likely |
| cartridge SRAM | 7040 | 20 | event: local variables | 10 short-lived event-script variables (16-bit), cleared when a script starts | u16le x10 | likely |
| cartridge SRAM | 7054 | 8 | event: unknown 220c | Unknown | raw | guessed |
| cartridge SRAM | 705c | 124 | event: script work area | Area cleared when an event script starts; purpose not decoded | raw | guessed |
| cartridge SRAM | 70d8 | 16 | event: unknown 2290 | Unknown tail of the event block | raw | guessed |
| cartridge SRAM | 70e8 | 2 | event block checksum | 16-bit sum of the 1200 event bytes (6C38-70E7) plus 0xFF | u16le | confirmed |
| cartridge SRAM | 70ea | 2 | restart counter | Counts restarts of the story through the game's own restart routine (0 in tested saves); when not zero some values are raised by 0x14 | u16le | likely |
| cartridge SRAM | 70ec | 2 | party size | Number of characters in the party (1 in tested saves, at most 5) | u16le | confirmed |
| cartridge SRAM | 70ee | 2 | party member 1: character number | Which character this is (1 = the hero). New-game setup picks per-character starting values from it | u16le | likely |
| cartridge SRAM | 70f0 | 32 | party member 1: name | Character name typed on the name screen, up to 32 bytes, zero-padded. Kana take two bytes (first byte 0xAA), letters and the space one byte (ASCII). Test name typed: two kana, d, space, then five kana | game text codes | confirmed |
| cartridge SRAM | 7110 | 10 | party member 1: unknown 22 | Unknown words (2, 0, 1, 0, 0 for the hero at the start) | u16le x5 | guessed |
| cartridge SRAM | 711a | 2 | party member 1: unknown 2c | Unknown (100 for the hero at the start) | u16le | guessed |
| cartridge SRAM | 711c | 2 | party member 1: unknown 2e | Unknown (0) | u16le | guessed |
| cartridge SRAM | 711e | 2 | party member 1: unknown 30 | Unknown (4 for the hero at the start) | u16le | guessed |
| cartridge SRAM | 7120 | 2 | party member 1: unknown 32 | Unknown (0) | u16le | guessed |
| cartridge SRAM | 7122 | 4 | party member 1: unknown pair 34 | Two words (30 and 25 for the hero at the start) | u16le x2 | guessed |
| cartridge SRAM | 7126 | 4 | party member 1: unknown pair 38 | Two words (10 and 10 for the hero at the start) | u16le x2 | guessed |
| cartridge SRAM | 712a | 2 | party member 1: HP | Current hit points (90 at the start) | u16le | confirmed |
| cartridge SRAM | 712c | 2 | party member 1: max HP | Maximum hit points (90 at the start) | u16le | confirmed |
| cartridge SRAM | 712e | 2 | party member 1: MP | Current magic points (35 at the start); spell cost is taken from it | u16le | likely |
| cartridge SRAM | 7130 | 2 | party member 1: max MP | Maximum magic points (35 at the start) | u16le | likely |
| cartridge SRAM | 7132 | 10 | party member 1: unknown 44 | Unknown (zero at the start) | raw | guessed |
| cartridge SRAM | 713c | 12 | party member 1: unknown 4e | Unknown words (5, 5, 55, 5, 0, 3363 for the hero at the start); probably more character values | u16le x6 | guessed |
| cartridge SRAM | 7148 | 36 | party member 1: unknown 5a | Unknown (zero at the start) | raw | guessed |
| cartridge SRAM | 716c | 32 | party member 1: magic list | Up to 16 magic numbers the character knows (ten at the start: 1,3,5,7,23,20,32,9,41,52) | u16le x16 | likely |
| cartridge SRAM | 718c | 32 | party member 1: magic slot values | One word per magic slot, read alongside the magic list; new-game setup sets some to 1 depending on the character | u16le x16 | guessed |
| cartridge SRAM | 71ac | 2 | party member 1: unknown be | Set to 3 by new-game setup | u16le | guessed |
| cartridge SRAM | 71ae | 2 | party member 1: unknown c0 | Set to 10 by new-game setup | u16le | guessed |
| cartridge SRAM | 71b0 | 32 | party member 1: graphics name | Name of the character's graphics set as plain text (the hero: hr_fighter01) | ASCII, zero-padded | likely |
| cartridge SRAM | 71d0 | 904 | party members 2-5 | Four more party records, 0xE2 bytes each, same layout as member 1 (empty in tested saves) | 4 x 0xE2-byte records | likely |
| cartridge SRAM | 7558 | 2 | stored character count | Number of characters held in the second character list (at most 10); also sent over the link cable | u16le | likely |
| cartridge SRAM | 755a | 2260 | stored characters | Second character list: 10 records of 0xE2 bytes in the party-record layout (empty in tested saves) | 10 x 0xE2-byte records | likely |
| cartridge SRAM | 7e2e | 2 | money | Money. A new game starts with 300; gains are capped at 65535 and spending stops at 0 | u16le | confirmed |
| cartridge SRAM | 7e30 | 2 | item count | Number of entries in the item list (0 in tested saves, at most 60) | u16le | likely |
| cartridge SRAM | 7e32 | 120 | item list | Up to 60 item numbers (16-bit each) | u16le x60 | likely |
| cartridge SRAM | 7eaa | 80 | unknown 4c40 | Unknown tail of the party block (zero in tested saves) | raw | guessed |
| cartridge SRAM | 7efa | 2 | party block checksum | 16-bit sum of the 3600 party bytes (70EA-7EF9) plus 0xFF | u16le | confirmed |
| cartridge SRAM | 7efc | 260 | unused | Not used by the save (zero) | - | likely |

## Saved fields (7)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x14e20 | 2 | sram_save_marker | code e000:0fca/0fe8 | e000:0fc3 |
| 0x14e22-16c35 | 7700 | sram_save_field_snapshot | code e000:1106-110a; boot-time reads e000:1133 | e000:10f8 |
| 0x16c36 | 2 | sram_save_field_sum | code e000:111b; recomputed test saves | e000:10f8 |
| 0x16c38-170e7 | 1200 | sram_save_event_block | code e000:2ac6-2aca; boot-time reads e000:2af3 | e000:2ab8 |
| 0x170e8 | 2 | sram_save_event_sum | code e000:2adb; recomputed | e000:2ab8 |
| 0x170ea-17ef9 | 3600 | sram_save_party_block | code e000:f98e-f992; boot-time reads e000:f9bb | e000:f980 |
| 0x17efa | 2 | sram_save_party_sum | code e000:f9a3; recomputed | e000:f980 |

## Game code that changes saved values (20)

| Address | Name | Updates |
|---|---|---|
| e000:0fc3 | save_game | sram_save_marker, sram_save_field_snapshot, sram_save_event_block, sram_save_party_block + sums |
| e000:10f8 | save_field_block | sram 4e22-6c37 |
| e000:2ab8 | save_event_block | sram 6c38-70e9 |
| e000:f980 | save_party_block | sram 70ea-7efb |
| e000:0fe2 | save_exists | - |
| e000:0fa7 | load_game | work 0000-229f,  3e80-4c8f |
| e000:1121 | check_field_block | - |
| e000:2ae1 | check_event_block | - |
| e000:f9a9 | check_party_block | - |
| e000:10ce | load_field_block | work 0000-1e13 |
| e000:2a8e | load_event_block | work 1df0-229f |
| e000:f956 | load_party_block | work 3e80-4c8f |
| e000:f9d9 | new_game_party_setup | work_restart_count, work_party_count, work_stock_*, work_money(=300), party record 1 |
| e000:fb1a | add_party_member | work_party_count,  work_party_records |
| e000:fc0b | heal_party | record+0x3c, +0x40 |
| e000:6c51 | money_gain_and_save | work_money |
| e000:6c7e | money_spend_and_save | work_money |
| e000:1037 | restart_story | work_event_vars (clear),  work_restart_count++ |
| e000:2b44 | start_event_script | work_script_seg/entry/ptr,  clears script locals and 2214 area |
| e000:fc90 | add_item | work_item_list,  work_item_count |

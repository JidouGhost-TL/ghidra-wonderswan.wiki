# Makai Toushi SaGa: save map

Part of [Makai Toushi SaGa](Makai-Toushi-SaGa#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (46 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x3100 | work area | Not save data: the game uses this part of the battery memory as scratch space for map and screen data while playing; it is rewritten after power-on and never read before being written | - | confirmed |
| cartridge SRAM | 0x3100 | 0x200 | unused gap | Not used; stays zero | - | confirmed |
| cartridge SRAM | 0x3300 | 0x1 | last file | Number of the file saved or loaded last (0-2 = file 1-3); the file menus open with the cursor on it. Set to 0 when no file is valid | u8 | confirmed |
| cartridge SRAM | 0x3301 | 0xcb1 | files | Three save files of 0x43b bytes, file n (n=1..3) at 0x3301 + (n-1)*0x43b: a 0x439-byte copy of the game RAM at 0xd000-0xd438 followed by a 16-bit checksum. The rows below give the layout using file 1; the same layout applies to every file | struct[3] | confirmed |
| cartridge SRAM | 0x3301 | 0x1 | m1 status | Party member 1 status: 0xff = empty party place; bit 0 = fallen (reviving clears it for 100 money if the member has hearts left); bits 0-1 both mark a member who cannot act (skipped by floor damage, cannot be swapped); 0 = normal (file 1 position; in the game RAM at 0xd000) | u8 (0xff empty, bitflags) | likely |
| cartridge SRAM | 0x3302 | 0x4 | m1 name | Member 1 name, 4 characters (shown on the file list). Characters are in kana order: 0x00=あ 0x01=い 0x02=う ...; 0xd9 is a blank. a test save holds ああ followed by two blanks (file 1 position; in the game RAM at 0xd001) | game text codes | confirmed |
| cartridge SRAM | 0x3306 | 0x1 | m1 type | Member 1 race / monster type number (0xb1 for the starting human male); picks the stats table and the picture (file 1 position; in the game RAM at 0xd005) | u8 | likely |
| cartridge SRAM | 0x3307 | 0x2 | m1 hp | Member 1 current HP (file 1 position; in the game RAM at 0xd006) | u16le | confirmed |
| cartridge SRAM | 0x3309 | 0x2 | m1 max hp | Member 1 maximum HP (file 1 position; in the game RAM at 0xd008) | u16le | confirmed |
| cartridge SRAM | 0x330b | 0x1 | m1 hearts | Member 1 hearts (lives) in the low 4 bits; high 4 bits unknown flags (0x8 in a test save) (file 1 position; in the game RAM at 0xd00a) | u8 (low nibble count + flags) | confirmed |
| cartridge SRAM | 0x330c | 0x4 | m1 abilities | Member 1 four ability values copied from the type table when the member joins (likely strength, defence, agility, magic power in this order) (file 1 position; in the game RAM at 0xd00b) | u8 x4 | likely |
| cartridge SRAM | 0x3310 | 0x10 | m1 items | Member 1 eight item places, each 2 bytes: item number, then uses left (0xfe in a test save for an item without a use count); ff ff = empty (file 1 position; in the game RAM at 0xd00f) | 8 x (u8 id, u8 uses) | confirmed |
| cartridge SRAM | 0x3320 | 0x1f | m2 | Party member 2: same 0x1f-byte layout as member 1 (status, name, type, HP, max HP, hearts, abilities, items); first byte 0xff when the place is empty (file 1 position; in the game RAM at 0xd01f) | struct | confirmed |
| cartridge SRAM | 0x333f | 0x1f | m3 | Party member 3: same 0x1f-byte layout as member 1 (status, name, type, HP, max HP, hearts, abilities, items); first byte 0xff when the place is empty (file 1 position; in the game RAM at 0xd03e) | struct | confirmed |
| cartridge SRAM | 0x335e | 0x1f | m4 | Party member 4: same 0x1f-byte layout as member 1 (status, name, type, HP, max HP, hearts, abilities, items); first byte 0xff when the place is empty (file 1 position; in the game RAM at 0xd05d) | struct | confirmed |
| cartridge SRAM | 0x337d | 0x10 | bag | Eight more item places outside the members (item number, uses); ff ff = empty. Likely the shared bag (file 1 position; in the game RAM at 0xd07c) | 8 x (u8 id, u8 uses) | likely |
| cartridge SRAM | 0x338d | 0x12 | key items | Nine "important things" (だいじなもの) entries of 2 bytes; 0xff = empty (file 1 position; in the game RAM at 0xd08c) | 9 x (u8, u8) | likely |
| cartridge SRAM | 0x339f | 0x4 | unknown 9e | Unknown; zero in every save seen (file 1 position; in the game RAM at 0xd09e) | - | guessed |
| cartridge SRAM | 0x33a3 | 0x4 | money | Money; capped at 999999 (file 1 position; in the game RAM at 0xd0a2) | u32le | confirmed |
| cartridge SRAM | 0x33a7 | 0x8 | progress nibbles | Sixteen 4-bit story progress counters (two per byte, even number in the high half) (file 1 position; in the game RAM at 0xd0a6) | 16 x u4 | likely |
| cartridge SRAM | 0x33af | 0x1 | event bits ae | One-time event bits; the high 4 bits are set one by one by an event that runs only once each (file 1 position; in the game RAM at 0xd0ae) | bitflags | likely |
| cartridge SRAM | 0x33b0 | 0xc | vehicles | Three 4-byte place records (map, x, y, extra) for things the party can leave on the map and ride (likely vehicles); start values come from a table in the game (file 1 position; in the game RAM at 0xd0af) | 3 x (u8 map, u8 x, u8 y, u8) | likely |
| cartridge SRAM | 0x33bc | 0x1b | event flags | Story event flags, one bit each (bit n of flag k: byte k/8, bit k mod 8) (file 1 position; in the game RAM at 0xd0bb) | bitflags | likely |
| cartridge SRAM | 0x33d7 | 0x1 | riding | Which of the three place records (0xaf) the party is riding now: 0 = on foot, 1-3 (file 1 position; in the game RAM at 0xd0d6) | u8 | likely |
| cartridge SRAM | 0x33d8 | 0x3 | return point | A second map position (map, x, y); same start values as the current position (1, 0x11, 0x22). Likely the point to return to (last entrance) (file 1 position; in the game RAM at 0xd0d7) | u8 x3 | guessed |
| cartridge SRAM | 0x33db | 0x1 | max floor | Highest tower floor reached (load screen: "Nかいまで いきました") (file 1 position; in the game RAM at 0xd0da) | u8 | confirmed |
| cartridge SRAM | 0x33dc | 0x1 | current floor | Tower floor the party is on now (load screen: "いまは とうの Nかい") (file 1 position; in the game RAM at 0xd0db) | u8 | confirmed |
| cartridge SRAM | 0x33dd | 0x3 | position | Current map number and x, y position (file 1 position; in the game RAM at 0xd0dc) | u8 x3 | likely |
| cartridge SRAM | 0x33e0 | 0x4 | play time | Play time in screen frames (about 75.5 per second), shown as hours:minutes on the file list (file 1 position; in the game RAM at 0xd0df) | u32le | confirmed |
| cartridge SRAM | 0x33e4 | 0x1 | leader | Which party member (0-3) is shown on the file list (picture, name, HP, hearts) (file 1 position; in the game RAM at 0xd0e3) | u8 | confirmed |
| cartridge SRAM | 0x33e5 | 0x1 | carry over | Set to 0xff when the game is saved in a special state (likely after the ending); loading such a file starts a new game that keeps the monster book (ずかん) and the settings ("ずかんを ひきつぎ..." message) (file 1 position; in the game RAM at 0xd0e4) | u8 (0 / 0xff) | likely |
| cartridge SRAM | 0x33e6 | 0x1 | clear mark | When not 0 the file list draws an extra mark next to the file; carried into a new game together with the book (file 1 position; in the game RAM at 0xd0e5) | u8 | likely |
| cartridge SRAM | 0x33e7 | 0x1 | option number | A number setting on the settings (コンフィグ) screen, shown as value+1; new game value 4 (file 1 position; in the game RAM at 0xd0e6) | u8 | likely |
| cartridge SRAM | 0x33e8 | 0x1 | option switches | On/off settings on the settings screen, one bit each (bit 0 also shows はやい/おそい with bit 2); new game value 0x1f (file 1 position; in the game RAM at 0xd0e7) | bitflags | likely |
| cartridge SRAM | 0x33e9 | 0x4 | y buttons | What each of the Y1-Y4 buttons does (one number per button); new game values 3, 1, 8, 2 (file 1 position; in the game RAM at 0xd0e8) | u8 x4 | likely |
| cartridge SRAM | 0x33ed | 0x13 | monster book | Monster book (ずかん): one bit per type 0-149, set when a party member becomes that type (file 1 position; in the game RAM at 0xd0ec) | bitflags (150 bits) | likely |
| cartridge SRAM | 0x3400 | 0x6 | unknown ff | Unknown; zero in every save seen; kept with the settings and book when a new game is carried over (file 1 position; in the game RAM at 0xd0ff) | - | guessed |
| cartridge SRAM | 0x3406 | 0xcc | m1 history | History record of the member in party place 1: count of type changes (u16, stops at 999), position of the next entry (u16, counts down from 99 and wraps), 100 type numbers, then 100 more bytes stored with them. Moves with the member when the party order changes (file 1 position; in the game RAM at 0xd105) | u16le, u16le, u8 x100, u8 x100 | likely |
| cartridge SRAM | 0x34d2 | 0xcc | m2 history | History record of party place 2, same layout as place 1 (file 1 position; in the game RAM at 0xd1d1) | struct | likely |
| cartridge SRAM | 0x359e | 0xcc | m3 history | History record of party place 3, same layout as place 1 (file 1 position; in the game RAM at 0xd29d) | struct | likely |
| cartridge SRAM | 0x366a | 0xcc | m4 history | History record of party place 4, same layout as place 1 (file 1 position; in the game RAM at 0xd369) | struct | likely |
| cartridge SRAM | 0x3736 | 0x2 | magic | Fixed marker bytes 1b e4; a file without them counts as empty or broken (file 1 position; in the game RAM at 0xd435) | bytes | confirmed |
| cartridge SRAM | 0x3738 | 0x2 | unknown 437 | Unknown; last two bytes of the RAM copy, zero in every save seen (file 1 position; in the game RAM at 0xd437) | - | guessed |
| cartridge SRAM | 0x373a | 0x2 | checksum | Checksum: 16-bit sum of the file's 0x439 bytes before it (all bytes 0x00-0x438, marker included). An empty file is all zero; an erased file stores sum+1 so it fails (file 1 position; in the game RAM at 0xd439) | u16le | confirmed |
| cartridge SRAM | 0x3fb2 | 0xcb1 | backup files | Second copy of each of the three files at file + 0xcb1 (0x3fb2, 0x43ed, 0x4828), written at the same time as the first copy. At loading, the second copy is used only when the first fails its checksum or marker | struct[3] | confirmed |
| cartridge SRAM | 0x4c63 | 0x339d | unused tail | Not used; stays zero | - | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x13300 | 0x1 | sram_last_file | code 4000:6a0c/4000:6b04/4000:6b18; diff test saves | 4000:6a0c,4000:6b18,4000:6ace |
| 0x13301 | 0xcb1 | sram_files | code 4000:6a0c/4000:69a4; diff test saves; recomputed | 4000:6a48,4000:6a62 |
| 0x13fb2 | 0xcb1 | sram_files_copy2 | code 4000:6a0c/4000:69a4; diff test saves | 4000:6a48,4000:6a96 |

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| 4000:6a0c | save_file | sram_last_file, sram_files, sram_files_copy2, save_marker |
| 4000:6a48 | copy_and_sum | sram_files |
| 4000:69a4 | read_file | load_buffer (or caller DI) |
| 4000:69e1 | copy_check_file | - |
| 4000:6a62 | erase_file_copy1 | sram_files |
| 4000:6a96 | erase_file_copy2 | sram_files_copy2 |
| 4000:6ace | any_file_valid | sram_last_file |
| 4000:6b04 | get_last_file | - |
| 4000:6b18 | set_last_file | sram_last_file |
| 4000:6102 | save_menu_confirm | carry_over |
| 4000:7854 | load_file | party_members .. save_marker (RAM 0xd000) |
| 4000:66c6 | draw_file_entry | - |
| 4000:106d | new_game_init | party_members, bag_items, key_items, place_records, position, max_floor, current_floor, settings, monster_book, member_history |
| 4000:114e | frame_interrupt | play_frames |
| 4000:11f8 | member_join | party_members |
| 4000:5eb7 | add_type_history | monster_book, member_history |
| 4000:5f89 | swap_history | member_history |
| 4000:7722 | default_settings | settings |
| 6000:38f5 | add_money | money |
| 4000:9690 | revive_member | money, party_members |
| 5000:84e2 | leave_vehicle | place_records, riding |

# Umizuri ni Ikou!: save map

Part of [Umizuri ni Ikou!](Umizuri-ni-Ikou#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (15 fields, 11 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| built-in EEPROM | 0000 | 7 | shared-table ages | Age of each of the seven entries in a table that several games share in the console's built-in memory (one byte per entry, entry 1 first): 0 = most recently used, up to 6. When all are 0 they are first set to 6. Updated only when this game saves or loads | u8 x7 | confirmed |
| built-in EEPROM | 0007 | 1 | table header spare byte | Read and written back unchanged with the ages; never set by this game | u8 | confirmed |
| built-in EEPROM | 000c | 2 | game key | Key that marks this game's entry in the shared table: 000A. The game looks through entries 1-7 for this key; on the first save it takes the oldest entry (here entry 1, bytes 000C-0017) | u16le | confirmed |
| built-in EEPROM | 000e | 7 | progress record | The player's progress packed into 56 bits, stored plain (not scrambled). Bytes 000E..0014 form one number, 000E most significant; the rows below give its parts. The 10-character password the game shows is made from these bytes (see report) | packed bits, big-endian | confirmed |
| built-in EEPROM | 0014 | 1 (bits 0-4) | password key | Random number 8-31 picked each time a password is made; it scrambles the shown password so the same progress gives different passwords. Passwords with a key below 8 are refused | u5 | confirmed |
| built-in EEPROM | 0014 | 1 (bits 5-7) | stage | Current stage: 0-3 = stages 1-4, 4 = special stage | u3 | confirmed |
| built-in EEPROM | 0013 | 3 (bytes 0011-0013) | catch record, current stage | Twelve 2-bit values, one per fish (or monster) of the current stage in the stage's own list order: 0 = never caught, 1-3 = best catch grade so far. Fish 1-4 in 0013 (low bits first), 5-8 in 0012, 9-12 in 0011. Records for other stages are not kept | u2 x12 | confirmed |
| built-in EEPROM | 0010 | 1 (bits 0-5) | items | Six flags, one per item owned (3F = all six). Stage clear gives one random item not yet owned; using some items clears their flag | bitflags u6 | confirmed |
| built-in EEPROM | 000f | 2 (bits 38-45) | unknown counter | 8 bits packed between the items and the special-stage counter. Cleared on a new game; no other writer found in this game. Zero in both saves and in all seven public passwords | u8 | guessed |
| built-in EEPROM | 000e | 2 (bits 46-53) | special-stage counter | Two-digit counter shown on screen. Each stage clear adds a bonus worked out from the grades of fish caught; set to 10 when the special stage is chosen directly; counts down in the special stage, which ends when it reaches 0 | u8 | likely |
| built-in EEPROM | 000e | 1 (bits 6-7) | padding | Two zero bits at the top of the record | zero | confirmed |
| built-in EEPROM | 0015 | 2 | unused | Copied from two save-buffer bytes that no code fills; always 0 | zero | likely |
| built-in EEPROM | 0017 | 1 | valid marker | AA when the entry holds a saved password. On load the game shows the stored password only if this byte is AA | u8 const | confirmed |
| built-in EEPROM | 0018 | 48 | other shared-table entries | Entries 2-7 of the shared table (12 bytes each), free for other games; this game only uses one entry | bytes | confirmed |
| built-in EEPROM | 0060 | 20 | console owner data | The console owner's name and details set up in the console's own menu; not written or read by this game | bytes | likely |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xieep:0000 | 8 | ieep_table_ages | code f000:3ef1/3f88; diff boot->a test save | f000:3ef1 (via f000:406f) |
| 0xieep:000c | 2 | ieep_umizuri_key | code f000:4027; diff boot->a test save | f000:4014 |
| 0xieep:000e | 7 | ieep_progress_record | code f000:4032 loop; diff test saves; password recomputed | f000:4014 |
| 0xieep:0015 | 2 | ieep_unused | code; diff | f000:4014 |
| 0xieep:0017 | 1 | ieep_valid_marker | code f000:7e1d; diff | f000:4014 |

## Game code that changes saved values (22)

| Address | Name | Updates |
|---|---|---|
| f000:3d60 | ieep_table_dispatch | - |
| f000:3ea6 | ieep_table_save | ieep entry,  ieep_table_ages |
| f000:3e90 | ieep_table_load | ds:dx 10 bytes,  ieep_table_ages |
| f000:3ec6 | ieep_find_key | - |
| f000:3ef1 | ieep_update_ages | ieep_table_ages |
| f000:3f88 | ieep_pick_oldest | - |
| f000:4014 | ieep_write_entry | ieep_umizuri_key, ieep_progress_record, ieep_unused, ieep_valid_marker |
| f000:3ff1 | ieep_read_entry | ds:dx (08a2..08ab) |
| f000:4042 | ieep_read_word | dx |
| f000:406f | ieep_write_word | ieep word |
| f000:7e1d | save_password | save_buffer[9]=AA,  ieep entry |
| f000:7dff | load_password | 08a2-08ab |
| f000:a65f | pack_progress | pw_bits 08a2-08a8 |
| f000:a72b | copy_record_to_save | save_buffer 0e9e-0ea4,  record_backup 0f07 |
| f000:a74f | restore_save_buffer | save_buffer 0e9e-0ea4 |
| f000:a5c1 | make_password_text | 0e6a-0e73 (password chars),  pw_bits scrambled |
| f000:a80e | decode_password | pw_bits |
| f000:a917 | unpack_progress | stage 0e80,  catch_grades,  items 0e24,  0e28,  0e2b,  count 0e26 |
| f000:555c | get_stage_catch | - |
| f000:5454 | record_catch | catch_grades,  0e25,  0e26,  0e27,  0e2c |
| f000:f46d | stage_clear_bonus | 0e2a,  0e2b |
| f000:e4b5 | stage_clear | stage 0e80 (+1),  items 0e24 (random new item) |

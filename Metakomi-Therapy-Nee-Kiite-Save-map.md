# Metakomi Therapy: Nee Kiite!: save map

Part of [Metakomi Therapy: Nee Kiite!](Metakomi-Therapy-Nee-Kiite#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (23 fields, 10 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 8 | signature | The text "YOUYOU00". Checked at power-on; if it does not match, the whole save is wiped and rebuilt (new game with the first-meeting introduction). A save whose first six bytes form a repeated three-letter pattern but differ otherwise is reported as a different-version save | ASCII | confirmed |
| cartridge SRAM | 0008 | 1 | person count | How many people the game knows (you and everyone you have told it about), 0-40; the people list and the record area below are used up to this count | u8 | confirmed |
| cartridge SRAM | 0009 | 32 | story flags | On/off story flags (256 intended). The game places flag n at byte 9+8*n, bit (n mod 8) (it multiplies instead of divides), so only flags 0-3 fall inside this block, at 0009 bit0, 0011 bit1, 0019 bit2, 0021 bit3; higher flag numbers would land on later fields | bitflags | confirmed |
| cartridge SRAM | 0021 | 1 | flag 3: introduction finished | Bit 3 set when the opening introduction ends; at power-on it decides between the returning-visitor greeting and the first-meeting introduction | bitflags (bit 3) | confirmed |
| cartridge SRAM | 0029 | 8 | story counters 0-3 | Story counters 0-3 (two bytes each), never seen non-zero | u16le x4 | likely |
| cartridge SRAM | 0031 | 2 | story counter 4 | Story counter that changes during conversations: 50 at the start of the game, then 19, 20, 21 as conversations are finished. Read at power-on when choosing the greeting. Exact meaning not identified (possibly the current conversation topic number) | u16le | likely |
| cartridge SRAM | 0033 | 2 | story counter 5 | Story counter set to 50 at the start of the game and unchanged since; read at power-on together with counter 4. Meaning unknown | u16le | guessed |
| cartridge SRAM | 0035 | 52 | story counters 6-31 | Remaining story counters, all zero in every state seen | u16le x26 | likely |
| cartridge SRAM | 0069 | 640 | people list (names as shown) | 40 entries of 16 bytes: the name the game calls each person, up to 8 characters of 2 bytes each, padded with F0 00. Entry n belongs to person n (entry 0 is you). The entry after the last person holds "その他" (other / new person), shown as the last choice in the who-is-it menu. Entries 0 and 1 are copied to work memory at power-on for the dialogue | 2-byte font codes (F1xx = kana), F0 00 = end | confirmed |
| cartridge SRAM | 02e9 | 120 | text slots | 8 slots of 15 bytes for free text the story keeps (typed by the player); first byte FF = empty. Exact use not identified | 1-byte character codes, FF = empty | likely |
| cartridge SRAM | 0361 | 27680 | person records | 40 records of 692 (0x2B4) bytes, record n at 0361 + n*0x2B4 belongs to person n; layout in the following rows (offsets given for person 0). Unused records are FF with 8 zero bytes at the end | see rows below | confirmed |
| cartridge SRAM | 0361 | 8 | record: family name | Real name part 1 (本名) of the person, up to 8 characters, FF = end | 1-byte character codes (game font table), FF end | likely |
| cartridge SRAM | 0369 | 8 | record: given name | Real name part 2 (本名) of the person, up to 8 characters, FF = end | 1-byte character codes, FF end | likely |
| cartridge SRAM | 0371 | 8 | record: called name | The name the game calls the person (same text as the people list entry, one byte per character); used to find an existing person by name | 1-byte character codes, FF end | confirmed |
| cartridge SRAM | 0379 | 1 | record: sex and blood type | Low 4 bits: blood type (0=A, 1=B, 2=O, 3=AB, F=not told). High 4 bits: second profile answer, set during the introduction (most likely sex: 性別); F = not told | nibbles | confirmed |
| cartridge SRAM | 037a | 2 | record: birthday | Birthday: bits 0-4 day, bits 5-8 month, bits 9-15 year minus 1900; FFFF = not told | u16le bitfield | confirmed |
| cartridge SRAM | 037c | 7 | record: phone number | Phone number, two digits per byte (high 4 bits first), up to 14 digits; F = no digit | packed digits (digit = character code - 0xDC) | likely |
| cartridge SRAM | 0383 | 2 | record: unknown | 2 bytes between the phone number and the relationship list; FF in every state | unknown | guessed |
| cartridge SRAM | 0385 | 456 | record: relationships | 24 entries of 19 bytes, one per other person this person is linked to: byte 0 = other person number (FF = end of list); byte 1 = relationship type (low 6 bits, 0x18 = none); byte 2 = feeling (low 6 bits, 7 = none); byte 3 + bytes 4-15 = a code and up to 12 characters of text (what happened); bytes 16-18 = the last three values given, newest first | u8 codes + 1-byte character text | likely |
| cartridge SRAM | 054d | 192 | record: profile answers | 24 short text answers of 8 characters each (hobby, where they live, special skill and other profile questions), indexed by question number; first byte FF = not told | 1-byte character codes, FF end | likely |
| cartridge SRAM | 060d | 8 | record: trailer | 8 bytes set to zero when the cartridge is formatted and when a person is added or removed; never non-zero in any state. Meaning unknown (not a checksum: nothing reads it at power-on) | unknown | guessed |
| cartridge SRAM | 6f81 | 4223 | link transfer area | Area used when exchanging data with another WonderSwan (通信): received blocks of 240 or 173 bytes are stored here before being merged into the person records. Filled with FF when formatted | raw | likely |
| built-in EEPROM | 0000 | 128 | not used | The game never changes the console's internal memory (it holds only the console owner data); identical to power-on in every state | - | confirmed |

## Saved fields (0)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|

## Game code that changes saved values (21)

| Address | Name | Updates |
|---|---|---|
| e000:3b14 | save_check_signature | returns 1 valid / 2 other-version pattern / 0 invalid |
| e000:3b77 | save_format | whole SRAM: FF,  0000-0068=0,  names F0 00,  record trailers 0,  signature |
| e000:3bd2 | story_counter_set | SRAM 0029+2n (n<32) |
| e000:3bee | story_counter_get | AX |
| e000:3c04 | flag_set | SRAM 0009+8n bit n%8 |
| e000:3c2d | flag_clear | SRAM 0009+8n bit n%8 |
| e000:3c58 | flag_test | AL |
| e000:3c7b | names01_to_ram | RAM 1ccd |
| e000:3cb0 | person_count_get | AL |
| e000:3cbc | knowledge_percent | AX |
| e000:4133 | person_add_or_find | SRAM 0069 entry,  record+0x10,  0008,  その他 entry |
| e000:4210 | person_remove | shifts records and names up,  0008-1,  renumbers relationship links |
| e000:4411 - | relationship_find_or_add | record+0x24 entry byte 0 |
| e000:439c - | font_code_to_byte | AL |
| e000:470e | person_field_set | record fields 0-14 via table e000:46f0 |
| e000:4458 | person_field_get | RAM/registers |
| e000:4f00 | text_slot_set | SRAM 02e9+15n |
| e000:4f6d | text_slot_clear | SRAM 02e9+15n = FF |
| e000:5092 | link_send_prepare | RAM 02e1 |
| e000:518a | link_receive_store | SRAM 6f81 area |
| e000:52e5 | link_merge_person | person record fields |

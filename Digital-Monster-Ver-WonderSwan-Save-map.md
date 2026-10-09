# Digital Monster Ver. WonderSwan: save map

Part of [Digital Monster Ver. WonderSwan](Digital-Monster-Ver-WonderSwan#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (50 fields, 14 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 28671 | work memory | Game working memory and stack. Wiped to zero at every power-on, so nothing here survives a power cycle; not part of the save | - | confirmed |
| cartridge SRAM | 6fff | 1 | unknown | Byte just below the save block; not cleared at power-on, not written by the save routine, always 00 in all states | - | guessed |
| cartridge SRAM | 7000 | 1 | start marker | Start-of-block marker, always 02; the loader rejects the save if it is not 02 | u8 const 02 | confirmed |
| cartridge SRAM | 7001 | 2 | data length | Length of the data part, always 0x035a (858 bytes) | u16le | confirmed |
| cartridge SRAM | 7003 | 1 | clock ticks | Sub-second part of the in-game clock (0-74, one game second = 75 ticks) (in play kept at work address 0ec6) | u8 | confirmed |
| cartridge SRAM | 7004 | 1 | clock seconds | In-game clock seconds (0-59) (in play kept at work address 0ec7) | u8 | confirmed |
| cartridge SRAM | 7005 | 1 | clock minutes | In-game clock minutes (0-59); test save: 28, matching the clock shown after loading (12:29) (in play kept at work address 0ec8) | u8 | confirmed |
| cartridge SRAM | 7006 | 1 | clock hours | In-game clock hours (0-23); a new game starts at 12:00 (in play kept at work address 0ec9) | u8 | confirmed |
| cartridge SRAM | 7007 | 1 | clock speed | Ticks added per clock update (new game: 30); controls how fast the in-game clock runs (in play kept at work address 0eca) | u8 | likely |
| cartridge SRAM | 7008 | 4 | battle counter A | 32-bit counter raised by 1 after a match when a mode flag is clear; shown together with counter B (likely wins or losses) (in play kept at work address 0ecb) | u32le | likely |
| cartridge SRAM | 700c | 4 | battle counter B | 32-bit counter raised by 1 after a match when the same mode flag is set (the other half of the win/loss record) (in play kept at work address 0ecf) | u32le | likely |
| cartridge SRAM | 7010 | 4 | hours played | Number of in-game hours that have passed; raised each time the clock rolls over to a new hour (in play kept at work address 0ed3) | u32le | confirmed |
| cartridge SRAM | 7014 | 1 | unknown | Cleared at new game; no other use found (in play kept at work address 0ed7) | u8 | guessed |
| cartridge SRAM | 7015 | 1 | state flags | Bit flags tested in many places (bits 0x10, 0x08, value 0x1f checked) (in play kept at work address 0ed8) | bitflags | likely |
| cartridge SRAM | 7016 | 5 | list A | Five one-byte entries, ff = empty (an inventory-like list) (in play kept at work address 0ed9) | u8 x5 | likely |
| cartridge SRAM | 701b | 5 | list A counts | Five one-byte values paired with list A (counts or levels; compared with 4) (in play kept at work address 0ede) | u8 x5 | likely |
| cartridge SRAM | 7020 | 2 | money | Money total, capped at 60000 (in play kept at work address 0ee3) | u16le | likely |
| cartridge SRAM | 7022 | 30 | list B | Thirty one-byte entries, ff = empty slot (an item-like list) (in play kept at work address 0ee5) | u8 x30 | likely |
| cartridge SRAM | 7040 | 250 | records C | Ten records of 25 bytes, all empty (ff) in a new game; meaning unknown (in play kept at work address 0f03) | 10 x 25 bytes | guessed |
| cartridge SRAM | 713a | 10 | flag bytes | Ten bytes of bit flags set with OR (collection or event flags) (in play kept at work address 0ffd) | bitflags | likely |
| cartridge SRAM | 7144 | 1 | end constant | Last byte of the header part, set to fc at new game (in play kept at work address 1007) | u8 | likely |
| cartridge SRAM | 7145 | 2 | creature record +00 state | Record state/mode word (new game: 0; other modes set 8 or 6c). Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0934 + n*0x43 | u16le | guessed |
| cartridge SRAM | 7147 | 8 | creature record +02 unknown | Four words, zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0936 + n*0x43 | u16le x4 | guessed |
| cartridge SRAM | 714f | 2 | creature record +0a unknown | Word set to 1 at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 093e + n*0x43 | u16le | guessed |
| cartridge SRAM | 7151 | 1 | creature record +0c unknown | Zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0940 + n*0x43 | u8 | guessed |
| cartridge SRAM | 7152 | 1 | creature record +0d species | Creature kind number, used to index the ROM creature table (all 0 = starting kind). Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0941 + n*0x43 | u8 | likely |
| cartridge SRAM | 7153 | 9 | creature record +0e unknown | Eight bytes cleared then filled from the creature table, plus one more byte . Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0942 + n*0x43 | bytes | guessed |
| cartridge SRAM | 715c | 1 | creature record +17 unknown | Zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 094b + n*0x43 | u8 | guessed |
| cartridge SRAM | 715d | 1 | creature record +18 table value 1 | Copied from the creature table at creation . Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 094c + n*0x43 | u8 | guessed |
| cartridge SRAM | 715e | 2 | creature record +19 unknown | Zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 094d + n*0x43 | u8 x2 | guessed |
| cartridge SRAM | 7160 | 1 | creature record +1b table value 2 | Copied from the creature table at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 094f + n*0x43 | u8 | guessed |
| cartridge SRAM | 7161 | 1 | creature record +1c birth hour | Clock hour when the record was created (12 in a new game). Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0950 + n*0x43 | u8 | confirmed |
| cartridge SRAM | 7162 | 1 | creature record +1d birth minute | Clock minute when the record was created. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0951 + n*0x43 | u8 | confirmed |
| cartridge SRAM | 7163 | 3 | creature record +1e unknown | Zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0952 + n*0x43 | u8 x3 | guessed |
| cartridge SRAM | 7166 | 1 | creature record +21 table value 3 | Copied from the creature table at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0955 + n*0x43 | u8 | guessed |
| cartridge SRAM | 7167 | 3 | creature record +22 random stat | Value = creature table value + random 0-15, stored three times (likely current/max/base of one stat). Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0956 + n*0x43 | u8 x3 | likely |
| cartridge SRAM | 716a | 1 | creature record +25 unknown | Zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0959 + n*0x43 | u8 | guessed |
| cartridge SRAM | 716b | 1 | creature record +26 timer | Set to 25 or 180 at creation depending on a kind test. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 095a + n*0x43 | u8 | guessed |
| cartridge SRAM | 716c | 5 | creature record +27 unknown | Zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 095b + n*0x43 | u8 x5 | guessed |
| cartridge SRAM | 7171 | 1 | creature record +2c unknown | Set to 59 at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0960 + n*0x43 | u8 | guessed |
| cartridge SRAM | 7172 | 2 | creature record +2d random stat 2 | Creature table value + random 0-15. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0961 + n*0x43 | u16le | likely |
| cartridge SRAM | 7174 | 9 | creature record +2f unknown | Bytes and three words zero at creation (20 in some modes for +2f/+30). Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0963 + n*0x43 | mixed | guessed |
| cartridge SRAM | 717d | 1 | creature record +38 table value 4 | Copied from the creature table at creation . Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 096c + n*0x43 | u8 | guessed |
| cartridge SRAM | 717e | 6 | creature record +39 kind list | Kind number again followed by five ff (empty) entries. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 096d + n*0x43 | u8 x6 | guessed |
| cartridge SRAM | 7184 | 1 | creature record +3f group | Group number derived from the kind (kind/14, or 4/5 for high kinds). Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0973 + n*0x43 | u8 | likely |
| cartridge SRAM | 7185 | 3 | creature record +40 unknown | Word and byte zero at creation. Repeated for 8 records, 0x43 bytes apart (7145, 7188, 71cb, 720e, 7251, 7294, 72d7, 731a); in play kept at work address 0974 + n*0x43 | mixed | guessed |
| cartridge SRAM | 735d | 1 | end marker | End-of-block marker, always 03; the loader rejects the save if it is not 03 | u8 const 03 | confirmed |
| cartridge SRAM | 735e | 2 | checksum | CRC-16/KERMIT (polynomial 0x1021 reflected, start 0) over the length field, the data and the end marker (7001-735d), stored low byte first | CRC16 (2 bytes) | confirmed |
| cartridge SRAM | 7360 | 858 | hourly backup copy | Second copy written by the hourly save (same layout, starting at 735a, so its first 6 bytes overlap the main copy and are overwritten by the next main save). The loader never reads it (it checks the main copy twice), so it has no effect | same as main copy | confirmed |
| cartridge SRAM | 76ba | 2374 | unused | Never written by the game | - | confirmed |

## Saved fields (7)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x17000-17000 | 1 | save_stx | code d000:6713 / d000:6854 | 1 |
| 0x17001-17002 | 2 | save_len | code d000:6713 / d000:6854 | 1 |
| 0x17003-17144 | 322 | save_hdr | code d000:6713 copy from 10b52; diff | 1 |
| 0x17145-1735c | 536 | save_records | code d000:6713 copy from 10c94; diff | 1 |
| 0x1735d-1735d | 1 | save_etx | code d000:6713 / d000:6854 | 1 |
| 0x1735e-1735f | 2 | save_crc | code d000:051e; recomputed | 1 |
| 0x1735a-176b9 | 864 | save_backup | code f000:1c0c; diff test saves | 1 |

## Game code that changes saved values (13)

| Address | Name | Updates |
|---|---|---|
| d000:001a reset | reset | work memory 10000-16ffe (cleared) |
| d000:26a8 | boot_load_game | img_hdr, img_records, clk_*, creature_rec |
| d000:4bd1 | new_game_init | creature_rec, clk_*, cnt_*, hours_played, list_a, list_b, records_c, flag_bytes, money |
| d000:44a4 | creature_record_create | creature_rec[n] |
| d000:4cff | save_pack_or_unpack | al=0: img_records<-creature_rec,  img_hdr<-10ec6,  then save_*; al=1: reverse + clk_step |
| d000:4ddc | save_pack_stage | img_records[n] (n 0-7) or img_hdr (n=8) |
| d000:6713 | save_block_write | save_stx, save_len, save_hdr, save_records, save_etx, save_crc (dl=0) or save_backup (dl=1) |
| d000:67ea | save_block_load | img_hdr, img_records |
| d000:6854 | save_block_verify | - |
| d000:051e | crc16_kermit | - |
| f000:1b0d | clock_tick_and_autosave | clk_*, hours_played, save_* (phase 9 of main_counter), save_backup (hour rollover) |
| e000:013d | menu_save_exit (likely) | save_* |
| e000:c96a | add_money_reward | money |

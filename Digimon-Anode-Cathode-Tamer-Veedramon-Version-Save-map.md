# Digimon Anode/Cathode Tamer: Veedramon Version: save map

Part of [Digimon Anode/Cathode Tamer: Veedramon Version](Digimon-Anode-Cathode-Tamer-Veedramon-Version#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (57 fields, 16 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 0x5fc8 | game work memory | Everything below 5FC8 is live game memory (the game keeps its working variables on the save chip); the save itself is the copy at 6000 | - | confirmed |
| cartridge SRAM | 5fc8 | 0x38 | work area below save | Not save data: written on every power-on even with blank memory and never read before being rewritten; most likely the top of the game stack | - | likely |
| cartridge SRAM | 6000 | 0x1 | copy 0 start marker | Start marker of the first save copy, always 02; a copy without it counts as empty | u8 const 0x02 | confirmed |
| cartridge SRAM | 6001 | 0x2 | copy 0 length | Length of the saved data block that follows (always 0B1F = 2847 bytes) | u16le | confirmed |
| cartridge SRAM | 6003 | 0x10 | game tag | Which of the two games on the cartridge the save belongs to: "ｱﾉｰﾄﾞﾃﾞｼﾞﾓﾝV000" (Anode Tamer) or "ｶｿｰﾄﾞﾃﾞｼﾞﾓﾝV000" (Cathode Tamer), 15 characters and a 00; Continue first tries the copy as Anode, then as Cathode, and a copy whose tag matches neither is rejected. The natural save is an Anode Tamer save | half-width katakana + ascii, 00 end | confirmed |
| cartridge SRAM | 6013 | 0x1 | resume mode | Where Continue resumes: 0 = on the field map (normal save from the field menu); 2 is written by a second saving routine; 1 is set by other code | u8 | likely |
| cartridge SRAM | 6014 | 0x4 | unknown 0a4e | Unknown 4-byte value (zero in both natural saves) | u32le? | guessed |
| cartridge SRAM | 6018 | 0x4 | battle counter | Counter raised in battles (+1 or +3 per event) and capped at 10000, then reset to 0; 13 in the natural save | u32le | likely |
| cartridge SRAM | 601c | 0x870 | Digimon list | 30 Digimon records of 0x48 (72) bytes each; only the first is used in the natural saves; per-byte rows below are for record 0 and apply to every record | 30 x 72-byte records | confirmed |
| cartridge SRAM | 601c | 0x1 | record: in use | 1 = this record holds a Digimon, 0 = empty | u8 | confirmed |
| cartridge SRAM | 601d | 0x1 | record: species | Species number of the Digimon (2 = Agumon in the natural save, third entry of the game species name list Botamon, Koromon, Agumon, ...); used to mark the species as owned | u8 | confirmed |
| cartridge SRAM | 601e | 0x8 | record: name | Name of the Digimon ("Agumon"), in the game letter codes (A=0x21..Z=0x3A, a=0x3E..z=0x57, space=00), ended and padded with FF | game letter codes, FF end | confirmed |
| cartridge SRAM | 6026 | 0x8 | record: second name | A second name in the same letter codes ("Biyomon" in the natural save); meaning unknown | game letter codes, FF end | guessed |
| cartridge SRAM | 602e | 0x3 | record: bytes 12-14 | Unknown (03 00 00); part of a run copied from a ROM table of per-species starting values | u8[3] | guessed |
| cartridge SRAM | 6031 | 0xa | record: base values | Five 16-bit values (150, 32, 7, 10, 24 for Agumon) equal to the per-species starting values in the ROM; most likely the Digimon parameters (hit points and the attack power / defense power / speed the game text talks about), exact order not proven | u16le x5 | likely |
| cartridge SRAM | 603b | 0x2 | record: bytes 1f-20 | Two small values (03, 08) also taken from the same species table | u8 x2 | guessed |
| cartridge SRAM | 603d | 0x3 | record: bytes 21-23 | Unknown (zero) | u8[3] | guessed |
| cartridge SRAM | 6040 | 0x2 | record: walk counters | Two counters that rise together while walking on the map (3 -> 43 between the two natural saves) | u8 x2 | likely |
| cartridge SRAM | 6042 | 0xe | record: bytes 26-33 | Unknown Digimon data (zero) | unknown | guessed |
| cartridge SRAM | 6050 | 0x14 | record: bytes 34-47 | Unknown Digimon data (ten FF 00 pairs in the used record, likely ten empty slots) | unknown | guessed |
| cartridge SRAM | 688c | 0x20 | unknown 4fc8 | Unknown 32-byte list (02 then FF fill in the natural save) | u8[32] | guessed |
| cartridge SRAM | 68ac | 0x1 | unknown 4ff0 | Unknown count-like byte (1); raised and lowered by one routine in the fixed code | u8 | guessed |
| cartridge SRAM | 68ad | 0x1 | Digimon count | Number of used records in the Digimon list (1) | u8 | confirmed |
| cartridge SRAM | 68ae | 0x3 | unknown 0a32 | Unknown 3 bytes (FF FF FF) | u8[3] | guessed |
| cartridge SRAM | 68b1 | 0x1 | unknown 0a36 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 68b2 | 0x1 | unknown 0a30 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 68b3 | 0x12 | event triggers | 18 story-event trigger flags; 1 starts the matching event once (the first is set at new game, 1 in the natural save) | u8[18] | likely |
| cartridge SRAM | 68c5 | 0x1 | Digimon capacity | How many Digimon the player may hold; 8 at new game, raised by 2, 3 or 5 by story events (8 in the natural save) | u8 | likely |
| cartridge SRAM | 68c6 | 0x71 | species table | One byte per species (113): 2 = owned (refreshed from the Digimon list before every save), 1 = other state (likely seen) | u8[113] | likely |
| cartridge SRAM | 6937 | 0x49 | unknown 13b8 | Unknown 73 bytes (all zero) | u8[73] | guessed |
| cartridge SRAM | 6980 | 0x71 | unknown 0a5a | Unknown 113 bytes, one per species (all zero) | u8[113] | guessed |
| cartridge SRAM | 69f1 | 0xd8 | unknown 0952 | Unknown 216 bytes (all zero) | u8[216] | guessed |
| cartridge SRAM | 6ac9 | 0xb | unknown 0a38 | Unknown 11 bytes (zero) | u8[11] | guessed |
| cartridge SRAM | 6ad4 | 0x1 | map number | Map the player is on (4 = lake house area in a test save, 1 = facility hub in a test save) | u8 | confirmed |
| cartridge SRAM | 6ad5 | 0x1 | player X | Player X position on the map (0x48 in a test save, 0x18 in a test save) | u8 | confirmed |
| cartridge SRAM | 6ad6 | 0x1 | player Y | Player Y position on the map (0x58 in a test save, 0x48 in a test save) | u8 | confirmed |
| cartridge SRAM | 6ad7 | 0x12 | unknown 36aa | 18 bytes counting 00..11 (an order/permutation table) | u8[18] | guessed |
| cartridge SRAM | 6ae9 | 0x1 | unknown 369e | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6aea | 0xc | event done flags | 12 flags set to 1 when a story event has been played (all 0 in the natural saves) | u8[12] | likely |
| cartridge SRAM | 6af6 | 0x1 | unknown 3796 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6af7 | 0x14 | unknown 52c6 | Unknown 20 bytes (32 39 2F then FF and 00) | u8[20] | guessed |
| cartridge SRAM | 6b0b | 0x1 | unknown 384c | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6b0c | 0x1 | unknown 3830 | Unknown byte (0x1E) | u8 | guessed |
| cartridge SRAM | 6b0d | 0x1 | unknown 0a2e | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6b0e | 0x1 | unknown 0a2c | Unknown byte (0); one saving routine raises it by one just for the save and lowers it after, battle code also changes it (likely an area or chapter number) | u8 | guessed |
| cartridge SRAM | 6b0f | 0x6 | unknown 0948-094d | Three unknown 16-bit values (zero) | u16le x3 | guessed |
| cartridge SRAM | 6b15 | 0x6 | unknown 1340-1345 | Three unknown 16-bit values (zero) | u16le x3 | guessed |
| cartridge SRAM | 6b1b | 0x3 | unknown 5238 | Unknown 3 bytes (FF FF FF) | u8[3] | guessed |
| cartridge SRAM | 6b1e | 0x4 | unknown 36c4-36c7 | Two unknown 16-bit values (zero) | u16le x2 | guessed |
| cartridge SRAM | 6b22 | 0x1 | copy 0 end marker | End marker, always 03 | u8 const 0x03 | confirmed |
| cartridge SRAM | 6b23 | 0x2 | copy 0 checksum | CRC-16/KERMIT (polynomial 0x1021 reflected, start 0) over the length field, data and end marker (copy bytes 1..0xB22), stored low byte first | u16le | confirmed |
| cartridge SRAM | 6b25 | 0x4 | copy 0 padding | Unused gap between copies (zero) | - | confirmed |
| cartridge SRAM | 6b29 | 0xb29 | copy 1 (backup) | Second identical copy with the same layout as 6000-6B28, written right after the first on every save; read only when the first copy is missing, damaged or has the wrong tag | same as copy 0 | confirmed |
| cartridge SRAM | 7652 | 0x1ae | gap after save | Unused by the save (zero) | - | likely |
| cartridge SRAM | 7800 | 0x10 | gift buffer | 16 bytes checked after loading against the tag text "ﾓﾝﾓﾝﾃﾞｼﾞﾓﾝ V002"; when they match and there is room, the Digimon record that follows at 7810 is added to the list (its name filled from the species name list), the game saves itself and the buffer is cleared (likely a link/download gift mailbox); zero in the natural saves | u8[16] + 72-byte record | likely |
| cartridge SRAM | 7810 | 0x48 | gift record | The Digimon record delivered with the gift buffer (same 72-byte layout as the list records) | 72-byte record | likely |
| cartridge SRAM | 7858 | 0x7a8 | rest of chip | Unused by the save (zero) | - | likely |

## Saved fields (2)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x16000-16b28 | 2857 | save_copy0 | code d000:5703; recomputed CRC test saves | d000:5703 |
| 0x16b29-17651 | 2857 | save_copy1 | code d000:5703 DL=1 | d000:5703 |

## Game code that changes saved values (18)

| Address | Name | Updates |
|---|---|---|
| d000:58ef | save_game | save_staging, save_copy0, save_copy1 |
| d000:5703 | write_save_copy | save_copy0/1 |
| d000:5850 | check_save_copy | - |
| d000:57ec | read_save_copy | save_staging |
| d000:5b3d | load_game | all live save vars,  digimon_count,  gift_mailbox |
| d000:05f7 | crc16_kermit | - |
| f000:e228 (called as fe22:0008) | far_memcpy | - |
| f000:0ce3 | mark_owned_species | species_table |
| d000:78f9 | field_menu_handler | resume_mode, map_number, player_x, player_y |
| d000:a9c9 | special_save | resume_mode |
| f000:3fcc | event_save | - |
| f000:de70 | area_save | var_0a2c, event_triggers |
| d000:946e | story_event_handler | event_done, digimon_capacity, digimon_count, battle_counter, player_x, player_y, map_number |
| e000:a07d | battle_score | battle_counter |
| e000:0d70 | battle_counter_reset | battle_counter |
| f000:bf95 | new_game_init | resume_mode, battle_counter, digimon_capacity, event_triggers, var_4ff0 |
| d000:8b81 | field_walk | player_x, player_y |
| d000:2d7e | title_continue | game_side |

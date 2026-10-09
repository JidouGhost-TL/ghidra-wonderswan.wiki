# Digimon Adventure (Campaign Limited Version): save map

Part of [Digimon Adventure (Campaign Limited Version)](Digimon-Adventure-Campaign-Limited-Version#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (52 fields, 13 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 0x5fd7 | game work memory | Live game memory: the game runs out of the save chip, so everything below 5FD7 changes all the time; it is rebuilt at power-on and is not the save | - | confirmed |
| cartridge SRAM | 5fd7 | 0x29 | work area below save | Not save data: written at every power-on even with blank memory and never read back first (most likely the top of the game stack) | - | likely |
| cartridge SRAM | 6000 | 0x1 | copy 1 start marker | Start marker of the first save copy, always 02; a copy without it counts as empty | u8 const 0x02 | confirmed |
| cartridge SRAM | 6001 | 0x2 | copy 1 length | Length of the saved data block that follows, always 0B1F (2847 bytes) | u16le | confirmed |
| cartridge SRAM | 6003 | 0x10 | game tag | Fixed tag text "ﾓﾝﾓﾝﾃﾞｼﾞﾓﾝ V002" (half-width katakana and ASCII) copied from the game ROM; a copy whose tag does not match is not loaded | half-width katakana/ascii | confirmed |
| cartridge SRAM | 6013 | 0x1 | resume mode | Where Continue resumes: 0 = on the field map (normal save from the menu); 1 = inside a card-battle chapter (restarts the chapter from chapter/stage numbers below); 2 is written by a second save path | u8 | likely |
| cartridge SRAM | 6014 | 0x4 | unknown 0a4c | Unknown 4-byte value (zero in both natural saves; cleared at new game) | u32le? | guessed |
| cartridge SRAM | 6018 | 0x4 | battle counter | Counter that grows by 1 or 3 in card battles and is capped at 10000 (12 in the natural save); a story event resets it to 0 | u32le | likely |
| cartridge SRAM | 601c | 0x870 | Digimon list | 30 Digimon records of 72 bytes each (only the first is used in the natural save); bytes per record below, shown for record 1 | 30 x 72-byte records | confirmed |
| cartridge SRAM | 601c | 0x1 | record: in use | 1 = this record holds a Digimon, 0 = empty | u8 | confirmed |
| cartridge SRAM | 601d | 0x1 | record: species | Species number of the Digimon (2 in the natural save) | u8 | confirmed |
| cartridge SRAM | 601e | 0x10 | record: bytes 02-11 | 16-byte block copied from a table in the game ROM when a story event gives a Digimon (likely its base data and name); byte 02 is FF in empty records | u8[16] | likely |
| cartridge SRAM | 602e | 0x12 | record: bytes 12-23 | Unknown Digimon data (likely stats) | unknown | guessed |
| cartridge SRAM | 6040 | 0x2 | record: walk counters | Two counters that rise together while walking on the map (1 -> 5 between the two natural saves) | u8 x2 | likely |
| cartridge SRAM | 6042 | 0x22 | record: bytes 26-47 | Unknown Digimon data; bytes 26, 2F and 30 are cleared at new game and 2F when a Digimon is given (FF/00 pairs in the used record) | unknown | guessed |
| cartridge SRAM | 688c | 0x20 | unknown list 2a68 | Unknown 32-byte list (02 then FF fill in the natural save; all FF at new game) | u8[32] | guessed |
| cartridge SRAM | 68ac | 0x1 | unknown count 2a90 | Unknown count-like byte (1 in the natural save; 0 at new game), likely the number of used entries of the previous list | u8 | guessed |
| cartridge SRAM | 68ad | 0x1 | Digimon count | Number of used records in the Digimon list (1) | u8 | confirmed |
| cartridge SRAM | 68ae | 0x3 | unknown 0a30 | Unknown 3 bytes (FF FF FF, the new-game value) | u8[3] | guessed |
| cartridge SRAM | 68b1 | 0x1 | unknown 0a34 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 68b2 | 0x1 | unknown 0a2e | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 68b3 | 0x12 | event triggers | 18 event trigger flags; a value of 1 starts the matching story event once (the first is 1, set at new game) | u8[18] | likely |
| cartridge SRAM | 68c5 | 0x1 | Digimon capacity | How many Digimon the player may hold; 8 at new game, story events raise it by 2, 3 or 5 | u8 | likely |
| cartridge SRAM | 68c6 | 0x71 | species table | One byte per species (113): 2 = owned/registered. In this edition a new game already marks every species 2 (all 113 are 2 in the natural save) | u8[113] | likely |
| cartridge SRAM | 6937 | 0x49 | unknown table 13b2 | Unknown 73-byte table; a new game sets every entry to 2 in this edition (all 2 in the natural save) | u8[73] | guessed |
| cartridge SRAM | 6980 | 0x71 | per-species counters | One counter per species (113), raised by 1 by battle code and capped at 100 (all zero in the natural save) | u8[113] | likely |
| cartridge SRAM | 69f1 | 0xd8 | unknown records 0950 | Unknown 216 bytes = 3 records of 72 bytes, same size as a Digimon record (all zero) | 3 x 72 bytes | guessed |
| cartridge SRAM | 6ac9 | 0xb | unknown 0a36 | Unknown 11 bytes (zero) | u8[11] | guessed |
| cartridge SRAM | 6ad4 | 0x1 | map number | Map the player is on (4 = the island area in the natural save) | u8 | likely |
| cartridge SRAM | 6ad5 | 0x1 | player X | Player X position on the map (0x58 next to the terminal box) | u8 | confirmed |
| cartridge SRAM | 6ad6 | 0x1 | player Y | Player Y position on the map (0x48) | u8 | likely |
| cartridge SRAM | 6ad7 | 0x12 | order table 2864 | 18 bytes 00..11 (set in this order at new game); used as an index table by the field code (a slot/order permutation) | u8[18] | likely |
| cartridge SRAM | 6ae9 | 0x1 | unknown flag 2858 | Unknown flag (0); a story event sets it to 1 | u8 | guessed |
| cartridge SRAM | 6aea | 0xc | event done flags | 12 flags set to 1 when a story event has been played (all 0 in the natural save) | u8[12] | likely |
| cartridge SRAM | 6af6 | 0x1 | unknown flag 2958 | Unknown flag (0); set to 1 by one routine | u8 | guessed |
| cartridge SRAM | 6af7 | 0x14 | unknown 437c | Unknown 20 bytes (E8 E8 EA EA EA, then FF and 00 in the natural save); one routine scans it for FF | u8[20] | guessed |
| cartridge SRAM | 6b0b | 0x1 | unknown 2a10 | Unknown byte (0) | u8 | guessed |
| cartridge SRAM | 6b0c | 0x1 | story progress byte 29f4 | Unknown byte, 0x1E at new game; story events set it to 0x1F and 0x20 | u8 | guessed |
| cartridge SRAM | 6b0d | 0x1 | chapter number | Card-battle chapter number (0 in the natural save; menu choices set 1-17); Continue in resume mode 1 uses it with the next byte to pick the chapter | u8 | likely |
| cartridge SRAM | 6b0e | 0x1 | stage number | Stage within the chapter (0); checked together with the chapter number; a battle-time save stores it plus one | u8 | likely |
| cartridge SRAM | 6b0f | 0x6 | unknown 0946-094b | Three unknown 16-bit values (zero) | u16le x3 | guessed |
| cartridge SRAM | 6b15 | 0x6 | unknown 133a-133f | Three unknown 16-bit values (zero) | u16le x3 | guessed |
| cartridge SRAM | 6b1b | 0x3 | unknown 42f2 | Unknown 3 bytes (FF FF FF, the new-game value) | u8[3] | guessed |
| cartridge SRAM | 6b1e | 0x4 | unknown 287e | Unknown 32-bit value (zero; cleared at new game) | u32le? | guessed |
| cartridge SRAM | 6b22 | 0x1 | copy 1 end marker | End marker, always 03 | u8 const 0x03 | confirmed |
| cartridge SRAM | 6b23 | 0x2 | copy 1 checksum | CRC-16/KERMIT (polynomial 0x1021 reflected, start 0) over the length field, data and end marker (copy bytes 1..0xB22), stored low byte first | u16le | confirmed |
| cartridge SRAM | 6b25 | 0x4 | copy 1 padding | Unused gap between the copies (zero) | - | confirmed |
| cartridge SRAM | 6b29 | 0xb29 | copy 2 (backup) | Second identical copy with the same layout as 6000-6B28; written right after the first on every save; read only when the first copy is missing, damaged or has the wrong tag | same as copy 1 | confirmed |
| cartridge SRAM | 7652 | 0x1ae | gap after save | Unused by the save (zero) | - | likely |
| cartridge SRAM | 7800 | 0x10 | gift buffer | 16 bytes checked after loading: when they equal the game tag and there is room, the 72-byte Digimon record that follows at 7810 is added to the list, the game saves itself and this tag is cleared (most likely a link/download gift) | u8[16] | likely |
| cartridge SRAM | 7810 | 0x48 | gift record | The Digimon record that goes with the gift buffer (zero in the natural save) | 72-byte record | likely |
| cartridge SRAM | 7858 | 0x7a8 | unused tail | Unused by the save (zero) | - | likely |

## Saved fields (243)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x16000-16b28 | 2857 | save_copy1 | code d000:5327; recomputed CRC test saves | d000:5327 |
| 0x16b29-17651 | 2857 | save_copy2 | code d000:5327 called twice by d000:5513 | d000:5327 |
| 0x17800-1780f | 16 | gift_tag | code d000:598b..5a0a; boot reads a test save | - |
| 0x17810-17857 | 72 | gift_record | code d000:59ca..59e6 | - |
| 0x0415-041e | 10 | sram_023c | - | 1 |
| 0x1d2f-1d36 | 8 | sram_023e | - | 4 |
| 0x10000 | 1 | sram_0000 | - | 3 |
| 0x10001 | 1 | sram_0001 | - | 4 |
| 0x10002 | 1 | sram_0002 | - | 3 |
| 0x10003 | 1 | sram_0003 | - | 2 |
| 0x10004 | 1 | sram_0004 | - | 3 |
| 0x10005 | 1 | sram_0005 | - | 4 |
| 0x100b0 | 1 | sram_00b0 | - | 5 |
| 0x100b1-100b2 | 2 | sram_00b1 | - | 5 |
| 0x100b3-100b4 | 2 | sram_00b3 | - | 5 |
| 0x100b5-100b6 | 2 | sram_00b5 | - | 3 |
| 0x100b7-100b8 | 2 | sram_00b7 | - | 3 |
| 0x100b9-100c0 | 8 | sram_00b9 | - | 2 |
| 0x100c1 | 1 | sram_00c1 | - | 3 |
| 0x100c2 | 1 | sram_00c2 | - | 2 |
| 0x100c3 | 1 | sram_00c3 | - | 3 |
| 0x100c4 | 1 | sram_00c4 | - | 4 |
| 0x100c5 | 1 | sram_00c5 | - | 3 |
| 0x100c6-100cb | 6 | sram_00c6 | - | 2 |
| 0x100cc-100cd | 2 | sram_00cc | - | 3 |
| 0x100ce-100d1 | 4 | sram_00ce | - | 2 |
| 0x100d2-100d3 | 2 | sram_00d2 | - | 5 |
| 0x100d4-100d5 | 2 | sram_00d4 | - | 3 |
| 0x100d6-100d7 | 2 | sram_00d6 | - | 5 |
| 0x10436-10473 | 62 | sram_0436 | - | 3 |
| 0x10606-10609 | 4 | sram_0606 | - | 2 |
| 0x1060a | 1 | sram_060a | - | 4 |
| 0x1060b-10643 | 57 | sram_060b | - | 3 |
| 0x107d6-107ed | 24 | sram_07d6 | - | 2 |
| 0x1091e-1091f | 2 | sram_091e | - | 5 |
| 0x10920-10921 | 2 | sram_0920 | - | 4 |
| 0x10922-10923 | 2 | sram_0922 | - | 3 |
| 0x10924-10925 | 2 | sram_0924 | - | 3 |
| 0x10926 | 1 | sram_0926 | - | 26 |
| 0x1092c | 1 | sram_092c | - | 7 |
| 0x1092d | 1 | sram_092d | - | 1 |
| 0x1092e | 1 | sram_092e | - | 5 |
| 0x1092f | 1 | sram_092f | - | 1 |
| 0x10930 | 1 | sram_0930 | - | 7 |
| 0x10931 | 1 | sram_0931 | - | 1 |
| 0x10932 | 1 | sram_0932 | - | 21 |
| 0x10933 | 1 | sram_0933 | - | 1 |
| 0x10a2d | 1 | sram_0a2d | - | 1 |
| 0x10a2f | 1 | sram_0a2f | - | 1 |
| 0x10a33 | 1 | sram_0a33 | - | 1 |
| 0x10a35 | 1 | sram_0a35 | - | 1 |
| 0x10a42-10a43 | 2 | key_changed | button-reading code | 3 |
| 0x10a44-10a45 | 2 | key_held | button-reading code | 2 |
| 0x10a46-10a47 | 2 | key_held\|changed | button-reading code | 2 |
| 0x10a48 | 1 | sram_0a48 | - | 3 |
| 0x10a49 | 1 | sram_0a49 | - | 1 |
| 0x10a4b | 1 | sram_0a4b | - | 1 |
| 0x10a50 | 1 | sram_0a50 | - | 6 |
| 0x10a51-10a53 | 3 | sram_0a51 | - | 1 |
| 0x10a55 | 1 | sram_0a55 | - | 1 |
| 0x10ac8 | 1 | sram_0ac8 | - | 2 |
| 0x10ac9 | 1 | sram_0ac9 | - | 1 |
| 0x113fc | 1 | sram_13fc | - | 3 |
| 0x113fd | 1 | sram_13fd | - | 6 |
| 0x113fe | 1 | sram_13fe | - | 99 |
| 0x113ff | 1 | sram_13ff | - | 2 |
| 0x11414 | 1 | sram_1414 | - | 3 |
| 0x11415 | 1 | sram_1415 | - | 1 |
| 0x11416 | 1 | sram_1416 | - | 4 |
| 0x11417 | 1 | sram_1417 | - | 1 |
| 0x11418 | 1 | sram_1418 | - | 4 |
| 0x11419 | 1 | sram_1419 | - | 1 |
| 0x1141a | 1 | sram_141a | - | 33 |
| 0x1141b | 1 | sram_141b | - | 1 |
| 0x1141c | 1 | sram_141c | - | 32 |
| 0x1141d | 1 | sram_141d | - | 1 |
| 0x1141e | 1 | sram_141e | - | 60 |
| 0x1141f | 1 | sram_141f | - | 1 |
| 0x11420 | 1 | sram_1420 | - | 49 |
| 0x11421 | 1 | sram_1421 | - | 1 |
| 0x11422 | 1 | sram_1422 | - | 4 |
| 0x11423 | 1 | sram_1423 | - | 1 |
| 0x11424-11425 | 2 | sram_1424 | - | 5 |
| 0x11426-11427 | 2 | sram_1426 | - | 5 |
| 0x11428-11429 | 2 | sram_1428 | - | 5 |
| 0x1142a-1142b | 2 | sram_142a | - | 5 |
| 0x1142c-1142d | 2 | sram_142c | - | 11 |
| 0x1142e-1142f | 2 | sram_142e | - | 11 |
| 0x11430-11431 | 2 | sram_1430 | - | 11 |
| 0x11432-11433 | 2 | sram_1432 | - | 11 |
| 0x11434-11435 | 2 | sram_1434 | - | 5 |
| 0x11436-11437 | 2 | sram_1436 | - | 7 |
| 0x11438-11439 | 2 | sram_1438 | - | 5 |
| 0x1143a-1143b | 2 | sram_143a | - | 7 |
| 0x1143c-1143d | 2 | sram_143c | - | 5 |
| 0x1143e-1143f | 2 | sram_143e | - | 5 |
| 0x11440-11441 | 2 | sram_1440 | - | 5 |
| 0x11442-11443 | 2 | sram_1442 | - | 5 |
| 0x11444 | 1 | sram_1444 | - | 9 |
| 0x1146a | 1 | sram_146a | - | 4 |
| 0x1146b | 1 | sram_146b | - | 1 |
| 0x1146c | 1 | sram_146c | - | 3 |
| 0x1146d-11491 | 37 | sram_146d | - | 3 |
| 0x11492-11493 | 2 | sram_1492 | - | 2 |
| 0x11494-11495 | 2 | sram_1494 | - | 2 |
| 0x11496-11497 | 2 | sram_1496 | - | 2 |
| 0x11588 | 1 | sram_1588 | - | 5 |
| 0x11589 | 1 | sram_1589 | - | 9 |
| 0x1158a | 1 | sram_158a | - | 9 |
| 0x1158b | 1 | sram_158b | - | 3 |
| 0x1159f | 1 | sram_159f | - | 2 |
| 0x115a0 | 1 | sram_15a0 | - | 5 |
| 0x115a1 | 1 | sram_15a1 | - | 3 |
| 0x115a2 | 1 | sram_15a2 | - | 2 |
| 0x115a3-115d1 | 47 | sram_15a3 | - | 40 |
| 0x115e5-115e6 | 2 | sram_15e5 | - | 3 |
| 0x115fc-115fd | 2 | sram_15fc | - | 3 |
| 0x11613-11614 | 2 | sram_1613 | - | 3 |
| 0x1162a-1162b | 2 | sram_162a | - | 3 |
| 0x11641-11642 | 2 | sram_1641 | - | 3 |
| 0x11658-11659 | 2 | sram_1658 | - | 3 |
| 0x1166f-11670 | 2 | sram_166f | - | 3 |
| 0x11686-11687 | 2 | sram_1686 | - | 3 |
| 0x1169d-1169e | 2 | sram_169d | - | 3 |
| 0x116b4-116b5 | 2 | sram_16b4 | - | 3 |
| 0x116cb-116cc | 2 | sram_16cb | - | 3 |
| 0x116e2-116e3 | 2 | sram_16e2 | - | 3 |
| 0x116f9-116fa | 2 | sram_16f9 | - | 3 |
| 0x11710-11711 | 2 | sram_1710 | - | 3 |
| 0x11727-11728 | 2 | sram_1727 | - | 3 |
| 0x1173e-1173f | 2 | sram_173e | - | 3 |
| 0x11755-11756 | 2 | sram_1755 | - | 3 |
| 0x1176c-1176d | 2 | sram_176c | - | 3 |
| 0x11783-11784 | 2 | sram_1783 | - | 3 |
| 0x1179a-1179b | 2 | sram_179a | - | 3 |
| 0x117b1-117b2 | 2 | sram_17b1 | - | 3 |
| 0x117c8-117c9 | 2 | sram_17c8 | - | 3 |
| 0x117df-117e0 | 2 | sram_17df | - | 3 |
| 0x117f6-117f7 | 2 | sram_17f6 | - | 3 |
| 0x1180d-1180e | 2 | sram_180d | - | 3 |
| 0x11824-11825 | 2 | sram_1824 | - | 3 |
| 0x1183b-1183c | 2 | sram_183b | - | 3 |
| 0x11852-11853 | 2 | sram_1852 | - | 3 |
| 0x11869-1186a | 2 | sram_1869 | - | 3 |
| 0x11880-11881 | 2 | sram_1880 | - | 3 |
| 0x11897-11898 | 2 | sram_1897 | - | 3 |
| 0x118ae-118af | 2 | sram_18ae | - | 3 |
| 0x118c5-118c6 | 2 | sram_18c5 | - | 3 |
| 0x118dc-118dd | 2 | sram_18dc | - | 3 |
| 0x118f3-118f4 | 2 | sram_18f3 | - | 3 |
| 0x1190a-1190d | 4 | sram_190a | - | 3 |
| 0x1190e | 1 | sram_190e | - | 26 |
| 0x1190f | 1 | sram_190f | - | 8 |
| 0x11936 | 1 | sram_1936 | - | 4 |
| 0x12748 | 1 | sram_2748 | - | 5 |
| 0x12749 | 1 | sram_2749 | - | 1 |
| 0x1274a | 1 | sram_274a | - | 18 |
| 0x1274b | 1 | sram_274b | - | 8 |
| 0x1274c-12750 | 5 | sram_274c | - | 5 |
| 0x12751 | 1 | sram_2751 | - | 4 |
| 0x12752 | 1 | sram_2752 | - | 2 |
| 0x12753-12759 | 7 | sram_2753 | - | 4 |
| 0x12776-12777 | 2 | sram_2776 | - | 2 |
| 0x12778-12779 | 2 | sram_2778 | - | 6 |
| 0x1277a-1277b | 2 | sram_277a | - | 6 |
| 0x1277c-1277d | 2 | sram_277c | - | 3 |
| 0x1277e | 1 | sram_277e | - | 2 |
| 0x1277f | 1 | sram_277f | - | 5 |
| 0x12828 | 1 | sram_2828 | - | 9 |
| 0x12829 | 1 | sram_2829 | - | 1 |
| 0x1282a | 1 | sram_282a | - | 4 |
| 0x1282b | 1 | sram_282b | - | 1 |
| 0x12839 | 1 | sram_2839 | - | 1 |
| 0x1283a | 1 | sram_283a | - | 3 |
| 0x1283b | 1 | sram_283b | - | 1 |
| 0x1283c | 1 | sram_283c | - | 6 |
| 0x1283d | 1 | sram_283d | - | 1 |
| 0x1283e | 1 | sram_283e | - | 8 |
| 0x1283f | 1 | sram_283f | - | 1 |
| 0x12840 | 1 | sram_2840 | - | 33 |
| 0x12846 | 1 | sram_2846 | - | 3 |
| 0x12847 | 1 | sram_2847 | - | 1 |
| 0x12849 | 1 | sram_2849 | - | 1 |
| 0x1284b | 1 | sram_284b | - | 1 |
| 0x1284c | 1 | sram_284c | - | 7 |
| 0x1284d | 1 | sram_284d | - | 1 |
| 0x1284e | 1 | sram_284e | - | 7 |
| 0x1284f | 1 | sram_284f | - | 1 |
| 0x12850 | 1 | sram_2850 | - | 4 |
| 0x12851 | 1 | sram_2851 | - | 1 |
| 0x12852 | 1 | sram_2852 | - | 3 |
| 0x12853 | 1 | sram_2853 | - | 1 |
| 0x12854 | 1 | sram_2854 | - | 8 |
| 0x12855 | 1 | sram_2855 | - | 1 |
| 0x12856 | 1 | sram_2856 | - | 5 |
| 0x12857 | 1 | sram_2857 | - | 1 |
| 0x129b6 | 1 | sram_29b6 | - | 3 |
| 0x129b7 | 1 | sram_29b7 | - | 4 |
| 0x129b8 | 1 | sram_29b8 | - | 3 |
| 0x129b9 | 1 | sram_29b9 | - | 2 |
| 0x12a11-12a12 | 2 | sram_2a11 | - | 2 |
| 0x12a13 | 1 | sram_2a13 | - | 2 |
| 0x12a14 | 1 | sram_2a14 | - | 2 |
| 0x12a15 | 1 | sram_2a15 | - | 2 |
| 0x12a16 | 1 | sram_2a16 | - | 2 |
| 0x12a17-12a1e | 8 | sram_2a17 | - | 2 |
| 0x12a1f-12a20 | 2 | sram_2a1f | - | 2 |
| 0x12a21-12a22 | 2 | sram_2a21 | - | 2 |
| 0x12a23-12a24 | 2 | sram_2a23 | - | 2 |
| 0x12a25-12a2c | 8 | sram_2a25 | - | 2 |
| 0x12a91 | 1 | sram_2a91 | - | 1 |
| 0x12a98-12a99 | 2 | sram_2a98 | - | 4 |
| 0x12a9a-12acb | 50 | sram_2a9a | - | 3 |
| 0x140f2-14100 | 15 | sram_40f2 | - | 26 |
| 0x14101-14102 | 2 | sram_4101 | - | 3 |
| 0x14103-14108 | 6 | sram_4103 | - | 8 |
| 0x14109 | 1 | sram_4109 | - | 3 |
| 0x1410a-1410d | 4 | sram_410a | - | 3 |
| 0x1410e | 1 | sram_410e | - | 7 |
| 0x1410f | 1 | sram_410f | - | 1 |
| 0x14110 | 1 | sram_4110 | - | 10 |
| 0x14111 | 1 | sram_4111 | - | 1 |
| 0x14112 | 1 | sram_4112 | - | 10 |
| 0x14113 | 1 | sram_4113 | - | 1 |
| 0x14114 | 1 | sram_4114 | - | 3 |
| 0x14115-14118 | 4 | sram_4115 | - | 7 |
| 0x14119 | 1 | sram_4119 | - | 3 |
| 0x1411a | 1 | sram_411a | - | 3 |
| 0x1411b-14124 | 10 | sram_411b | - | 12 |
| 0x14125-14126 | 2 | sram_4125 | - | 3 |
| 0x14127-14131 | 11 | sram_4127 | - | 10 |
| 0x14132 | 1 | sram_4132 | - | 12 |
| 0x14133 | 1 | sram_4133 | - | 1 |
| 0x14134 | 1 | sram_4134 | - | 5 |
| 0x14135 | 1 | sram_4135 | - | 1 |
| 0x14136 | 1 | sram_4136 | - | 5 |
| 0x14137 | 1 | sram_4137 | - | 1 |
| 0x14138-14139 | 2 | sram_4138 | - | 2 |
| 0x141a4-141a5 | 2 | sram_41a4 | - | 5 |
| 0x141a6-141a7 | 2 | sram_41a6 | - | 3 |
| 0x141a8 | 1 | sram_41a8 | - | 2 |
| 0x141f0 | 1 | sram_41f0 | - | 4 |
| 0x143c4 | 1 | sram_43c4 | - | 4 |

## Game code that changes saved values (236)

| Address | Name | Updates |
|---|---|---|
| d000:5513 | save_game | save_staging, save_copy1, save_copy2, species_table |
| d000:5327 | write_save_copy | save_copy1/2 |
| d000:5474 | check_save_copy | - |
| d000:5410 | read_save_copy | save_staging |
| d000:5741 | load_game | all live save variables, digimon_list, digimon_count, gift_tag |
| d000:0580 | crc16_kermit | - |
| d000:05ac | crc16_step | - |
| de66:0cb8 (d000:f318) | mark_owned_species | species_table |
| d000:7065 | field_menu_handler | resume_mode, chapter_number, stage_number |
| d000:a3a7 | special_save | resume_mode |
| f000:f62a | battle_stage_save | stage_number |
| f000:e733 | battle_mode_entry | resume_mode |
| d000:8d30 | story_event_handler | event_done, digimon_list, digimon_count, digimon_capacity, battle_counter, map_number, story_byte_29f4, flag_2858 |
| e000:c3d9 | battle_score | battle_counter |
| f000:d5ff | new_game_init | all live save variables |
| d000:5e3c | title_menu | - |
| - | add_to_sram_0a56 *(guessed)* | -, sram_0a56 |
| d000:0000 | load_sram_0000_etc_from_rom *(guessed)* | sram_0000, sram_0001, sram_0002, sram_0003 |
| d000:001a reset | reset | -, key_changed, key_held, key_held\|changed, sram_0000, sram_0001, sram_0002, sram_0003, sram_0004, sram_0005, sram_00b0, sram_00b1, sram_00b3, sram_00b5, sram_00b7, sram_00b9, sram_00c1, sram_00c2, sram_00c3, sram_00c4,  |
| d000:009b | read_input_into_key_changed_etc *(guessed)* | key_changed, key_held, key_held\|changed |
| d000:0213 | set_sram_0005_const *(guessed)* | sram_0005 |
| d000:0413 | add_to_v009f *(guessed)* | - |
| d000:04c0 | sub_from_sram_060a *(guessed)* | sram_060a |
| d000:07f7 | clear_bits_sram_0000_etc *(guessed)* | sram_0000, sram_00b1, sram_00b3 |
| d000:086c | sub_from_sram_0001_etc *(guessed)* | sram_0001, sram_0002 |
| d000:0999 | set_sram_023e_const *(guessed)* | sram_023e |
| d000:09d5 | set_sram_023e_const *(guessed)* | sram_023e |
| d000:0a3c | writes_6_vars_sram_00b0_etc *(guessed)* | -, sram_00b0, sram_00b1, sram_00cc, sram_00d2, sram_00d4 |
| d000:0c06 | load_sram_023c_from_rom *(guessed)* | sram_023c |
| d000:0c4c | writes_9_vars_sram_00b0_etc *(guessed)* | sram_00b0, sram_00b1, sram_00b3, sram_00c1, sram_00c3, sram_00c4, sram_00d2, sram_00d4, sram_00d6 |
| d000:0edd | writes_8_vars_sram_00b3_etc *(guessed)* | -, sram_00b3, sram_00b5, sram_00b7, sram_00c4, sram_00c5, sram_00d6, sram_023e |
| d000:1850 | add_sub_sram_0004_etc *(guessed)* | sram_0004, sram_00b0, sram_00d2, sram_00d6 |
| d000:1b0e | load_v009f_from_rom *(guessed)* | - |
| d000:1d51 | writes_20_vars_sram_00b0_etc *(guessed)* | sram_00b0, sram_00b1, sram_00b3, sram_00b5, sram_00b7, sram_00b9, sram_00c1, sram_00c2, sram_00c3, sram_00c4, sram_00c5, sram_00c6, sram_00cc, sram_00ce, sram_00d2, sram_0436, sram_0606, sram_060a, sram_060b, sram_07d6 |
| d000:1e05 | set_sram_0005_const *(guessed)* | sram_0005 |
| d000:2988 | writes_17_vars_sram_091e_etc *(guessed)* | sram_091e, sram_0920, sram_0922, sram_0924, sram_0926, sram_0932, sram_0a48, sram_0a50, sram_13fc, sram_13fd, sram_1414, sram_1416, sram_1418, sram_141a, sram_141c, sram_141e, sram_1420 |
| d000:2adb | writes_7_vars_sram_0922_etc *(guessed)* | sram_0922, sram_0924, sram_13fc, sram_13fd, sram_13fe, sram_13ff, sram_1422 |
| d000:2d27 | writes_7_vars_sram_0926_etc *(guessed)* | sram_0926, sram_0932, sram_0a50, sram_141a, sram_141c, sram_141e, sram_1420 |
| d000:2de9 | add_to_sram_091e_etc *(guessed)* | sram_091e, sram_0920 |
| d000:2e55 | add_to_sram_1414_etc *(guessed)* | sram_1414, sram_1416, sram_1418 |
| d000:4055 | write_sram_142c_etc *(guessed)* | sram_142c, sram_142e, sram_1430, sram_1432 |
| d000:4193 | writes_13_vars_sram_1424_etc *(guessed)* | sram_1424, sram_1426, sram_1428, sram_142a, sram_1434, sram_1436, sram_1438, sram_143a, sram_143c, sram_143e, sram_1440, sram_1442, sram_1444 |
| d000:41e2 | writes_13_vars_sram_1424_etc *(guessed)* | sram_1424, sram_1426, sram_1428, sram_142a, sram_1434, sram_1436, sram_1438, sram_143a, sram_143c, sram_143e, sram_1440, sram_1442, sram_1444 |
| d000:4275 | writes_13_vars_sram_1424_etc *(guessed)* | sram_1424, sram_1426, sram_1428, sram_142a, sram_1434, sram_1436, sram_1438, sram_143a, sram_143c, sram_143e, sram_1440, sram_1442, sram_1444 |
| d000:42c6 | writes_13_vars_sram_1424_etc *(guessed)* | sram_1424, sram_1426, sram_1428, sram_142a, sram_1434, sram_1436, sram_1438, sram_143a, sram_143c, sram_143e, sram_1440, sram_1442, sram_1444 |
| d000:4359 | write_sram_142c_etc *(guessed)* | sram_142c, sram_142e, sram_1430, sram_1432 |
| d000:44e4 | add_to_sram_1492_etc *(guessed)* | sram_1492, sram_1494, sram_1496, sram_1936 |
| d000:452d | set_sram_1936_const *(guessed)* | sram_1936 |
| d000:461d | writes_49_vars_sram_146a_etc *(guessed)* | sram_146a, sram_146c, sram_146d, sram_1588, sram_1589, sram_158a, sram_158b, sram_159f, sram_15a0, sram_15a1, sram_15a2, sram_15a3, sram_15e5, sram_15fc, sram_1613, sram_162a, sram_1641, sram_1658, sram_166f, sram_1686,  |
| d000:469d | writes_8_vars_sram_146a_etc *(guessed)* | sram_146a, sram_1496_work, sram_1588, sram_1589, sram_158a, sram_158b, sram_15a0, sram_15a3 |
| d000:48fb | writes_8_vars_sram_146a_etc *(guessed)* | sram_146a, sram_146c, sram_146d, sram_1588, sram_1589, sram_158a, sram_15a0, sram_15a3 |
| d000:49a0 | modify_sram_1588_etc *(guessed)* | sram_1588, sram_1589, sram_158a |
| d000:4ad6 | add_to_key_changed_etc *(guessed)* | key_changed, sram_1422 |
| d000:4b5d | write_sram_15a3 *(guessed)* | sram_15a3 |
| d000:51d9 | write_sram_1496_work *(guessed)* | sram_1496_work |
| d000:5513 | writes_20_vars_sram_0a54_work_etc *(guessed)* | sram_094c_work, sram_094e_work, sram_0a2c_work, sram_0a2e_work, sram_0a34_work, sram_0a4a_work, sram_0a4c_work, sram_0a4e_work, sram_0a54_work, sram_2838_work, sram_2848_work, sram_284a_work, sram_2858_work, sram_ |
| d000:5741 | writes_20_vars_sram_094c_etc *(guessed)* | sram_094c, sram_094e, sram_0a2c, sram_0a2e, sram_0a34, sram_0a4a, sram_0a4c, sram_0a4e, sram_0a54, sram_2838, sram_2848, sram_284a, sram_2858, sram_287e, sram_2880, sram_2958, sram_29f4, sram_2a10, sram_2a90, sram_2a92 |
| d000:5e3c | writes_9_vars_sram_092c_etc *(guessed)* | sram_092c, sram_13fe, sram_15a3, sram_2748, sram_274a, sram_274b, sram_2751, sram_2776, sram_2778 |
| d000:622f | write_sram_15a3_etc *(guessed)* | sram_15a3, sram_190e |
| d000:62f6 | writes_8_vars_sram_0950_etc *(guessed)* | sram_0950, sram_0998, sram_09e0, sram_29b6, sram_29b7, sram_29b8, sram_29b9, sram_41f0 |
| d000:631f | set_sram_0a56_etc_const *(guessed)* | sram_0a56, sram_1340, sram_13b2 |
| d000:636f | add_sub_sram_2748_etc *(guessed)* | sram_2748, sram_2778 |
| d000:63fd | add_sub_sram_277a_etc *(guessed)* | sram_277a, sram_277c |
| d000:647b | set_sram_277a_etc_const *(guessed)* | sram_277a, sram_277c, sram_277e, sram_277f |
| d000:6b81 | set_sram_0a50_const *(guessed)* | sram_0a50 |
| d000:6b9a | set_sram_0a50_const *(guessed)* | sram_0a50 |
| d000:6ba9 | write_sram_0932_etc *(guessed)* | sram_0932, sram_141a, sram_141c |
| d000:6c6d | set_sram_0932_etc_const *(guessed)* | sram_0932, sram_141a, sram_141c |
| d000:6ce3 | writes_6_vars_sram_2828_etc *(guessed)* | sram_2828, sram_283e, sram_2840, sram_2846, sram_284e, sram_2854 |
| d000:6d02 | writes_9_vars_sram_0a54_etc *(guessed)* | sram_0a54, sram_190e, sram_283a, sram_2848, sram_284a, sram_284c, sram_2852, sram_2854, sram_2856 |
| d000:7065 | writes_15_vars_sram_0926_etc *(guessed)* | sram_0926, sram_092c, sram_0a2c, sram_0a54, sram_13fe, sram_13fe_work, sram_2828, sram_2838, sram_283c, sram_2840, sram_2848, sram_284a, sram_284c, sram_284e, sram_2854 |
| d000:82db | add_sub_sram_283e_etc *(guessed)* | sram_283e, sram_2840, sram_2846, sram_2848, sram_284a |
| d000:8970 | add_sub_sram_2828 *(guessed)* | sram_2828 |
| d000:8a5d | writes_11_vars_sram_2865_etc *(guessed)* | sram_2865, sram_2866, sram_2867, sram_2868, sram_2869, sram_286a, sram_286b, sram_286c, sram_2870, sram_2872, sram_2874 |
| d000:8b9d | write_sram_190e *(guessed)* | sram_190e |
| d000:8d30 | writes_27_vars_sram_094c_etc *(guessed)* | sram_094c, sram_094e, sram_0a4a, sram_0af9, sram_13fe, sram_13fe_work, sram_282a, sram_282c, sram_282d, sram_282e, sram_282f, sram_2830, sram_2831, sram_2832, sram_2833, sram_2834, sram_2835, sram_2836, sram_2837, sram_ |
| d000:948e | set_sram_2838_etc_const *(guessed)* | sram_2838, sram_2840, sram_2848, sram_284a |
| d000:95a7 | add_to_sram_0930_etc *(guessed)* | sram_0930, sram_0a56 |
| d000:9854 | set_sram_2856_const *(guessed)* | sram_2856 |
| d000:996d | add_to_sram_2850_etc *(guessed)* | sram_2850, sram_287e, sram_2880 |
| d000:99c9 | add_to_sram_2a92 *(guessed)* | sram_2a92 |
| d000:9db4 | set_sram_13fe_etc_const *(guessed)* | sram_13fe, sram_141a |
| d000:9e0b | write_sram_141a_etc *(guessed)* | sram_141a, sram_141c |
| d000:a3a7 | set_sram_0a54_const *(guessed)* | sram_0a54 |
| d000:a425 | set_sram_13fe_const *(guessed)* | sram_13fe |
| d000:a754 | set_sram_0926_const *(guessed)* | sram_0926 |
| d000:a8b4 | set_sram_092c_etc_const *(guessed)* | sram_092c, sram_13fe, sram_13fe_work |
| d000:aeed | set_sram_0926_etc_const *(guessed)* | sram_0926, sram_13fe, sram_2958 |
| d000:b06c | update_sram_092c_etc *(guessed)* | -, sram_092c, sram_0ac8, sram_0ac8_work, sram_13fe |
| d000:b547 | write_sram_190e *(guessed)* | sram_190e |
| d000:b8a4 | write_sram_190f *(guessed)* | sram_190f |
| d000:bb98 | set_sram_0926_etc_const *(guessed)* | sram_0926, sram_13fe |
| d000:bbae | set_sram_13fe_const *(guessed)* | sram_13fe |
| d000:bd21 | add_to_sram_0926_etc *(guessed)* | sram_0926, sram_29b6, sram_29b7, sram_29b8 |
| d000:c0d1 | set_sram_13fe_etc_const *(guessed)* | sram_13fe, sram_13fe_work |
| d000:c47e | set_sram_0926_const *(guessed)* | sram_0926 |
| d000:c52f | writes_7_vars_sram_0926_etc *(guessed)* | sram_0926, sram_0a4a, sram_0a4c, sram_0a4e, sram_13fe, sram_13fe_work, sram_2a10 |
| d000:cb9f | set_sram_13fe_const *(guessed)* | sram_13fe |
| d000:ce25 | writes_11_vars_sram_40f2_etc *(guessed)* | sram_40f2, sram_4101, sram_4103, sram_4109, sram_410a, sram_4115, sram_4119, sram_411a, sram_411b, sram_4125, sram_4127 |
| d000:cef2 | add_to_sram_40f2_etc *(guessed)* | sram_40f2, sram_4103, sram_4115, sram_411b, sram_4127 |
| d000:d215 | add_to_sram_40f2_etc *(guessed)* | sram_40f2, sram_4103, sram_4115, sram_411b |
| d000:d4e7 | add_to_sram_40f2_etc *(guessed)* | sram_40f2, sram_4103, sram_4115, sram_411b, sram_4127 |
| d000:e673 | write_sram_190e *(guessed)* | sram_190e |
| d000:e77c | write_sram_190e *(guessed)* | sram_190e |
| d000:ea2c | set_sram_0af9_etc_const *(guessed)* | sram_0af9, sram_2a92 |
| d000:ea69 | write_sram_190e_etc *(guessed)* | sram_190e, sram_190f |
| d000:ebcb | update_sram_2a68_etc *(guessed)* | sram_2a68, sram_2a69, sram_2a6a |
| d000:ec61 | add_sub_sram_2a68_etc *(guessed)* | sram_2a68, sram_2a90 |
| d000:eccd | add_sub_sram_2a68_etc *(guessed)* | sram_2a68, sram_2a90 |
| d000:ef65 | sub_from_sram_12f2_etc *(guessed)* | sram_12f2, sram_2a92 |
| d000:f12a | load_sram_2a98_etc_from_rom *(guessed)* | sram_2a98, sram_2a9a |
| d000:f318 | set_sram_1340_etc_const *(guessed)* | sram_1340, sram_1342 |
| e000:0000 | update_sram_092e_etc *(guessed)* | sram_092e, sram_141a, sram_141c |
| e000:06c1 | write_sram_190e_etc *(guessed)* | sram_190e, sram_190f |
| e000:0a4d | update_sram_141a_etc *(guessed)* | sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:0d47 | copy_into_sram_092e_work *(guessed)* | sram_092e_work |
| e000:0e22 | writes_18_vars_sram_092e_etc *(guessed)* | -, sram_092e, sram_092e_work, sram_0930, sram_0932, sram_094c, sram_094e, sram_0a56, sram_0aea_work, sram_0aeb_work, sram_0aee_work, sram_0aef_work, sram_0af0_work, sram_0af1_work, sram_0afe_work, sram_13fe, sram_141 |
| e000:357a | set_sram_0aeb_work_const *(guessed)* | sram_0aeb_work |
| e000:3603 | writes_6_vars_sram_0932_etc *(guessed)* | sram_0932, sram_0a50, sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:36c6 | update_sram_141a_etc *(guessed)* | sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:3a8c | update_sram_092e_work *(guessed)* | -, sram_092e_work |
| e000:3b5e | writes_6_vars_sram_141a_etc *(guessed)* | -, sram_092e_work, sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:3e44 | update_sram_141a_etc *(guessed)* | -, sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:4008 | add_to_v13bf0 *(guessed)* | - |
| e000:4479 | write_v13f34 *(guessed)* | - |
| e000:4c19 | update_sram_141a_etc *(guessed)* | sram_141a, sram_141c |
| e000:4f45 | update_sram_141e_etc *(guessed)* | sram_141e, sram_1420 |
| e000:50ba | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:52f4 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:54b2 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:58a0 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:5efa | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:5feb | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:6138 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:6292 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:63fe | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:684d | update_sram_141e_etc *(guessed)* | sram_141e, sram_1420 |
| e000:6cb9 | update_sram_141e_etc *(guessed)* | sram_141e, sram_1420 |
| e000:70e7 | update_sram_141a_etc *(guessed)* | sram_141a, sram_141a_work, sram_141c |
| e000:71c4 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:7380 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| e000:792f | add_sub_sram_141a_etc *(guessed)* | sram_141a, sram_141a_work |
| e000:798b | update_sram_141a_etc *(guessed)* | sram_141a, sram_141c |
| e000:79ec | update_sram_141e_etc *(guessed)* | sram_141e, sram_1420 |
| e000:7bcb | update_sram_141a_etc *(guessed)* | sram_141a, sram_141c |
| e000:81ec | add_sub_sram_0932_etc *(guessed)* | sram_0932, sram_141c, sram_141c_work |
| e000:8cef | update_sram_141a_etc *(guessed)* | -, sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:8de1 | sub_from_sram_141a_etc *(guessed)* | -, sram_141a, sram_141e |
| e000:8fb6 | writes_7_vars_sram_0932_etc *(guessed)* | -, sram_0932, sram_0afe_work, sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:9fcc | set_sram_0932_const *(guessed)* | sram_0932 |
| e000:a0c3 | set_sram_141a_etc_const *(guessed)* | sram_141a, sram_141c |
| e000:a140 | set_sram_0932_etc_const *(guessed)* | sram_0932, sram_141a, sram_141c, sram_141e, sram_1420 |
| e000:a53a | set_sram_0a2c_etc_const *(guessed)* | sram_0a2c, sram_141a, sram_141c |
| e000:a665 | add_sub_sram_0a2c *(guessed)* | sram_0a2c |
| e000:a977 | writes_9_vars_sram_0aea_work_etc *(guessed)* | sram_0aea_work, sram_0aeb_work, sram_0aee_work, sram_0aef_work, sram_0af0_work, sram_0af1_work, sram_0af6_work, sram_0af7_work, sram_0af8_work |
| e000:acb6 | writes_9_vars_sram_0aea_work_etc *(guessed)* | sram_0aea_work, sram_0aeb_work, sram_0aee_work, sram_0aef_work, sram_0af0_work, sram_0af1_work, sram_0af6_work, sram_0af7_work, sram_0af8_work |
| e000:afa0 | writes_9_vars_sram_0aea_work_etc *(guessed)* | sram_0aea_work, sram_0aeb_work, sram_0aee_work, sram_0aef_work, sram_0af0_work, sram_0af1_work, sram_0af6_work, sram_0af7_work, sram_0af8_work |
| e000:b25b | add_sub_sram_0af0_work_etc *(guessed)* | sram_0af0_work, sram_0af1_work |
| e000:c0b9 | set_sram_092e_work_const *(guessed)* | -, sram_092e_work |
| e000:c3d9 | add_to_sram_094c_etc *(guessed)* | sram_094c, sram_094e, sram_0af6_work, sram_0af7_work |
| e000:c708 | update_sram_092e_work *(guessed)* | -, sram_092e_work |
| e000:c8b0 | add_to_sram_0aea_work_etc *(guessed)* | sram_0aea_work, sram_0aeb_work, sram_0af7_work, sram_0af8_work |
| e000:d282 | update_sram_0afd_etc *(guessed)* | sram_0afd, sram_0afe, sram_0aff, sram_0b00, sram_0b01 |
| e000:d481 | add_to_sram_0afd_etc *(guessed)* | sram_0afd, sram_0afe, sram_0aff |
| e000:d6a4 | set_sram_0aff_const *(guessed)* | sram_0aff |
| e000:d88c | add_sub_sram_0aea_work_etc *(guessed)* | sram_0aea_work, sram_0aeb_work, sram_0aee_work, sram_0aef_work |
| e000:da36 | add_sub_sram_0aea_etc *(guessed)* | sram_0aea, sram_0aeb, sram_0aee, sram_0aef |
| e000:dba2 | add_to_sram_0aea_work *(guessed)* | sram_0aea_work |
| e000:e760 | set_sram_1340_const *(guessed)* | sram_1340 |
| e000:e776 | set_sram_13b2_const *(guessed)* | sram_13b2 |
| e000:e7b6 | write_sram_0afe_work *(guessed)* | sram_0afe_work |
| f000:0000 | set_sram_4132_etc_const *(guessed)* | sram_4132, sram_4138, sram_437c, sram_437d |
| f000:0022 | writes_11_vars_sram_4101_etc *(guessed)* | sram_4101, sram_4109, sram_410e, sram_4110, sram_4112, sram_4114, sram_4132, sram_4134, sram_4136, sram_437c, sram_437d |
| f000:0273 | writes_7_vars_sram_410e_etc *(guessed)* | sram_410e, sram_4110, sram_4112, sram_4114, sram_4134, sram_4136, sram_437d |
| f000:08ab | set_sram_4119_etc_const *(guessed)* | sram_4119, sram_411a, sram_4125 |
| f000:08ea | add_to_sram_410e_etc *(guessed)* | sram_410e, sram_4134, sram_437d |
| f000:0a0e | add_sub_sram_0926_etc *(guessed)* | -, sram_0926, sram_13fe |
| f000:0cf3 | write_sram_190e *(guessed)* | sram_190e |
| f000:0fb6 | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_1420 |
| f000:10da | add_to_v14140 *(guessed)* | - |
| f000:11fb | add_to_sram_141e *(guessed)* | -, sram_141e |
| f000:12ef | add_sub_sram_141e_etc *(guessed)* | -, sram_141e, sram_1420 |
| f000:1a52 | set_sram_141e_const *(guessed)* | sram_141e |
| f000:24e9 | write_sram_190e_etc *(guessed)* | sram_190e, sram_190f |
| f000:2af6 | add_to_sram_15a3_etc *(guessed)* | sram_15a3, sram_190e, sram_190f, sram_274c, sram_2753 |
| f000:2fc4 | write_sram_141e_etc *(guessed)* | sram_141e, sram_1420, sram_41a4, sram_41a6, sram_41a8 |
| f000:301c | add_to_sram_1420_etc *(guessed)* | sram_1420, sram_41a4 |
| f000:30c5 | write_sram_190e *(guessed)* | sram_190e |
| f000:36cd | set_sram_141a_etc_const *(guessed)* | sram_141a, sram_141c, sram_141e, sram_1420 |
| f000:387e | set_sram_0926_const *(guessed)* | sram_0926 |
| f000:38b8 | writes_6_vars_sram_0950_etc *(guessed)* | sram_0950, sram_0afa, sram_0afb, sram_13fe, sram_2a92, sram_41f0 |
| f000:43a7 | write_sram_190e *(guessed)* | sram_190e |
| f000:4503 | add_to_sram_0ad6_etc *(guessed)* | sram_0ad6, sram_0af0, sram_2a92 |
| f000:46b2 | set_sram_0afa_const *(guessed)* | sram_0afa |
| f000:4715 | sub_from_sram_0afb *(guessed)* | sram_0afb |
| f000:4db1 | writes_6_vars_sram_0926_etc *(guessed)* | sram_0926, sram_0a30, sram_0a31, sram_0a32, sram_0a34, sram_0a34_work |
| f000:4fd2 | writes_8_vars_sram_0a30_etc *(guessed)* | sram_0a30, sram_0a31, sram_0a32, sram_0a34, sram_13fe, sram_42f2, sram_42f3, sram_42f4 |
| f000:5e90 | write_sram_190e *(guessed)* | sram_190e |
| f000:8446 | write_sram_0a30_work *(guessed)* | -, sram_0a30_work |
| f000:851f | update_sram_0a30_etc *(guessed)* | sram_0a30, sram_0a32 |
| f000:863a | write_sram_190e *(guessed)* | sram_190e |
| f000:8a0e | set_sram_0a30_work_const *(guessed)* | -, sram_0a30_work |
| f000:8a56 | write_sram_0a30_work *(guessed)* | -, sram_0a30_work |
| f000:8ae6 | write_sram_0a30_work *(guessed)* | -, sram_0a30_work |
| f000:8b44 | set_sram_0a30_work_const *(guessed)* | -, sram_0a30_work |
| f000:8ba0 | set_sram_0a30_work_const *(guessed)* | -, sram_0a30_work |
| f000:8bff | sub_from_sram_0a30_etc *(guessed)* | sram_0a30, sram_0a34, sram_42f2 |
| f000:8cb0 | copy_into_sram_13fe *(guessed)* | sram_13fe |
| f000:95eb | write_sram_190e *(guessed)* | sram_190e |
| f000:ae0b | add_to_sram_0aea_etc *(guessed)* | sram_0aea, sram_0aeb |
| f000:afe9 | add_sub_sram_0a4c_etc *(guessed)* | sram_0a4c, sram_0a4e, sram_13fe |
| f000:b941 | write_sram_190f *(guessed)* | sram_190f |
| f000:bd2a | write_sram_190e_etc *(guessed)* | sram_190e, sram_190f |
| f000:be8c | set_sram_0926_const *(guessed)* | sram_0926 |
| f000:beaf | set_sram_13fe_etc_const *(guessed)* | sram_13fe, sram_13fe_work |
| f000:c542 | set_sram_0926_etc_const *(guessed)* | sram_0926, sram_43c4 |
| f000:c5f8 | writes_6_vars_sram_0926_etc *(guessed)* | sram_0926, sram_0a56, sram_13fe, sram_13fe_work, sram_2a92, sram_43c4 |
| f000:cce7 | writes_33_vars_sram_0aca_etc *(guessed)* | sram_0aca, sram_0acb, sram_0adc, sram_0add, sram_0ade, sram_0adf, sram_0ae1, sram_0ae3, sram_0ae5, sram_0ae7, sram_0ae9, sram_0aea, sram_0aeb, sram_0aec, sram_0aed, sram_0aee, sram_0aef, sram_0af0, sram_0af1, sram_0af2,  |
| f000:d0ea | write_sram_190e *(guessed)* | sram_190e |
| f000:d28c | set_sram_13fe_const *(guessed)* | sram_13fe |
| f000:d5db | writes_6_vars_sram_092c_etc *(guessed)* | sram_092c, sram_0930, sram_0a48, sram_282a, sram_283c, sram_2850 |
| f000:d5ff | writes_180_vars_sram_0934_etc *(guessed)* | sram_0934, sram_0935, sram_0936, sram_0937, sram_0938, sram_0939, sram_093a, sram_093b, sram_093c, sram_093d, sram_093e, sram_093f, sram_0940, sram_0941, sram_0942, sram_094c, sram_094e, sram_0950, sram_0998, sram_09e0,  |
| f000:d7e2 | set_sram_0932_const *(guessed)* | sram_0932 |
| f000:d863 | update_sram_092c_etc *(guessed)* | sram_092c, sram_13fe, sram_282a |
| f000:e13a | copy_into_sram_0926 *(guessed)* | sram_0926 |
| f000:e230 | set_sram_141a_etc_const *(guessed)* | sram_141a, sram_141c |
| f000:e29d | load_sram_0926_work_from_rom *(guessed)* | sram_0926_work |
| f000:e56b | set_sram_141e_etc_const *(guessed)* | sram_141e, sram_141e_work, sram_1420 |
| f000:e5b1 | sub_from_sram_141e_etc *(guessed)* | sram_141e, sram_141e_work |
| f000:e733 | add_to_sram_0934_etc *(guessed)* | -, sram_0934, sram_0a4c, sram_0a4e, sram_0a54 |
| f000:eec7 | writes_6_vars_sram_0aea_etc *(guessed)* | sram_0aea, sram_0aeb, sram_0aee, sram_0aef, sram_0af0, sram_0af1 |
| f000:f088 | writes_6_vars_sram_0ae1_etc *(guessed)* | sram_0ae1, sram_0ae3, sram_0ae7, sram_0af6, sram_0af7, sram_0af8 |
| f000:f3f3 | set_sram_0a54_etc_const *(guessed)* | sram_0a54, sram_13fe |
| f000:f62a | set_sram_0930_const *(guessed)* | sram_0930 |
| f000:f87d | set_sram_0934_const *(guessed)* | sram_0934 |
| f000:fa14 | writes_18_vars_sram_0acc_etc *(guessed)* | sram_0acc, sram_0acd, sram_0ad6, sram_0ad7, sram_274c, sram_2751, sram_2752, sram_2753, sram_2a11, sram_2a13, sram_2a14, sram_2a15, sram_2a16, sram_2a17, sram_2a1f, sram_2a21, sram_2a23, sram_2a25 |

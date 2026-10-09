# Armored Unit: save map

Part of [Armored Unit](Armored-Unit#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (72 fields, 66 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 7680 | work memory | Game working memory (map, battle and screen state). Rebuilt at power-on; not part of the save (no byte here is read before the game rewrites it) | - | confirmed |
| cartridge SRAM | 1e00 | 2 | signature | Save signature, the letters MS | ascii | confirmed |
| cartridge SRAM | 1e02 | 2 | signature version | Second half of the signature, bytes 01 03; any mismatch in the 4 signature bytes makes the game wipe and rebuild the whole save block | u8 x2 | confirmed |
| cartridge SRAM | 1e04 | 1 | music on | Music switch (1 = on, 0 = off); music calls are skipped when 0 | u8 bool | likely |
| cartridge SRAM | 1e05 | 1 | sound effects on | Sound effect switch (1 = on, 0 = off) | u8 bool | likely |
| cartridge SRAM | 1e06 | 1 | ending seen | Set to 1 after the story ending; lets the mode menu cursor reach extra entries | u8 bool | likely |
| cartridge SRAM | 1e07 | 1 | game mode | Mode last chosen on the mode menu: 0 story, 1 trial, 2 duel (3 also handled) | u8 enum | confirmed |
| cartridge SRAM | 1e08 | 1 | last battle won | 1 after a stage is cleared, 0 when a stage starts or is lost | u8 bool | confirmed |
| cartridge SRAM | 1e09 | 1 | current stage / result | Stage being played (0-15); 0x10 = final stage cleared, 0x13 = game over (0x11/0x12 other end results) | u8 | confirmed |
| cartridge SRAM | 1e0a | 1 | active file | Number of the save file in use (1-8); 0 before any file is made | u8 | confirmed |
| cartridge SRAM | 1e0b | 42 | unit unlock flags | One byte per unit type 0-41: bit 7 set = type can be picked on the unit screen (others show as X). Types 0-7, 13, 14 open from the start; beating a story stage opens the unit type listed for that stage in a game table | bitflags (bit7) | confirmed |
| cartridge SRAM | 1e35 | 7 | unknown | No reader or writer found; zero in template and in every state | - | unknown |
| cartridge SRAM | 1e3c | 29 | opponent record | Record 0: the current stage opponent, same layout as a file record; rebuilt from ROM tables when a stage starts (TP and stage bytes set to FF) | record | confirmed |
| cartridge SRAM | 1e59 | 1 | file 1 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1e5a | 1 | file 1 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1e5b | 1 | file 1 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1e5c | 1 | file 1 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1e5d | 1 | file 1 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1e5e | 8 | file 1 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1e66 | 16 | file 1 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1e76 | 1 | file 2 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1e77 | 1 | file 2 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1e78 | 1 | file 2 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1e79 | 1 | file 2 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1e7a | 1 | file 2 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1e7b | 8 | file 2 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1e83 | 16 | file 2 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1e93 | 1 | file 3 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1e94 | 1 | file 3 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1e95 | 1 | file 3 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1e96 | 1 | file 3 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1e97 | 1 | file 3 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1e98 | 8 | file 3 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1ea0 | 16 | file 3 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1eb0 | 1 | file 4 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1eb1 | 1 | file 4 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1eb2 | 1 | file 4 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1eb3 | 1 | file 4 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1eb4 | 1 | file 4 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1eb5 | 8 | file 4 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1ebd | 16 | file 4 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1ecd | 1 | file 5 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1ece | 1 | file 5 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1ecf | 1 | file 5 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1ed0 | 1 | file 5 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1ed1 | 1 | file 5 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1ed2 | 8 | file 5 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1eda | 16 | file 5 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1eea | 1 | file 6 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1eeb | 1 | file 6 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1eec | 1 | file 6 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1eed | 1 | file 6 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1eee | 1 | file 6 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1eef | 8 | file 6 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1ef7 | 16 | file 6 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1f07 | 1 | file 7 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1f08 | 1 | file 7 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1f09 | 1 | file 7 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1f0a | 1 | file 7 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1f0b | 1 | file 7 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1f0c | 8 | file 7 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1f14 | 16 | file 7 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1f24 | 1 | file 8 type | Unit type 0-41 (FF = empty file); also picks the pilot name shown (type 0 = KNIGHT, pilot SHUNER) | u8 (FF empty) | confirmed |
| cartridge SRAM | 1f25 | 1 | file 8 second round | 0 = first round of 16 stages, 1 = second round with harder opponents; flips when stage 16 has a mark (marks then reset) | u8 bool | confirmed |
| cartridge SRAM | 1f26 | 1 | file 8 HP | Hit points | u8 | confirmed |
| cartridge SRAM | 1f27 | 1 | file 8 ENG | Energy | u8 | confirmed |
| cartridge SRAM | 1f28 | 1 | file 8 TP | Upgrade points (TP); the stage mark earned is added on clear | u8 | confirmed |
| cartridge SRAM | 1f29 | 8 | file 8 equipment | 8 equipment slots, one item id each (FF empty): 00 MOVE, 01 SONOR, 04 VULCAN, 0A STUN-G | u8 x8 (FF empty) | confirmed |
| cartridge SRAM | 1f31 | 16 | file 8 stage marks | 16 bytes, one per stage: best mark 0-4 (0 = not cleared; 4 = best; the mark depends on how the battle ended and on a battle counter being under 64). The unit screen shows the furthest stage | u8 x16 (0-4) | confirmed |
| cartridge SRAM | 1f41 | 29 | spare record | Record 9: formatted as empty (FF) but never used; file loops stop at 8 | record | confirmed |
| cartridge SRAM | 1f5e | 162 | unused | Not touched by the game; zero | - | likely |
| cartridge SRAM | 2000 | 24576 | beyond cartridge SRAM | Outside the 8 KB SRAM; the save file of this size is padding | - | likely |

## Saved fields (243)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-10001 | 2 | sram_0000 | - | 2 |
| 0x10002-10044 | 67 | sram_0002 | - | 1 |
| 0x10045-10046 | 2 | sram_0045 | - | 2 |
| 0x10047-10048 | 2 | sram_0047 | - | 2 |
| 0x10049-1004a | 2 | sram_0049 | - | 3 |
| 0x1004b | 1 | sram_004b | - | 5 |
| 0x1004c-1004d | 2 | sram_004c | - | 2 |
| 0x1004e-1004f | 2 | sram_004e | - | 2 |
| 0x10050-10051 | 2 | sram_0050 | - | 3 |
| 0x10052-10053 | 2 | sram_0052 | - | 3 |
| 0x10054-10055 | 2 | sram_0054 | - | 7 |
| 0x10056-10057 | 2 | sram_0056 | - | 3 |
| 0x10058-10059 | 2 | sram_0058 | - | 4 |
| 0x1005a-1005b | 2 | sram_005a | - | 2 |
| 0x1005c-1005d | 2 | sram_005c | - | 1 |
| 0x1005e-1005f | 2 | sram_005e | - | 1 |
| 0x10060-10061 | 2 | sram_0060 | - | 1 |
| 0x10062-10063 | 2 | sram_0062 | - | 1 |
| 0x10064-10065 | 2 | sram_0064 | - | 1 |
| 0x10066-10067 | 2 | sram_0066 | - | 1 |
| 0x10068-10069 | 2 | sram_0068 | - | 2 |
| 0x1006a-1006b | 2 | sram_006a | - | 2 |
| 0x1006c-1006d | 2 | sram_006c | - | 3 |
| 0x1006e-1006f | 2 | sram_006e | - | 3 |
| 0x10070-10071 | 2 | sram_0070 | - | 3 |
| 0x10072-10073 | 2 | sram_0072 | - | 6 |
| 0x10074 | 1 | sram_0074 | - | 3 |
| 0x10075-10076 | 2 | sram_0075 | - | 7 |
| 0x10077-10078 | 2 | sram_0077 | - | 4 |
| 0x10079-1007a | 2 | sram_0079 | - | 5 |
| 0x1007b-1007c | 2 | sram_007b | - | 11 |
| 0x1007d-1007e | 2 | sram_007d | - | 4 |
| 0x1007f-10080 | 2 | sram_007f | - | 3 |
| 0x10081-10082 | 2 | sram_0081 | - | 2 |
| 0x10083-100a6 | 36 | sram_0083 | - | 1 |
| 0x100a7-100a8 | 2 | sram_00a7 | - | 4 |
| 0x100a9-100aa | 2 | sram_00a9 | - | 4 |
| 0x100ab-100ac | 2 | sram_00ab | - | 3 |
| 0x100ad-100ae | 2 | sram_00ad | - | 5 |
| 0x100af-100b0 | 2 | sram_00af | - | 5 |
| 0x100b1-100b2 | 2 | sram_00b1 | - | 33 |
| 0x100b3 | 1 | sram_00b3 | - | 8 |
| 0x100b4-100f7 | 68 | sram_00b4 | - | 1 |
| 0x100f8-100f9 | 2 | sram_00f8 | - | 1 |
| 0x100fa-1010f | 22 | sram_00fa | - | 1 |
| 0x10110-10111 | 2 | sram_0110 | - | 3 |
| 0x10112-10113 | 2 | sram_0112 | - | 3 |
| 0x10114-10115 | 2 | sram_0114 | - | 3 |
| 0x10116-10117 | 2 | sram_0116 | - | 3 |
| 0x10118-10119 | 2 | sram_0118 | - | 3 |
| 0x1011a-10133 | 26 | sram_011a | - | 1 |
| 0x10134 | 1 | sram_0134 | - | 2 |
| 0x10135 | 1 | sram_0135 | - | 9 |
| 0x10136 | 1 | sram_0136 | - | 9 |
| 0x10137 | 1 | sram_0137 | - | 8 |
| 0x10138 | 1 | sram_0138 | - | 6 |
| 0x10139 | 1 | sram_0139 | - | 12 |
| 0x1013a | 1 | sram_013a | - | 12 |
| 0x1013b-1013c | 2 | sram_013b | - | 3 |
| 0x1013d-1013e | 2 | sram_013d | - | 2 |
| 0x1013f-10140 | 2 | sram_013f | - | 4 |
| 0x10141-10142 | 2 | sram_0141 | - | 4 |
| 0x10143-10144 | 2 | sram_0143 | - | 2 |
| 0x10145-10146 | 2 | sram_0145 | - | 2 |
| 0x10147-1014c | 6 | sram_0147 | - | 1 |
| 0x1014d-1014e | 2 | sram_014d | - | 2 |
| 0x1014f-10150 | 2 | sram_014f | - | 2 |
| 0x10151-10152 | 2 | sram_0151 | - | 2 |
| 0x10153-10154 | 2 | sram_0153 | - | 2 |
| 0x10155-10156 | 2 | sram_0155 | - | 2 |
| 0x10157-10158 | 2 | sram_0157 | - | 1 |
| 0x10159-1015a | 2 | sram_0159 | - | 2 |
| 0x1015b-1016a | 16 | sram_015b | - | 1 |
| 0x1016b | 1 | sram_016b | - | 8 |
| 0x1016c | 1 | sram_016c | - | 3 |
| 0x1016d | 1 | sram_016d | - | 5 |
| 0x1016e | 1 | sram_016e | - | 5 |
| 0x1016f | 1 | sram_016f | - | 5 |
| 0x10170 | 1 | sram_0170 | - | 5 |
| 0x10171 | 1 | sram_0171 | - | 7 |
| 0x10172 | 1 | sram_0172 | - | 4 |
| 0x10173 | 1 | sram_0173 | - | 4 |
| 0x10174 | 1 | sram_0174 | - | 3 |
| 0x10175 | 1 | sram_0175 | - | 3 |
| 0x10176 | 1 | sram_0176 | - | 3 |
| 0x10177-1017e | 8 | sram_0177 | - | 1 |
| 0x1017f-10180 | 2 | sram_017f | - | 2 |
| 0x10181-10182 | 2 | sram_0181 | - | 2 |
| 0x10183-10184 | 2 | sram_0183 | - | 2 |
| 0x10185-10186 | 2 | sram_0185 | - | 2 |
| 0x10187-1020b | 133 | sram_0187 | - | 1 |
| 0x1020c | 1 | sram_020c | - | 13 |
| 0x1020d | 1 | sram_020d | - | 1 |
| 0x1020e-1020f | 2 | sram_020e | - | 2 |
| 0x10210-10211 | 2 | sram_0210 | - | 2 |
| 0x10212-10709 | 1272 | sram_0212 | - | 1 |
| 0x1070a | 1 | sram_070a | - | 1 |
| 0x1070b-1070f | 5 | sram_070b | - | 0 |
| 0x10710 | 1 | sram_0710 | - | 1 |
| 0x10711-10712 | 2 | sram_0711 | - | 0 |
| 0x10713 | 1 | sram_0713 | - | 4 |
| 0x10714 | 1 | sram_0714 | - | 1 |
| 0x10715 | 1 | sram_0715 | - | 1 |
| 0x10716-10717 | 2 | sram_0716 | - | 2 |
| 0x10718-10719 | 2 | sram_0718 | - | 2 |
| 0x1071a | 1 | sram_071a | - | 2 |
| 0x1071b | 1 | sram_071b | - | 1 |
| 0x1071c | 1 | sram_071c | - | 0 |
| 0x1071d | 1 | sram_071d | - | 1 |
| 0x1071e-1071f | 2 | sram_071e | - | 3 |
| 0x10720 | 1 | sram_0720 | - | 1 |
| 0x10721-10722 | 2 | sram_0721 | - | 1 |
| 0x10723 | 1 | sram_0723 | - | 1 |
| 0x10724-10725 | 2 | sram_0724 | - | 1 |
| 0x10726-1077d | 88 | sram_0726 | - | 0 |
| 0x1077e-1077f | 2 | sram_077e | - | 1 |
| 0x10780-10781 | 2 | sram_0780 | - | 2 |
| 0x10782-10783 | 2 | sram_0782 | - | 2 |
| 0x10784-10815 | 146 | sram_0784 | - | 0 |
| 0x10816-10817 | 2 | sram_0816 | - | 2 |
| 0x10818-10819 | 2 | sram_0818 | - | 2 |
| 0x1081a-10883 | 106 | sram_081a | - | 0 |
| 0x10884 | 1 | sram_0884 | - | 0 |
| 0x10885 | 1 | sram_0885 | - | 0 |
| 0x10886-10887 | 2 | sram_0886 | - | 5 |
| 0x10888-10889 | 2 | sram_0888 | - | 3 |
| 0x1088a-1088b | 2 | sram_088a | - | 3 |
| 0x1088c-1088d | 2 | sram_088c | - | 2 |
| 0x1088e-1088f | 2 | sram_088e | - | 2 |
| 0x10890-108c7 | 56 | sram_0890 | - | 2 |
| 0x108c8-108c9 | 2 | sram_08c8 | - | 2 |
| 0x108ca-108cb | 2 | sram_08ca | - | 2 |
| 0x108cc-10905 | 58 | sram_08cc | - | 0 |
| 0x10906-10907 | 2 | sram_0906 | - | 0 |
| 0x10908-10909 | 2 | sram_0908 | - | 2 |
| 0x1090a-10927 | 30 | sram_090a | - | 1 |
| 0x10928-10929 | 2 | sram_0928 | - | 2 |
| 0x1092a-10947 | 30 | sram_092a | - | 0 |
| 0x10948-10949 | 2 | sram_0948 | - | 2 |
| 0x1094a-1094b | 2 | sram_094a | - | 7 |
| 0x1094c-1094d | 2 | sram_094c | - | 15 |
| 0x1094e-1094f | 2 | sram_094e | - | 4 |
| 0x10950-10951 | 2 | sram_0950 | - | 4 |
| 0x10952-10953 | 2 | sram_0952 | - | 2 |
| 0x10954-10955 | 2 | sram_0954 | - | 2 |
| 0x10956-10957 | 2 | sram_0956 | - | 6 |
| 0x10958-10959 | 2 | sram_0958 | - | 2 |
| 0x1095a-1095b | 2 | sram_095a | - | 4 |
| 0x1095c-1095d | 2 | sram_095c | - | 3 |
| 0x1095e-1095f | 2 | sram_095e | - | 4 |
| 0x10960-10961 | 2 | sram_0960 | - | 2 |
| 0x10962-10963 | 2 | sram_0962 | - | 3 |
| 0x10964-10965 | 2 | sram_0964 | - | 2 |
| 0x10966-10967 | 2 | sram_0966 | - | 2 |
| 0x10968-10969 | 2 | sram_0968 | - | 3 |
| 0x1096a-1096b | 2 | sram_096a | - | 2 |
| 0x1096c-1096d | 2 | sram_096c | - | 3 |
| 0x1096e-1096f | 2 | sram_096e | - | 2 |
| 0x10970-10971 | 2 | sram_0970 | - | 2 |
| 0x10972-10973 | 2 | sram_0972 | - | 2 |
| 0x10974-10975 | 2 | sram_0974 | - | 2 |
| 0x10976-10977 | 2 | sram_0976 | - | 2 |
| 0x10978-10979 | 2 | sram_0978 | - | 4 |
| 0x1097a-1097b | 2 | sram_097a | - | 4 |
| 0x1097c-1097d | 2 | sram_097c | - | 4 |
| 0x1097e-10d65 | 1000 | sram_097e | - | 110 |
| 0x10d66-10d67 | 2 | sram_0d66 | - | 3 |
| 0x10d68-10d69 | 2 | sram_0d68 | - | 1 |
| 0x10d6a-10d6b | 2 | sram_0d6a | - | 1 |
| 0x10d6c-10d6d | 2 | sram_0d6c | - | 1 |
| 0x10d6e-10d7d | 16 | sram_0d6e | - | 0 |
| 0x10d7e-10d7f | 2 | sram_0d7e | - | 4 |
| 0x10d80-10d81 | 2 | sram_0d80 | - | 3 |
| 0x10d82-10d83 | 2 | sram_0d82 | - | 3 |
| 0x10d84-10d85 | 2 | sram_0d84 | - | 3 |
| 0x10d86-10d87 | 2 | sram_0d86 | - | 4 |
| 0x10d88-10d89 | 2 | sram_0d88 | - | 3 |
| 0x10d8a-10d8b | 2 | sram_0d8a | - | 2 |
| 0x10d8c-10e8b | 256 | sram_0d8c | - | 0 |
| 0x10e8c | 1 | sram_0e8c | - | 2 |
| 0x10e8d | 1 | sram_0e8d | - | 0 |
| 0x10e8e | 1 | sram_0e8e | - | 2 |
| 0x10e8f | 1 | sram_0e8f | - | 0 |
| 0x10e90 | 1 | sram_0e90 | - | 2 |
| 0x10e91 | 1 | sram_0e91 | - | 0 |
| 0x10e92-10e93 | 2 | sram_0e92 | - | 3 |
| 0x10e94-10e95 | 2 | sram_0e94 | - | 3 |
| 0x10e96 | 1 | sram_0e96 | - | 0 |
| 0x10e97 | 1 | sram_0e97 | - | 2 |
| 0x10e98-10ea5 | 14 | sram_0e98 | - | 0 |
| 0x10ea6-10ea7 | 2 | sram_0ea6 | - | 2 |
| 0x10ea8-10ea9 | 2 | sram_0ea8 | - | 3 |
| 0x10eaa-10eab | 2 | sram_0eaa | - | 3 |
| 0x10eac-10ff1 | 326 | sram_0eac | - | 2 |
| 0x10ff2 | 1 | sram_0ff2 | - | 2 |
| 0x10ff3 | 1 | sram_0ff3 | - | 1 |
| 0x10ff4-11001 | 14 | sram_0ff4 | - | 0 |
| 0x11002-11003 | 2 | sram_1002 | - | 7 |
| 0x11004-11005 | 2 | sram_1004 | - | 1 |
| 0x11006-11007 | 2 | sram_1006 | - | 1 |
| 0x11008-11009 | 2 | sram_1008 | - | 1 |
| 0x1100a-1100b | 2 | sram_100a | - | 1 |
| 0x1100c-1100d | 2 | sram_100c | - | 1 |
| 0x1100e-1100f | 2 | sram_100e | - | 0 |
| 0x11010 | 1 | sram_1010 | - | 8 |
| 0x11011-1110b | 251 | sram_1011 | - | 0 |
| 0x11e00 | 1 | sram_1e00 | - | 1 |
| 0x11e01 | 1 | sram_1e01 | - | 1 |
| 0x11e02-11e03 | 2 | sram_1e02 | - | 1 |
| 0x11e04 | 1 | sram_1e04 | - | 3 |
| 0x11e05 | 1 | sram_1e05 | - | 3 |
| 0x11e06 | 1 | sram_1e06 | - | 1 |
| 0x11e07 | 1 | sram_1e07 | - | 4 |
| 0x11e08 | 1 | sram_1e08 | - | 8 |
| 0x11e09 | 1 | sram_1e09 | - | 4 |
| 0x11e0a | 1 | sram_1e0a | - | 6 |
| 0x11e0b | 1 | sram_1e0b | - | 2 |
| 0x11e0c-11e3b | 48 | sram_1e0c | - | 1 |
| 0x11e3c | 1 | sram_1e3c | - | 7 |
| 0x11e3d | 1 | sram_1e3d | - | 5 |
| 0x11e3e | 1 | sram_1e3e | - | 6 |
| 0x11e3f | 1 | sram_1e3f | - | 6 |
| 0x11e40 | 1 | sram_1e40 | - | 8 |
| 0x11e41 | 1 | sram_1e41 | - | 5 |
| 0x11e42 | 1 | sram_1e42 | - | 5 |
| 0x11e43 | 1 | sram_1e43 | - | 5 |
| 0x11e44-11e48 | 5 | sram_1e44 | - | 2 |
| 0x11e49 | 1 | sram_1e49 | - | 7 |
| 0x11e4a | 1 | sram_1e4a | - | 7 |
| 0x11e4b | 1 | sram_1e4b | - | 5 |
| 0x11e4c-11f5d | 274 | sram_1e4c | - | 9 |
| 0x11e00-11e03 | 4 | save_signature | code 9000:17b6 compare with ROM e42f:0000; recomputed equal in a test save | 9000:1783 |
| 0x11e04 | 1 | opt_music_on | code 8000:008f gate | 8000:a696 (8000:ab09,8000:abff) |
| 0x11e05 | 1 | opt_se_on | code 8000:009f gate | 8000:a696 (8000:aa98,8000:ab92) |
| 0x11e06 | 1 | ending_seen | code 9000:1657 | 9000:1657 |
| 0x11e07 | 1 | game_mode | code 8000:a101; a test save | 8000:a101,8000:b2fc,8000:b3e5 |
| 0x11e08 | 1 | last_battle_won | code 8000:5223,8000:d846,8000:5010 | 8000:5223,8000:d846,8000:5010,9000:01bd,9000:1636 |
| 0x11e09 | 1 | cur_stage_or_result | code 8000:d843,8000:500b; diff test saves | 8000:d843,8000:500b,9000:01b8,9000:1631 |
| 0x11e0a | 1 | active_file | code 8000:ca2d; diff test saves | 8000:ca04,8000:ca2d,8000:cc26,8000:cdfb,8000:ce3d |
| 0x11e0b-11e34 | 42 | unit_unlock_flags | code 8000:bed3 base, 8000:518c set | 8000:518c,9000:162c,9000:1783 |
| 0x11e3c-11e58 | 29 | opponent_record | code 8000:d82a | 8000:d82a,8000:cf48 |
| 0x11e59-11f40 | 232 | file_records | code 8000:ca30; a test save | 8000:c874 (new file),8000:4a18 (stage clear),8000:b5ec (round flip) |
| 0x11f41-11f5d | 29 | spare_record | template only | 9000:1783 |

## Game code that changes saved values (139)

| Address | Name | Updates |
|---|---|---|
| 8000:0000 reset | reset | -, sram_0000, sram_0002, sram_0045, sram_0047, sram_0049, sram_004b, sram_004c, sram_004e, sram_0050, sram_0052, sram_0054, sram_0056, sram_0058, sram_005a, sram_005c, sram_005e, sram_0060, sram_0062, sram_0064, sram_006 |
| 8000:0234 | writes_9_vars_sram_0886_etc *(guessed)* | sram_0886, sram_0888, sram_088a, sram_088c, sram_088e, sram_08c8, sram_08ca, sram_0908, sram_0928 |
| 8000:0297 | writes_8_vars_sram_0886_etc *(guessed)* | sram_0886, sram_0888, sram_088a, sram_088c, sram_088e, sram_0890, sram_0908, sram_090a |
| 8000:0314 | sub_from_sram_0886 *(guessed)* | sram_0886 |
| 8000:036d | set_sram_0886_const *(guessed)* | sram_0886 |
| 8000:046b | set_sram_08c8_etc_const *(guessed)* | sram_08c8, sram_08ca, sram_0928 |
| 8000:0494 | copy_into_sram_0948 *(guessed)* | sram_0948 |
| 8000:049d | copy_into_sram_0948 *(guessed)* | sram_0948 |
| 8000:076b | add_to_sram_094a_etc *(guessed)* | sram_094a, sram_094c |
| 8000:0bb0 | add_to_sram_094c *(guessed)* | sram_094c |
| 8000:0c1c | add_to_sram_094c *(guessed)* | sram_094c |
| 8000:0c92 | add_sub_sram_094c *(guessed)* | sram_094c |
| 8000:0d0c | add_to_sram_094c *(guessed)* | sram_094c |
| 8000:0e17 | add_to_sram_094c *(guessed)* | sram_094c |
| 8000:0eb7 | set_sram_0068_etc_const *(guessed)* | sram_0068, sram_006a |
| 8000:0ef1 | set_sram_006c_const *(guessed)* | sram_006c |
| 8000:0f22 | write_sram_006e_etc *(guessed)* | sram_006e, sram_0070, sram_0072, sram_0074, sram_0075 |
| 8000:1182 | write_sram_0077_etc *(guessed)* | sram_0077, sram_0079, sram_007b, sram_007d, sram_007f |
| 8000:11de | add_to_sram_094e_etc *(guessed)* | sram_094e, sram_0950 |
| 8000:1220 | set_sram_094e_const *(guessed)* | sram_094e |
| 8000:1224 | set_sram_0950_const *(guessed)* | sram_0950 |
| 8000:122f | write_sram_0950 *(guessed)* | sram_0950 |
| 8000:123c | set_sram_0075_const *(guessed)* | sram_0075 |
| 8000:1252 | set_sram_0075_const *(guessed)* | sram_0075 |
| 8000:126a | set_sram_0075_const *(guessed)* | sram_0075 |
| 8000:1280 | set_sram_0075_const *(guessed)* | sram_0075 |
| 8000:1350 | writes_14_vars_sram_0952_etc *(guessed)* | sram_0952, sram_0954, sram_0956, sram_0958, sram_095a, sram_095c, sram_095e, sram_0960, sram_0962, sram_0964, sram_0966, sram_0968, sram_096a, sram_096c |
| 8000:13a5 | writes_14_vars_sram_0952_etc *(guessed)* | sram_0952, sram_0954, sram_0956, sram_0958, sram_095a, sram_095c, sram_095e, sram_0960, sram_0962, sram_0964, sram_0966, sram_0968, sram_096a, sram_096c |
| 8000:14d5 | writes_13_vars_sram_096e_etc *(guessed)* | sram_096e, sram_0970, sram_0972, sram_0974, sram_0976, sram_0978, sram_097a, sram_097c, sram_097e, sram_0d66, sram_0d68, sram_0d6a, sram_0d6c |
| 8000:1529 | writes_9_vars_sram_017f_etc *(guessed)* | sram_017f, sram_0181, sram_0183, sram_0185, sram_0978, sram_097a, sram_097c, sram_097e, sram_0d66 |
| 8000:1589 | update_sram_0978_etc *(guessed)* | sram_0978, sram_097a, sram_0d66 |
| 8000:15c1 | set_sram_097c_const *(guessed)* | sram_097c |
| 8000:1a34 | writes_6_vars_sram_0110_etc *(guessed)* | sram_0110, sram_0112, sram_0114, sram_0116, sram_0118, sram_0956 |
| 8000:2a9d | set_sram_0d7e_const *(guessed)* | sram_0d7e |
| 8000:2ab8 | set_sram_0d7e_const *(guessed)* | sram_0d7e |
| 8000:2b30 | load_sram_0718_work_from_rom *(guessed)* | -, sram_0718_work |
| 8000:2bac | write_sram_0d84 *(guessed)* | sram_0d84 |
| 8000:2bc4 | write_sram_0d80_etc *(guessed)* | sram_0d80, sram_0d84, sram_0d88 |
| 8000:2bdc | write_sram_0d86 *(guessed)* | sram_0d86 |
| 8000:2c14 | write_sram_0d82_etc *(guessed)* | sram_0d82, sram_0d86, sram_0d88 |
| 8000:2c2e | set_sram_0d8a_const *(guessed)* | sram_0d8a |
| 8000:2c48 | set_sram_0d86_const *(guessed)* | sram_0d86 |
| 8000:2d29 | add_to_sram_100a *(guessed)* | sram_100a |
| 8000:2eef | add_sub_sram_0e8c_etc *(guessed)* | sram_0e8c, sram_0e8e, sram_0e90, sram_100c |
| 8000:2fd3 | set_sram_020c_const *(guessed)* | sram_020c |
| 8000:2fff | set_sram_020c_const *(guessed)* | sram_020c |
| 8000:3097 | set_sram_020c_const *(guessed)* | sram_020c |
| 8000:30b1 | write_sram_020e_etc *(guessed)* | sram_020e, sram_0210 |
| 8000:3276 | set_sram_0e92_etc_const *(guessed)* | sram_0e92, sram_0e94, sram_0ea8, sram_0eaa, sram_0eac |
| 8000:32f8 | write_sram_0ff3 *(guessed)* | sram_0ff3 |
| 8000:3316 | write_sram_0e92_etc *(guessed)* | sram_0e92, sram_0e94, sram_0e97, sram_0ea6, sram_0ff2 |
| 8000:33c6 | set_sram_0ea8_etc_const *(guessed)* | sram_0ea8, sram_0eaa |
| 8000:3568 | set_sram_0ea8_etc_const *(guessed)* | sram_0ea8, sram_0eaa |
| 8000:3e3f | write_sram_097e *(guessed)* | sram_097e |
| 8000:4041 | add_to_sram_097e *(guessed)* | sram_097e |
| 8000:4276 | write_sram_097e *(guessed)* | sram_097e |
| 8000:42e6 | write_sram_097e *(guessed)* | sram_097e |
| 8000:434e | writes_48_vars_sram_0045_etc *(guessed)* | sram_0045, sram_0047, sram_0049, sram_004c, sram_004e, sram_0050, sram_0052, sram_0054, sram_0056, sram_0058, sram_005a, sram_006c, sram_006e, sram_0070, sram_0072, sram_0074, sram_0075, sram_0077, sram_0079, sram_007b,  |
| 8000:49bf | set_sram_004b_etc_const *(guessed)* | sram_004b, sram_0072, sram_00b3, sram_097e |
| 8000:4a18 | writes_17_vars_sram_004b_etc *(guessed)* | sram_004b, sram_0054, sram_0072, sram_007b, sram_00b1, sram_00b3, sram_016b, sram_016c, sram_016e, sram_0175, sram_0176, sram_097e, sram_1e08, sram_1e09, sram_1e0b, sram_1e40, sram_1e49 |
| 8000:571f | add_sub_sram_00a7_etc *(guessed)* | sram_00a7, sram_00a9, sram_00ab, sram_00b1 |
| 8000:5ab8 | set_sram_00b1_const *(guessed)* | sram_00b1 |
| 8000:5c91 | update_sram_00ad_etc *(guessed)* | sram_00ad, sram_00af |
| 8000:5cff | add_sub_sram_007b_etc *(guessed)* | sram_007b, sram_00b1, sram_097e |
| 8000:5fb3 | update_sram_00ad_etc *(guessed)* | sram_00ad, sram_00af |
| 8000:6029 | sub_from_sram_007b_etc *(guessed)* | sram_007b, sram_00b1, sram_0172, sram_0173 |
| 8000:6651 | set_sram_004b_etc_const *(guessed)* | sram_004b, sram_007b |
| 8000:6692 | sub_from_sram_0049_etc *(guessed)* | sram_0049, sram_0058 |
| 8000:67f2 | set_sram_0171_const *(guessed)* | sram_0171 |
| 8000:76a7 | write_sram_097e *(guessed)* | sram_097e |
| 8000:7d45 | writes_6_vars_sram_014d_etc *(guessed)* | sram_014d, sram_014f, sram_0151, sram_0153, sram_0155, sram_0159 |
| 8000:7d80 | write_sram_013b_etc *(guessed)* | sram_013b, sram_013f, sram_0141, sram_097e |
| 8000:7f95 | write_sram_097e *(guessed)* | sram_097e |
| 8000:849e | sub_from_sram_016d *(guessed)* | sram_016d |
| 8000:84ee | sub_from_sram_016f_etc *(guessed)* | sram_016f, sram_0170, sram_0171 |
| 8000:86ac | update_sram_00ad_etc *(guessed)* | sram_00ad, sram_00af |
| 8000:889c | set_sram_00b1_const *(guessed)* | sram_00b1 |
| 8000:8999 | set_sram_00b1_const *(guessed)* | sram_00b1 |
| 8000:8bbe | set_sram_00b1_const *(guessed)* | sram_00b1 |
| 8000:8bdd | set_sram_00b1_const *(guessed)* | sram_00b1 |
| 8000:8d19 | set_sram_00b1_etc_const *(guessed)* | sram_00b1, sram_016e |
| 8000:8e21 | update_sram_00b1_etc *(guessed)* | sram_00b1, sram_016f, sram_0170, sram_0171 |
| 8000:8f70 | set_sram_00b1_etc_const *(guessed)* | sram_00b1, sram_016e |
| 8000:90a9 | writes_13_vars_sram_0050_etc *(guessed)* | sram_0050, sram_0052, sram_0054, sram_0056, sram_0077, sram_0079, sram_016d, sram_016f, sram_0170, sram_0171, sram_0172, sram_0173, sram_0174 |
| 8000:9376 | write_sram_0139_etc *(guessed)* | sram_0139, sram_013a |
| 8000:94ab | update_sram_0135_etc *(guessed)* | sram_0135, sram_0136 |
| 8000:9572 | update_sram_0135_etc *(guessed)* | sram_0135, sram_0136, sram_0137, sram_0138 |
| 8000:965c | writes_7_vars_sram_0134_etc *(guessed)* | sram_0134, sram_0135, sram_0136, sram_0137, sram_0138, sram_0139, sram_013a |
| 8000:9689 | write_sram_016d_etc *(guessed)* | sram_016d, sram_0171, sram_097e |
| 8000:9b05 | add_sub_sram_0816_etc *(guessed)* | sram_0816, sram_0818, sram_097e |
| 8000:9d78 | write_sram_097e_etc *(guessed)* | sram_097e, sram_1002 |
| 8000:9fb9 | update_sram_097e_etc *(guessed)* | sram_097e, sram_1e07, sram_1e08 |
| 8000:a696 | set_sram_1e04_etc_const *(guessed)* | sram_1e04, sram_1e05 |
| 8000:b17b | set_sram_1002_const *(guessed)* | sram_1002 |
| 8000:b2e1 | write_sram_1002_etc *(guessed)* | sram_1002, sram_1e07, sram_1e08 |
| 8000:b3b1 | write_sram_1002_etc *(guessed)* | sram_1002, sram_1e07, sram_1e08 |
| 8000:b5ec | set_sram_1e3d_etc_const *(guessed)* | sram_1e3d, sram_1e4a |
| 8000:c775 | write_sram_097e *(guessed)* | sram_097e |
| 8000:c874 | writes_14_vars_sram_097e_etc *(guessed)* | sram_097e, sram_1e0a, sram_1e3c, sram_1e3d, sram_1e3e, sram_1e3f, sram_1e40, sram_1e41, sram_1e42, sram_1e43, sram_1e49, sram_1e4a, sram_1e4b, sram_1e4c |
| 8000:cf48 | write_sram_1e3c_etc *(guessed)* | sram_1e3c, sram_1e3e, sram_1e3f |
| 8000:d74c | write_sram_097e *(guessed)* | sram_097e |
| 8000:d82a | writes_14_vars_sram_1e08_etc *(guessed)* | sram_1e08, sram_1e09, sram_1e3c, sram_1e3e, sram_1e3f, sram_1e40, sram_1e41, sram_1e42, sram_1e43, sram_1e44, sram_1e49, sram_1e4a, sram_1e4b, sram_1e4c |
| 8000:f9ff | write_sram_097e *(guessed)* | sram_097e |
| 8000:ff9e | copy_into_sram_097e *(guessed)* | sram_097e |
| 9000:00ee | set_sram_1e08_etc_const *(guessed)* | sram_1e08, sram_1e09 |
| 9000:01d9 | write_sram_097e *(guessed)* | sram_097e |
| 9000:075e | write_sram_097e *(guessed)* | sram_097e |
| 9000:08c8 | write_sram_097e *(guessed)* | sram_097e |
| 9000:09eb | write_sram_0713_work_etc *(guessed)* | -, sram_0713_work, sram_0716_work |
| 9000:0a96 | writes_17_vars_sram_070a_etc *(guessed)* | -, sram_070a, sram_0713, sram_0713_work, sram_0714, sram_0715, sram_0716, sram_0716_work, sram_0718, sram_071a, sram_071b, sram_071d, sram_071e, sram_0720, sram_0721, sram_0723, sram_0724 |
| 9000:0d10 | set_sram_0710_const *(guessed)* | -, sram_0710 |
| 9000:0e05 | modify_sram_0713_work_etc *(guessed)* | -, sram_0713_work, sram_0716_work, sram_071e_work |
| 9000:1783 | writes_25_vars_sram_1e00_etc *(guessed)* | sram_1e00, sram_1e01, sram_1e02, sram_1e04, sram_1e05, sram_1e06, sram_1e07, sram_1e08, sram_1e09, sram_1e0a, sram_1e0b, sram_1e0c, sram_1e3c, sram_1e3d, sram_1e3e, sram_1e3f, sram_1e40, sram_1e41, sram_1e42, sram_1e43,  |
| 9000:18ea | load_sram_0718_work_from_rom *(guessed)* | -, sram_0718_work |
| 9000:1a3e | set_sram_077e_etc_const *(guessed)* | -, sram_0718_work, sram_077e |
| 9000:1b6e | writes_6_vars_sram_0d80_etc *(guessed)* | sram_0d80, sram_0d82, sram_0d84, sram_0d86, sram_0d88, sram_0d8a |
| 9000:1b7e | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1b96 | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1bad | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1bc5 | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1bdd | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1bf5 | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1c0d | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1c25 | set_bits_sram_1010 *(guessed)* | sram_1010 |
| 9000:1cc5 | add_to_sram_1004 *(guessed)* | sram_1004 |
| 9000:1cd9 | add_to_sram_1006 *(guessed)* | sram_1006 |
| 9000:1cf7 | add_to_sram_1008 *(guessed)* | sram_1008 |
| 9000:1d27 | write_sram_0780_etc *(guessed)* | sram_0780, sram_0782 |
| 9000:1d60 | write_sram_0780_etc *(guessed)* | sram_0780, sram_0782 |
| 9000:1783 | save_format_from_template | sram_1e00..1f5d (0x15e bytes) |
| 9000:17b6 | save_check_signature | calls 9000:1783 on mismatch |
| 8000:c874 | new_file_record (site 8000:ca30) | 1e0a,  record[n] type/round/HP/ENG/TP/equip/marks |
| 8000:d82a | stage_start_set_opponent | 1e09, 1e08, record0 (1e3c-1e58) |
| 8000:4a18 | battle_end (stage clear/loss branch) | 1e09=13, 1e08 on loss (8000:500b); stage mark,  TP add,  unlock flag,  1e08=1 on clear (8000:5174-5223) |
| 8000:b5ec | file_pass_clamp_and_round_flip | record[1..8] marks (clamp 4),  +1 round flag |
| 8000:b67e | find_file_by_type | - |
| 8000:b6ab | find_free_file | - |
| 9000:1735 | furthest_stage_of_file | - |
| 9000:1620 | ending_unlock (site) | 1e0b+rom[a79f:001a] bit7,  1e09=10,  1e08=1,  1e06=1 at 9000:1657 |

# Neon Genesis Evangelion: Shito Ikusei: save map

Part of [Neon Genesis Evangelion: Shito Ikusei](Neon-Genesis-Evangelion-Shito-Ikusei#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (316)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10014 | 1 | sram_0014 | - | 1 |
| 0x10114 | 1 | sram_0114 | - | 1 |
| 0x10214 | 1 | sram_0214 | - | 1 |
| 0x10314 | 1 | sram_0314 | - | 1 |
| 0x10414 | 1 | sram_0414 | - | 1 |
| 0x10514 | 1 | sram_0514 | - | 1 |
| 0x10614 | 1 | sram_0614 | - | 1 |
| 0x10714 | 1 | sram_0714 | - | 1 |
| 0x10814 | 1 | sram_0814 | - | 1 |
| 0x10900-10914 | 21 | sram_0900 | - | 16 |
| 0x10a00-10a17 | 24 | sram_0a00 | - | 18 |
| 0x10a20-10a2f | 16 | sram_0a20 | - | 42 |
| 0x10a34-10a43 | 16 | sram_0a34 | - | 30 |
| 0x10b00-10b17 | 24 | sram_0b00 | - | 35 |
| 0x10b20-10b61 | 66 | sram_0b20 | - | 136 |
| 0x10c00-10c61 | 98 | sram_0c00 | - | 150 |
| 0x10c66-10c85 | 32 | sram_0c66 | - | 39 |
| 0x10d00-10d61 | 98 | sram_0d00 | - | 175 |
| 0x10d66-10d85 | 32 | sram_0d66 | - | 35 |
| 0x10e00 | 1 | sram_0e00 | - | 3 |
| 0x10e01 | 1 | sram_0e01 | - | 6 |
| 0x10e02 | 1 | sram_0e02 | - | 4 |
| 0x10e03 | 1 | sram_0e03 | - | 4 |
| 0x10e04 | 1 | sram_0e04 | - | 5 |
| 0x10e05 | 1 | sram_0e05 | - | 6 |
| 0x10e06-10e07 | 2 | sram_0e06 | - | 2 |
| 0x10e08 | 1 | sram_0e08 | - | 3 |
| 0x10e09 | 1 | sram_0e09 | - | 2 |
| 0x10e0a | 1 | sram_0e0a | - | 5 |
| 0x10e0b | 1 | sram_0e0b | - | 2 |
| 0x10e0c | 1 | sram_0e0c | - | 1 |
| 0x10e0d | 1 | sram_0e0d | - | 3 |
| 0x10e0e | 1 | sram_0e0e | - | 5 |
| 0x10e0f-10e10 | 2 | sram_0e0f | - | 6 |
| 0x10e11-10e12 | 2 | sram_0e11 | - | 7 |
| 0x10e13-10e14 | 2 | sram_0e13 | - | 9 |
| 0x10e15-10e16 | 2 | sram_0e15 | - | 12 |
| 0x10e17 | 1 | sram_0e17 | - | 10 |
| 0x10e18 | 1 | sram_0e18 | - | 1 |
| 0x10e19 | 1 | sram_0e19 | - | 3 |
| 0x10e1a-10e1c | 3 | sram_0e1a | - | 2 |
| 0x10e1d-10e1e | 2 | sram_0e1d | - | 4 |
| 0x10e1f | 1 | sram_0e1f | - | 1 |
| 0x10e20-10e21 | 2 | sram_0e20 | - | 5 |
| 0x10e22 | 1 | sram_0e22 | - | 4 |
| 0x10e23 | 1 | sram_0e23 | - | 7 |
| 0x10e24 | 1 | sram_0e24 | - | 3 |
| 0x10e25 | 1 | sram_0e25 | - | 3 |
| 0x10e26 | 1 | sram_0e26 | - | 1 |
| 0x10e27 | 1 | sram_0e27 | - | 3 |
| 0x10e28 | 1 | sram_0e28 | - | 3 |
| 0x10e29 | 1 | sram_0e29 | - | 3 |
| 0x10e2a | 1 | sram_0e2a | - | 2 |
| 0x10e2b-10e2e | 4 | sram_0e2b | - | 5 |
| 0x10e2f | 1 | sram_0e2f | - | 3 |
| 0x10e30-10e31 | 2 | sram_0e30 | - | 15 |
| 0x10e32-10e33 | 2 | sram_0e32 | - | 4 |
| 0x10e34-10e41 | 14 | sram_0e34 | - | 33 |
| 0x10e42 | 1 | sram_0e42 | - | 2 |
| 0x10e43 | 1 | sram_0e43 | - | 3 |
| 0x10e44-10e46 | 3 | sram_0e44 | - | 5 |
| 0x10e47-10e48 | 2 | sram_0e47 | - | 5 |
| 0x10e49-10e61 | 25 | sram_0e49 | - | 45 |
| 0x10e66-10e85 | 32 | sram_0e66 | - | 38 |
| 0x10f00-10f3b | 60 | sram_0f00 | - | 113 |
| 0x11000-11001 | 2 | sram_1000 | - | 3 |
| 0x11002-11003 | 2 | sram_1002 | - | 3 |
| 0x11004-11005 | 2 | sram_1004 | - | 4 |
| 0x11006-11011 | 12 | sram_1006 | - | 10 |
| 0x11012-11013 | 2 | sram_1012 | - | 3 |
| 0x11014-11015 | 2 | sram_1014 | - | 3 |
| 0x11016-11017 | 2 | sram_1016 | - | 4 |
| 0x11018-1101d | 6 | sram_1018 | - | 3 |
| 0x1101e-1101f | 2 | sram_101e | - | 4 |
| 0x11020-11021 | 2 | sram_1020 | - | 2 |
| 0x11022-11023 | 2 | sram_1022 | - | 16 |
| 0x11024-11025 | 2 | sram_1024 | - | 2 |
| 0x11026-11027 | 2 | sram_1026 | - | 4 |
| 0x11028-11029 | 2 | sram_1028 | - | 3 |
| 0x1102a-1102b | 2 | sram_102a | - | 4 |
| 0x1102c-1102d | 2 | sram_102c | - | 4 |
| 0x1102e-1102f | 2 | sram_102e | - | 4 |
| 0x11030-11031 | 2 | sram_1030 | - | 3 |
| 0x11032-11033 | 2 | sram_1032 | - | 3 |
| 0x11034-11035 | 2 | sram_1034 | - | 3 |
| 0x11036-11037 | 2 | sram_1036 | - | 3 |
| 0x11038-11039 | 2 | sram_1038 | - | 3 |
| 0x1103a-1103b | 2 | sram_103a | - | 3 |
| 0x1103c-1103d | 2 | sram_103c | - | 2 |
| 0x1103e-1103f | 2 | sram_103e | - | 4 |
| 0x11040-11041 | 2 | sram_1040 | - | 3 |
| 0x11042-11043 | 2 | sram_1042 | - | 5 |
| 0x11044-11045 | 2 | sram_1044 | - | 2 |
| 0x11046-11047 | 2 | sram_1046 | - | 4 |
| 0x11048-11049 | 2 | sram_1048 | - | 4 |
| 0x1104a-1104b | 2 | sram_104a | - | 2 |
| 0x1104c-1104d | 2 | sram_104c | - | 2 |
| 0x1104e-1104f | 2 | sram_104e | - | 3 |
| 0x11050-11051 | 2 | sram_1050 | - | 3 |
| 0x11052-11053 | 2 | sram_1052 | - | 4 |
| 0x11054-11055 | 2 | sram_1054 | - | 2 |
| 0x11056-11057 | 2 | sram_1056 | - | 2 |
| 0x11058-11059 | 2 | sram_1058 | - | 2 |
| 0x1105a-1105b | 2 | sram_105a | - | 3 |
| 0x1105c-1105d | 2 | sram_105c | - | 3 |
| 0x1105e | 1 | sram_105e | - | 3 |
| 0x1105f-11060 | 2 | sram_105f | - | 4 |
| 0x11061-1106d | 13 | sram_1061 | - | 8 |
| 0x1106e | 1 | sram_106e | - | 3 |
| 0x1106f-11075 | 7 | sram_106f | - | 3 |
| 0x11076 | 1 | sram_1076 | - | 4 |
| 0x11077-11084 | 14 | sram_1077 | - | 2 |
| 0x11085 | 1 | sram_1085 | - | 3 |
| 0x11086 | 1 | sram_1086 | - | 3 |
| 0x11087 | 1 | sram_1087 | - | 3 |
| 0x11088 | 1 | sram_1088 | - | 3 |
| 0x11089-11091 | 9 | sram_1089 | - | 2 |
| 0x11092 | 1 | sram_1092 | - | 3 |
| 0x11093 | 1 | sram_1093 | - | 3 |
| 0x11094 | 1 | sram_1094 | - | 3 |
| 0x11095 | 1 | sram_1095 | - | 3 |
| 0x11096-110dd | 72 | sram_1096 | - | 4 |
| 0x110de | 1 | sram_10de | - | 4 |
| 0x110df-110e9 | 11 | sram_10df | - | 2 |
| 0x110ea-110eb | 2 | sram_10ea | - | 5 |
| 0x110ec-110ed | 2 | sram_10ec | - | 5 |
| 0x110ee-110ef | 2 | sram_10ee | - | 4 |
| 0x110f0-110f1 | 2 | sram_10f0 | - | 4 |
| 0x110f2 | 1 | sram_10f2 | - | 3 |
| 0x110f3-110f7 | 5 | sram_10f3 | - | 3 |
| 0x110f8-110f9 | 2 | sram_10f8 | - | 3 |
| 0x110fa-110fb | 2 | sram_10fa | - | 5 |
| 0x110fc-110fd | 2 | sram_10fc | - | 3 |
| 0x110fe-11117 | 26 | sram_10fe | - | 14 |
| 0x11118-11119 | 2 | sram_1118 | - | 3 |
| 0x1111a-1147b | 866 | sram_111a | - | 15 |
| 0x1147c-1147d | 2 | sram_147c | - | 2 |
| 0x1147e | 1 | sram_147e | - | 1 |
| 0x1147f-11480 | 2 | sram_147f | - | 3 |
| 0x11481-11488 | 8 | sram_1481 | - | 6 |
| 0x11489-1148a | 2 | sram_1489 | - | 1 |
| 0x1148b-1148c | 2 | sram_148b | - | 9 |
| 0x1148d-1148e | 2 | sram_148d | - | 8 |
| 0x1148f-11490 | 2 | sram_148f | - | 9 |
| 0x11491-11492 | 2 | sram_1491 | - | 12 |
| 0x11493-11494 | 2 | sram_1493 | - | 2 |
| 0x11495-11496 | 2 | sram_1495 | - | 0 |
| 0x11497-1149e | 8 | sram_1497 | - | 11 |
| 0x1149f-114a0 | 2 | sram_149f | - | 7 |
| 0x114a1-114a2 | 2 | sram_14a1 | - | 7 |
| 0x114a7-114a8 | 2 | sram_14a7 | - | 12 |
| 0x114a9-114aa | 2 | sram_14a9 | - | 2 |
| 0x114ab-114ac | 2 | sram_14ab | - | 3 |
| 0x114ad-114ae | 2 | sram_14ad | - | 3 |
| 0x114af-114b0 | 2 | sram_14af | - | 1 |
| 0x114b1-114b2 | 2 | sram_14b1 | - | 1 |
| 0x114b3-114b4 | 2 | sram_14b3 | - | 1 |
| 0x114b5-114b6 | 2 | sram_14b5 | - | 1 |
| 0x114b7-114b8 | 2 | sram_14b7 | - | 1 |
| 0x114b9-114ba | 2 | sram_14b9 | - | 1 |
| 0x114bb-114bc | 2 | sram_14bb | - | 3 |
| 0x114bd-114be | 2 | sram_14bd | - | 3 |
| 0x114bf-114c0 | 2 | sram_14bf | - | 1 |
| 0x114c1-114c2 | 2 | sram_14c1 | - | 7 |
| 0x114c3-114c4 | 2 | sram_14c3 | - | 2 |
| 0x114c5-114c6 | 2 | sram_14c5 | - | 2 |
| 0x114c7-114c8 | 2 | sram_14c7 | - | 2 |
| 0x114d1-114d2 | 2 | sram_14d1 | - | 2 |
| 0x114d3-114d4 | 2 | sram_14d3 | - | 2 |
| 0x114d5-114d6 | 2 | sram_14d5 | - | 6 |
| 0x114d7-114d8 | 2 | sram_14d7 | - | 8 |
| 0x114d9-114da | 2 | sram_14d9 | - | 3 |
| 0x114db-114dc | 2 | sram_14db | - | 3 |
| 0x114dd-114de | 2 | sram_14dd | - | 2 |
| 0x114df-114e0 | 2 | sram_14df | - | 2 |
| 0x114e1-114e2 | 2 | sram_14e1 | - | 2 |
| 0x114e3-114e4 | 2 | sram_14e3 | - | 2 |
| 0x114e5-114e6 | 2 | sram_14e5 | - | 7 |
| 0x114e7-114e8 | 2 | sram_14e7 | - | 7 |
| 0x114e9-114ea | 2 | sram_14e9 | - | 3 |
| 0x114eb-114ec | 2 | sram_14eb | - | 3 |
| 0x114ed-114ee | 2 | sram_14ed | - | 3 |
| 0x114ef-114f0 | 2 | sram_14ef | - | 3 |
| 0x114f1-114f2 | 2 | sram_14f1 | - | 2 |
| 0x114f3-114f4 | 2 | sram_14f3 | - | 2 |
| 0x114f5-114f6 | 2 | sram_14f5 | - | 1 |
| 0x114f7-114f8 | 2 | sram_14f7 | - | 1 |
| 0x114f9-114fa | 2 | sram_14f9 | - | 1 |
| 0x114fb-114fc | 2 | sram_14fb | - | 1 |
| 0x11637-11638 | 2 | sram_1637 | - | 2 |
| 0x11639 | 1 | sram_1639 | - | 2 |
| 0x1163a | 1 | sram_163a | - | 1 |
| 0x1163b-1163c | 2 | sram_163b | - | 2 |
| 0x1163d-1163e | 2 | sram_163d | - | 1 |
| 0x1163f-11640 | 2 | sram_163f | - | 2 |
| 0x11641-11642 | 2 | sram_1641 | - | 1 |
| 0x11643-11644 | 2 | sram_1643 | - | 2 |
| 0x11645-11646 | 2 | sram_1645 | - | 1 |
| 0x11647-11648 | 2 | sram_1647 | - | 2 |
| 0x11649-1164a | 2 | sram_1649 | - | 1 |
| 0x1164b-1164c | 2 | sram_164b | - | 2 |
| 0x1164d-1164e | 2 | sram_164d | - | 1 |
| 0x1164f-11650 | 2 | sram_164f | - | 2 |
| 0x11651-11652 | 2 | sram_1651 | - | 1 |
| 0x11653-11654 | 2 | sram_1653 | - | 2 |
| 0x11655-11656 | 2 | sram_1655 | - | 1 |
| 0x11657-11658 | 2 | sram_1657 | - | 2 |
| 0x11659-1165a | 2 | sram_1659 | - | 1 |
| 0x1165b-1165c | 2 | sram_165b | - | 2 |
| 0x1165d-1165e | 2 | sram_165d | - | 1 |
| 0x1165f-11660 | 2 | sram_165f | - | 1 |
| 0x11695-11696 | 2 | sram_1695 | - | 29 |
| 0x11697-11698 | 2 | sram_1697 | - | 29 |
| 0x11699-1169a | 2 | sram_1699 | - | 2 |
| 0x1169b-1169c | 2 | sram_169b | - | 2 |
| 0x1169d-1169e | 2 | sram_169d | - | 2 |
| 0x1169f-116a0 | 2 | sram_169f | - | 2 |
| 0x116a1-116a2 | 2 | sram_16a1 | - | 2 |
| 0x116a3-116a4 | 2 | sram_16a3 | - | 13 |
| 0x116a5-116a6 | 2 | sram_16a5 | - | 4 |
| 0x116a7-116ac | 6 | sram_16a7 | - | 3 |
| 0x116ad-116ae | 2 | sram_16ad | - | 2 |
| 0x116af-116b0 | 2 | sram_16af | - | 4 |
| 0x116b1-116b8 | 8 | sram_16b1 | - | 4 |
| 0x116b9-116ba | 2 | sram_16b9 | - | 2 |
| 0x116bb-116bc | 2 | sram_16bb | - | 3 |
| 0x116bd-116be | 2 | sram_16bd | - | 2 |
| 0x116bf-116c0 | 2 | sram_16bf | - | 2 |
| 0x116c1-116c2 | 2 | sram_16c1 | - | 4 |
| 0x116c3-116c4 | 2 | sram_16c3 | - | 4 |
| 0x116c5-116c6 | 2 | sram_16c5 | - | 1 |
| 0x116cb-116d0 | 6 | sram_16cb | - | 3 |
| 0x116d5-116da | 6 | sram_16d5 | - | 3 |
| 0x116df-116e4 | 6 | sram_16df | - | 3 |
| 0x116e9-116ee | 6 | sram_16e9 | - | 3 |
| 0x116f3-116f8 | 6 | sram_16f3 | - | 3 |
| 0x116fd-11702 | 6 | sram_16fd | - | 4 |
| 0x11707-1170a | 4 | sram_1707 | - | 4 |
| 0x1175b-1175c | 2 | sram_175b | - | 3 |
| 0x1175d-1175e | 2 | sram_175d | - | 2 |
| 0x1175f-11760 | 2 | sram_175f | - | 1 |
| 0x11761-11762 | 2 | sram_1761 | - | 1 |
| 0x11763-118b0 | 334 | sram_1763 | - | 1 |
| 0x118b1-118b2 | 2 | sram_18b1 | - | 1 |
| 0x118b3-11930 | 126 | sram_18b3 | - | 1 |
| 0x11931-11932 | 2 | sram_1931 | - | 2 |
| 0x11933-11934 | 2 | sram_1933 | - | 2 |
| 0x11935-11936 | 2 | sram_1935 | - | 1 |
| 0x16000 | 1 | sram_6000 | - | 1 |
| 0x16001-16003 | 3 | sram_6001 | - | 1 |
| 0x16004-16005 | 2 | sram_6004 | - | 2 |
| 0x16006-16007 | 2 | sram_6006 | - | 2 |
| 0x16008-16009 | 2 | sram_6008 | - | 2 |
| 0x1600a-1600b | 2 | sram_600a | - | 2 |
| 0x1600c-1600d | 2 | sram_600c | - | 2 |
| 0x1600e-1600f | 2 | sram_600e | - | 2 |
| 0x16010-16011 | 2 | sram_6010 | - | 2 |
| 0x16012-16013 | 2 | sram_6012 | - | 2 |
| 0x16014-16015 | 2 | sram_6014 | - | 2 |
| 0x16016-16017 | 2 | sram_6016 | - | 2 |
| 0x16018-16019 | 2 | sram_6018 | - | 2 |
| 0x1601a-1601b | 2 | sram_601a | - | 2 |
| 0x1601c-1601d | 2 | sram_601c | - | 2 |
| 0x1601e-1601f | 2 | sram_601e | - | 2 |
| 0x16020-16021 | 2 | sram_6020 | - | 2 |
| 0x16022-16023 | 2 | sram_6022 | - | 2 |
| 0x16024-16025 | 2 | sram_6024 | - | 2 |
| 0x16026-16027 | 2 | sram_6026 | - | 2 |
| 0x16028-16029 | 2 | sram_6028 | - | 2 |
| 0x1602a-1602b | 2 | sram_602a | - | 2 |
| 0x1602c-1602d | 2 | sram_602c | - | 2 |
| 0x1602e-1602f | 2 | sram_602e | - | 2 |
| 0x16030-16031 | 2 | sram_6030 | - | 2 |
| 0x16032-16033 | 2 | sram_6032 | - | 2 |
| 0x16034-16035 | 2 | sram_6034 | - | 2 |
| 0x16036-16037 | 2 | sram_6036 | - | 2 |
| 0x16038-16039 | 2 | sram_6038 | - | 2 |
| 0x1603a-1603b | 2 | sram_603a | - | 2 |
| 0x1603c-1603d | 2 | sram_603c | - | 2 |
| 0x1603e-1603f | 2 | sram_603e | - | 2 |
| 0x16040-1645f | 1056 | sram_6040 | - | 1 |
| 0x16460 | 1 | sram_6460 | - | 1 |
| 0x16800 | 1 | sram_6800 | - | 1 |
| 0x16801-16803 | 3 | sram_6801 | - | 1 |
| 0x16804-16805 | 2 | sram_6804 | - | 2 |
| 0x16806-16807 | 2 | sram_6806 | - | 2 |
| 0x16808-16809 | 2 | sram_6808 | - | 2 |
| 0x1680a-1680b | 2 | sram_680a | - | 2 |
| 0x1680c-1680d | 2 | sram_680c | - | 2 |
| 0x1680e-1680f | 2 | sram_680e | - | 2 |
| 0x16810-16811 | 2 | sram_6810 | - | 2 |
| 0x16812-16813 | 2 | sram_6812 | - | 2 |
| 0x16814-16815 | 2 | sram_6814 | - | 2 |
| 0x16816-16817 | 2 | sram_6816 | - | 2 |
| 0x16818-16819 | 2 | sram_6818 | - | 2 |
| 0x1681a-1681b | 2 | sram_681a | - | 2 |
| 0x1681c-1681d | 2 | sram_681c | - | 2 |
| 0x1681e-1681f | 2 | sram_681e | - | 2 |
| 0x16820-16821 | 2 | sram_6820 | - | 2 |
| 0x16822-16823 | 2 | sram_6822 | - | 2 |
| 0x16824-16825 | 2 | sram_6824 | - | 2 |
| 0x16826-16827 | 2 | sram_6826 | - | 2 |
| 0x16828-16829 | 2 | sram_6828 | - | 2 |
| 0x1682a-1682b | 2 | sram_682a | - | 2 |
| 0x1682c-1682d | 2 | sram_682c | - | 2 |
| 0x1682e-1682f | 2 | sram_682e | - | 2 |
| 0x16830-16831 | 2 | sram_6830 | - | 2 |
| 0x16832-16833 | 2 | sram_6832 | - | 2 |
| 0x16834-16835 | 2 | sram_6834 | - | 2 |
| 0x16836-16837 | 2 | sram_6836 | - | 2 |
| 0x16838-16839 | 2 | sram_6838 | - | 2 |
| 0x1683a-1683b | 2 | sram_683a | - | 2 |
| 0x1683c-1683d | 2 | sram_683c | - | 2 |
| 0x1683e-1683f | 2 | sram_683e | - | 2 |
| 0x16840-16c5f | 1056 | sram_6840 | - | 1 |
| 0x16c60 | 1 | sram_6c60 | - | 0 |

## Game code that changes saved values (151)

| Address | Name | Updates |
|---|---|---|
| - | writes_57_vars_sram_0a00_etc *(guessed)* | -, sram_0a00, sram_0a20, sram_0a34, sram_0b00, sram_0b20, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0e34, sram_0e47, sram_0e49, sram_0e66, sram_0f00, sram_101e, sram_1022, sram_1032, sram_1034, sram_1036, sram_103 |
| 4000:0880 | writes_19_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e00, sram_0e01, sram_0e02, sram_0e03, sram_0e04, sram_0e05, sram_0f00, sram_1000, sram_1002, sram_1004, sram_1006, sram_1012, sram_1014, sram_1016 |
| 4000:08db | writes_14_vars_sram_0b00_etc *(guessed)* | sram_0b00, sram_0c00, sram_0e02, sram_0e03, sram_0e04, sram_0e05, sram_0f00, sram_1000, sram_1002, sram_1004, sram_1006, sram_1012, sram_1014, sram_1016 |
| 4000:0906 | writes_19_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e06, sram_0e08, sram_0e09, sram_0e0a, sram_0e0b, sram_0f00, sram_1000, sram_1002, sram_1004, sram_1006, sram_1012, sram_1014, sram_1016, sram_1018 |
| 4000:0915 | writes_16_vars_sram_0014_etc *(guessed)* | sram_0014, sram_0114, sram_0214, sram_0314, sram_0414, sram_0514, sram_0614, sram_0714, sram_0814, sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e13, sram_0f00 |
| 4000:0970 | writes_12_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e0c, sram_0e0d, sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0f00 |
| 4000:0a42 | writes_8_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e11, sram_0e13, sram_0f00 |
| 4000:0a8a | writes_8_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e11, sram_0e13, sram_0f00 |
| 4000:0ad8 | writes_8_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e0e, sram_0e0f, sram_0f00 |
| 4000:0ae4 | writes_7_vars_sram_0a00_etc *(guessed)* | sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0e15, sram_0e17, sram_0f00 |
| 4000:0aed | writes_6_vars_sram_0900_etc *(guessed)* | sram_0900, sram_0a00, sram_0b00, sram_0c00, sram_0d00, sram_0f00 |
| 4000:0b08 | write_sram_0c00_etc *(guessed)* | sram_0c00, sram_0d00 |
| 4000:0c40 | writes_10_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e20, sram_0e22, sram_0e23, sram_0f00, sram_1931, sram_1933 |
| 4000:0c7c | writes_13_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e20, sram_0e22, sram_0e23, sram_0e24, sram_0e25, sram_0f00, sram_1931, sram_1933, sram_1935 |
| 4000:0e7f | writes_8_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e24, sram_0e25, sram_0e30, sram_0f00 |
| 4000:1217 | write_sram_1761_etc *(guessed)* | sram_1761, sram_1763 |
| 4000:1254 | write_sram_18b1_etc *(guessed)* | sram_18b1, sram_18b3 |
| 4000:159b | write_sram_0d00 *(guessed)* | sram_0d00 |
| 4000:15b9 | write_sram_0f00 *(guessed)* | sram_0f00 |
| 4000:18d0 | writes_22_vars_sram_0a20_etc *(guessed)* | -, sram_0a20, sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e26, sram_0e27, sram_0e28, sram_0e29, sram_0e2a, sram_0e2b, sram_0e2f, sram_0e30, sram_0e32, sram_0e34, sram_0e42, sram_0e43, sram_0e44, sram_0e47, sram_0e4 |
| 4000:1953 | write_sram_0e28_etc *(guessed)* | sram_0e28, sram_0e29 |
| 4000:1967 | writes_10_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e2b, sram_0e30, sram_0e32, sram_0e34, sram_0f00 |
| 4000:19a9 | writes_8_vars_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e30, sram_0e34, sram_0e44, sram_0e49 |
| 4000:19c8 | writes_8_vars_sram_0a34_etc *(guessed)* | -, sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e34, sram_0e49, sram_0f00 |
| 4000:1b87 | writes_6_vars_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e30, sram_0e34 |
| 4000:1bac | writes_6_vars_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e30, sram_0e34 |
| 4000:1bcd | write_sram_0c00_etc *(guessed)* | sram_0c00, sram_0d00, sram_0e30, sram_0e34, sram_0e44 |
| 4000:1e80 | writes_32_vars_sram_14a9_etc *(guessed)* | sram_14a9, sram_14ab, sram_14ad, sram_14bb, sram_14bd, sram_14bf, sram_14c1, sram_14c3, sram_14c5, sram_14c7, sram_14d1, sram_14d3, sram_14d5, sram_14d7, sram_14d9, sram_14db, sram_14dd, sram_14df, sram_14e1, sram_14e3,  |
| 4000:1ee3 | writes_20_vars_sram_14c1_etc *(guessed)* | sram_14c1, sram_14c3, sram_14c5, sram_14c7, sram_14d1, sram_14d3, sram_14d5, sram_14d7, sram_14d9, sram_14db, sram_14dd, sram_14df, sram_14e1, sram_14e3, sram_14e5, sram_14e7, sram_14e9, sram_14eb, sram_14ed, sram_14ef |
| 4000:2118 | writes_8_vars_sram_14d5_etc *(guessed)* | sram_14d5, sram_14d7, sram_14d9, sram_14db, sram_14e5, sram_14e7, sram_14e9, sram_14eb |
| 4000:21f1 | writes_6_vars_sram_14d5_etc *(guessed)* | sram_14d5, sram_14d7, sram_14e5, sram_14e7, sram_14f1, sram_14f3 |
| 4000:22a1 | writes_11_vars_sram_16bb_etc *(guessed)* | sram_16bb, sram_16c1, sram_16c3, sram_16c5, sram_16cb, sram_16d5, sram_16df, sram_16e9, sram_16f3, sram_16fd, sram_1707 |
| 4000:230a | load_sram_14ab_etc_from_rom *(guessed)* | sram_14ab, sram_14ad, sram_14bb, sram_14bd |
| 4000:2333 | writes_13_vars_sram_14ab_etc *(guessed)* | sram_14ab, sram_14ad, sram_14af, sram_14b1, sram_14b3, sram_14b5, sram_14b7, sram_14b9, sram_14bb, sram_14bd, sram_169d, sram_169f, sram_16a1 |
| 4000:2840 | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:284f | set_sram_147f_const *(guessed)* | sram_147f |
| 4000:2891 | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:28ac | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:28b8 | set_sram_149f_etc_const *(guessed)* | sram_149f, sram_14a1 |
| 4000:28c4 | writes_64_vars_sram_101e_etc *(guessed)* | sram_101e, sram_1020, sram_1022, sram_1024, sram_1026, sram_1028, sram_102a, sram_102c, sram_102e, sram_1030, sram_1032, sram_1034, sram_1036, sram_1038, sram_103a, sram_103c, sram_103e, sram_1040, sram_1042, sram_1044,  |
| 4000:28f1 | update_sram_101e_etc *(guessed)* | sram_101e, sram_1020 |
| 4000:2909 | writes_70_vars_sram_101e_etc *(guessed)* | sram_101e, sram_147c, sram_147e, sram_6000, sram_6001, sram_6004, sram_6006, sram_6008, sram_600a, sram_600c, sram_600e, sram_6010, sram_6012, sram_6014, sram_6016, sram_6018, sram_601a, sram_601c, sram_601e, sram_6020,  |
| 4000:294c | writes_94_vars_sram_1022_etc *(guessed)* | -, sram_1022, sram_1024, sram_1026, sram_1028, sram_102a, sram_102c, sram_102e, sram_1030, sram_1032, sram_1034, sram_1036, sram_1038, sram_103a, sram_103c, sram_103e, sram_1040, sram_1042, sram_1044, sram_1046, sram_104 |
| 4000:29e5 | writes_28_vars_sram_106e_etc *(guessed)* | sram_106e, sram_106f, sram_1076, sram_1077, sram_1085, sram_1086, sram_1087, sram_1088, sram_1089, sram_1092, sram_1093, sram_1094, sram_1095, sram_1096, sram_10de, sram_10df, sram_10ea, sram_10ec, sram_10ee, sram_10f0,  |
| 4000:2b72 | add_to_sram_10fa_etc *(guessed)* | sram_10fa, sram_14a7, sram_1695, sram_1697 |
| 4000:2c37 | add_to_sram_14d5_etc *(guessed)* | sram_14d5, sram_14d7 |
| 4000:2dae | add_to_sram_10fa_etc *(guessed)* | sram_10fa, sram_14a7, sram_1695, sram_1697 |
| 4000:2dcc | update_sram_14a7_etc *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:2de6 | set_clear_bits_sram_1022_etc *(guessed)* | sram_1022, sram_14a7, sram_1695, sram_1697 |
| 4000:2ea2 | set_clear_bits_sram_1022 *(guessed)* | sram_1022 |
| 4000:2f26 | writes_6_vars_sram_1699_etc *(guessed)* | sram_1699, sram_169b, sram_169d, sram_169f, sram_16a1, sram_16a3 |
| 4000:2f66 | update_sram_1695_etc *(guessed)* | sram_1695, sram_1697 |
| 4000:2f87 | set_clear_bits_sram_1022_etc *(guessed)* | sram_1022, sram_1042, sram_1695, sram_1697 |
| 4000:3201 | writes_23_vars_sram_0f00_etc *(guessed)* | sram_0f00, sram_1637, sram_1639, sram_163a, sram_163b, sram_163d, sram_163f, sram_1641, sram_1643, sram_1645, sram_1647, sram_1649, sram_164b, sram_164d, sram_164f, sram_1651, sram_1653, sram_1655, sram_1657, sram_1659,  |
| 4000:32fc | writes_6_vars_sram_1046_etc *(guessed)* | sram_1046, sram_1076, sram_10de, sram_10ea, sram_10ee, sram_10f0 |
| 4000:3336 | writes_14_vars_sram_1046_etc *(guessed)* | sram_1046, sram_1076, sram_1085, sram_1086, sram_1087, sram_1088, sram_1092, sram_1093, sram_1094, sram_1095, sram_10de, sram_10ea, sram_10ee, sram_10f0 |
| 4000:33d0 | writes_7_vars_sram_1022_etc *(guessed)* | sram_1022, sram_1026, sram_1028, sram_102a, sram_102c, sram_102e, sram_1030 |
| 4000:4006 | write_sram_0b20_etc *(guessed)* | sram_0b20, sram_0d00 |
| 4000:41fe | set_sram_1040_const *(guessed)* | sram_1040 |
| 4000:4f90 | copy_into_v10068 *(guessed)* | - |
| 4000:50db | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:50fe | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:5182 | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:51a5 | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:51e5 | add_to_sram_14d7 *(guessed)* | sram_14d7 |
| 4000:51f7 | set_sram_14c1_const *(guessed)* | sram_14c1 |
| 4000:5963 | set_sram_14a7_const *(guessed)* | sram_14a7 |
| 4000:5a6b | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:5a91 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:5ba8 | set_sram_1697_work_const *(guessed)* | sram_1697_work |
| 4000:5bdc | copy_into_sram_1697_work *(guessed)* | sram_1697_work |
| 4000:5c0c | copy_into_v10066 *(guessed)* | - |
| 4000:5c85 | set_v10066_const *(guessed)* | - |
| 4000:5ca8 | load_v10066_from_rom *(guessed)* | - |
| 4000:5ea3 | set_sram_14a7_const *(guessed)* | sram_14a7 |
| 4000:6241 | set_v1303e_const *(guessed)* | - |
| 4000:632e | set_v1302c_const *(guessed)* | - |
| 4000:6374 | set_v1302c_const *(guessed)* | - |
| 4000:638d | copy_into_v1302a *(guessed)* | - |
| 4000:6423 | copy_into_v1302a *(guessed)* | - |
| 4000:6a66 | copy_into_v10066 *(guessed)* | - |
| 4000:6ef5 | set_v13042_const *(guessed)* | - |
| 4000:72b0 | set_bits_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0d00, sram_0f00, sram_16a3 |
| 4000:72d6 | clear_bits_sram_16a3 *(guessed)* | sram_16a3 |
| 4000:7452 | writes_19_vars_sram_0b00_etc *(guessed)* | -, sram_0b00, sram_0b20, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0f00, sram_106e, sram_106f, sram_1697_work, sram_16a3, sram_16bb, sram_16bd, sram_16bf, sram_16c1, sram_16c3, sram_16fd, sram_1707 |
| 4000:7c2c | set_bits_sram_10ea *(guessed)* | sram_10ea |
| 4000:828f | add_to_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0d00 |
| 4000:832d | add_to_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0d00 |
| 4000:83e6 | write_sram_0b20_etc *(guessed)* | sram_0b20, sram_0d00 |
| 4000:83f3 | write_sram_0b20_etc *(guessed)* | sram_0b20, sram_0d00 |
| 4000:8401 | write_sram_0b20 *(guessed)* | sram_0b20 |
| 4000:842d | write_sram_0b20 *(guessed)* | sram_0b20 |
| 4000:8700 | writes_9_vars_sram_16a5_etc *(guessed)* | sram_16a5, sram_16a7, sram_16ad, sram_16af, sram_16b1, sram_16b9, sram_175b, sram_175d, sram_175f |
| 4000:874d | set_sram_16a5_etc_const *(guessed)* | sram_16a5, sram_16a7, sram_16af, sram_16b1 |
| 4000:8766 | writes_8_vars_sram_0c66_etc *(guessed)* | -, sram_0c66, sram_0d66, sram_1697_work, sram_16a5, sram_16a7, sram_16af, sram_16b1 |
| 4000:87bb | writes_8_vars_sram_0e66_etc *(guessed)* | -, sram_0e66, sram_1697_work, sram_16a5, sram_16ad, sram_16af, sram_16b1, sram_16b9 |
| 4000:8814 | write_sram_0c00_etc *(guessed)* | sram_0c00, sram_0d00, sram_0e30 |
| 4000:8841 | writes_9_vars_sram_0a20_etc *(guessed)* | sram_0a20, sram_0b20, sram_0c00, sram_0d00, sram_0e2b, sram_0e2f, sram_0e30, sram_0e47, sram_0e49 |
| 4000:88ca | write_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e34 |
| 4000:88e5 | writes_7_vars_sram_0b20_etc *(guessed)* | sram_0b20, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0e49, sram_0e66 |
| 4000:892c | write_sram_0e34_etc *(guessed)* | -, sram_0e34, sram_0e66 |
| 4000:897a | writes_7_vars_sram_0c00_etc *(guessed)* | -, sram_0c00, sram_0c66, sram_0d00, sram_0d66, sram_0e34, sram_0e66 |
| 4000:89b1 | write_v10076 *(guessed)* | - |
| 4000:89e8 | modify_sram_0a34_etc *(guessed)* | sram_0a34, sram_0b20, sram_0c00, sram_0d00, sram_0e34 |
| 4000:8a40 | set_clear_bits_sram_0c66_etc *(guessed)* | -, sram_0c66, sram_0d66 |
| 4000:8a6f | set_clear_bits_sram_0e66 *(guessed)* | -, sram_0e66 |
| 4000:8ab7 | set_sram_0c66_etc_const *(guessed)* | sram_0c66, sram_0e66 |
| 4000:8af4 | set_sram_0c66_etc_const *(guessed)* | sram_0c66, sram_0d66, sram_0e66 |
| 4000:8ba5 | load_sram_0c66_etc_from_rom *(guessed)* | sram_0c66, sram_0d66, sram_0e66 |
| 4000:8bfb | update_sram_1695_etc *(guessed)* | sram_1695, sram_1697 |
| 4000:8cd6 | update_sram_1695_etc *(guessed)* | sram_1695, sram_1697 |
| 4000:8d23 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:8d6e | set_bits_sram_0e66_etc *(guessed)* | sram_0e66, sram_16a3 |
| 4000:8e35 | write_sram_175b_etc *(guessed)* | -, sram_1697_work, sram_175b |
| 4000:8e81 | set_sram_175b_const *(guessed)* | sram_175b |
| 4000:8e93 | write_sram_175d_etc *(guessed)* | -, sram_1697_work, sram_175d |
| 4000:9e08 | load_sram_0c00_etc_from_rom *(guessed)* | sram_0c00, sram_0f00 |
| 4000:9e43 | add_to_sram_0c00_etc *(guessed)* | sram_0c00, sram_0f00 |
| 4000:9ee0 | add_to_sram_0c00_etc *(guessed)* | sram_0c00, sram_0f00 |
| 4000:a0a3 | load_sram_148b_etc_from_rom *(guessed)* | sram_148b, sram_148d |
| 4000:a6b3 | write_sram_0f00_etc *(guessed)* | sram_0f00, sram_1491 |
| 4000:a6fa | set_sram_0f00_etc_const *(guessed)* | sram_0f00, sram_148b, sram_148d, sram_148f, sram_1491 |
| 4000:a727 | write_sram_0f00_etc *(guessed)* | sram_0f00, sram_148b, sram_148d, sram_148f, sram_1491 |
| 4000:a86f | set_sram_0e15_etc_const *(guessed)* | sram_0e15, sram_0e17 |
| 4000:a8cd | set_sram_0f00_etc_const *(guessed)* | sram_0f00, sram_148b, sram_148d, sram_148f, sram_1491 |
| 4000:a95d | writes_7_vars_sram_0d00_etc *(guessed)* | sram_0d00, sram_0e18, sram_0e19, sram_0e1a, sram_0e1d, sram_0f00, sram_1489 |
| 4000:a97d | update_sram_0d00_etc *(guessed)* | sram_0d00, sram_0e30, sram_0e34, sram_0f00 |
| 4000:a9b8 | modify_sram_0d00_etc *(guessed)* | sram_0d00, sram_0e34, sram_0e49 |
| 4000:ab00 | update_sram_14a7_etc *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:b983 | add_to_sram_1639 *(guessed)* | sram_1639 |
| 4000:e683 | set_sram_148f_const *(guessed)* | sram_148f |
| 4000:e8bc | set_sram_148f_etc_const *(guessed)* | sram_148f, sram_1491 |
| 4000:edb7 | update_sram_10fc_etc *(guessed)* | sram_10fc, sram_1118 |
| 4000:ee04 | add_to_sram_103e_etc *(guessed)* | sram_103e, sram_10f2, sram_10f8 |
| 4000:eeba | set_sram_14a7_const *(guessed)* | sram_14a7 |
| 4000:eff9 | set_sram_14a7_etc_const *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:f563 | set_sram_14a7_etc_const *(guessed)* | sram_14a7, sram_1695, sram_1697 |
| 4000:f5ac | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:f646 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:f68f | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| 4000:f6b8 | set_sram_1695_etc_const *(guessed)* | sram_1695, sram_1697 |
| f000:0014 | set_sram_0e08_etc_const *(guessed)* | sram_0e08, sram_0e09, sram_0e0a |
| f000:0022 | set_sram_0e01_etc_const *(guessed)* | sram_0e01, sram_0e0b, sram_0e0d, sram_0e1d, sram_0e47 |
| f000:00a8 | writes_7_vars_sram_0e01_etc *(guessed)* | sram_0e01, sram_0e06, sram_0e1d, sram_0e1f, sram_0e20, sram_0e27, sram_0e32 |
| f000:01eb | writes_20_vars_sram_0e00_etc *(guessed)* | sram_0e00, sram_0e02, sram_0e03, sram_0e04, sram_0e05, sram_0e08, sram_0e0a, sram_0e0d, sram_0e19, sram_0e1d, sram_0e23, sram_0e24, sram_0e25, sram_0e27, sram_0e28, sram_0e29, sram_0e2a, sram_0e2f, sram_0e42, sram_0e43 |
| f000:0570 | set_clear_bits_sram_0e01_etc *(guessed)* | sram_0e01, sram_0e19 |
| f000:0771 | clear_bits_sram_0e01 *(guessed)* | sram_0e01 |
| f000:0a15 | set_sram_0e0e_etc_const *(guessed)* | sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0e15 |
| f000:0a33 | writes_6_vars_sram_0e0e_etc *(guessed)* | sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0e15, sram_0e17 |
| f000:0a84 | load_sram_0e0f_etc_from_rom *(guessed)* | sram_0e0f, sram_0e11, sram_0e13, sram_0e15, sram_0e17 |
| f000:0ab0 | set_sram_0e0e_etc_const *(guessed)* | sram_0e0e, sram_0e0f, sram_0e11, sram_0e13, sram_0e15 |

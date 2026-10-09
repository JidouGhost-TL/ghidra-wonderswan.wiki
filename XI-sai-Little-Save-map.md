# XI [sai] Little: save map

Part of [XI [sai] Little](XI-sai-Little#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (247)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000 | 1 | sram_0000 | - | 2 |
| 0x10001 | 1 | sram_0001 | - | 6 |
| 0x10002 | 1 | sram_0002 | - | 4 |
| 0x10003 | 1 | sram_0003 | - | 5 |
| 0x10010-10011 | 2 | sram_0010 | - | 8 |
| 0x10012-10013 | 2 | sram_0012 | - | 30 |
| 0x10014-10015 | 2 | sram_0014 | - | 4 |
| 0x10016-10017 | 2 | sram_0016 | - | 4 |
| 0x10018-1001b | 4 | sram_0018 | - | 2 |
| 0x10020-10021 | 2 | sram_0020 | - | 69 |
| 0x10022-10023 | 2 | sram_0022 | - | 1 |
| 0x10024-10025 | 2 | sram_0024 | - | 3 |
| 0x10026-10027 | 2 | sram_0026 | - | 1 |
| 0x10028-1003f | 24 | sram_0028 | - | 5 |
| 0x10040-10041 | 2 | sram_0040 | - | 5 |
| 0x10042 | 1 | sram_0042 | - | 13 |
| 0x10043 | 1 | sram_0043 | - | 13 |
| 0x10044-10045 | 2 | sram_0044 | - | 6 |
| 0x10046-10047 | 2 | sram_0046 | - | 5 |
| 0x10048-1004f | 8 | sram_0048 | - | 7 |
| 0x10050-10051 | 2 | sram_0050 | - | 8 |
| 0x10052 | 1 | sram_0052 | - | 4 |
| 0x10053 | 1 | sram_0053 | - | 3 |
| 0x10054-10055 | 2 | sram_0054 | - | 4 |
| 0x10056-1005b | 6 | sram_0056 | - | 6 |
| 0x1005c-1005d | 2 | sram_005c | - | 16 |
| 0x1005e-1005f | 2 | sram_005e | - | 8 |
| 0x10060-1007d | 30 | sram_0060 | - | 7 |
| 0x1007e-1007f | 2 | sram_007e | - | 3 |
| 0x10080-100a7 | 40 | sram_0080 | - | 8 |
| 0x100a8-100a9 | 2 | sram_00a8 | - | 3 |
| 0x100aa | 1 | sram_00aa | - | 6 |
| 0x100ab | 1 | sram_00ab | - | 2 |
| 0x100ac-100ad | 2 | sram_00ac | - | 1 |
| 0x100ae-100af | 2 | sram_00ae | - | 1 |
| 0x100b0 | 1 | sram_00b0 | - | 4 |
| 0x100b1 | 1 | sram_00b1 | - | 0 |
| 0x100b2-100b3 | 2 | sram_00b2 | - | 4 |
| 0x100b4-100b5 | 2 | sram_00b4 | - | 3 |
| 0x100b6-100b7 | 2 | sram_00b6 | - | 1 |
| 0x100bc-100bd | 2 | sram_00bc | - | 3 |
| 0x100be-100bf | 2 | sram_00be | - | 1 |
| 0x100c4-100c5 | 2 | sram_00c4 | - | 4 |
| 0x100c6-100cb | 6 | sram_00c6 | - | 2 |
| 0x100d0-100d1 | 2 | sram_00d0 | - | 7 |
| 0x100d2-100d3 | 2 | sram_00d2 | - | 3 |
| 0x100d4-100fb | 40 | sram_00d4 | - | 32 |
| 0x100fc-100fd | 2 | sram_00fc | - | 4 |
| 0x100fe-10125 | 40 | sram_00fe | - | 19 |
| 0x10126-10127 | 2 | sram_0126 | - | 2 |
| 0x10128-10bff | 2776 | sram_0128 | - | 134 |
| 0x10c00-10c01 | 2 | sram_0c00 | - | 3 |
| 0x10c02 | 1 | sram_0c02 | - | 1 |
| 0x10c03-10c04 | 2 | sram_0c03 | - | 2 |
| 0x10c05 | 1 | sram_0c05 | - | 1 |
| 0x10c06 | 1 | sram_0c06 | - | 4 |
| 0x10c07 | 1 | sram_0c07 | - | 2 |
| 0x10c08 | 1 | sram_0c08 | - | 2 |
| 0x10c09 | 1 | sram_0c09 | - | 1 |
| 0x10c0a | 1 | sram_0c0a | - | 3 |
| 0x10c0b | 1 | sram_0c0b | - | 2 |
| 0x10c0c | 1 | sram_0c0c | - | 2 |
| 0x10c0d | 1 | sram_0c0d | - | 2 |
| 0x10c0e-10c11 | 4 | sram_0c0e | - | 1 |
| 0x10c12 | 1 | sram_0c12 | - | 2 |
| 0x10c13-10c14 | 2 | sram_0c13 | - | 1 |
| 0x10c15-10c16 | 2 | sram_0c15 | - | 2 |
| 0x10c17-10c24 | 14 | sram_0c17 | - | 1 |
| 0x10c25 | 1 | sram_0c25 | - | 2 |
| 0x10c26 | 1 | sram_0c26 | - | 3 |
| 0x10c27-10c29 | 3 | sram_0c27 | - | 1 |
| 0x10c2a-10c2b | 2 | sram_0c2a | - | 2 |
| 0x10c2c-10d4f | 292 | sram_0c2c | - | 1 |
| 0x10d50 | 1 | sram_0d50 | - | 3 |
| 0x10d51 | 1 | sram_0d51 | - | 7 |
| 0x10d52 | 1 | sram_0d52 | - | 2 |
| 0x10d53 | 1 | sram_0d53 | - | 2 |
| 0x10d54 | 1 | sram_0d54 | - | 2 |
| 0x10d55 | 1 | sram_0d55 | - | 3 |
| 0x10d56-10d57 | 2 | sram_0d56 | - | 1 |
| 0x10d58 | 1 | sram_0d58 | - | 3 |
| 0x10d59 | 1 | sram_0d59 | - | 2 |
| 0x10d5a | 1 | sram_0d5a | - | 5 |
| 0x10d5b | 1 | sram_0d5b | - | 4 |
| 0x10d5c | 1 | sram_0d5c | - | 1 |
| 0x10d5d | 1 | sram_0d5d | - | 3 |
| 0x10d5e | 1 | sram_0d5e | - | 4 |
| 0x10d5f-10d60 | 2 | sram_0d5f | - | 5 |
| 0x10d61-10d62 | 2 | sram_0d61 | - | 5 |
| 0x10d63-10d64 | 2 | sram_0d63 | - | 5 |
| 0x10d65-10d66 | 2 | sram_0d65 | - | 5 |
| 0x10d67 | 1 | sram_0d67 | - | 3 |
| 0x10d68 | 1 | sram_0d68 | - | 1 |
| 0x10d69 | 1 | sram_0d69 | - | 3 |
| 0x10d6a-10d6c | 3 | sram_0d6a | - | 1 |
| 0x10d6d | 1 | sram_0d6d | - | 3 |
| 0x10d6e | 1 | sram_0d6e | - | 1 |
| 0x10d6f-118d5 | 2919 | sram_0d6f | - | 4 |
| 0x118d6-118d7 | 2 | sram_18d6 | - | 3 |
| 0x118d8-120f1 | 2074 | sram_18d8 | - | 26 |
| 0x120f2-120f3 | 2 | sram_20f2 | - | 2 |
| 0x120f4-120f5 | 2 | sram_20f4 | - | 2 |
| 0x120f6-120f7 | 2 | sram_20f6 | - | 2 |
| 0x120f8-120f9 | 2 | sram_20f8 | - | 2 |
| 0x12140-12141 | 2 | sram_2140 | - | 7 |
| 0x12180 | 1 | sram_2180 | - | 23 |
| 0x12181 | 1 | sram_2181 | - | 15 |
| 0x12182 | 1 | sram_2182 | - | 1 |
| 0x12183 | 1 | sram_2183 | - | 0 |
| 0x12184 | 1 | sram_2184 | - | 10 |
| 0x12185 | 1 | sram_2185 | - | 29 |
| 0x12186 | 1 | sram_2186 | - | 6 |
| 0x12187 | 1 | sram_2187 | - | 5 |
| 0x12191-12192 | 2 | sram_2191 | - | 11 |
| 0x12193 | 1 | sram_2193 | - | 14 |
| 0x1219c | 1 | sram_219c | - | 7 |
| 0x1219d | 1 | sram_219d | - | 7 |
| 0x1219e | 1 | sram_219e | - | 7 |
| 0x1219f | 1 | sram_219f | - | 7 |
| 0x121a0-121a1 | 2 | sram_21a0 | - | 3 |
| 0x121a2-121a3 | 2 | sram_21a2 | - | 1 |
| 0x121a4-121a5 | 2 | sram_21a4 | - | 1 |
| 0x121a6-121a7 | 2 | sram_21a6 | - | 1 |
| 0x121a8-121a9 | 2 | sram_21a8 | - | 1 |
| 0x121aa-121ab | 2 | sram_21aa | - | 1 |
| 0x121ac-121ad | 2 | sram_21ac | - | 1 |
| 0x121ae-121af | 2 | sram_21ae | - | 1 |
| 0x121b0-121b1 | 2 | sram_21b0 | - | 1 |
| 0x121b2-121b3 | 2 | sram_21b2 | - | 1 |
| 0x121b4-121b5 | 2 | sram_21b4 | - | 1 |
| 0x121b6-121b7 | 2 | sram_21b6 | - | 1 |
| 0x121b8-121b9 | 2 | sram_21b8 | - | 1 |
| 0x121ba-121bb | 2 | sram_21ba | - | 1 |
| 0x121bc-12217 | 92 | sram_21bc | - | 1 |
| 0x12218-12219 | 2 | sram_2218 | - | 1 |
| 0x1221a-1221b | 2 | sram_221a | - | 1 |
| 0x1221c-12287 | 108 | sram_221c | - | 1 |
| 0x12288-12289 | 2 | sram_2288 | - | 1 |
| 0x1228a-1228b | 2 | sram_228a | - | 0 |
| 0x1228c | 1 | sram_228c | - | 1 |
| 0x1228d | 1 | sram_228d | - | 1 |
| 0x1228e | 1 | sram_228e | - | 1 |
| 0x1228f | 1 | sram_228f | - | 1 |
| 0x12290 | 1 | sram_2290 | - | 4 |
| 0x12291-122f3 | 99 | sram_2291 | - | 0 |
| 0x122f4 | 1 | sram_22f4 | - | 0 |
| 0x122f5-126db | 999 | sram_22f5 | - | 0 |
| 0x126dc | 1 | sram_26dc | - | 4 |
| 0x126dd | 1 | sram_26dd | - | 2 |
| 0x126de-126df | 2 | sram_26de | - | 0 |
| 0x126e0 | 1 | sram_26e0 | - | 32 |
| 0x126e1 | 1 | sram_26e1 | - | 7 |
| 0x126e2 | 1 | sram_26e2 | - | 7 |
| 0x126e3-126e9 | 7 | sram_26e3 | - | 1 |
| 0x126ea | 1 | sram_26ea | - | 3 |
| 0x126eb | 1 | sram_26eb | - | 1 |
| 0x126ec | 1 | sram_26ec | - | 5 |
| 0x126ed-126ef | 3 | sram_26ed | - | 3 |
| 0x126f0-126f1 | 2 | sram_26f0 | - | 3 |
| 0x126f2-12d8b | 1690 | sram_26f2 | - | 44 |
| 0x12d8c-12d8d | 2 | sram_2d8c | - | 11 |
| 0x12d8e | 1 | sram_2d8e | - | 4 |
| 0x12d8f | 1 | sram_2d8f | - | 4 |
| 0x12d90 | 1 | sram_2d90 | - | 4 |
| 0x12d96 | 1 | sram_2d96 | - | 4 |
| 0x12d97-12d9c | 6 | sram_2d97 | - | 6 |
| 0x12da2-12da8 | 7 | sram_2da2 | - | 8 |
| 0x12dae-12db4 | 7 | sram_2dae | - | 8 |
| 0x12dba-12dbd | 4 | sram_2dba | - | 2 |
| 0x12dbe-12dbf | 2 | sram_2dbe | - | 6 |
| 0x12dc0-12dc1 | 2 | sram_2dc0 | - | 7 |
| 0x12dc2-12ebf | 254 | sram_2dc2 | - | 3 |
| 0x12ec0-12ec1 | 2 | sram_2ec0 | - | 4 |
| 0x12ec2-12f13 | 82 | sram_2ec2 | - | 2 |
| 0x12fc0-12fc1 | 2 | sram_2fc0 | - | 8 |
| 0x12fc2-13013 | 82 | sram_2fc2 | - | 4 |
| 0x130c0-130c1 | 2 | sram_30c0 | - | 11 |
| 0x130c2-130c3 | 2 | sram_30c2 | - | 10 |
| 0x130c4-1311b | 88 | sram_30c4 | - | 2 |
| 0x1311c-1311d | 2 | sram_311c | - | 9 |
| 0x1311e-1311f | 2 | sram_311e | - | 9 |
| 0x13120-13177 | 88 | sram_3120 | - | 1 |
| 0x13178-13179 | 2 | sram_3178 | - | 11 |
| 0x1317a-1317b | 2 | sram_317a | - | 10 |
| 0x1317c-1319f | 36 | sram_317c | - | 2 |
| 0x131a0-131a1 | 2 | sram_31a0 | - | 5 |
| 0x131a2-13205 | 100 | sram_31a2 | - | 12 |
| 0x13216-1324d | 56 | sram_3216 | - | 3 |
| 0x13286-13287 | 2 | sram_3286 | - | 4 |
| 0x13288-13289 | 2 | sram_3288 | - | 22 |
| 0x1328a-1328b | 2 | sram_328a | - | 13 |
| 0x1328c-1328d | 2 | sram_328c | - | 8 |
| 0x1328e-1328f | 2 | sram_328e | - | 3 |
| 0x13290-13291 | 2 | sram_3290 | - | 4 |
| 0x13292-13293 | 2 | sram_3292 | - | 4 |
| 0x13294-13295 | 2 | sram_3294 | - | 3 |
| 0x13296-13297 | 2 | sram_3296 | - | 3 |
| 0x13298-13299 | 2 | sram_3298 | - | 3 |
| 0x1329a-1329b | 2 | sram_329a | - | 2 |
| 0x1329c-1329d | 2 | sram_329c | - | 2 |
| 0x1329e-1329f | 2 | sram_329e | - | 1 |
| 0x132a0-132a1 | 2 | sram_32a0 | - | 2 |
| 0x132a2-132a3 | 2 | sram_32a2 | - | 2 |
| 0x132a4-132a5 | 2 | sram_32a4 | - | 1 |
| 0x132a6-132a7 | 2 | sram_32a6 | - | 2 |
| 0x132a8 | 1 | sram_32a8 | - | 9 |
| 0x132a9 | 1 | sram_32a9 | - | 4 |
| 0x132aa-132ab | 2 | sram_32aa | - | 8 |
| 0x132ac-132ad | 2 | sram_32ac | - | 13 |
| 0x132ae-132af | 2 | sram_32ae | - | 13 |
| 0x132d0-132d1 | 2 | sram_32d0 | - | 5 |
| 0x132e4 | 1 | sram_32e4 | - | 5 |
| 0x132e5 | 1 | sram_32e5 | - | 7 |
| 0x132f0-132f1 | 2 | sram_32f0 | - | 7 |
| 0x132f2-132f3 | 2 | sram_32f2 | - | 9 |
| 0x132f4-132f5 | 2 | sram_32f4 | - | 9 |
| 0x132f6-132f7 | 2 | sram_32f6 | - | 12 |
| 0x132f8-132f9 | 2 | sram_32f8 | - | 12 |
| 0x132fa-132fb | 2 | sram_32fa | - | 7 |
| 0x132fc-132fd | 2 | sram_32fc | - | 5 |
| 0x13310-13311 | 2 | sram_3310 | - | 1 |
| 0x13312-13313 | 2 | sram_3312 | - | 3 |
| 0x13314-13315 | 2 | sram_3314 | - | 9 |
| 0x13316-13317 | 2 | sram_3316 | - | 3 |
| 0x13318-13319 | 2 | sram_3318 | - | 9 |
| 0x1331a-1331b | 2 | sram_331a | - | 3 |
| 0x1331c-1331d | 2 | sram_331c | - | 6 |
| 0x1331e-1331f | 2 | sram_331e | - | 3 |
| 0x13320-13321 | 2 | sram_3320 | - | 1 |
| 0x13322-13323 | 2 | sram_3322 | - | 3 |
| 0x13324-13325 | 2 | sram_3324 | - | 1 |
| 0x13326-13327 | 2 | sram_3326 | - | 3 |
| 0x13328-13329 | 2 | sram_3328 | - | 1 |
| 0x1332a-1332b | 2 | sram_332a | - | 3 |
| 0x1332c-13351 | 38 | sram_332c | - | 12 |
| 0x13368-133cf | 104 | sram_3368 | - | 3 |
| 0x134c8 | 1 | sram_34c8 | - | 2 |
| 0x134c9-134f8 | 48 | sram_34c9 | - | 2 |
| 0x1353d | 1 | sram_353d | - | 7 |
| 0x13550 | 1 | sram_3550 | - | 2 |
| 0x13551-1355d | 13 | sram_3551 | - | 2 |
| 0x1355e-1355f | 2 | sram_355e | - | 3 |
| 0x13560-13fbf | 2656 | sram_3560 | - | 7 |
| 0x14060-14061 | 2 | sram_4060 | - | 8 |
| 0x14070 | 1 | sram_4070 | - | 11 |
| 0x14071 | 1 | sram_4071 | - | 5 |
| 0x14072 | 1 | sram_4072 | - | 6 |

## Game code that changes saved values (108)

| Address | Name | Updates |
|---|---|---|
| - | writes_184_vars_sram_0000_etc *(guessed)* | sram_0000, sram_0001, sram_0002, sram_0003, sram_0010, sram_0012, sram_0014, sram_0016, sram_0018, sram_0020, sram_0024, sram_00d0, sram_00d2, sram_00d4, sram_00fc, sram_00fe, sram_0126, sram_0128, sram_0c00, sram_0c02,  |
| ROM 0x2073c | add_to_sram_0000 *(guessed)* | sram_0000 |
| ROM 0x20786 | set_sram_0003_const *(guessed)* | sram_0003 |
| ROM 0x20795 | add_to_sram_0001_etc *(guessed)* | sram_0001, sram_0002 |
| ROM 0x207ec | add_to_sram_2140 *(guessed)* | sram_2140 |
| ROM 0x207ff | set_sram_0001_etc_const *(guessed)* | sram_0001, sram_0003 |
| ROM 0x20907 | set_sram_00d0_const *(guessed)* | sram_00d0 |
| ROM 0x20936 | set_sram_18d6_const *(guessed)* | sram_18d6 |
| ROM 0x20959 | set_sram_0044_const *(guessed)* | sram_0044 |
| ROM 0x209b1 | set_sram_0040_etc_const *(guessed)* | sram_0040, sram_0046 |
| ROM 0x20a20 | set_bits_sram_0044 *(guessed)* | sram_0044 |
| ROM 0x20a4b | write_sram_00d0 *(guessed)* | sram_00d0 |
| ROM 0x20a8a | write_sram_00d0 *(guessed)* | sram_00d0 |
| ROM 0x20b6e | copy_into_sram_0046 *(guessed)* | sram_0046 |
| ROM 0x20c85 | set_sram_00d0_etc_const *(guessed)* | sram_00d0, sram_20f2, sram_20f4, sram_20f6, sram_20f8 |
| ROM 0x20ff6 | add_to_sram_2140 *(guessed)* | sram_2140 |
| ROM 0x210d7 | update_sram_0010_etc *(guessed)* | -, sram_0010, sram_0012 |
| ROM 0x21178 | write_sram_0010_etc *(guessed)* | sram_0010, sram_2180 |
| ROM 0x211c2 | writes_10_vars_sram_0002_etc *(guessed)* | -, sram_0002, sram_0002_work, sram_0010, sram_2140, sram_2140_work, sram_2186, sram_2187, sram_2191, sram_219f |
| ROM 0x2167a | writes_7_vars_sram_0010_etc *(guessed)* | sram_0010, sram_0012, sram_0014, sram_0016, sram_0020, sram_2180, sram_2181 |
| ROM 0x2184f | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_2180, sram_2181 |
| ROM 0x218de | set_sram_2180_const *(guessed)* | sram_2180 |
| ROM 0x21991 | writes_7_vars_sram_0010_etc *(guessed)* | sram_0010, sram_0012, sram_0014, sram_0016, sram_0020, sram_2180, sram_2181 |
| ROM 0x21b41 | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_2180, sram_2181 |
| ROM 0x21d78 | writes_10_vars_sram_2185_etc *(guessed)* | -, sram_0042_work, sram_0043_work, sram_2185, sram_2186, sram_2187, sram_2193, sram_219c, sram_219d, sram_219e |
| ROM 0x2201e | writes_7_vars_sram_2182_etc *(guessed)* | sram_2182, sram_2186, sram_2187, sram_2191, sram_219f, sram_26dc, sram_26dd |
| ROM 0x239e5 | set_sram_2dc0_const *(guessed)* | sram_2dc0 |
| ROM 0x23a43 | writes_6_vars_sram_30c0_etc *(guessed)* | sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a |
| ROM 0x23c7a | writes_9_vars_sram_2d8c_etc *(guessed)* | sram_2d8c, sram_2d8e, sram_2d8f, sram_2d90, sram_2d96, sram_2dbe, sram_2dc0, sram_2ec0, sram_2fc0 |
| ROM 0x2513e | write_sram_0042_etc *(guessed)* | sram_0042, sram_0043, sram_32aa |
| ROM 0x252c1 | add_to_sram_3286_etc *(guessed)* | sram_3286, sram_3288, sram_328a, sram_328c, sram_328e |
| ROM 0x2530c | writes_6_vars_sram_26e0_etc *(guessed)* | -, sram_0042_work, sram_0043_work, sram_26e0, sram_26e1, sram_26e2 |
| ROM 0x25486 | set_sram_26e0_const *(guessed)* | sram_26e0 |
| ROM 0x25539 | add_to_sram_2180_etc *(guessed)* | sram_2180, sram_3288, sram_328a |
| ROM 0x25592 | add_to_sram_005c_etc *(guessed)* | sram_005c, sram_005e, sram_3288, sram_328a |
| ROM 0x25b14 | writes_6_vars_sram_2290_etc *(guessed)* | sram_2290, sram_26ec, sram_26f0, sram_32ac, sram_32ae, sram_353d |
| ROM 0x25c8e | add_sub_sram_3288_etc *(guessed)* | sram_3288, sram_32ac, sram_32ae |
| ROM 0x25e63 | write_sram_0042_etc *(guessed)* | sram_0042, sram_0043, sram_3288, sram_32aa |
| ROM 0x2605c | add_to_sram_21a0 *(guessed)* | sram_21a0 |
| ROM 0x260b8 | writes_7_vars_sram_21a0_etc *(guessed)* | sram_21a0, sram_3288, sram_328a, sram_328c, sram_32a9, sram_32ac, sram_32ae |
| ROM 0x26532 | writes_7_vars_sram_2d8c_etc *(guessed)* | sram_2d8c, sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a |
| ROM 0x26669 | writes_7_vars_sram_2d8c_etc *(guessed)* | sram_2d8c, sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a |
| ROM 0x26772 | writes_7_vars_sram_2d8c_etc *(guessed)* | sram_2d8c, sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a |
| ROM 0x2687b | write_sram_26ea *(guessed)* | sram_26ea |
| ROM 0x26ae9 | set_sram_26e0_etc_const *(guessed)* | sram_26e0, sram_3288, sram_328a, sram_328c |
| ROM 0x26d02 | writes_9_vars_sram_2d8c_etc *(guessed)* | sram_2d8c, sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a, sram_31a0, sram_32aa |
| ROM 0x26e22 | writes_18_vars_sram_26e0_etc *(guessed)* | sram_26e0, sram_26e1, sram_26e2, sram_2d8c, sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a, sram_31a0, sram_3286, sram_3288, sram_328a, sram_328c, sram_32aa, sram_32ac, sram_32ae |
| ROM 0x27088 | writes_33_vars_sram_26e0_etc *(guessed)* | sram_26e0, sram_26e1, sram_26e2, sram_2d8c, sram_30c0, sram_30c2, sram_311c, sram_311e, sram_3178, sram_317a, sram_31a0, sram_3286, sram_3288, sram_328a, sram_328c, sram_328e, sram_3290, sram_3292, sram_3294, sram_3296,  |
| ROM 0x273d9 | set_sram_30c0_etc_const *(guessed)* | sram_30c0, sram_311c, sram_3178 |
| ROM 0x281eb | write_sram_005c_etc *(guessed)* | sram_005c, sram_32d0, sram_32e4, sram_32e5 |
| ROM 0x28730 | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_2180 |
| ROM 0x288f2 | add_sub_sram_2193 *(guessed)* | sram_2193 |
| ROM 0x28981 | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_2180 |
| ROM 0x28b84 | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_2180 |
| ROM 0x2929b | writes_10_vars_sram_3294_etc *(guessed)* | sram_3294, sram_3296, sram_3298, sram_32f0, sram_32f2, sram_32f4, sram_32f6, sram_32f8, sram_32fa, sram_32fc |
| ROM 0x29a23 | writes_6_vars_sram_32f0_etc *(guessed)* | sram_32f0, sram_32f2, sram_32f4, sram_32f6, sram_32f8, sram_32fa |
| ROM 0x29f28 | writes_7_vars_sram_32f0_etc *(guessed)* | sram_32f0, sram_32f2, sram_32f4, sram_32f6, sram_32f8, sram_32fa, sram_32fc |
| ROM 0x2a1c5 | set_sram_0052_const *(guessed)* | sram_0052 |
| ROM 0x2a284 | update_sram_26e0_etc *(guessed)* | sram_0012_work, sram_26e0, sram_26e1, sram_26e2 |
| ROM 0x2a404 | set_sram_0012_const *(guessed)* | sram_0012 |
| ROM 0x2a4f0 | update_sram_0012_etc *(guessed)* | -, sram_0012, sram_0012_work |
| ROM 0x2ac4d | copy_into_sram_0012_work *(guessed)* | sram_0012_work |
| ROM 0x2ad8d | copy_into_sram_0012_work *(guessed)* | sram_0012_work |
| ROM 0x2aeab | update_sram_26e0_etc *(guessed)* | sram_0012_work, sram_26e0, sram_26e1, sram_26e2 |
| ROM 0x2b06c | load_sram_0012_etc_from_rom *(guessed)* | -, sram_0012, sram_0012_work |
| ROM 0x2b841 | writes_8_vars_sram_3290_etc *(guessed)* | sram_3290, sram_3292, sram_329a, sram_329c, sram_32a0, sram_32a2, sram_32a6, sram_32a8 |
| ROM 0x2c09e | set_sram_34c8_const *(guessed)* | sram_34c8 |
| ROM 0x2e4d2 | set_sram_0012_etc_const *(guessed)* | sram_0012, sram_353d |
| ROM 0x2ea6e | writes_20_vars_sram_0042_etc *(guessed)* | -, sram_0012_work, sram_0042, sram_0043, sram_0050, sram_3310, sram_3312, sram_3314, sram_3316, sram_3318, sram_331a, sram_331c, sram_331e, sram_3320, sram_3322, sram_3324, sram_3326, sram_3328, sram_332a, sram_353d |
| ROM 0x2f3e1 | load_sram_4070_etc_from_rom *(guessed)* | sram_4070, sram_4072 |
| ROM 0x2f40f | write_sram_4070_etc *(guessed)* | sram_4070, sram_4071 |
| ROM 0x2f494 | write_sram_4070_etc *(guessed)* | sram_4070, sram_4071, sram_4072 |
| e000:0000 | set_sram_0d51_etc_const *(guessed)* | sram_0d51, sram_0d5b |
| e000:000b | set_sram_0d51_etc_const *(guessed)* | sram_0d51, sram_0d5b |
| e000:0014 | set_sram_0d58_etc_const *(guessed)* | sram_0d58, sram_0d59, sram_0d5a |
| e000:0022 | writes_12_vars_sram_0054_etc *(guessed)* | sram_0054, sram_007e, sram_00a8, sram_00d2, sram_00fc, sram_0126, sram_0c00, sram_0c2a, sram_0d51, sram_0d5b, sram_0d5d, sram_0d6d |
| e000:00aa | write_sram_0c03_etc *(guessed)* | sram_0c03, sram_0c0a, sram_0c15 |
| e000:0219 | writes_20_vars_sram_0c00_etc *(guessed)* | sram_0c00, sram_0c06, sram_0c07, sram_0c08, sram_0c0a, sram_0c0b, sram_0c0c, sram_0c0d, sram_0c12, sram_0c25, sram_0c26, sram_0d50, sram_0d52, sram_0d53, sram_0d54, sram_0d55, sram_0d58, sram_0d5a, sram_0d5d, sram_0d69 |
| e000:05a9 | set_clear_bits_sram_0d51_etc *(guessed)* | sram_0d51, sram_0d69, sram_0d6d |
| e000:07b0 | clear_bits_sram_0d51 *(guessed)* | sram_0d51 |
| e000:0a54 | set_sram_0d5e_etc_const *(guessed)* | sram_0d5e, sram_0d5f, sram_0d61, sram_0d63, sram_0d65 |
| e000:0a72 | writes_6_vars_sram_0d5e_etc *(guessed)* | sram_0d5e, sram_0d5f, sram_0d61, sram_0d63, sram_0d65, sram_0d67 |
| e000:0ac3 | load_sram_0d5f_etc_from_rom *(guessed)* | sram_0d5f, sram_0d61, sram_0d63, sram_0d65, sram_0d67 |
| e000:0aef | set_sram_0d5e_etc_const *(guessed)* | sram_0d5e, sram_0d5f, sram_0d61, sram_0d63, sram_0d65 |
| f000:0000 | set_sram_00b0_const *(guessed)* | sram_00b0 |
| f000:0359 | writes_8_vars_sram_00aa_etc *(guessed)* | sram_00aa, sram_00b2, sram_00b4, sram_00b6, sram_00bc, sram_00be, sram_00c4, sram_00c6 |
| f000:0675 | add_to_sram_00aa_etc *(guessed)* | sram_00aa, sram_00b2, sram_00b4, sram_00bc, sram_00c4 |
| f000:11e7 | add_to_sram_00aa_etc *(guessed)* | sram_00aa, sram_00b2, sram_00b4, sram_00bc, sram_00c4 |
| f000:1272 | add_sub_sram_00b0_etc *(guessed)* | sram_00b0, sram_00d4, sram_00fc, sram_00fe, sram_0128 |
| f000:15db | write_sram_00d4_etc *(guessed)* | sram_00d4, sram_0128 |
| f000:15ec | update_sram_0024_etc *(guessed)* | sram_0024, sram_00d4, sram_0128 |
| f000:1626 | write_sram_00d4_etc *(guessed)* | sram_00d4, sram_00fc, sram_00fe, sram_0128 |
| f000:16ba | write_sram_31a2 *(guessed)* | sram_31a2 |
| f000:1703 | writes_11_vars_sram_0040_etc *(guessed)* | sram_0040, sram_0042, sram_0043, sram_0048, sram_0050, sram_0052, sram_0053, sram_0056, sram_0060, sram_31a2, sram_332c |
| f000:17e7 | writes_24_vars_sram_0028_etc *(guessed)* | sram_0028, sram_0040, sram_0042, sram_0043, sram_0044, sram_0046, sram_0048, sram_0050, sram_0052, sram_0053, sram_0054, sram_0056, sram_005c, sram_005e, sram_0060, sram_007e, sram_0080, sram_00a8, sram_00aa, sram_00ab,  |
| f000:18bb | writes_19_vars_sram_0028_etc *(guessed)* | sram_0028, sram_0040, sram_0042, sram_0043, sram_0044, sram_0046, sram_0048, sram_0050, sram_0052, sram_0053, sram_0054, sram_0056, sram_005c, sram_005e, sram_0060, sram_007e, sram_0080, sram_00d4, sram_0128 |
| f000:192a | set_sram_0022_etc_const *(guessed)* | sram_0022, sram_0024, sram_0026, sram_00ab |
| f000:195b | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_00ac, sram_00ae |
| f000:5f16 | set_sram_0003_etc_const *(guessed)* | sram_0003, sram_0020 |
| f000:7fa0 | load_from_save *(guessed)* | sram_3550, sram_3551, sram_355e, sram_3560 |
| f000:9a31 | writes_6_vars_sram_26e0_etc *(guessed)* | -, sram_0042_work, sram_0043_work, sram_26e0, sram_26e1, sram_26e2 |
| f000:bb90 | sub_from_sram_005c_etc *(guessed)* | sram_005c, sram_005e, sram_18d8 |
| f000:bdff | write_sram_00fe_etc *(guessed)* | sram_00fe, sram_18d8 |
| f000:be2a | write_sram_0128_etc *(guessed)* | sram_0128, sram_18d8 |
| f000:be55 | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_00fe, sram_18d8 |
| f000:c06f | add_sub_sram_0020_etc *(guessed)* | sram_0020, sram_00d4, sram_2184, sram_2186, sram_4060 |
| f000:c429 | set_sram_0020_etc_const *(guessed)* | sram_0020, sram_4060 |
| f000:c4bf | set_sram_0020_const *(guessed)* | sram_0020 |

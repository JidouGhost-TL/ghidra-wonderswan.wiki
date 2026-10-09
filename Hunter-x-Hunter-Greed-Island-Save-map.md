# Hunter × Hunter: Greed Island: save map

Part of [Hunter × Hunter: Greed Island](Hunter-x-Hunter-Greed-Island#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (262)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x0500 | 1 | fieldMode | field/scene mode 0/1/2 (c000:0000 main loop, c000:1790; c000:12ce tests ==2) | 11 |
| 0x0501 | 1 | menuOpen | current menu/window id, FF = none (c000:3aa8 sets, 3ab2/4960/0000 clear; c000:1bc2 tests) | 7 |
| 0x0502 | 1 | month | calendar month (c000:4532 writes, file screen D000:26EA and c000:0f88/55de read; a new game starts 9/11) | 6 |
| 0x0503 | 1 | day | calendar day (c000:4532) | 2 |
| 0x0504-0507 | 4 | flags2 | flag field 2, 32 bits (COND kind 1 reads [0504 + i>>3]; field text code af) | 7 |
| 0x0508 | 1 | location | current location (event op MOVE writes it; c000:0000 switch, c000:12ce indexes the location table 0508*4) | 6 |
| 0x0509 | 1 | unused0509 | high byte of the location word (written with it by d000:1cb0, read by c000:12ce) | 2 |
| 0x050a-050b | 2 | areaBank | map/area bank: c000:4960 sets it, c000:4ea0 maps bank 2000 with it (f000:0348) | 5 |
| 0x050c-050d | 2 | areaEntry | sub-location / entry id (c000:12ce/4ea0 load it from the location record; c000:35ae/3732 compare) | 6 |
| 0x050e-050f | 2 | playerX | player position X (copied from 2612 by c000:0000/1790; c000:12ce restores 2612) | 9 |
| 0x0510-0511 | 2 | playerY | player position Y (copied from 2614) | 9 |
| 0x0512 | 1 | facing | facing / entry nibble (copied from 2611; event op MOVE sets the high nibble) | 11 |
| 0x0513-0515 | 3 | party[3] | party members (character ids, FF = empty); COND 12 walks [0513+i] (c000:26fa), c000:3c20/3d26 write | 12 |
| 0x0516-0549 | 52 | flags | event flags (COND kind 0: bit [0516 + i>>3], i = arg (+0x100); bounded by money at 054a: 416 bits) | 23 |
| 0x054a-054d | 4 | money | money, 32-bit, capped at 999,999 (c000:44ce set/add/sub; COND kind 9; the byte search found two more writers in b000:3765 and e000:4fba) | 22 |
| 0x054e | 1 | char0.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x054f | 1 | char0.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x0550 | 1 | char0.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x0551 | 1 | char0.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x0552 | 1 | char0.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x0553 | 1 | char0.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0554-0555 | 2 | char0.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 5 |
| 0x0556-0557 | 2 | char0.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x0558-0559 | 2 | char0.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 5 |
| 0x055a-055b | 2 | char0.apMax | max AP (status field 9) | 4 |
| 0x055c-055d | 2 | char0.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x055e-055f | 2 | char0.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x0560-0561 | 2 | char0.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x0562-0563 | 2 | char0.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0564-0567 | 4 | char0.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x0568-0569 | 2 | char0.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x056a | 1 | char0.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x056b | 1 | char0.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x056c | 1 | char1.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x056d | 1 | char1.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x056e | 1 | char1.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x056f | 1 | char1.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x0570 | 1 | char1.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x0571 | 1 | char1.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0572-0573 | 2 | char1.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 5 |
| 0x0574-0575 | 2 | char1.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x0576-0577 | 2 | char1.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 5 |
| 0x0578-0579 | 2 | char1.apMax | max AP (status field 9) | 4 |
| 0x057a-057b | 2 | char1.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x057c-057d | 2 | char1.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x057e-057f | 2 | char1.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x0580-0581 | 2 | char1.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0582-0585 | 4 | char1.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x0586-0587 | 2 | char1.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x0588 | 1 | char1.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x0589 | 1 | char1.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x058a | 1 | char2.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x058b | 1 | char2.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x058c | 1 | char2.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x058d | 1 | char2.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x058e | 1 | char2.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x058f | 1 | char2.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0590-0591 | 2 | char2.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x0592-0593 | 2 | char2.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x0594-0595 | 2 | char2.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x0596-0597 | 2 | char2.apMax | max AP (status field 9) | 4 |
| 0x0598-0599 | 2 | char2.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x059a-059b | 2 | char2.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x059c-059d | 2 | char2.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x059e-059f | 2 | char2.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x05a0-05a3 | 4 | char2.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x05a4-05a5 | 2 | char2.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x05a6 | 1 | char2.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x05a7 | 1 | char2.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x05a8 | 1 | char3.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x05a9 | 1 | char3.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x05aa | 1 | char3.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x05ab | 1 | char3.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x05ac | 1 | char3.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x05ad | 1 | char3.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x05ae-05af | 2 | char3.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x05b0-05b1 | 2 | char3.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x05b2-05b3 | 2 | char3.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x05b4-05b5 | 2 | char3.apMax | max AP (status field 9) | 4 |
| 0x05b6-05b7 | 2 | char3.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x05b8-05b9 | 2 | char3.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x05ba-05bb | 2 | char3.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x05bc-05bd | 2 | char3.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x05be-05c1 | 4 | char3.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x05c2-05c3 | 2 | char3.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x05c4 | 1 | char3.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x05c5 | 1 | char3.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x05c6 | 1 | char4.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x05c7 | 1 | char4.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x05c8 | 1 | char4.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x05c9 | 1 | char4.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x05ca | 1 | char4.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x05cb | 1 | char4.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x05cc-05cd | 2 | char4.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x05ce-05cf | 2 | char4.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x05d0-05d1 | 2 | char4.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x05d2-05d3 | 2 | char4.apMax | max AP (status field 9) | 4 |
| 0x05d4-05d5 | 2 | char4.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x05d6-05d7 | 2 | char4.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x05d8-05d9 | 2 | char4.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x05da-05db | 2 | char4.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x05dc-05df | 4 | char4.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x05e0-05e1 | 2 | char4.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x05e2 | 1 | char4.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x05e3 | 1 | char4.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x05e4 | 1 | char5.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x05e5 | 1 | char5.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x05e6 | 1 | char5.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x05e7 | 1 | char5.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x05e8 | 1 | char5.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x05e9 | 1 | char5.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x05ea-05eb | 2 | char5.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x05ec-05ed | 2 | char5.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x05ee-05ef | 2 | char5.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x05f0-05f1 | 2 | char5.apMax | max AP (status field 9) | 4 |
| 0x05f2-05f3 | 2 | char5.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x05f4-05f5 | 2 | char5.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x05f6-05f7 | 2 | char5.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x05f8-05f9 | 2 | char5.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x05fa-05fd | 4 | char5.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x05fe-05ff | 2 | char5.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x0600 | 1 | char5.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x0601 | 1 | char5.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x0602 | 1 | char6.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x0603 | 1 | char6.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x0604 | 1 | char6.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x0605 | 1 | char6.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x0606 | 1 | char6.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x0607 | 1 | char6.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0608-0609 | 2 | char6.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x060a-060b | 2 | char6.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x060c-060d | 2 | char6.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x060e-060f | 2 | char6.apMax | max AP (status field 9) | 4 |
| 0x0610-0611 | 2 | char6.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x0612-0613 | 2 | char6.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x0614-0615 | 2 | char6.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x0616-0617 | 2 | char6.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0618-061b | 4 | char6.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x061c-061d | 2 | char6.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x061e | 1 | char6.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x061f | 1 | char6.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x0620 | 1 | char7.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x0621 | 1 | char7.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x0622 | 1 | char7.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x0623 | 1 | char7.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x0624 | 1 | char7.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x0625 | 1 | char7.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0626-0627 | 2 | char7.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x0628-0629 | 2 | char7.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x062a-062b | 2 | char7.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x062c-062d | 2 | char7.apMax | max AP (status field 9) | 4 |
| 0x062e-062f | 2 | char7.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x0630-0631 | 2 | char7.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x0632-0633 | 2 | char7.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x0634-0635 | 2 | char7.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0636-0639 | 4 | char7.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x063a-063b | 2 | char7.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x063c | 1 | char7.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x063d | 1 | char7.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x063e | 1 | char8.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x063f | 1 | char8.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x0640 | 1 | char8.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x0641 | 1 | char8.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x0642 | 1 | char8.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x0643 | 1 | char8.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0644-0645 | 2 | char8.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x0646-0647 | 2 | char8.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x0648-0649 | 2 | char8.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x064a-064b | 2 | char8.apMax | max AP (status field 9) | 4 |
| 0x064c-064d | 2 | char8.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x064e-064f | 2 | char8.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x0650-0651 | 2 | char8.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x0652-0653 | 2 | char8.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0654-0657 | 4 | char8.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x0658-0659 | 2 | char8.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x065a | 1 | char8.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x065b | 1 | char8.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x065c | 1 | char9.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x065d | 1 | char9.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x065e | 1 | char9.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x065f | 1 | char9.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x0660 | 1 | char9.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x0661 | 1 | char9.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0662-0663 | 2 | char9.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x0664-0665 | 2 | char9.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x0666-0667 | 2 | char9.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x0668-0669 | 2 | char9.apMax | max AP (status field 9) | 4 |
| 0x066a-066b | 2 | char9.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x066c-066d | 2 | char9.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x066e-066f | 2 | char9.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x0670-0671 | 2 | char9.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0672-0675 | 4 | char9.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x0676-0677 | 2 | char9.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x0678 | 1 | char9.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x0679 | 1 | char9.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x067a | 1 | char10.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x067b | 1 | char10.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x067c | 1 | char10.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x067d | 1 | char10.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x067e | 1 | char10.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x067f | 1 | char10.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x0680-0681 | 2 | char10.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x0682-0683 | 2 | char10.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x0684-0685 | 2 | char10.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x0686-0687 | 2 | char10.apMax | max AP (status field 9) | 4 |
| 0x0688-0689 | 2 | char10.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x068a-068b | 2 | char10.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x068c-068d | 2 | char10.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x068e-068f | 2 | char10.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x0690-0693 | 4 | char10.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x0694-0695 | 2 | char10.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x0696 | 1 | char10.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x0697 | 1 | char10.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x0698 | 1 | char11.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x0699 | 1 | char11.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x069a | 1 | char11.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x069b | 1 | char11.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x069c | 1 | char11.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x069d | 1 | char11.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x069e-069f | 2 | char11.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x06a0-06a1 | 2 | char11.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x06a2-06a3 | 2 | char11.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x06a4-06a5 | 2 | char11.apMax | max AP (status field 9) | 4 |
| 0x06a6-06a7 | 2 | char11.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x06a8-06a9 | 2 | char11.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x06aa-06ab | 2 | char11.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x06ac-06ad | 2 | char11.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x06ae-06b1 | 4 | char11.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 7 |
| 0x06b2-06b3 | 2 | char11.exp | experience (c000:721b: next-level need minus +1a) | 4 |
| 0x06b4 | 1 | char11.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x06b5 | 1 | char11.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x06b6 | 1 | char12.level | LV, 1-99 (status screen c000:7132 prints +00; c000:720f caps at 0x63) | 4 |
| 0x06b7 | 1 | char12.r01 | copied by d000:1d44 from the template (kept in [bp-3]); meaning not decoded | 2 |
| 0x06b8 | 1 | char12.r02 | template byte (d000:1d44); not decoded | 4 |
| 0x06b9 | 1 | char12.r03 | template byte (d000:1d44); not decoded | 1 |
| 0x06ba | 1 | char12.growth | experience curve id: c000:7208 passes +04 with the level to d000:1fa8 (exp needed for next level) | 4 |
| 0x06bb | 1 | char12.r05 | template byte (d000:1d44); not decoded | 1 |
| 0x06bc-06bd | 2 | char12.hp | HP (status screen field 3; template FFFF -> computed by d000:1f48) | 4 |
| 0x06be-06bf | 2 | char12.hpMax | max HP (status field 5; written with hp) | 4 |
| 0x06c0-06c1 | 2 | char12.ap | AP (status field 7; template FFFF -> computed by d000:1f7c) | 4 |
| 0x06c2-06c3 | 2 | char12.apMax | max AP (status field 9) | 4 |
| 0x06c4-06c5 | 2 | char12.power | Power (c000:7014 level-up add; c000:7239 compare) | 4 |
| 0x06c6-06c7 | 2 | char12.speed | Speed (c000:701a; c000:7241) | 4 |
| 0x06c8-06c9 | 2 | char12.skill | Skill (c000:7020; c000:7249) | 4 |
| 0x06ca-06cb | 2 | char12.luck | Luck (c000:7026; c000:7251) | 4 |
| 0x06cc-06cf | 4 | char12.r16 | four template bytes (d000:1d44 movsb x4); not decoded | 8 |
| 0x06d0-06d1 | 2 | char12.exp | experience (c000:721b: next-level need minus +1a) | 5 |
| 0x06d2 | 1 | char12.face | portrait/sprite id passed to d000:161c by the status screen (c000:7145) | 4 |
| 0x06d3 | 1 | char12.title | index into the text table 7000:a600 shown on the status screen (c000:717f) | 1 |
| 0x06d4-06e0 | 13 | binder0.designated | designated pocket, one bit per card 000-100 (d000:1e9a; COND kind 12) | 7 |
| 0x06e1-070d | 45 | binder0.free | free pocket: 45 card ids (card id = card table index + 1; 2026-10-07 save holds spell ids 0x97.. = No.1001..) | 5 |
| 0x070e-071a | 13 | binder1.designated | designated pocket, one bit per card 000-100 (d000:1e9a; COND kind 12) | 4 |
| 0x071b-0747 | 45 | binder1.free | free pocket: 45 card ids (card id = card table index + 1; 2026-10-07 save holds spell ids 0x97.. = No.1001..) | 4 |
| 0x0748-0754 | 13 | binder2.designated | designated pocket, one bit per card 000-100 (d000:1e9a; COND kind 12) | 4 |
| 0x0755-0781 | 45 | binder2.free | free pocket: 45 card ids (card id = card table index + 1; 2026-10-07 save holds spell ids 0x97.. = No.1001..) | 4 |
| 0x0782-078e | 13 | binder3.designated | designated pocket, one bit per card 000-100 (d000:1e9a; COND kind 12) | 4 |
| 0x078f-07bb | 45 | binder3.free | free pocket: 45 card ids (card id = card table index + 1; 2026-10-07 save holds spell ids 0x97.. = No.1001..) | 5 |
| 0x07bc-07c8 | 13 | binder4.designated | designated pocket, one bit per card 000-100 (d000:1e9a; COND kind 12) | 4 |
| 0x07c9-07f5 | 45 | binder4.free | free pocket: 45 card ids (card id = card table index + 1; 2026-10-07 save holds spell ids 0x97.. = No.1001..) | 5 |
| 0x07f6-0802 | 13 | binder5.designated | designated pocket, one bit per card 000-100 (d000:1e9a; COND kind 12) | 3 |
| 0x0803-082f | 45 | binder5.free | free pocket: 45 card ids (card id = card table index + 1; 2026-10-07 save holds spell ids 0x97.. = No.1001..) | 3 |
| 0x0830-0861 | 50 | locationState | 50-byte table taken as a DS pointer by c000:12ce and c000:1790 (location handlers); per-location state | 14 |

## Game code that changes saved values (135)

| Address | Name | Updates |
|---|---|---|
| - | write_money_etc *(guessed)* | -, char12.exp, char12.r16, money, scratch_2a6a |
| b000:0000 | battle_engine | scratch_2a6a |
| b000:01d9 | battle_sort_turn_order | -, scratch_2a6a, scratch_2a6c |
| b000:1ddb | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| b000:2177 | battle_action_03 | scratch_2a6a |
| b000:36f8 | battle_cmd_money | money |
| b000:5093 | battle_set_rec_0a | - |
| b000:5348 | battle_check_end | scratch_2a6a, scratch_2a6c |
| b000:5447 | battle_rec_calc | scratch_2a6a |
| b000:5518 | battle_slot_pick_0 | scratch_2a6a, scratch_2a6c |
| b000:559d | battle_slot_pick_1 | scratch_2a6a, scratch_2a6c |
| b000:5622 | write_scratch_2a6a_etc *(guessed)* | -, scratch_2a6a, scratch_2a6c |
| b000:56ab | add_sub_scratch_2a6a_etc *(guessed)* | -, scratch_2a6a, scratch_2a6c |
| b000:5e4e | battle_map_mask_calc_0 | scratch_2a6a |
| b000:5ebc | battle_enemy_commit | scratch_2a6a, scratch_2a6c |
| b000:5f92 | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| b000:6415 | battle_hp_update_0 | -, scratch_2a6a, scratch_2a6c |
| b000:64ae | battle_hp_update_1 | -, scratch_2a6c |
| b000:6546 | battle_rec_0a_update_0 | -, scratch_2a6a, scratch_2a6c |
| b000:661d | battle_rec_0a_update_1 | -, scratch_2a6a, scratch_2a6c |
| b000:66ec | update_scratch_2a6a_etc *(guessed)* | -, scratch_2a6a, scratch_2a6c |
| b000:67df | update_scratch_2a6c *(guessed)* | -, scratch_2a6c |
| b000:68b9 | update_scratch_2a6c *(guessed)* | -, scratch_2a6c |
| b000:69ac | update_scratch_2a6a_etc *(guessed)* | -, scratch_2a6a, scratch_2a6c |
| c000:0000 | sys_main_loop | -, facing, facing_work, fieldFlags_work, fieldMode, flags, locationState, playerX, playerY, txt_window_state |
| c000:0752 | map_actors_update | -, facing_work |
| c000:092c | map_player_update | playerX_work, playerY_work |
| c000:0f88 | sys_calendar_show | txt_window_state |
| c000:12ce | map_field_load | -, areaEntry, facing_work, fieldFlags_work, flags, locationState, playerX_work, playerY_work |
| c000:149c | evt_op_battle | -, char0.ap, char0.hp, char1.ap, char1.hp, menuOpen, txt_window_state |
| c000:180e | evt_run_field | txt_window_state |
| c000:1a12 | evt_op_input | txt_window_state |
| c000:1a50 | evt_op_screen | txt_window_state |
| c000:1aa0 | evt_op_screen7 | txt_window_state |
| c000:1b08 | evt_run_location | txt_window_state |
| c000:1b4c | evt_run_setup | txt_window_state |
| c000:1bc2 | evt_run_restore | txt_window_state |
| c000:1d70 | travel_set_location | facing, location, unused0509 |
| c000:27ac | evt_op_move | facing, location, unused0509 |
| c000:28e0 | evt_op_fx | fieldMode, menuOpen |
| c000:2b82 | txt_window_open | - |
| c000:2d46 | txt_show_desc | -, block_2042(contains txt_branch_depth), txt_desc_buf |
| c000:2d7a | txt_print_event | -, block_2042(contains txt_branch_depth), txt_desc_buf |
| c000:2ee4 | txt_ctl_80 | - |
| c000:2f7c | txt_ctl_81 | - |
| c000:3024 | txt_ctl_82 | - |
| c000:3386 | txt_branch_push | block_2042(contains txt_branch_depth) |
| c000:33b2 | sub_from_block_2042 *(guessed)* | block_2042(contains txt_branch_depth) |
| c000:33e4 | txt_set_cursor | - |
| c000:3414 | txt_ctl_8f | - |
| c000:3452 | txt_ctl_90 | - |
| c000:35ae | txt_ctl_94 | fieldFlags_work |
| c000:3654 | txt_ctl_95 | fieldFlags_work |
| c000:369a | txt_ctl_96 | fieldFlags_work |
| c000:3732 | txt_ctl_97 | fieldFlags_work |
| c000:3aa8 | txt_ctl_a5 | menuOpen |
| c000:3ab2 | txt_ctl_a6 | menuOpen |
| c000:3bc0 | txt_ctl_ad | flags |
| c000:3be0 | txt_ctl_ae | flags |
| c000:3c00 | txt_ctl_af | flags2 |
| c000:3c20 | txt_ctl_c3 | party[3] |
| c000:3d26 | txt_ctl_c4 | party[3] |
| c000:3d9e | txt_ctl_c5 | binder0.designated, binder0.free |
| c000:4020 | txt_ctl_a0 | facing_work |
| c000:44ce | txt_ctl_d1 | money |
| c000:4532 | txt_ctl_d2 | day, month |
| c000:4742 | copy_into_v20d2 *(guessed)* | - |
| c000:4772 | update_txt_desc_buf_etc *(guessed)* | -, block_2042(contains txt_branch_depth), txt_desc_buf |
| c000:4960 | writes_7_vars_fieldMode_etc *(guessed)* | -, areaBank, areaBank_work, fieldMode, flags, menuOpen, txt_window_state |
| c000:4ea0 | load_areaEntry_etc_from_rom *(guessed)* | -, areaBank_work, areaEntry |
| c000:5716 | add_sub_month_etc *(guessed)* | day, month |
| c000:5890 | evt_scene_transition | - |
| c000:5e7d | write_v26f9 *(guessed)* | - |
| c000:65e4 | io_bank_map_switch | binder0.designated |
| c000:6708 | battle_card_load | - |
| c000:6ac4 | txt_show_record | - |
| d000:090e | gfx_spr_set_pos | playerX_work, playerY_work |
| d000:0b34 | gfx_spr_set_target | -, facing_work |
| d000:12b0 | txt_window_load | txt_window_state |
| d000:13b4 | txt_window_show | txt_window_state |
| d000:14ce | txt_window_hide | txt_window_state |
| d000:1586 | menu_choice_load | txt_window_state |
| d000:1cb0 | save_new_game | areaBank, areaEntry, binder0.designated, binder0.free, binder1.designated, binder1.free, binder2.designated, binder2.free, binder3.designated, binder3.free, binder4.designated, binder4.free, binder5.designated, bi |
| d000:1d44 | save_char_init | char0.ap, char0.apMax, char0.exp, char0.face, char0.growth, char0.hp, char0.hpMax, char0.level, char0.luck, char0.power, char0.r01, char0.r02, char0.r03, char0.r05, char0.r16, char0.skill, char0.speed, char0.title, cha |
| d000:1e9a | save_binder_init | binder0.designated, binder0.free, binder1.designated, binder1.free, binder2.designated, binder2.free, binder3.designated, binder3.free, binder4.designated, binder4.free |
| d000:1fdc | save_slot_read | areaBank, areaEntry, binder0.designated, binder0.free, binder1.designated, binder1.free, binder2.designated, binder2.free, binder3.designated, binder3.free, binder4.designated, binder4.free, binder5.designated, bi |
| d000:3e98 | card_record_load | - |
| e000:0435 | sys_intro_scene_4 | scratch_2a6a |
| e000:070a | sys_intro_scene_6 | scratch_2a6a, scratch_2a6c |
| e000:0aa2 | add_to_scratch_2a6a_etc *(guessed)* | scratch_2a6a, scratch_2a6c |
| e000:0b4f | sys_intro_scene_7 | scratch_2a6a |
| e000:109e | sys_intro_scene_9 | scratch_2a6a |
| e000:11ca | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:13cb | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:1455 | sys_intro_scene_10 | scratch_2a6a |
| e000:1581 | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:171f | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:18f1 | write_scratch_2a6a_etc *(guessed)* | scratch_2a6a, scratch_2a6c |
| e000:1a78 | add_to_scratch_2a6a_etc *(guessed)* | scratch_2a6a, scratch_2a6c |
| e000:1ac2 | sys_intro_scene_11 | scratch_2a6a |
| e000:1c00 | sys_scene_scroll_load | scratch_2a6a |
| e000:1e2e | sys_scene_scroll_step | scratch_2a6a |
| e000:1f48 | sys_title_run | scratch_2a6a |
| e000:295b | menu_title_new_game | scratch_2a6a, scratch_2a6c |
| e000:2b8e | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:2be9 | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:2dd4 | evt_input_exec | scratch_2a6a, scratch_2a6c |
| e000:3029 | mini_password_input | -, mini_password_buffer, scratch_2a6a, scratch_2a6c |
| e000:33c9 | load_mini_password_buffer_from_rom *(guessed)* | -, mini_password_buffer |
| e000:36f6 | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:3cf5 | menu_save_select_loop | scratch_2a6a, scratch_2a6c |
| e000:3e12 | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:4e9a | menu_save_commit | scratch_2a6a |
| e000:4f67 | modify_scratch_2a6a_etc *(guessed)* | scratch_2a6a, scratch_2a6c |
| e000:4f92 | evt_screen_exec | money, money_work, shop_money_work |
| e000:5070 | mini_slot_loop | money_work, shop_money_work |
| e000:5f4c | mini_slot_payout | money_work, shop_money_work |
| e000:6936 | menu_shop_buy | money |
| e000:6de5 | menu_shop_sell | money |
| e000:8326 | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:840a | write_scratch_2a6a *(guessed)* | scratch_2a6a |
| e000:868f | sys_party_intro_run | -, scratch_2a6a, scratch_2a6c |
| e000:896c | sys_party_intro_spr_0 | -, scratch_2a6a, scratch_2a6c |
| e000:8a32 | sys_party_intro_spr_1 | -, scratch_2a6a |
| e000:8af8 | sys_party_intro_spr_2 | scratch_2a6a |
| e000:8be2 | sys_party_intro_pal_tick | scratch_2a6a, scratch_2a6c |
| e000:8d09 | sys_party_intro_res_tick_0 | -, scratch_2a6c |
| e000:8d6e | sys_party_intro_res_tick_1 | - |
| e000:8e38 | menu_omake_run | scratch_2a6a, scratch_2a6c |
| e000:8e5b | menu_omake_select | scratch_2a6a, scratch_2a6c |
| e000:8f3a | menu_sound_test | -, scratch_2a6a |
| e000:9135 | menu_omake_setup | scratch_2a6c |
| e000:9378 | add_to_scratch_2a6c *(guessed)* | scratch_2a6c |
| f000:0176 | sys_init_memory | -, areaBank, areaBank_work, areaEntry, binder0.designated, binder0.free, binder1.designated, binder1.free, binder2.designated, binder2.free, binder3.designated, binder3.free, binder4.designated, binder4.free, binde |
| f000:2e08 | res_fill | -, flags, playerX_work, playerY_work |

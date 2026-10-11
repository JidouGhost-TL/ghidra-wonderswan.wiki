# Hanafuda Shiyouyo

**Japanese title:** 花札しようよ（はなふだしようよ）

<a href="images/hanafuda-shiyouyo/title-menus/f000602.png"><img src="images/hanafuda-shiyouyo/title-menus/f000602.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a>

**Hanafuda Shiyouyo** (Japanese: 花札しようよ) is a WonderSwan game. **Release:** Japan: 17 February 2000. It was developed by CyberDreams and published by Kaga Tech. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `1eda3327eb9b5a5844a95ac789f71b669f4cb6a7`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/hanafuda-shiyouyo/opening/f000106.png"><img src="images/hanafuda-shiyouyo/opening/f000106.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/opening/f000240.png"><img src="images/hanafuda-shiyouyo/opening/f000240.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000602.png"><img src="images/hanafuda-shiyouyo/title-menus/f000602.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000782.png"><img src="images/hanafuda-shiyouyo/title-menus/f000782.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000814.png"><img src="images/hanafuda-shiyouyo/title-menus/f000814.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000990.png"><img src="images/hanafuda-shiyouyo/title-menus/f000990.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 41 pictures: [screenshot gallery](Hanafuda-Shiyouyo-Screenshots).

## Save data

**Detailed save map:** [Hanafuda Shiyouyo save map](Hanafuda-Shiyouyo-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/hanafuda-shiyouyo/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/hanafuda-shiyouyo/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/hanafuda-shiyouyo/hanafuda-shiyouyo.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- The game saves by itself during a match: each time a month (round) ends and you press A on the score table to go on, the match is saved.
- There is no save menu. Koi-koi and hana-awase each keep one saved match.
- To continue: on the title screen choose 1人であそぶ, then pick つづきから (it only appears when a saved match exists).
- After the last month of a match no new save is made; leaving a finished match erases its save.

The game's save code uses battery-backed SRAM on the cartridge.

**Checksum:** Each save block is protected by a signature (ALREADYSAVED plus a zero byte at the block start) and a check byte: the low 8 bits of the sum of (byte XOR its index) over the block, stored right after the blocks (koi-koi block at 0x4150 checked at 0x43ea, hana-awase block at 0x4289 checked at 0x43eb). The check routine is at 8000:81ab, called by the writers (8000:81cf/822d) and the title-screen validators (8000:828b/82e0). If either the signature or the check byte mismatches, that block is treated as no save and the title screen offers only a new game.

**What the save holds:** 55 fields are mapped, including work and scratch, koikoi signature, koikoi match length, koikoi moon viewing rule, koikoi dealer draw rule, koikoi character ids, koikoi random seed, koikoi month scores p, koikoi total p, koikoi dealer, koikoi last winner, koikoi month, koikoi year, koikoi end flag and more.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 109 functions identified so far. How much of the game's code that covers is not known yet.
- **ROM:** 1 MiB (8 Mbit); footer declares 4 Mbit, which differs from the file size, Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `1eda3327eb9b5a5844a95ac789f71b669f4cb6a7`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

<details><summary>Text found in the ROM (2 strings: version 2)</summary>

| ROM offset | Text |
|---|---|
| 0xc0000 | CyberDreams,Inc. katsumata 1999.11.15 |
| 0xc0026 | ROM Build Number #004 |

</details>

# Hanafuda Shiyouyo

**Japanese title:** 花札しようよ（はなふだしようよ）

<a href="images/hanafuda-shiyouyo/title-menus/f000602.png"><img src="images/hanafuda-shiyouyo/title-menus/f000602.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a>

**Hanafuda Shiyouyo** (Japanese: 花札しようよ) is a WonderSwan game. **Release:** Japan: 17 February 2000. It was developed by CyberDreams and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `1eda3327eb9b5a5844a95ac789f71b669f4cb6a7`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/hanafuda-shiyouyo/opening/f000106.png"><img src="images/hanafuda-shiyouyo/opening/f000106.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/opening/f000240.png"><img src="images/hanafuda-shiyouyo/opening/f000240.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000602.png"><img src="images/hanafuda-shiyouyo/title-menus/f000602.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000782.png"><img src="images/hanafuda-shiyouyo/title-menus/f000782.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000814.png"><img src="images/hanafuda-shiyouyo/title-menus/f000814.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a> <a href="images/hanafuda-shiyouyo/title-menus/f000990.png"><img src="images/hanafuda-shiyouyo/title-menus/f000990.png" width="224" alt="Hanafuda Shiyouyo screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](Hanafuda-Shiyouyo-Screenshots).

## Save data


**Checksum:** An 8-bit sum of each byte XORed with its index (masked to 8 bits) is taken over the block, covering 0x139 bytes at 0x4150 stored at 0x43ea, and 0x160 bytes at 0x4289 stored at 0x43eb, with code at 8000:81ab and 8000:828b. Verified by recomputing it over real saves made by playing.

**What the save holds:** 35 fields are mapped, including work and scratch, koikoi signature, koikoi match length, koikoi random seed, koikoi month scores p, koikoi total p, koikoi month, koikoi year, hanaawase signature, koikoi checksum, hanaawase checksum, internal eeprom.

**How to save and load:**

- The game saves by itself during a match: each time a month (round) ends and you press A on the score table to go on, the match is saved.
- There is no save menu. Koi-koi and hana-awase each keep one saved match.
- To continue: on the title screen choose 1人であそぶ, then pick つづきから (it only appears when a saved match exists).
- After the last month of a match no new save is made; the saved match may also be erased when you leave a finished match (not checked in play).

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/hanafuda-shiyouyo/hanafuda-shiyouyo.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Hanafuda Shiyouyo save map](Hanafuda-Shiyouyo-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 109 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 1 MB (4 Mbit), Bandai 2001 mapper; SHA-1 `1eda3327eb9b5a5844a95ac789f71b669f4cb6a7`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

<details><summary>Text found in the ROM (2 strings: version 2)</summary>

| ROM offset | Text |
|---|---|
| 0xc0000 | CyberDreams,Inc. katsumata 1999.11.15 |
| 0xc0026 | ROM Build Number #004 |

</details>

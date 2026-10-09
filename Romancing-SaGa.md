# Romancing SaGa

**Japanese title:** ロマンシング サ・ガ（ろまんしんぐ さが）

<a href="images/romancing-saga/title-menus/f000730.png"><img src="images/romancing-saga/title-menus/f000730.png" width="224" alt="Romancing SaGa screenshot"></a>

**Romancing SaGa** (Japanese: ロマンシング サ・ガ) is a WonderSwan Color game. **Release:** Japan: 20 December 2001. It was probably developed by Kan Navi and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `06fcc9aad3ae478db6eed27621af4f56a6488a67`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/romancing-saga/opening/f001188.png"><img src="images/romancing-saga/opening/f001188.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f001728.png"><img src="images/romancing-saga/opening/f001728.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f003472.png"><img src="images/romancing-saga/opening/f003472.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f003652.png"><img src="images/romancing-saga/opening/f003652.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f004602.png"><img src="images/romancing-saga/opening/f004602.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f005322.png"><img src="images/romancing-saga/opening/f005322.png" width="224" alt="Romancing SaGa screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 42 pictures: [screenshot gallery](Romancing-SaGa-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Not a debug feature (false lead)**: A few short byte runs in the cartridge look like source file names (such as "jlh6.h"), which can hint at leftover developer text. They are actually pieces of the game's running code that happen to read as letters; there is nothing behind them to show. (removed; only traces are left)

## Save data

**Detailed save map:** [Romancing SaGa save map](Romancing-SaGa-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/romancing-saga/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/romancing-saga/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/romancing-saga/romancing-saga.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- Save from the field menu: press START, open the command menu, pick Save, choose one of 4 slots and answer Yes.
- Each slot shows the lead character (portrait, name, HP), play time, gold, jewels and the current place; empty slots say no data.
- There is no automatic save.
- To load: at the title screen choose LOAD (only selectable when a save exists), pick a slot and answer Yes.
- If a slot's data is damaged the game quietly empties that slot when it is powered on or the list is opened.


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x40-0xeeb (3,756 bytes) <-> RAM 0xc60e

**Checksum:** Each of the 4 slots is protected by a 16-bit byte sum over its 0xEAC bytes, stored little-endian in the slot table (writer c000:02d2, checker c000:12e7). At power-on (c000:1257) and whenever the save/load list opens (c000:0428), a used slot whose sum mismatches is silently erased (filled with 0xCC, flag cleared); the header itself has no checksum, and a bad header signature reformats the whole save area instead.

**What the save holds:** 65 fields are mapped, including signature, last slot, slot1 checksum, slot1 used, slot2 checksum, slot2 used, slot3 checksum, slot3 used, slot4 checksum, slot4 used, slots, y assign, opt sound, opt b button and more.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x3f40d3 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,094 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `20ac` (held, 2 bytes), `20ae` (held, 2 bytes), `20b0` (just pressed, 2 bytes), `20b2` (auto-repeat, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `06fcc9aad3ae478db6eed27621af4f56a6488a67`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://en.wikipedia.org/wiki/Romancing_SaGa).

<details><summary>Text found in the ROM (4 strings: debug messages 4)</summary>

| ROM offset | Text |
|---|---|
| 0x3ab293 | jlh6.h |
| 0x3ab434 | j0hj.h |
| 0x3aba5f | j0jhhj.h |
| 0x3aba88 | j0jhho.h |

</details>

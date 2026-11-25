# Riviera: The Promised Land

**Japanese title:** Riviera 〜約束の地リヴィエラ〜（りゔぃえら やくそくのちりゔぃえら）

<a href="images/riviera-the-promised-land/title-menus/f000782.png"><img src="images/riviera-the-promised-land/title-menus/f000782.png" width="224" alt="Riviera: The Promised Land screenshot"></a>

**Riviera: The Promised Land** (Japanese: Riviera 〜約束の地リヴィエラ〜) is a WonderSwan Color game. **Release:** Japan: 12 July 2002. It was developed by Sting and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `862e59fc9322b1177cfff86d405f288fa904788c`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/riviera-the-promised-land/opening/f000556.png"><img src="images/riviera-the-promised-land/opening/f000556.png" width="224" alt="Riviera: The Promised Land screenshot"></a> <a href="images/riviera-the-promised-land/opening/f000736.png"><img src="images/riviera-the-promised-land/opening/f000736.png" width="224" alt="Riviera: The Promised Land screenshot"></a> <a href="images/riviera-the-promised-land/opening/f001004.png"><img src="images/riviera-the-promised-land/opening/f001004.png" width="224" alt="Riviera: The Promised Land screenshot"></a> <a href="images/riviera-the-promised-land/opening/f002174.png"><img src="images/riviera-the-promised-land/opening/f002174.png" width="224" alt="Riviera: The Promised Land screenshot"></a> <a href="images/riviera-the-promised-land/opening/f003746.png"><img src="images/riviera-the-promised-land/opening/f003746.png" width="224" alt="Riviera: The Promised Land screenshot"></a> <a href="images/riviera-the-promised-land/opening/f005210.png"><img src="images/riviera-the-promised-land/opening/f005210.png" width="224" alt="Riviera: The Promised Land screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 65 pictures: [screenshot gallery](Riviera-The-Promised-Land-Screenshots).

## Save data

**Detailed save map:** [Riviera: The Promised Land save map](Riviera-The-Promised-Land-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/riviera-the-promised-land/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/riviera-the-promised-land/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` writes a copy with recomputed checksums to a new output file and refuses to overwrite the input. Keep the original: a hand edit fixed this way is untested in the game unless the editing status for this game lists it). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/riviera-the-promised-land/riviera-the-promised-land.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Editing status:** [Swankit](Swankit-Saves) can decode and check this save. Editing it is untested: the game may ignore or reject a changed value, and restoring from a backup has not been checked.

**Swankit CLI**:

```sh
swankit save decode "Riviera_-_Yakusoku_no_Chi_Riviera_Japan_Rev_1" "<save-file>" --json
```

**How to save and load:**

- At chapter breaks the game offers "advance to the next area" or "save".
- Pick save, choose one of the three DATA slots, confirm OK to write it.
- Saving records your clock time, area, turns, score, party and progress.
- On the title screen, Continue opens the DATA list; empty slots show NO DATA.
- Loading restores the game exactly as it was when you saved.

The cartridge header declares battery-backed SRAM on the cartridge (32 KB).

**What the save holds:** 40 fields are mapped, including magic, flags valid, flags last, slot0 data, slot0 checksum, slot1 data, slot1 checksum, slot2 data, slot2 checksum, play time, region3 data, region3 checksum, work mirror, work3 mirror and more.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (screen layout plus the later tile set).
- **Code analysis:** analysis incomplete; only 30 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `02ce` (held, 2 bytes), `02d0` (just pressed, 2 bytes), `02d2` (auto-repeat, 2 bytes), `02d4` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 8 MiB (64 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `862e59fc9322b1177cfff86d405f288fa904788c`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles).

<details><summary>Text found in the ROM (1 strings: title and build text 1)</summary>

| ROM offset | Text |
|---|---|
| 0x7243ec | WANDER SWAN RIVI2002BANDAI/STING |

</details>

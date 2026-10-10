# Moero!! Pro Yakyuu Rookies

**Japanese title:** 燃えろ!!プロ野球 ルーキーズ（もえろ ぷろやきゅう るーきーず）

<a href="images/moero-pro-yakyuu-rookies/title-menus/f000044.png"><img src="images/moero-pro-yakyuu-rookies/title-menus/f000044.png" width="224" alt="Moero!! Pro Yakyuu Rookies screenshot"></a>

**Moero!! Pro Yakyuu Rookies** (Japanese: 燃えろ!!プロ野球 ルーキーズ) is a WonderSwan game. **Release:** Japan: 30 March 2000. It was probably developed by TOSE and published by Jaleco. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `e88e659cc04fc08a04b8c881f62fe086c5cdab06`).

**What's documented here:** cheat code that you can open with a patch from this page; a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/moero-pro-yakyuu-rookies/title-menus/f000044.png"><img src="images/moero-pro-yakyuu-rookies/title-menus/f000044.png" width="224" alt="Moero!! Pro Yakyuu Rookies screenshot"></a> <a href="images/moero-pro-yakyuu-rookies/title-menus/f000152.png"><img src="images/moero-pro-yakyuu-rookies/title-menus/f000152.png" width="224" alt="Moero!! Pro Yakyuu Rookies screenshot"></a> <a href="images/moero-pro-yakyuu-rookies/title-menus/f003070.png"><img src="images/moero-pro-yakyuu-rookies/title-menus/f003070.png" width="224" alt="Moero!! Pro Yakyuu Rookies screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 38 pictures: [screenshot gallery](Moero-Pro-Yakyuu-Rookies-Screenshots).

## Hidden features and debug menus

This one needs a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `eb995e86`, SHA-256 `bdd61edcbde0678ca58caffbba9b001bee52bb2edc398254dbf17e64a8fc8d05`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Cheat code

**Needs a patch:** [download xskip-combo.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/moero-pro-yakyuu-rookies/xskip-combo.ips) (15 bytes) · Partly tested in an emulator.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Save data

**Detailed save map:** [Moero!! Pro Yakyuu Rookies save map](Moero-Pro-Yakyuu-Rookies-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/moero-pro-yakyuu-rookies/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/moero-pro-yakyuu-rookies/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/moero-pro-yakyuu-rookies/moero-pro-yakyuu-rookies.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- Saving is only in the pennant race (single-player season) mode.
- After each season game, the result screen leads to a "data save" screen with three slots.
- Pick a slot and press A; if the slot already holds a season, confirm to overwrite it.
- The slot then shows your team letter and the number of games played (for example "D team, 1 game").
- To load: on the title menu choose Continue, then pick the slot on the "data load" list (empty slots show NO DATA).


**Checksum:** Each of the 3 season slots starts with a 16-bit checksum word equal to the plain byte sum (mod 0x10000) of the 0x281 body bytes that follow it. A slot counts as used only if the recomputed sum matches the stored word and is nonzero; otherwise the slot shows NO DATA and cannot be loaded. Checksum code b000:e1fa (sum), title check c000:7c40, save-screen init 4000:266e, load-screen init 4000:28e6; the loader itself (b000:de6f) does not re-verify.

**What the save holds:** 33 fields are mapped, including live stats, your team, live stats, opponent, slot checksum, games played, wins, season day, same-opponent flag, fielding positions, saved stats, your team, batter: batting average, batter: at-bats, batter: hits, batter: home runs, pitcher: earned run average and more.

## Link play

Two players can play against each other with two consoles and a link cable.
**Tested with two consoles:** linked play works in our own emulator (two emulated consoles connected by an emulated cable, not real hardware).

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/moero-pro-yakyuu-rookies/link-play/consoleA.png"><img src="images/moero-pro-yakyuu-rookies/link-play/consoleA.png" width="224" alt="Console A: versus match introduction"></a><br><sub>Console A: versus match introduction</sub></td><td valign="top"><a href="images/moero-pro-yakyuu-rookies/link-play/consoleA.png"><img src="images/moero-pro-yakyuu-rookies/link-play/consoleA.png" width="224" alt="Console B: the same introduction"></a><br><sub>Console B: the same introduction</sub></td><td valign="top"><a href="images/moero-pro-yakyuu-rookies/link-play/consoleA-2.png"><img src="images/moero-pro-yakyuu-rookies/link-play/consoleA-2.png" width="224" alt="Console A: an at-bat in the linked match"></a><br><sub>Console A: an at-bat in the linked match</sub></td></tr>
<tr><td valign="top"><a href="images/moero-pro-yakyuu-rookies/link-play/consoleA-2.png"><img src="images/moero-pro-yakyuu-rookies/link-play/consoleA-2.png" width="224" alt="Console B: the same pitch"></a><br><sub>Console B: the same pitch</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks START individually; X1, X2, X3, X4, Y1, Y2, Y3, Y4, A, B are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Our emulator stopped early; results after that point are not available. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0e4a70 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 53 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013e` (held, 2 bytes), `0140` (just pressed, 1 byte), `0141` (just pressed, 1 byte), `0142` (held, 1 byte), `0143` (held, 1 byte), `0148` (held, 1 byte), `0149` (held, 1 byte), `0184` (held, 2 bytes), `0186` (held, 1 byte), `0187` (held, 1 byte), `0190` (just pressed, 1 byte), `0191` (just pressed, 1 byte), `019b` (held, 1 byte), `019c` (held, 1 byte), `01b5` (held, 1 byte), `01ba` (held, 1 byte), `01bb` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `e88e659cc04fc08a04b8c881f62fe086c5cdab06`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

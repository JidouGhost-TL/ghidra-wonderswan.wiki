# Hataraku Chocobo

**Japanese title:** はたらくチョコボ（はたらくちょこぼ）

<a href="images/hataraku-chocobo/title-menus/f000120.png"><img src="images/hataraku-chocobo/title-menus/f000120.png" width="224" alt="Hataraku Chocobo screenshot"></a>

**Hataraku Chocobo** (Japanese: はたらくチョコボ) is a WonderSwan Color game. **Release:** Japan: 21 September 2000. It was probably developed by Square and published by Squaresoft. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `9bd63ed48926b27be70333fbe07da2ceed56328a`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/hataraku-chocobo/title-menus/f000120.png"><img src="images/hataraku-chocobo/title-menus/f000120.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f000300.png"><img src="images/hataraku-chocobo/title-menus/f000300.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f000546.png"><img src="images/hataraku-chocobo/title-menus/f000546.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f001266.png"><img src="images/hataraku-chocobo/title-menus/f001266.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f001910.png"><img src="images/hataraku-chocobo/title-menus/f001910.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f002446.png"><img src="images/hataraku-chocobo/title-menus/f002446.png" width="224" alt="Hataraku Chocobo screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 37 pictures: [screenshot gallery](Hataraku-Chocobo-Screenshots).

## Save data

**Detailed save map:** [Hataraku Chocobo save map](Hataraku-Chocobo-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/hataraku-chocobo/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/hataraku-chocobo/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` writes a copy with recomputed checksums to a new output file and refuses to overwrite the input. Keep the original: a hand edit fixed this way is untested in the game unless the editing status for this game lists it). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/hataraku-chocobo/hataraku-chocobo.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Editing status:** [Swankit](Swankit-Saves) can decode and check this save. Editing it is untested: the game may ignore or reject a changed value, and restoring from a backup has not been checked.

**Swankit CLI**:

```sh
swankit save decode "Hataraku_Chocobo_Japan" "<save-file>" --json
```

**How to save and load:**

- The game saves by itself at story and menu transitions; there is no save menu.
- Leaving the ranch screen and reaching the world map both store progress.
- To load, start the game and confirm past the title screen: with a save, the
- campaign resumes on the world map; without one, a newcomer registration
- starts instead. The title screen also offers a data-erase option (with a
- yes/no confirm) that resets the save to its fresh state.

The cartridge header declares battery-backed SRAM on the cartridge (32 KB).

**What the save holds:** 37 fields are mapped, including format mark, zero, const, zero 33a, magic, checksum, slot, live window.

## Link play

Two players can trade or exchange with two consoles and a link cable.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/hataraku-chocobo/link-play/consoleA.png"><img src="images/hataraku-chocobo/link-play/consoleA.png" width="224" alt="Both consoles show the same screen: exchange complete"></a><br><sub>Both consoles show the same screen: exchange complete</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** analysis incomplete; only 1 function identified so far. This may be only the reset entry. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `11a6` (held, 2 bytes), `11a8` (held, 1 byte), `11a9` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `9bd63ed48926b27be70333fbe07da2ceed56328a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

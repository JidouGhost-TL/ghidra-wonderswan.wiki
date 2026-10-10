# Nihon Pro Mahjong Renmei Kounin: Tetsuman

**Japanese title:** 日本プロ麻雀連盟公認 徹萬（にほんぷろまーじゃんれんめいこうにん てつまん）

<a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a>

**Nihon Pro Mahjong Renmei Kounin: Tetsuman** (Japanese: 日本プロ麻雀連盟公認 徹萬) is a WonderSwan game. **Release:** Japan: 15 July 1999. It was developed by Chat Noir and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `4eefc5a51008c2ab33e8d04064ec9bdcbc03d036`).

**What's documented here:** developer leftover that you can open with a patch from this page; a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/opening/f000078.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/opening/f000078.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000294.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000294.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000544.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000544.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000670.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000670.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f001280.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f001280.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 41 pictures: [screenshot gallery](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman-Screenshots).

## Hidden features and debug menus

This one needs a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `44b3e67c`, SHA-256 `ef1261b6ccb253f7e2929a62e64da4c37bc0c0096a8d5d787c715be928744d4d`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Developer leftover

**Needs a patch:** [download tetsuman-force850-pass.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/nihon-pro-mahjong-renmei-kounin-tetsuman/tetsuman-force850-pass.ips) (24 bytes) · Partly tested in an emulator.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Save data

**Detailed save map:** [Nihon Pro Mahjong Renmei Kounin: Tetsuman save map](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/nihon-pro-mahjong-renmei-kounin-tetsuman/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/nihon-pro-mahjong-renmei-kounin-tetsuman/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/nihon-pro-mahjong-renmei-kounin-tetsuman/nihon-pro-mahjong-renmei-kounin-tetsuman.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- The game saves by itself; there is no save command. It saves after name, gender and rules are set, after every settings change, and repeatedly during play (every hand start and logged action).
- The save lives in the cartridge's battery memory as two copies written in turn, so one always survives.
- Switch on to load: with a save you go straight to the main menu with your name and tickets; without one you start at name entry.
- Free-match rule tweaks apply to that match only and are not saved; your saved rules are the ones picked when the player was created.
- データ消去 on the main menu erases the player and starts over at name entry.


**Checksum:** Each 0x1D4-byte record ends with marker 0x5200 plus a checksum word equal to minus the 16-bit sum of all other words, so the whole record adds to 0 mod 0x10000 (writer 4800:1d51, checker 4800:1cbb). At power-on the live copy must also sum to zero and the newest index (1 or 2) must point at a copy carrying the marker, or the game starts a new player instead of loading. Verified by recomputing it over real saves made by playing.

**What the save holds:** 69 fields are mapped, including record copy A, record copy B, newest copy index, working record, player name, player gender, opt bgm, opt alarm, opt tsumo, opt after riichi, opt warning, rule open tanyao, rule noten penalty, tickets and more.

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: 通信対戦.
Menu text: マスター制覇/フリー対戦/通信対戦.
**Tested with two consoles:** linked play works in our own emulator (two emulated consoles connected by an emulated cable, not real hardware).

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/link-play/consoleA.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/link-play/consoleA.png" width="224" alt="Console A: linked mahjong match, own hand"></a><br><sub>Console A: linked mahjong match, own hand</sub></td><td valign="top"><a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/link-play/consoleB.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/link-play/consoleB.png" width="224" alt="Console B: the same match, own hand"></a><br><sub>Console B: the same match, own hand</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (starts playback of a sampled voice clip stored in a ROM bank; stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (9)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_start_banked_voice | 0x0f091e |
| sdk_sound_stop_voice | 0x0f099b |
| ws_eeprom_read_word_internal | 0x0feae2 |
| ws_eeprom_write_word_internal | 0x0feb0f |
| ws_eeprom_write_unlock | 0x0feb51 |
| ws_eeprom_read_word | 0x0febae |
| ws_eeprom_write_word | 0x0fec54 |
| _LDIVU | 0x057c4a |
| _LMUL | 0x057be4 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 418 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `041e` (held, 1 byte), `041f` (held, 1 byte), `0ef8` (held, 1 byte), `0ef9` (held, 1 byte), `0efc` (held, 1 byte), `0efd` (held, 1 byte), `0f00` (held, 1 byte), `0f01` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `4eefc5a51008c2ab33e8d04064ec9bdcbc03d036`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧).

<details><summary>Text found in the ROM (1 strings: copyright notices 1)</summary>

| ROM offset | Text |
|---|---|
| 0x5871c | Copyright (c) 1995 Chatnoir, Inc. |

</details>

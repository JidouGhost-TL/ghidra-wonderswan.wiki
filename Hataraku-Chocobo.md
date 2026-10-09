# Hataraku Chocobo

**Japanese title:** はたらくチョコボ（はたらくちょこぼ）

<a href="images/hataraku-chocobo/title-menus/f000120.png"><img src="images/hataraku-chocobo/title-menus/f000120.png" width="224" alt="Hataraku Chocobo screenshot"></a>

**Hataraku Chocobo** (Japanese: はたらくチョコボ) is a WonderSwan Color game. **Release:** Japan: 21 September 2000. It was probably developed by Square and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `9bd63ed48926b27be70333fbe07da2ceed56328a`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/hataraku-chocobo/title-menus/f000120.png"><img src="images/hataraku-chocobo/title-menus/f000120.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f000300.png"><img src="images/hataraku-chocobo/title-menus/f000300.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f000546.png"><img src="images/hataraku-chocobo/title-menus/f000546.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f001266.png"><img src="images/hataraku-chocobo/title-menus/f001266.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f001910.png"><img src="images/hataraku-chocobo/title-menus/f001910.png" width="224" alt="Hataraku Chocobo screenshot"></a> <a href="images/hataraku-chocobo/title-menus/f002446.png"><img src="images/hataraku-chocobo/title-menus/f002446.png" width="224" alt="Hataraku Chocobo screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Hataraku-Chocobo-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `11a6` (held, 2 bytes), `11a8` (held, 1 byte), `11a9` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `9bd63ed48926b27be70333fbe07da2ceed56328a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

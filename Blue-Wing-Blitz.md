# Blue Wing Blitz

**Japanese title:** ブルーウィングブリッツ（ぶるーうぃんぐぶりっつ）

<a href="images/blue-wing-blitz/title-menus/f000238.png"><img src="images/blue-wing-blitz/title-menus/f000238.png" width="224" alt="Blue Wing Blitz screenshot"></a>

**Blue Wing Blitz** (Japanese: ブルーウィングブリッツ) is a WonderSwan Color game. **Release:** Japan: 5 July 2001. It was developed by Square and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `02103fc5fc97c3a38834ced32a3cfe6523832535`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/blue-wing-blitz/opening/f000182.png"><img src="images/blue-wing-blitz/opening/f000182.png" width="224" alt="Blue Wing Blitz screenshot"></a> <a href="images/blue-wing-blitz/title-menus/f000238.png"><img src="images/blue-wing-blitz/title-menus/f000238.png" width="224" alt="Blue Wing Blitz screenshot"></a> <a href="images/blue-wing-blitz/title-menus/f000412.png"><img src="images/blue-wing-blitz/title-menus/f000412.png" width="224" alt="Blue Wing Blitz screenshot"></a> <a href="images/blue-wing-blitz/title-menus/f000744.png"><img src="images/blue-wing-blitz/title-menus/f000744.png" width="224" alt="Blue Wing Blitz screenshot"></a> <a href="images/blue-wing-blitz/title-menus/f000998.png"><img src="images/blue-wing-blitz/title-menus/f000998.png" width="224" alt="Blue Wing Blitz screenshot"></a> <a href="images/blue-wing-blitz/title-menus/f001076.png"><img src="images/blue-wing-blitz/title-menus/f001076.png" width="224" alt="Blue Wing Blitz screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Blue-Wing-Blitz-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 388 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `2500` (held, 2 bytes), `2502` (held, 1 byte), `2503` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `02103fc5fc97c3a38834ced32a3cfe6523832535`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wsc/581503-blue-wing-blitz/data).

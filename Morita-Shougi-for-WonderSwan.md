# Morita Shougi for WonderSwan

**Japanese title:** 森田将棋 for ワンダースワン（もりたしょうぎ ふぉー わんだーすわん）

<a href="images/morita-shougi-for-wonderswan/opening/f000088.png"><img src="images/morita-shougi-for-wonderswan/opening/f000088.png" width="224" alt="Morita Shougi for WonderSwan screenshot"></a>

**Morita Shougi for WonderSwan** (Japanese: 森田将棋 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 22 December 1999. It was probably developed and published by Yuki Enterprise. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `3ce41c90cfc1d53a89ade2c88e0b16cdc92c0268`).

**What's documented here:** partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/morita-shougi-for-wonderswan/opening/f000088.png"><img src="images/morita-shougi-for-wonderswan/opening/f000088.png" width="224" alt="Morita Shougi for WonderSwan screenshot"></a> <a href="images/morita-shougi-for-wonderswan/title-menus/f001564.png"><img src="images/morita-shougi-for-wonderswan/title-menus/f001564.png" width="224" alt="Morita Shougi for WonderSwan screenshot"></a> <a href="images/morita-shougi-for-wonderswan/title-menus/f001672.png"><img src="images/morita-shougi-for-wonderswan/title-menus/f001672.png" width="224" alt="Morita Shougi for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 7 pictures: [screenshot gallery](Morita-Shougi-for-WonderSwan-Screenshots).

## Save data

**Detailed save map:** [Morita Shougi for WonderSwan save map](Morita-Shougi-for-WonderSwan-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed SRAM on the cartridge.

No checksum over the save blocks was found.

**What the save holds:** 13 fields are mapped; their meanings are not named yet.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 164 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0102` (other, 2 bytes), `0104` (other, 1 byte), `0106` (other, 2 bytes), `0108` (other, 1 byte), `010e` (other, 2 bytes), `0110` (other, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 1 MiB (8 Mbit); footer declares 4 Mbit, which differs from the file size, Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `3ce41c90cfc1d53a89ade2c88e0b16cdc92c0268`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

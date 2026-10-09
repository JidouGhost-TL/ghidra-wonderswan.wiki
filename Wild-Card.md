# Wild Card

**Japanese title:** ワイルドカード（わいるどかーど）

<a href="images/wild-card/title-menus/f000720.png"><img src="images/wild-card/title-menus/f000720.png" width="224" alt="Wild Card screenshot"></a>

**Wild Card** (Japanese: ワイルドカード) is a WonderSwan Color game. **Release:** Japan: 29 March 2001. It was probably developed by Square and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `ea878a485a20abd5251065fd66e82d9d8b8a669d`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/wild-card/opening/f000104.png"><img src="images/wild-card/opening/f000104.png" width="224" alt="Wild Card screenshot"></a> <a href="images/wild-card/opening/f000222.png"><img src="images/wild-card/opening/f000222.png" width="224" alt="Wild Card screenshot"></a> <a href="images/wild-card/opening/f000274.png"><img src="images/wild-card/opening/f000274.png" width="224" alt="Wild Card screenshot"></a> <a href="images/wild-card/title-menus/f000720.png"><img src="images/wild-card/title-menus/f000720.png" width="224" alt="Wild Card screenshot"></a> <a href="images/wild-card/title-menus/f001308.png"><img src="images/wild-card/title-menus/f001308.png" width="224" alt="Wild Card screenshot"></a> <a href="images/wild-card/title-menus/f003422.png"><img src="images/wild-card/title-menus/f003422.png" width="224" alt="Wild Card screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 7 pictures: [screenshot gallery](Wild-Card-Screenshots).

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
| sdk_display_mono_fallback | 0x1fb103 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 301 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0620` (held, 2 bytes), `0622` (held, 1 byte), `0623` (held, 1 byte), `0624` (previous frame, 2 bytes), `0626` (just pressed, 2 bytes), `0628` (just pressed, 2 bytes), `07d8` (held, 1 byte), `07d9` (held, 1 byte), `07da` (held, 1 byte), `07db` (held, 1 byte), `07dc` (held, 1 byte), `07dd` (held, 1 byte), `07de` (held, 1 byte), `07df` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `ea878a485a20abd5251065fd66e82d9d8b8a669d`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

<details><summary>Text found in the ROM (1 strings: version 1)</summary>

| ROM offset | Text |
|---|---|
| 0x1ff225 | WILDCARDDSD0927VWILDCARDSD927Ver |

</details>

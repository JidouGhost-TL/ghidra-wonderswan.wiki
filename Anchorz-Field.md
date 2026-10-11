# Anchorz Field

**Japanese title:** アンカーズ・フィールド（あんかーず ふぃーるど）

<a href="images/anchorz-field/title-menus/f000252.png"><img src="images/anchorz-field/title-menus/f000252.png" width="224" alt="Anchorz Field screenshot"></a>

**Anchorz Field** (Japanese: アンカーズ・フィールド) is a WonderSwan game. **Release:** Japan: 24 June 1999. It was developed and published by Sammy. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `06447c248afce04c4f4a1c3b5f7a4ab6f383c94b`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/anchorz-field/opening/f000072.png"><img src="images/anchorz-field/opening/f000072.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000252.png"><img src="images/anchorz-field/title-menus/f000252.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000392.png"><img src="images/anchorz-field/title-menus/f000392.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000524.png"><img src="images/anchorz-field/title-menus/f000524.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000654.png"><img src="images/anchorz-field/title-menus/f000654.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000784.png"><img src="images/anchorz-field/title-menus/f000784.png" width="224" alt="Anchorz Field screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 21 pictures: [screenshot gallery](Anchorz-Field-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 544 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0122` (previous frame, 2 bytes), `0124` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `06447c248afce04c4f4a1c3b5f7a4ab6f383c94b`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wonderswan/576633-anchorz-field/data).

# Saint Seiya: Ougon Densetsu Hen Perfect Edition

**Japanese title:** 聖闘士星矢 黄金伝説編 Perfect Edition（せいんとせいや おうごんでんせつへん ぱーふぇくと えでぃしょん）

<a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/title-menus/f000856.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/title-menus/f000856.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a>

**Saint Seiya: Ougon Densetsu Hen Perfect Edition** (Japanese: 聖闘士星矢 黄金伝説編 Perfect Edition) is a WonderSwan Color game. **Release:** Japan: 31 July 2003. It was probably developed by TOSE and published by Bandai. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `8542649963efe0976015759382c180b7c056be9a`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f000752.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f000752.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a> <a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f000932.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f000932.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a> <a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f001070.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f001070.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a> <a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f001140.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f001140.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a> <a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f001176.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f001176.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a> <a href="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f006506.png"><img src="images/saint-seiya-ougon-densetsu-hen-perfect-edition/opening/f006506.png" width="224" alt="Saint Seiya: Ougon Densetsu Hen Perfect Edition screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 35 pictures: [screenshot gallery](Saint-Seiya-Ougon-Densetsu-Hen-Perfect-Edition-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X3, A, START individually; X2, X4, Y1, Y2, Y3, Y4, B are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1f5664 |

</details>

- **Code analysis:** work in progress; 128 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `015c` (held, 2 bytes), `015e` (previous frame, 2 bytes), `0160` (just pressed, 2 bytes), `0162` (just released, 2 bytes), `0164` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `8542649963efe0976015759382c180b7c056be9a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://www.wsx.wiki/game/saint-seiya).

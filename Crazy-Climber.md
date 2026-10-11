# Crazy Climber

**Japanese title:** クレイジークライマー（くれいじー くらいまー）

<a href="images/crazy-climber/title-menus/f000560.png"><img src="images/crazy-climber/title-menus/f000560.png" width="224" alt="Crazy Climber screenshot"></a>

**Crazy Climber** (Japanese: クレイジークライマー) is a WonderSwan game. **Release:** Japan: 29 July 1999. It was developed and published by Nichibutsu. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `a88882426bf435416616191902a26b2b066f2491`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/crazy-climber/opening/f000028.png"><img src="images/crazy-climber/opening/f000028.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f000108.png"><img src="images/crazy-climber/opening/f000108.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f000628.png"><img src="images/crazy-climber/opening/f000628.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f000988.png"><img src="images/crazy-climber/opening/f000988.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f001014.png"><img src="images/crazy-climber/opening/f001014.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f001534.png"><img src="images/crazy-climber/opening/f001534.png" width="224" alt="Crazy Climber screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 58 pictures: [screenshot gallery](Crazy-Climber-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks A, B, START individually; X1, X2, X3, X4, Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 56 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0108` (previous frame, 2 bytes), `010a` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit); footer declares 4 Mbit, which differs from the file size, Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `a88882426bf435416616191902a26b2b066f2491`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

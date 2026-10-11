# Final Fantasy II

**Japanese title:** ファイナルファンタジーII（ふぁいなるふぁんたじー つー）

<a href="images/final-fantasy-ii/title-menus/f000474.png"><img src="images/final-fantasy-ii/title-menus/f000474.png" width="224" alt="Final Fantasy II screenshot"></a>

**Final Fantasy II** (Japanese: ファイナルファンタジーII) is a WonderSwan Color game. **Release:** Japan: 2 May 2001 (date not certain). It was probably developed and published by Square. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `959321e3b971516e38a4cbf95b0fc3efc0b0a825`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/final-fantasy-ii/opening/f000998.png"><img src="images/final-fantasy-ii/opening/f000998.png" width="224" alt="Final Fantasy II screenshot"></a> <a href="images/final-fantasy-ii/opening/f001598.png"><img src="images/final-fantasy-ii/opening/f001598.png" width="224" alt="Final Fantasy II screenshot"></a> <a href="images/final-fantasy-ii/opening/f002134.png"><img src="images/final-fantasy-ii/opening/f002134.png" width="224" alt="Final Fantasy II screenshot"></a> <a href="images/final-fantasy-ii/opening/f002802.png"><img src="images/final-fantasy-ii/opening/f002802.png" width="224" alt="Final Fantasy II screenshot"></a> <a href="images/final-fantasy-ii/opening/f002944.png"><img src="images/final-fantasy-ii/opening/f002944.png" width="224" alt="Final Fantasy II screenshot"></a> <a href="images/final-fantasy-ii/opening/f003476.png"><img src="images/final-fantasy-ii/opening/f003476.png" width="224" alt="Final Fantasy II screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 43 pictures: [screenshot gallery](Final-Fantasy-II-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x3f028a |

</details>

- **Code analysis:** work in progress; 317 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `013a` (auto-repeat, 2 bytes), `013e` (held, 2 bytes), `0140` (just pressed, 2 bytes), `01b2` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `959321e3b971516e38a4cbf95b0fc3efc0b0a825`.
- **Sources** for the release date and developer: [1](https://en.bdjogos.com.br/game.php?id=6913) [2](https://www.mobygames.com/game/4572/final-fantasy-ii/) [3](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [4](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [5](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles) [6](https://img1.wsimg.com/blobby/go/90627e89-ffc8-4a43-b7b8-8d0aa14bdb3a/Wonderswan%20Color%20Games%20List%20V1.1.pdf).

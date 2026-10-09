# Gekitou! Crush Gear Turbo: Gear Champion League

**Japanese title:** 激闘!クラッシュギアTURBO ギアチャンピオンリーグ（げきとう くらっしゅぎあ たーぼ ぎあ ちゃんぴおん りーぐ）

<a href="images/gekitou-crush-gear-turbo-gear-champion-league/title-menus/f000680.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/title-menus/f000680.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a>

**Gekitou! Crush Gear Turbo: Gear Champion League** (Japanese: 激闘!クラッシュギアTURBO ギアチャンピオンリーグ) is a WonderSwan Color game. **Release:** Japan: 10 August 2002. It was developed by Bandai and published by Wiz. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `1bc1e831b9e2aefc59f2cac5f19f7d22be574fc1`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f000648.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f000648.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a> <a href="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f001144.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f001144.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a> <a href="images/gekitou-crush-gear-turbo-gear-champion-league/title-menus/f000680.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/title-menus/f000680.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a> <a href="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f001822.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f001822.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a> <a href="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f002560.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f002560.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a> <a href="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f002760.png"><img src="images/gekitou-crush-gear-turbo-gear-champion-league/opening/f002760.png" width="224" alt="Gekitou! Crush Gear Turbo: Gear Champion League screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 23 pictures: [screenshot gallery](Gekitou-Crush-Gear-Turbo-Gear-Champion-League-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (screen layout plus the later tile set).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x390357 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 567 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `cc38` (held, 2 bytes), `cc3a` (just pressed, 2 bytes), `cc3c` (auto-repeat, 2 bytes); bit values (hex): 10=Y1, 20=Y2, 40=Y3, 80=Y4, 100=X1, 200=X2, 400=X3, 800=X4, 2000=START, 4000=A, 8000=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `1bc1e831b9e2aefc59f2cac5f19f7d22be574fc1`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://www.sockscap64.com/games/platform/wonderswan-color/page/10/) [4](https://www.computinghistory.org.uk/cgi/archive.pl?type=Games&platform=&author=&publisher=Bandai&order=Publisher) [5](https://www.gamesdatabase.org/game/bandai-wonderswan-color/gekitou-crash-gear-turbo-gear-champion-league).

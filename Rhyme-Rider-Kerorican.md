# Rhyme Rider Kerorican

**Japanese title:** ライムライダー・ケロリカン（らいむらいだー けろりかん）

<a href="images/rhyme-rider-kerorican/title-menus/f001040.png"><img src="images/rhyme-rider-kerorican/title-menus/f001040.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a>

**Rhyme Rider Kerorican** (Japanese: ライムライダー・ケロリカン) is a WonderSwan Color game. **Release:** Japan: 9 December 2000. It was developed by NanaOn-Sha and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `5973306a864c3804ee10b209e45067807d39a4de`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/rhyme-rider-kerorican/opening/f001060.png"><img src="images/rhyme-rider-kerorican/opening/f001060.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a> <a href="images/rhyme-rider-kerorican/opening/f001590.png"><img src="images/rhyme-rider-kerorican/opening/f001590.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a> <a href="images/rhyme-rider-kerorican/opening/f002670.png"><img src="images/rhyme-rider-kerorican/opening/f002670.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a> <a href="images/rhyme-rider-kerorican/opening/f003030.png"><img src="images/rhyme-rider-kerorican/opening/f003030.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a> <a href="images/rhyme-rider-kerorican/opening/f003750.png"><img src="images/rhyme-rider-kerorican/opening/f003750.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a> <a href="images/rhyme-rider-kerorican/opening/f004290.png"><img src="images/rhyme-rider-kerorican/opening/f004290.png" width="224" alt="Rhyme Rider Kerorican screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 67 pictures: [screenshot gallery](Rhyme-Rider-Kerorican-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x350d8a |

</details>

- **Code analysis:** work in progress; 353 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `1c54` (held, 2 bytes), `1c56` (just pressed, 2 bytes), `1c58` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `5973306a864c3804ee10b209e45067807d39a4de`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles) [4](https://en.wikipedia.org/wiki/Rhyme_Rider_Kerorican).

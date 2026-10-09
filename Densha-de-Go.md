# Densha de Go!

**Japanese title:** 電車でGO!（でんしゃでごー）

<a href="images/densha-de-go/title-menus/f000462.png"><img src="images/densha-de-go/title-menus/f000462.png" width="224" alt="Densha de Go! screenshot"></a>

**Densha de Go!** (Japanese: 電車でGO!) is a WonderSwan game. **Release:** Japan: 4 March 1999. It was developed and published by Taito. The cartridge has no save memory. This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `d3da0ae529c6f78162682141154a95879f288ca7`).

**What's documented here:** cheat code that work on the unmodified game; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/densha-de-go/opening/f000058.png"><img src="images/densha-de-go/opening/f000058.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f000418.png"><img src="images/densha-de-go/opening/f000418.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f003334.png"><img src="images/densha-de-go/opening/f003334.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f007464.png"><img src="images/densha-de-go/opening/f007464.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f007600.png"><img src="images/densha-de-go/opening/f007600.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f007736.png"><img src="images/densha-de-go/opening/f007736.png" width="224" alt="Densha de Go! screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 45 pictures: [screenshot gallery](Densha-de-Go-Screenshots).

## Hidden features and debug menus

These work on the unmodified game. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Cheat code

**Hidden in the unmodified game** (no patch needed) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

### Cheat code (1)

**Hidden in the unmodified game** (no patch needed) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f11fc |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 138 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013a` (held, 2 bytes), `013c` (just pressed, 2 bytes), `013e` (held, 2 bytes), `0223` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `d3da0ae529c6f78162682141154a95879f288ca7`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

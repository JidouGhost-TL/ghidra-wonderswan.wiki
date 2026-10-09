# Makai Toushi SaGa

**Japanese title:** 魔界塔士Sa・Ga（まかいとうし さが）

<a href="images/makai-toushi-saga/title-menus/f000764.png"><img src="images/makai-toushi-saga/title-menus/f000764.png" width="224" alt="Makai Toushi SaGa screenshot"></a>

**Makai Toushi SaGa** (Japanese: 魔界塔士Sa・Ga) is a WonderSwan Color game. **Release:** Japan: 20 March 2002. It was probably developed by Aspect and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `6b7a9b810c932974cbda4de7178cf0ea5a90e628`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/makai-toushi-saga/opening/f000606.png"><img src="images/makai-toushi-saga/opening/f000606.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f001096.png"><img src="images/makai-toushi-saga/opening/f001096.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f001456.png"><img src="images/makai-toushi-saga/opening/f001456.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f002782.png"><img src="images/makai-toushi-saga/opening/f002782.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f003008.png"><img src="images/makai-toushi-saga/opening/f003008.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f004088.png"><img src="images/makai-toushi-saga/opening/f004088.png" width="224" alt="Makai Toushi SaGa screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 21 pictures: [screenshot gallery](Makai-Toushi-SaGa-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3dcca6 |
| sdk_display_mono_fallback | 0x3fc803 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 821 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `c800` (held, 2 bytes), `c802` (previous frame, 2 bytes), `c804` (just pressed, 2 bytes), `c806` (auto-repeat, 2 bytes); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `6b7a9b810c932974cbda4de7178cf0ea5a90e628`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

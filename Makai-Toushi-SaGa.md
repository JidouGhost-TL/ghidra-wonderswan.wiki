# Makai Toushi SaGa

**Japanese title:** 魔界塔士Sa・Ga（まかいとうし さが）

<a href="images/makai-toushi-saga/title-menus/f000764.png"><img src="images/makai-toushi-saga/title-menus/f000764.png" width="224" alt="Makai Toushi SaGa screenshot"></a>

**Makai Toushi SaGa** (Japanese: 魔界塔士Sa・Ga) is a WonderSwan Color game. **Release:** Japan: 20 March 2002. It was probably developed by Aspect and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `6b7a9b810c932974cbda4de7178cf0ea5a90e628`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/makai-toushi-saga/opening/f000606.png"><img src="images/makai-toushi-saga/opening/f000606.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f001096.png"><img src="images/makai-toushi-saga/opening/f001096.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f001456.png"><img src="images/makai-toushi-saga/opening/f001456.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f002782.png"><img src="images/makai-toushi-saga/opening/f002782.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f003008.png"><img src="images/makai-toushi-saga/opening/f003008.png" width="224" alt="Makai Toushi SaGa screenshot"></a> <a href="images/makai-toushi-saga/opening/f004088.png"><img src="images/makai-toushi-saga/opening/f004088.png" width="224" alt="Makai Toushi SaGa screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 21 pictures: [screenshot gallery](Makai-Toushi-SaGa-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x3300-0x3300 (1 bytes) <-> RAM 0xd842

**Checksum:** It is a 16-bit sum over the 0x439-byte file, stored little-endian right after it, plus a marker 1b e4 at file+0x435; written at 4000:6a48 and checked at 4000:69e1. Verified by recomputing it over real saves made by playing.

**What the save holds:** 46 fields are mapped, including work area, last file, files, m1 name, m1 hp, m1 max hp, m1 hearts, m1 items, m, money, max floor, current floor, play time, leader and more.

**How to save and load:**

- Save from the field menu: press START, choose セーブ (the last entry), pick one of 3 files and answer はい to "セーブしますか？".
- Each file shows the lead party member (picture, name, HP, hearts), the tower floor you are on and the highest floor reached, and the play time.
- There is no automatic save of your progress.
- To load: at the title choose つづき, pick a file and confirm; empty files show EMPTY.
- Every file is kept twice; if the first copy is damaged the game uses the second one.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/makai-toushi-saga/makai-toushi-saga.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Makai Toushi SaGa save map](Makai-Toushi-SaGa-Save-map)**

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

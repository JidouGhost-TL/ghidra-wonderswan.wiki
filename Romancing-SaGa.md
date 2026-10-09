# Romancing SaGa

**Japanese title:** ロマンシング サ・ガ（ろまんしんぐ さが）

<a href="images/romancing-saga/title-menus/f000730.png"><img src="images/romancing-saga/title-menus/f000730.png" width="224" alt="Romancing SaGa screenshot"></a>

**Romancing SaGa** (Japanese: ロマンシング サ・ガ) is a WonderSwan Color game. **Release:** Japan: 20 December 2001. It was probably developed by Kan Navi and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `06fcc9aad3ae478db6eed27621af4f56a6488a67`).

**What's documented here:** a map of the save data; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/romancing-saga/opening/f001188.png"><img src="images/romancing-saga/opening/f001188.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f001728.png"><img src="images/romancing-saga/opening/f001728.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f003472.png"><img src="images/romancing-saga/opening/f003472.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f003652.png"><img src="images/romancing-saga/opening/f003652.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f004602.png"><img src="images/romancing-saga/opening/f004602.png" width="224" alt="Romancing SaGa screenshot"></a> <a href="images/romancing-saga/opening/f005322.png"><img src="images/romancing-saga/opening/f005322.png" width="224" alt="Romancing SaGa screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 24 pictures: [screenshot gallery](Romancing-SaGa-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Not a debug feature (false lead)**: A few short byte runs in the cartridge look like source file names (such as "jlh6.h"), which can hint at leftover developer text. They are actually pieces of the game's running code that happen to read as letters; there is nothing behind them to show. (removed; only traces are left)

## Save data

The game's save code uses battery-backed SRAM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x7c6a-0x7c7d (20 bytes) <-> RAM 0x3aac
- SRAM 0x7c7e-0x7c9d (32 bytes) <-> RAM 0x3a80
- SRAM 0x7c9e-0x7cb1 (20 bytes) <-> RAM 0x3aec
- SRAM 0x7cb2-0x7cd1 (32 bytes) <-> RAM 0x3ac0

No checksum over the save blocks was found.

Save code (segment:offset): writes `8000:02f7`, `8000:29ec`, `8000:2c3e`, `8000:2d4b`, `8000:2e90`, `9000:1dd7`, `e000:7431`, `e000:f02e`; reads `c000:0417`, `c000:1257`, `e000:02bb`, `e000:5cc6`, `e000:5d3f`, `e000:6a3c`, `e000:c388`, `e000:cc28`.

**What the save holds:** 5 fields are mapped, including party_gap3a, dyn_148c, dyn_.

**Detailed map of the saved fields traced so far: [Romancing SaGa save map](Romancing-SaGa-Save-map)**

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
| sdk_display_mono_fallback | 0x3f40d3 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,094 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `20ac` (held, 2 bytes), `20ae` (held, 2 bytes), `20b0` (just pressed, 2 bytes), `20b2` (auto-repeat, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `06fcc9aad3ae478db6eed27621af4f56a6488a67`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://en.wikipedia.org/wiki/Romancing_SaGa).

<details><summary>Text found in the ROM (4 strings: debug messages 4)</summary>

| ROM offset | Text |
|---|---|
| 0x3ab293 | jlh6.h |
| 0x3ab434 | j0hj.h |
| 0x3aba5f | j0jhhj.h |
| 0x3aba88 | j0jhho.h |

</details>

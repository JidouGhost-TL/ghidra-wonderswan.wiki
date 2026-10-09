# Dicing Knight.

**Japanese title:** Dicing Knight.（だいしんぐ ないと） *(from one source; not confirmed by a second)*

<a href="images/dicing-knight/title-menus/f000202.png"><img src="images/dicing-knight/title-menus/f000202.png" width="224" alt="Dicing Knight. screenshot"></a>

**Dicing Knight.** (Japanese: Dicing Knight.) is a WonderSwan Color game. **Release:** Japan: 31 May 2004. It was developed by Platine Dispositif and published by ?. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (256 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `1e4d8e8b3d16083968055cc76b604da91fa0a132`).

**What's documented here:** partial notes on its save data; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/dicing-knight/title-menus/f000202.png"><img src="images/dicing-knight/title-menus/f000202.png" width="224" alt="Dicing Knight. screenshot"></a> <a href="images/dicing-knight/title-menus/f000044.png"><img src="images/dicing-knight/title-menus/f000044.png" width="224" alt="Dicing Knight. screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 4 pictures: [screenshot gallery](Dicing-Knight-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Internal error messages**: Fatal error texts from the small operating system the game runs on, such as "Internal Error: proc_exit() failed" and "*** FLASH WRITE ERROR". They appear only if the game's system breaks internally. (left in the code; no way in without a patch)
- **Save data names (not a feature)**: Not a debug feature: internal names of the save files the game uses for dice and map data during normal saving. (works on the unmodified game)
- **Removed command shell**: A leftover setting name (DISABLE_SHELL_RESUME) hints that the game's operating system once had a developer command shell. No shell text or commands remain in the game. (removed; only traces are left)

## Save data

**Detailed save map:** [Dicing Knight. save map](Dicing-Knight-Save-map): every field, where it sits and what it means.


No checksum over the save blocks was found.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes `fd90:1121`; reads not found.

**What the save holds:** 1 fields are mapped; their meanings are not named yet.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Graphics: WonderWitch (FreyaOS) display setup routine, used by games made with WonderWitch.

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| freya_display_init | 0x1fdeb2 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 155 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0250` (held, 2 bytes), `0252` (other, 2 bytes), `0254` (held|other, 1 byte), `0255` (held|other, 1 byte), `0258` (held, 1 byte); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 2 MB (4 Mbit), Bandai 2003 mapper; SHA-1 `1e4d8e8b3d16083968055cc76b604da91fa0a132`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wsc/920960-dicing-knight-period/data) [4](https://www.mobygames.com/company/10679/platine-dispositif/games/).

<details><summary>Text found in the ROM (12 strings: debug messages 8, library 2, version 2)</summary>

| ROM offset | Text |
|---|---|
| 0x18379a | init.rc:%d: %s |
| 0x18400a | Internal Error: proc_exit() failed |
| 0x18402d | Internal Error: proc_swap() |
| 0x184049 | Internal Error: proc_yield() |
| 0x192630 | VER0416 |
| 0x192e80 | /ram0/dicedata.dat |
| 0x192e9c | /ram0/mapdat%02u.dat |
| 0x192ed6 | GET %s |
| 0x1e1e4a | SoundIL version 0.9 |
| 0x1e2116 | [Original SoundDriver for WonderSwan Version 1.0 Copyright(C) Ikuo Komiyama 1999,2000] |
| 0x1ffe2b | *** FLASH WRITE ERROR |
| 0x1ffe7b | Ver 1.3.1A |

</details>

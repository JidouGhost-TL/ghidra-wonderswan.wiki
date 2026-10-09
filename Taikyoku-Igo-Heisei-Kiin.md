# Taikyoku Igo: Heisei Kiin

**Japanese title:** 対局囲碁 平成棋院（たいきょくいご へいせいきいん）

<a href="images/taikyoku-igo-heisei-kiin/title-menus/f000060.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f000060.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a>

**Taikyoku Igo: Heisei Kiin** (Japanese: 対局囲碁 平成棋院) is a WonderSwan game. **Release:** Japan: 24 February 2000. It was developed by Success and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (128 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `636395a62d16f31cac845fef1927dda3890d3f0c`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/taikyoku-igo-heisei-kiin/title-menus/f000060.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f000060.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a> <a href="images/taikyoku-igo-heisei-kiin/title-menus/f000844.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f000844.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a> <a href="images/taikyoku-igo-heisei-kiin/title-menus/f001094.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f001094.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a> <a href="images/taikyoku-igo-heisei-kiin/title-menus/f001158.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f001158.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a> <a href="images/taikyoku-igo-heisei-kiin/title-menus/f001494.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f001494.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a> <a href="images/taikyoku-igo-heisei-kiin/title-menus/f002170.png"><img src="images/taikyoku-igo-heisei-kiin/title-menus/f002170.png" width="224" alt="Taikyoku Igo: Heisei Kiin screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 7 pictures: [screenshot gallery](Taikyoku-Igo-Heisei-Kiin-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Graphics: SDK display helper (sets a background layer's scroll position and keeps a copy in memory).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (7)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x000cdd |
| sdk_sound_update_channel_mask | 0x000cb1 |
| sdk_sound_start_banked_voice | 0x000f73 |
| sdk_sound_init | 0x000572 |
| sdk_sound_stop_voice | 0x000ff0 |
| sdk_display_set_scroll_shadow | 0x0032d7 |
| _LMUL | 0x00e226 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 488 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `085c` (held, 1 byte), `085d` (held, 1 byte); bit values (hex): 2=START, 4=A, 8=B.
- **ROM:** 512 KB (4 Mbit), Bandai 2001 mapper; SHA-1 `636395a62d16f31cac845fef1927dda3890d3f0c`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

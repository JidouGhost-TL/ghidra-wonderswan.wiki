# Sorobang

**Japanese title:** そろばんぐ（そろばんぐ）

<a href="images/sorobang/title-menus/f000648.png"><img src="images/sorobang/title-menus/f000648.png" width="144" alt="Sorobang screenshot"></a>

**Sorobang** (Japanese: そろばんぐ) is a WonderSwan Color game. **Release:** Japan: 9 December 2000. It was probably developed by Mechanic Arms and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `983582fe8d18839df30b6d29fb75780a9e32f4ec`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sorobang/opening/f000092.png"><img src="images/sorobang/opening/f000092.png" width="144" alt="Sorobang screenshot"></a> <a href="images/sorobang/opening/f000390.png"><img src="images/sorobang/opening/f000390.png" width="144" alt="Sorobang screenshot"></a> <a href="images/sorobang/title-menus/f000648.png"><img src="images/sorobang/title-menus/f000648.png" width="144" alt="Sorobang screenshot"></a> <a href="images/sorobang/title-menus/f000734.png"><img src="images/sorobang/title-menus/f000734.png" width="144" alt="Sorobang screenshot"></a> <a href="images/sorobang/title-menus/f003442.png"><img src="images/sorobang/title-menus/f003442.png" width="144" alt="Sorobang screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 6 pictures: [screenshot gallery](Sorobang-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0673e0 |
| sdk_sound_update_channel_mask | 0x0673b4 |
| sdk_sound_start_banked_voice | 0x067676 |
| sdk_sound_init | 0x066c68 |
| sdk_sound_stop_voice | 0x0676f3 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 300 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0052` (previous frame, 2 bytes), `0060` (held, 2 bytes), `0062` (just pressed, 2 bytes), `0064` (just pressed, 2 bytes), `1025` (previous frame, 1 byte), `1026` (previous frame, 1 byte), `103d` (previous frame, 1 byte), `103e` (previous frame, 1 byte); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `983582fe8d18839df30b6d29fb75780a9e32f4ec`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

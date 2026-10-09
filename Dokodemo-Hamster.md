# Dokodemo Hamster

**Japanese title:** どこでもハムスター（どこでもはむすたー）

<a href="images/dokodemo-hamster/title-menus/f000388.png"><img src="images/dokodemo-hamster/title-menus/f000388.png" width="224" alt="Dokodemo Hamster screenshot"></a>

**Dokodemo Hamster** (Japanese: どこでもハムスター) is a WonderSwan game. **Release:** Japan: 6 January 2000. It was developed by Bec and published by Interbec. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `3d5a1ed77e721908eb1145aaedef17c0ee6355ae`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/dokodemo-hamster/opening/f000752.png"><img src="images/dokodemo-hamster/opening/f000752.png" width="224" alt="Dokodemo Hamster screenshot"></a> <a href="images/dokodemo-hamster/opening/f001406.png"><img src="images/dokodemo-hamster/opening/f001406.png" width="224" alt="Dokodemo Hamster screenshot"></a> <a href="images/dokodemo-hamster/opening/f001436.png"><img src="images/dokodemo-hamster/opening/f001436.png" width="224" alt="Dokodemo Hamster screenshot"></a> <a href="images/dokodemo-hamster/title-menus/f000134.png"><img src="images/dokodemo-hamster/title-menus/f000134.png" width="224" alt="Dokodemo Hamster screenshot"></a> <a href="images/dokodemo-hamster/title-menus/f000388.png"><img src="images/dokodemo-hamster/title-menus/f000388.png" width="224" alt="Dokodemo Hamster screenshot"></a> <a href="images/dokodemo-hamster/title-menus/f000670.png"><img src="images/dokodemo-hamster/title-menus/f000670.png" width="224" alt="Dokodemo Hamster screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Dokodemo-Hamster-Screenshots).

## Save data


No checksum over the save blocks was found.

**What the save holds:** 5 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Dokodemo Hamster save map](Dokodemo-Hamster-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x08c795 |
| sdk_sound_update_channel_mask | 0x08c769 |
| sdk_sound_start_banked_voice | 0x08ca2b |
| sdk_sound_init | 0x08c022 |
| sdk_sound_stop_voice | 0x08caa8 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 202 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `024b` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `3d5a1ed77e721908eb1145aaedef17c0ee6355ae`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://gamefaqs.gamespot.com/games/franchise/3243-dokodemo-hamster).

# XI [sai] Little

**Japanese title:** Xi［sai］Little（さい りとる）

<a href="images/xi-sai-little/title-menus/f000450.png"><img src="images/xi-sai-little/title-menus/f000450.png" width="224" alt="XI [sai] Little screenshot"></a>

**XI [sai] Little** (Japanese: Xi［sai］Little) is a WonderSwan Color game. **Release:** Japan: 20 December 2001. It was probably developed by MBI and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `97c29917a78918a6905fd61a1466971cfd2a33c6`).

**What's documented here:** a map of the save data; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/xi-sai-little/opening/f000050.png"><img src="images/xi-sai-little/opening/f000050.png" width="224" alt="XI [sai] Little screenshot"></a> <a href="images/xi-sai-little/opening/f000292.png"><img src="images/xi-sai-little/opening/f000292.png" width="224" alt="XI [sai] Little screenshot"></a> <a href="images/xi-sai-little/title-menus/f000250.png"><img src="images/xi-sai-little/title-menus/f000250.png" width="224" alt="XI [sai] Little screenshot"></a> <a href="images/xi-sai-little/title-menus/f000450.png"><img src="images/xi-sai-little/title-menus/f000450.png" width="224" alt="XI [sai] Little screenshot"></a> <a href="images/xi-sai-little/title-menus/f000572.png"><img src="images/xi-sai-little/title-menus/f000572.png" width="224" alt="XI [sai] Little screenshot"></a> <a href="images/xi-sai-little/title-menus/f000728.png"><img src="images/xi-sai-little/title-menus/f000728.png" width="224" alt="XI [sai] Little screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](XI-sai-Little-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Sound sample names (not a debug feature)**: The sound data keeps the original names of the recorded sound samples it was built from (some in Japanese, such as "ウッキー1" and "スペシャル2"). They are leftovers in the data, not a sound test or other menu. (removed; only traces are left)

## Save data


No checksum over the save blocks was found.

**What the save holds:** 247 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [XI [sai] Little save map](XI-sai-Little-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1e07dc |
| sdk_sound_update_channel_mask | 0x1e07b0 |
| sdk_sound_start_banked_voice | 0x1e0a72 |
| sdk_sound_init | 0x1e0022 |
| sdk_sound_stop_voice | 0x1e0aef |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 43 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0010` (held, 2 bytes), `0014` (just pressed, 2 bytes), `0018` (held, 2 bytes); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `97c29917a78918a6905fd61a1466971cfd2a33c6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/games/company/7237-bandai) [4](https://www.gamesdatabase.org/game/bandai-wonderswan-color/xi-sai-little) [5](https://www.PriceCharting.com/game/wonderswan-color/xi-sai-little).

<details><summary>Text found in the ROM (4 strings: debug messages 4)</summary>

| ROM offset | Text |
|---|---|
| 0x1066fa | Mixed.wav |
| 0x10a079 | b.wav |
| 0x110e44 | ウッキー1.wav |
| 0x112544 | スペシャル2.wav |

</details>

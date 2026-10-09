# Sotsugyou for WonderSwan

**Japanese title:** 卒業 〜Graduation〜 for ワンダースワン（そつぎょう ぐらじゅえーしょん ふぉー わんだーすわん） *(from one source; not confirmed by a second)*

<a href="images/sotsugyou-for-wonderswan/title-menus/f000694.png"><img src="images/sotsugyou-for-wonderswan/title-menus/f000694.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a>

**Sotsugyou for WonderSwan** (Japanese: 卒業 〜Graduation〜 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 16 December 1999. It was probably developed by Imageworks and published by Bandai Visual. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `e461762566d529d1b103f119da50353902d180d7`).

**What's documented here:** developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sotsugyou-for-wonderswan/opening/f000042.png"><img src="images/sotsugyou-for-wonderswan/opening/f000042.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a> <a href="images/sotsugyou-for-wonderswan/opening/f000192.png"><img src="images/sotsugyou-for-wonderswan/opening/f000192.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a> <a href="images/sotsugyou-for-wonderswan/opening/f022190.png"><img src="images/sotsugyou-for-wonderswan/opening/f022190.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a> <a href="images/sotsugyou-for-wonderswan/title-menus/f000412.png"><img src="images/sotsugyou-for-wonderswan/title-menus/f000412.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a> <a href="images/sotsugyou-for-wonderswan/title-menus/f000526.png"><img src="images/sotsugyou-for-wonderswan/title-menus/f000526.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a> <a href="images/sotsugyou-for-wonderswan/title-menus/f000694.png"><img src="images/sotsugyou-for-wonderswan/title-menus/f000694.png" width="224" alt="Sotsugyou for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 16 pictures: [screenshot gallery](Sotsugyou-for-WonderSwan-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Empty ending slot (not a debug feature)**: The game's file list has a placeholder named "DUMMY.DAT" where the 15th ending file would be, between the files for endings 14 and 16. It looks like an ending removed or never finished in this revision; it has no content and nothing to open. (removed; only traces are left)

## Controls

The game reads X1, X2, X3, X4, Y1, Y2, Y3, Y4.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1f8bc2 |
| sdk_sound_update_channel_mask | 0x1f8906 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 367 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `2b71` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `e461762566d529d1b103f119da50353902d180d7`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://gamefaqs.gamespot.com/pc98/336323-sotsugyou-graduation/boxes) [3](https://gamefaqs.gamespot.com/wonderswan/576572-sotsugyou-graduation-for-wonderswan/data).

<details><summary>Text found in the ROM (1 strings: debug messages 1)</summary>

| ROM offset | Text |
|---|---|
| 0x1a0044 | DUMMY.DAT |

</details>

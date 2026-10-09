# Super Robot Taisen Compact for WonderSwan Color

**Japanese title:** スーパーロボット大戦COMPACT for WonderSwanColor（すーぱーろぼっとたいせん こんぱくと ふぉー わんだーすわんからー）

<a href="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a>

**Super Robot Taisen Compact for WonderSwan Color** (Japanese: スーパーロボット大戦COMPACT for WonderSwanColor) is a WonderSwan Color game. **Release:** Japan: 13 December 2001. It was probably developed by TOSE and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `bf212cecbbc51ee32ee2655a072f55e7bf70b9ec`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a> <a href="images/super-robot-taisen-compact-for-wonderswan-color/opening/f000656.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/opening/f000656.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a> <a href="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000362.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000362.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a> <a href="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000750.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000750.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a> <a href="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000974.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f000974.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a> <a href="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f001126.png"><img src="images/super-robot-taisen-compact-for-wonderswan-color/title-menus/f001126.png" width="224" alt="Super Robot Taisen Compact for WonderSwan Color screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 17 pictures: [screenshot gallery](Super-Robot-Taisen-Compact-for-WonderSwan-Color-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X2, X4, A, B, START individually; X1, X3, Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (early 1999 build) (writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (3)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f1fae |
| sdk_display_mono_fallback | 0x3f0683 |
| ws_eeprom_write_word_internal | 0x3da595 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 121 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013b` (held, 2 bytes), `013d` (just pressed, 2 bytes), `013f` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `bf212cecbbc51ee32ee2655a072f55e7bf70b9ec`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wonderswan/562901-super-robot-taisen-compact/data).

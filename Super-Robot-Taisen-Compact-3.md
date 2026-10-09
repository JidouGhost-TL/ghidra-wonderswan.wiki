# Super Robot Taisen Compact 3

**Japanese title:** スーパーロボット大戦COMPACT3（すーぱーろぼっとたいせん こんぱくと すりー）

<a href="images/super-robot-taisen-compact-3/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-3/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a>

**Super Robot Taisen Compact 3** (Japanese: スーパーロボット大戦COMPACT3) is a WonderSwan Color game. **Release:** Japan: 17 July 2003. It was probably developed and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 6 ([retail ROM](Glossary#retail-rom) SHA-1 `dd6fe0f278cdec2670d3be8552dbb0cf6a3a2841`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/super-robot-taisen-compact-3/opening/f021600.png"><img src="images/super-robot-taisen-compact-3/opening/f021600.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a> <a href="images/super-robot-taisen-compact-3/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-3/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a> <a href="images/super-robot-taisen-compact-3/title-menus/f000362.png"><img src="images/super-robot-taisen-compact-3/title-menus/f000362.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a> <a href="images/super-robot-taisen-compact-3/title-menus/f000772.png"><img src="images/super-robot-taisen-compact-3/title-menus/f000772.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a> <a href="images/super-robot-taisen-compact-3/title-menus/f001088.png"><img src="images/super-robot-taisen-compact-3/title-menus/f001088.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a> <a href="images/super-robot-taisen-compact-3/title-menus/f004714.png"><img src="images/super-robot-taisen-compact-3/title-menus/f004714.png" width="224" alt="Super Robot Taisen Compact 3 screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 6 pictures: [screenshot gallery](Super-Robot-Taisen-Compact-3-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (early 1999 build) (writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (screen layout plus the later tile set).

<details><summary>Library routines found in this ROM (3)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x7f24dc |
| sdk_display_mono_fallback | 0x7f0717 |
| ws_eeprom_write_word_internal | 0x7dc795 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 236 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0117` (held, 2 bytes), `0119` (just pressed, 2 bytes), `011b` (held, 2 bytes), `011d` (held|other, 1 byte), `011e` (held, 1 byte), `011f` (just released, 2 bytes), `0121` (auto-repeat, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 8 MB (64 Mbit), Bandai 2001 mapper; SHA-1 `dd6fe0f278cdec2670d3be8552dbb0cf6a3a2841`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wsc/917599-super-robot-taisen-compact-3).

<details><summary>Text found in the ROM (1 strings: leftovers from the developers' tools 1)</summary>

| ROM offset | Text |
|---|---|
| 0x8237c | Sonic Foundry Sound Forge 5.0 |

</details>

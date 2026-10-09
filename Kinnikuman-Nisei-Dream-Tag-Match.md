# Kinnikuman Nisei: Dream Tag Match

**Japanese title:** キン肉マンII世 ドリームタッグマッチ（きんにくまんにせい どりーむたっぐまっち）

<a href="images/kinnikuman-nisei-dream-tag-match/title-menus/f000420.png"><img src="images/kinnikuman-nisei-dream-tag-match/title-menus/f000420.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a>

**Kinnikuman Nisei: Dream Tag Match** (Japanese: キン肉マンII世 ドリームタッグマッチ) is a WonderSwan Color game. **Release:** Japan: 2 March 2002. It was developed by TOSE and published by Bandai. It saves to [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `81dd3124cce8a1aafd423bfe0814187fb7c646cb`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kinnikuman-nisei-dream-tag-match/opening/f000152.png"><img src="images/kinnikuman-nisei-dream-tag-match/opening/f000152.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a> <a href="images/kinnikuman-nisei-dream-tag-match/opening/f000332.png"><img src="images/kinnikuman-nisei-dream-tag-match/opening/f000332.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a> <a href="images/kinnikuman-nisei-dream-tag-match/opening/f000452.png"><img src="images/kinnikuman-nisei-dream-tag-match/opening/f000452.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a> <a href="images/kinnikuman-nisei-dream-tag-match/title-menus/f000420.png"><img src="images/kinnikuman-nisei-dream-tag-match/title-menus/f000420.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a> <a href="images/kinnikuman-nisei-dream-tag-match/opening/f002350.png"><img src="images/kinnikuman-nisei-dream-tag-match/opening/f002350.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a> <a href="images/kinnikuman-nisei-dream-tag-match/opening/f004900.png"><img src="images/kinnikuman-nisei-dream-tag-match/opening/f004900.png" width="224" alt="Kinnikuman Nisei: Dream Tag Match screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 39 pictures: [screenshot gallery](Kinnikuman-Nisei-Dream-Tag-Match-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (7)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x157f90 |
| sdk_sound_volume_slide | 0x1f3f60 |
| sdk_display_mono_fallback | 0x150054 |
| sdk_display_mono_fallback | 0x1f1f4c |
| ws_eeprom_read_word | 0x1f06bc |
| ws_eeprom_write_word | 0x1f0762 |
| ws_eeprom_write_unlock | 0x1f0660 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 289 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `00c6` (held, 2 bytes), `00c8` (previous frame, 2 bytes), `00ca` (just pressed, 2 bytes), `00cc` (just released, 2 bytes), `00ce` (auto-repeat, 2 bytes), `00de` (held, 2 bytes), `00e0` (previous frame, 2 bytes), `00e2` (just pressed, 2 bytes), `00e4` (just released, 2 bytes), `00e6` (auto-repeat, 2 bytes), `015e` (held, 2 bytes), `0160` (previous frame, 2 bytes), `0162` (just pressed, 2 bytes), `0164` (just released, 2 bytes), `0166` (auto-repeat, 2 bytes), `0402` (held, 1 byte), `0403` (held, 1 byte), `041f` (held, 1 byte), `0420` (held, 1 byte), `06b4` (held|pressed, 1 byte), `06b5` (just pressed, 1 byte), `06ba` (just pressed, 1 byte), `06bb` (just pressed, 1 byte), `06c6` (held|pressed, 1 byte), `06c7` (just pressed, 1 byte), `06cc` (just pressed, 1 byte), `06cd` (just pressed, 1 byte), `0c0c` (just pressed, 1 byte), `0c0d` (just pressed, 1 byte), `0c0e` (auto-repeat, 1 byte), `0c0f` (auto-repeat, 1 byte), `0c16` (just pressed, 1 byte), `0c17` (just pressed, 1 byte), `0c18` (auto-repeat, 1 byte), `0c19` (auto-repeat, 1 byte); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `81dd3124cce8a1aafd423bfe0814187fb7c646cb`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://www.mobygames.com/game/48441/kinnikuman-nisei-dream-tag-match/releases/) [4](https://gamefaqs.gamespot.com/wsc/567263-kinnikuman-nisei-dream-tag-match).

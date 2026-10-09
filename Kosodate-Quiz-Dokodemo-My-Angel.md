# Kosodate Quiz: Dokodemo My Angel

**Japanese title:** 子育てクイズ どこでもマイエンジェル（こそだてくいず どこでもまいえんじぇる）

<a href="images/kosodate-quiz-dokodemo-my-angel/title-menus/f000454.png"><img src="images/kosodate-quiz-dokodemo-my-angel/title-menus/f000454.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a>

**Kosodate Quiz: Dokodemo My Angel** (Japanese: 子育てクイズ どこでもマイエンジェル) is a WonderSwan game. **Release:** Japan: 15 April 1999. It was developed by Namco and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `52b154a3e36d01357649a9f7f614139ce6cc46b8`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kosodate-quiz-dokodemo-my-angel/opening/f000044.png"><img src="images/kosodate-quiz-dokodemo-my-angel/opening/f000044.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a> <a href="images/kosodate-quiz-dokodemo-my-angel/opening/f002462.png"><img src="images/kosodate-quiz-dokodemo-my-angel/opening/f002462.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a> <a href="images/kosodate-quiz-dokodemo-my-angel/opening/f002870.png"><img src="images/kosodate-quiz-dokodemo-my-angel/opening/f002870.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a> <a href="images/kosodate-quiz-dokodemo-my-angel/opening/f003256.png"><img src="images/kosodate-quiz-dokodemo-my-angel/opening/f003256.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a> <a href="images/kosodate-quiz-dokodemo-my-angel/opening/f003334.png"><img src="images/kosodate-quiz-dokodemo-my-angel/opening/f003334.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a> <a href="images/kosodate-quiz-dokodemo-my-angel/opening/f003850.png"><img src="images/kosodate-quiz-dokodemo-my-angel/opening/f003850.png" width="224" alt="Kosodate Quiz: Dokodemo My Angel screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 16 pictures: [screenshot gallery](Kosodate-Quiz-Dokodemo-My-Angel-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks Y1, Y2, A, B individually; X1, X2, X3, X4, Y3, Y4, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (12)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1f100f |
| sdk_sound_update_channel_mask | 0x1f0fe3 |
| sdk_sound_init | 0x1f07d2 |
| sdk_sound_stop_voice | 0x1f1402 |
| ws_eeprom_read_word_internal | 0x1fe5ca |
| ws_eeprom_write_word_internal | 0x1fe5f7 |
| ws_eeprom_write_unlock | 0x1fe639 |
| ws_eeprom_read_word | 0x1fe696 |
| ws_eeprom_write_word | 0x1fe73c |
| sdk_ieep_registry_find | 0x1fe44e |
| sdk_ieep_registry_pick_slot | 0x1fe510 |
| sdk_ieep_registry_update_rank | 0x1fe479 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 117 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0138` (held, 2 bytes), `013a` (just pressed, 2 bytes), `013c` (held, 2 bytes), `04f2` (just pressed, 1 byte), `04f3` (just pressed, 1 byte), `0534` (just pressed, 1 byte), `0535` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `52b154a3e36d01357649a9f7f614139ce6cc46b8`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (1 strings: title and build text 1)</summary>

| ROM offset | Text |
|---|---|
| 0x1fc94d | namco myangel |

</details>

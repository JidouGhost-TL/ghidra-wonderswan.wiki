# Soccer Yarou!: Challenge the World

**Japanese title:** サッカーやろう! 〜Challenge The World〜（さっかーやろう ちゃれんじ ざ わーるど）

<a href="images/soccer-yarou-challenge-the-world/title-menus/f001140.png"><img src="images/soccer-yarou-challenge-the-world/title-menus/f001140.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a>

**Soccer Yarou!: Challenge the World** (Japanese: サッカーやろう! 〜Challenge The World〜) is a WonderSwan game. **Release:** Japan: 12 August 1999. It was probably developed and published by Coconuts Japan. The cartridge has no save memory. This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `435f207cce79ad6ac5b564e8a37e0d4395bd3739`).

**What's documented here:** sound test that work on the unmodified game; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/soccer-yarou-challenge-the-world/opening/f000076.png"><img src="images/soccer-yarou-challenge-the-world/opening/f000076.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a> <a href="images/soccer-yarou-challenge-the-world/opening/f000240.png"><img src="images/soccer-yarou-challenge-the-world/opening/f000240.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a> <a href="images/soccer-yarou-challenge-the-world/title-menus/f000420.png"><img src="images/soccer-yarou-challenge-the-world/title-menus/f000420.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a> <a href="images/soccer-yarou-challenge-the-world/title-menus/f000780.png"><img src="images/soccer-yarou-challenge-the-world/title-menus/f000780.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a> <a href="images/soccer-yarou-challenge-the-world/title-menus/f001140.png"><img src="images/soccer-yarou-challenge-the-world/title-menus/f001140.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a> <a href="images/soccer-yarou-challenge-the-world/title-menus/f001914.png"><img src="images/soccer-yarou-challenge-the-world/title-menus/f001914.png" width="224" alt="Soccer Yarou!: Challenge the World screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 47 pictures: [screenshot gallery](Soccer-Yarou-Challenge-the-World-Screenshots).

## Hidden features and debug menus

These work on the unmodified game. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Sound test

**Hidden in the unmodified game** (no patch needed) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (10)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0e0778 |
| sdk_sound_update_channel_mask | 0x0e074c |
| sdk_sound_start_banked_voice | 0x0e0a0e |
| sdk_sound_init | 0x0e0022 |
| sdk_sound_stop_voice | 0x0e0a8b |
| ws_eeprom_read_word_internal | 0x0e82ea |
| ws_eeprom_write_word_internal | 0x0e8317 |
| ws_eeprom_write_unlock | 0x0e8359 |
| ws_eeprom_read_word | 0x0e83b6 |
| ws_eeprom_write_word | 0x0e845c |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 8 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0602` (held, 2 bytes), `0604` (just pressed, 2 bytes), `0606` (previous frame, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (4 Mbit), Bandai 2001 mapper; SHA-1 `435f207cce79ad6ac5b564e8a37e0d4395bd3739`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (9 strings: staff credits 9)</summary>

| ROM offset | Text |
|---|---|
| 0x9ec41 | !'S STAFF ARE.. DIRECTOR |
| 0x9ee3c | PLANNING |
| 0x9ef1d | GRAPHIC |
| 0x9effd | PROGRAM ATGC SOUND COMPOSE |
| 0x9f1df | SALES |
| 0x9f2db | PUBLICITY |
| 0x9f3be | DESIGN |
| 0x9f49c | PRODUCER |
| 0x9f57b | EXECUTIVE PRODUCER |

</details>

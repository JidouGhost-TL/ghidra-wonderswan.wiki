# Kiss yori...: Seaside Serenade

**Japanese title:** KISSより… 〜Seaside Serenade〜（きすより しーさいど せれなーで）

<a href="images/kiss-yori-seaside-serenade/title-menus/f000666.png"><img src="images/kiss-yori-seaside-serenade/title-menus/f000666.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a>

**Kiss yori...: Seaside Serenade** (Japanese: KISSより… 〜Seaside Serenade〜) is a WonderSwan game. **Release:** Japan: 2 December 1999. It was probably developed and published by KID. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `9ef89b6fe68c5a06d34344e8c783ec24114ad959`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kiss-yori-seaside-serenade/opening/f000032.png"><img src="images/kiss-yori-seaside-serenade/opening/f000032.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a> <a href="images/kiss-yori-seaside-serenade/title-menus/f000302.png"><img src="images/kiss-yori-seaside-serenade/title-menus/f000302.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a> <a href="images/kiss-yori-seaside-serenade/title-menus/f000404.png"><img src="images/kiss-yori-seaside-serenade/title-menus/f000404.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a> <a href="images/kiss-yori-seaside-serenade/title-menus/f000666.png"><img src="images/kiss-yori-seaside-serenade/title-menus/f000666.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a> <a href="images/kiss-yori-seaside-serenade/title-menus/f000924.png"><img src="images/kiss-yori-seaside-serenade/title-menus/f000924.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a> <a href="images/kiss-yori-seaside-serenade/title-menus/f001096.png"><img src="images/kiss-yori-seaside-serenade/title-menus/f001096.png" width="224" alt="Kiss yori...: Seaside Serenade screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 8 pictures: [screenshot gallery](Kiss-yori-Seaside-Serenade-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1fb79d |
| sdk_sound_update_channel_mask | 0x1fb771 |
| sdk_sound_start_banked_voice | 0x1fba33 |
| sdk_sound_init | 0x1fb022 |
| sdk_sound_stop_voice | 0x1fbab0 |
| ws_eeprom_read_word_internal | 0x1ffcc2 |
| ws_eeprom_write_word_internal | 0x1ffcef |
| ws_eeprom_write_unlock | 0x1ffd31 |
| ws_eeprom_read_word | 0x1ffd8e |
| ws_eeprom_write_word | 0x1ffe34 |
| sdk_ieep_registry_find | 0x1ffb46 |
| sdk_ieep_registry_pick_slot | 0x1ffc08 |
| sdk_ieep_registry_update_rank | 0x1ffb71 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 119 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `012a` (just pressed, 2 bytes), `012c` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `9ef89b6fe68c5a06d34344e8c783ec24114ad959`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

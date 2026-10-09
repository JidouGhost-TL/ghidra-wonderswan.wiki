# Tetris

**Japanese title:** テトリス（てとりす）

<a href="images/tetris/title-menus/f000386.png"><img src="images/tetris/title-menus/f000386.png" width="144" alt="Tetris screenshot"></a>

**Tetris** (Japanese: テトリス) is a WonderSwan Color game. **Release:** Japan: 18 April 2002. It was developed by Vanguard Works and published by Vanguard. It saves to [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `1a86403d7896d60fcb7a4c09367f5a976c7ea5a5`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tetris/title-menus/f000386.png"><img src="images/tetris/title-menus/f000386.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/opening/f000566.png"><img src="images/tetris/opening/f000566.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/title-menus/f000028.png"><img src="images/tetris/title-menus/f000028.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/title-menus/f003428.png"><img src="images/tetris/title-menus/f003428.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/title-menus/f003458.png"><img src="images/tetris/title-menus/f003458.png" width="144" alt="Tetris screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 6 pictures: [screenshot gallery](Tetris-Screenshots).

## Save data


No checksum over the save blocks was found.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes not found; reads `4000:7a61`.

**What the save holds:** 6 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Tetris save map](Tetris-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x04b65e |
| sdk_sound_update_channel_mask | 0x04b632 |
| sdk_sound_start_banked_voice | 0x04b8f4 |
| sdk_sound_init | 0x04aee2 |
| sdk_sound_stop_voice | 0x04b971 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 162 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `1a86403d7896d60fcb7a4c09367f5a976c7ea5a5`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://harddrop.com/wiki/Tetris_(Wonderswan_Color)).

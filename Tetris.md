# Tetris

**Japanese title:** テトリス（てとりす）

<a href="images/tetris/title-menus/f000386.png"><img src="images/tetris/title-menus/f000386.png" width="144" alt="Tetris screenshot"></a>

**Tetris** (Japanese: テトリス) is a WonderSwan Color game. **Release:** Japan: 18 April 2002. It was developed by Vanguard Works and published by Vanguard. It saves to [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `1a86403d7896d60fcb7a4c09367f5a976c7ea5a5`).

**What's documented here:** developer leftover that work on the unmodified game; a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tetris/title-menus/f000386.png"><img src="images/tetris/title-menus/f000386.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/opening/f000566.png"><img src="images/tetris/opening/f000566.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/title-menus/f000028.png"><img src="images/tetris/title-menus/f000028.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/title-menus/f003428.png"><img src="images/tetris/title-menus/f003428.png" width="144" alt="Tetris screenshot"></a> <a href="images/tetris/title-menus/f003458.png"><img src="images/tetris/title-menus/f003458.png" width="144" alt="Tetris screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 10 pictures: [screenshot gallery](Tetris-Screenshots).

## Hidden features and debug menus

These work on the unmodified game. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Developer leftover

**Hidden in the unmodified game** (no patch needed) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Save data

**Detailed save map:** [Tetris save map](Tetris-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/tetris/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/tetris/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge EEPROM (128 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/tetris/tetris.eeprom). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- Tetris saves automatically to the cartridge's built-in memory; there is no save menu.
- Options (NEXT PIECE, GHOST PIECE, HOLD, BGM, SE) are saved when you leave the OPTION screen with EXIT.
- The Marathon, 40 lines and 3 minutes rankings (top 3 each) are saved after you enter your initials for a new ranking.
- Everything is loaded automatically when the game is switched on. If the saved data is damaged, the game quietly goes back to the default options and rankings.


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- cartridge EEPROM 0x0-0x71 (114 bytes) <-> RAM 0x054e

**Checksum:** Checksum = XOR (16-bit, little-endian words) of the 57 data words (save bytes 0x00-0x71) and the 8 key words at ROM 5000:0d62, the UTF-16LE text "Vanguard" (net key contribution 0x003c); the result is stored at save bytes 0x74-0x75 (word 0x3a; word 0x39 is skipped by both writer and reader). Computed by 4000:7b0c on save, verified by 4000:7ad7 on load (returns 0 when valid); a mismatch makes the loader 4000:72cb silently install default options and ROM default rankings. Verified by recomputing it over real saves made by playing.

**What the save holds:** 54 fields are mapped, including ghost piece, hold, next piece, option cursor, bgm, se, marathon score, marathon time, marathon lines, 40lines score, 40lines time, 3min score, 3min lines, checksum.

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

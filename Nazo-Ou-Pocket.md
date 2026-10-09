# Nazo-Ou Pocket

**Japanese title:** 謎王pocket（なぞおう ぽけっと）

<a href="images/nazo-ou-pocket/title-menus/f000800.png"><img src="images/nazo-ou-pocket/title-menus/f000800.png" width="224" alt="Nazo-Ou Pocket screenshot"></a>

**Nazo-Ou Pocket** (Japanese: 謎王pocket) is a WonderSwan game. **Release:** Japan: 18 November 1999. It was probably developed by Avit and published by Bandai Visual. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `b358c65bae818c4b3de6bf668d16c311534036c2`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/nazo-ou-pocket/opening/f000086.png"><img src="images/nazo-ou-pocket/opening/f000086.png" width="224" alt="Nazo-Ou Pocket screenshot"></a> <a href="images/nazo-ou-pocket/opening/f000342.png"><img src="images/nazo-ou-pocket/opening/f000342.png" width="224" alt="Nazo-Ou Pocket screenshot"></a> <a href="images/nazo-ou-pocket/opening/f000716.png"><img src="images/nazo-ou-pocket/opening/f000716.png" width="224" alt="Nazo-Ou Pocket screenshot"></a> <a href="images/nazo-ou-pocket/opening/f001958.png"><img src="images/nazo-ou-pocket/opening/f001958.png" width="224" alt="Nazo-Ou Pocket screenshot"></a> <a href="images/nazo-ou-pocket/opening/f002248.png"><img src="images/nazo-ou-pocket/opening/f002248.png" width="224" alt="Nazo-Ou Pocket screenshot"></a> <a href="images/nazo-ou-pocket/opening/f002352.png"><img src="images/nazo-ou-pocket/opening/f002352.png" width="224" alt="Nazo-Ou Pocket screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 19 pictures: [screenshot gallery](Nazo-Ou-Pocket-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f083f |
| sdk_sound_stop_voice | 0x0f0b6d |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 108 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `073e` (held, 2 bytes), `0740` (just pressed, 2 bytes), `0744` (just pressed, 1 byte), `0745` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `b358c65bae818c4b3de6bf668d16c311534036c2`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

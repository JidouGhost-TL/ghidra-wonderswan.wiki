# Gunpey

**Japanese title:** GUNPEY（ぐんぺい）

<a href="images/gunpey/title-menus/f000558.png"><img src="images/gunpey/title-menus/f000558.png" width="224" alt="Gunpey screenshot"></a>

**Gunpey** (Japanese: GUNPEY) is a WonderSwan game. **Release:** Japan: 4 March 1999. It was developed by Koto Laboratory and published by Bandai. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `ee4b777f029bac9561e60c19407d08360e733822`).

**What's documented here:** test mode, sound test that you can open with a patch from this page; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/gunpey/opening/f000282.png"><img src="images/gunpey/opening/f000282.png" width="224" alt="Gunpey screenshot"></a> <a href="images/gunpey/opening/f001498.png"><img src="images/gunpey/opening/f001498.png" width="224" alt="Gunpey screenshot"></a> <a href="images/gunpey/opening/f001626.png"><img src="images/gunpey/opening/f001626.png" width="224" alt="Gunpey screenshot"></a> <a href="images/gunpey/opening/f002646.png"><img src="images/gunpey/opening/f002646.png" width="224" alt="Gunpey screenshot"></a> <a href="images/gunpey/opening/f003140.png"><img src="images/gunpey/opening/f003140.png" width="224" alt="Gunpey screenshot"></a> <a href="images/gunpey/opening/f003746.png"><img src="images/gunpey/opening/f003746.png" width="224" alt="Gunpey screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 80 pictures: [screenshot gallery](Gunpey-Screenshots).

## Hidden features and debug menus

These need a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `a1656bbb`, SHA-256 `98d4c8b823c797117f8132eef713ad1d249aba0394f899e7664c5b0d076227a7`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Test mode

**Needs a patch:** [download scene22-matrix16.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/gunpey/scene22-matrix16.ips) (14 bytes) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

### Test mode (1)

**Needs a patch:** [download scene1-matrix32.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/gunpey/scene1-matrix32.ips) (14 bytes) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

### Sound test

**Needs a patch:** [download scene0-sound.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/gunpey/scene0-sound.ips) (14 bytes) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

### Other leftovers in the code

Found in the game code, but not reachable in the game and without a patch:

- **Test mode** (left in the code; no way in without a patch)
- **Test mode** (left in the code; no way in without a patch)

## Link play

Two players can play against each other with two consoles and a link cable.
**Tested with two consoles:** linked play works in our own emulator (two emulated consoles connected by an emulated cable, not real hardware).

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/gunpey/link-play/consoleA.png"><img src="images/gunpey/link-play/consoleA.png" width="224" alt="Console A: character select, showing the partner's pick"></a><br><sub>Console A: character select, showing the partner's pick</sub></td><td valign="top"><a href="images/gunpey/link-play/consoleB.png"><img src="images/gunpey/link-play/consoleB.png" width="224" alt="Console B: character select, showing the partner's pick"></a><br><sub>Console B: character select, showing the partner's pick</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, Y1, Y2, Y3, Y4, START individually; A, B are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (12)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f0e49 |
| sdk_sound_update_channel_mask | 0x0f0e1d |
| sdk_sound_init | 0x0f0632 |
| sdk_sound_stop_voice | 0x0f123c |
| ws_eeprom_read_word_internal | 0x0aedea |
| ws_eeprom_write_word_internal | 0x0aee17 |
| ws_eeprom_write_unlock | 0x0aee59 |
| ws_eeprom_read_word | 0x0aeeb6 |
| ws_eeprom_write_word | 0x0aef5c |
| sdk_ieep_registry_find | 0x0aec6e |
| sdk_ieep_registry_pick_slot | 0x0aed30 |
| sdk_ieep_registry_update_rank | 0x0aec99 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 615 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0136` (held, 2 bytes), `0138` (just pressed, 2 bytes), `013a` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `ee4b777f029bac9561e60c19407d08360e733822`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://ja.wikipedia.org/wiki/GUNPEY) [4](https://en.wikipedia.org/wiki/Gunpey) [5](https://www.giantbomb.com/gunpey/3030-13414/similar-games/).

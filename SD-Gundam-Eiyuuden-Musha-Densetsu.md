# SD Gundam Eiyuuden: Musha Densetsu

**Japanese title:** SDガンダム英雄伝 武者伝説（えすでぃーがんだむえいゆうでん むしゃでんせつ）

<a href="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000824.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000824.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a>

**SD Gundam Eiyuuden: Musha Densetsu** (Japanese: SDガンダム英雄伝 武者伝説) is a WonderSwan Color game. **Release:** Japan: 15 March 2001. It was developed by Bec and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `d8097e25431f0ad5183b2479ee0837599677a300`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-eiyuuden-musha-densetsu/opening/f000602.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/opening/f000602.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-musha-densetsu/opening/f001236.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/opening/f001236.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-musha-densetsu/opening/f002954.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/opening/f002954.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000824.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000824.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000078.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000078.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000310.png"><img src="images/sd-gundam-eiyuuden-musha-densetsu/title-menus/f000310.png" width="224" alt="SD Gundam Eiyuuden: Musha Densetsu screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](SD-Gundam-Eiyuuden-Musha-Densetsu-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f11f3 |
| sdk_sound_update_channel_mask | 0x3f11c7 |
| sdk_sound_start_banked_voice | 0x3f1489 |
| sdk_sound_init | 0x3f0a62 |
| sdk_sound_stop_voice | 0x3f1506 |
| ws_eeprom_read_word_internal | 0x3fa50a |
| ws_eeprom_write_word_internal | 0x3fa537 |
| ws_eeprom_read_word | 0x3fa5d5 |
| ws_eeprom_write_word | 0x3fa67b |
| ws_eeprom_write_unlock | 0x3fa579 |
| sdk_ieep_registry_find | 0x3fa38e |
| sdk_ieep_registry_pick_slot | 0x3fa450 |
| sdk_ieep_registry_update_rank | 0x3fa3b9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 457 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0110` (held, 2 bytes), `0112` (just pressed, 2 bytes), `0114` (just pressed, 2 bytes), `0116` (held, 1 byte), `0117` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `d8097e25431f0ad5183b2479ee0837599677a300`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://ja.wikipedia.org/wiki/SDガンダム英雄伝).

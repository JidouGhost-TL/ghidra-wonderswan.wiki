# Memories Off Festa

**Japanese title:** Memories Off Festa（めもりーず おふ ふぇすた）

<a href="images/memories-off-festa/title-menus/f000620.png"><img src="images/memories-off-festa/title-menus/f000620.png" width="224" alt="Memories Off Festa screenshot"></a>

**Memories Off Festa** (Japanese: Memories Off Festa) is a WonderSwan Color game. **Release:** Japan: 8 March 2001. It was probably developed and published by KID. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `f47b4ab9197999bbec351750601baa20fbbd7177`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/memories-off-festa/opening/f000054.png"><img src="images/memories-off-festa/opening/f000054.png" width="224" alt="Memories Off Festa screenshot"></a> <a href="images/memories-off-festa/opening/f000184.png"><img src="images/memories-off-festa/opening/f000184.png" width="224" alt="Memories Off Festa screenshot"></a> <a href="images/memories-off-festa/opening/f001720.png"><img src="images/memories-off-festa/opening/f001720.png" width="224" alt="Memories Off Festa screenshot"></a> <a href="images/memories-off-festa/opening/f001878.png"><img src="images/memories-off-festa/opening/f001878.png" width="224" alt="Memories Off Festa screenshot"></a> <a href="images/memories-off-festa/opening/f002122.png"><img src="images/memories-off-festa/opening/f002122.png" width="224" alt="Memories Off Festa screenshot"></a> <a href="images/memories-off-festa/opening/f002682.png"><img src="images/memories-off-festa/opening/f002682.png" width="224" alt="Memories Off Festa screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 32 pictures: [screenshot gallery](Memories-Off-Festa-Screenshots).

## Save data


No checksum over the save blocks was found.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes `f000:286b`; reads not found.

**What the save holds:** 1 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Memories Off Festa save map](Memories-Off-Festa-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks A, B individually; X1, X2, X3, X4, Y1, Y2, Y3, Y4, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (10)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1fb79c |
| sdk_sound_update_channel_mask | 0x1fb770 |
| sdk_sound_start_banked_voice | 0x1fba32 |
| sdk_sound_init | 0x1fb022 |
| sdk_sound_stop_voice | 0x1fbaaf |
| ws_eeprom_read_word_internal | 0x1ffcc2 |
| ws_eeprom_write_word_internal | 0x1ffcef |
| ws_eeprom_write_unlock | 0x1ffd31 |
| ws_eeprom_read_word | 0x1ffd8e |
| ws_eeprom_write_word | 0x1ffe34 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 89 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `050a` (just pressed, 2 bytes), `050c` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `f47b4ab9197999bbec351750601baa20fbbd7177`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

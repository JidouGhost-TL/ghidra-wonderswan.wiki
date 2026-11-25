# Wonder Stadium '99

**Japanese title:** ワンダースタジアム'99（わんだーすたじあむ きゅうじゅうきゅう）

<a href="images/wonder-stadium-99/title-menus/f000914.png"><img src="images/wonder-stadium-99/title-menus/f000914.png" width="224" alt="Wonder Stadium '99 screenshot"></a>

**Wonder Stadium '99** (Japanese: ワンダースタジアム'99) is a WonderSwan game. **Release:** Japan: 30 September 1999. It was probably developed by Namco and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `bb138765346d9f4d77615444d090b1328a59818a`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/wonder-stadium-99/opening/f000172.png"><img src="images/wonder-stadium-99/opening/f000172.png" width="224" alt="Wonder Stadium '99 screenshot"></a> <a href="images/wonder-stadium-99/opening/f000352.png"><img src="images/wonder-stadium-99/opening/f000352.png" width="224" alt="Wonder Stadium '99 screenshot"></a> <a href="images/wonder-stadium-99/opening/f000390.png"><img src="images/wonder-stadium-99/opening/f000390.png" width="224" alt="Wonder Stadium '99 screenshot"></a> <a href="images/wonder-stadium-99/title-menus/f000914.png"><img src="images/wonder-stadium-99/title-menus/f000914.png" width="224" alt="Wonder Stadium '99 screenshot"></a> <a href="images/wonder-stadium-99/title-menus/f001094.png"><img src="images/wonder-stadium-99/title-menus/f001094.png" width="224" alt="Wonder Stadium '99 screenshot"></a> <a href="images/wonder-stadium-99/title-menus/f001810.png"><img src="images/wonder-stadium-99/title-menus/f001810.png" width="224" alt="Wonder Stadium '99 screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 41 pictures: [screenshot gallery](Wonder-Stadium-99-Screenshots).

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Link play

Two players can play against each other with two consoles and a link cable.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (12)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0d083d |
| sdk_sound_update_channel_mask | 0x0d0811 |
| sdk_sound_init | 0x0d0022 |
| sdk_sound_stop_voice | 0x0d0c30 |
| ws_eeprom_read_word_internal | 0x0f078a |
| ws_eeprom_write_word_internal | 0x0f07b7 |
| ws_eeprom_write_unlock | 0x0f07f9 |
| ws_eeprom_read_word | 0x0f0856 |
| ws_eeprom_write_word | 0x0f08fc |
| sdk_ieep_registry_find | 0x0f060e |
| sdk_ieep_registry_pick_slot | 0x0f06d0 |
| sdk_ieep_registry_update_rank | 0x0f0639 |

</details>

- **Code analysis:** work in progress; 203 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0136` (held, 2 bytes), `013a` (held, 1 byte), `013b` (held, 1 byte), `013c` (held|pressed, 1 byte), `013d` (held|pressed, 1 byte), `013e` (held, 2 bytes), `0140` (just pressed, 1 byte), `0141` (just pressed, 1 byte), `0154` (held, 1 byte), `0155` (held, 1 byte), `016b` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `bb138765346d9f4d77615444d090b1328a59818a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (1 strings: version 1)</summary>

| ROM offset | Text |
|---|---|
| 0xf031e | WONSTA 99 VER001i |

</details>

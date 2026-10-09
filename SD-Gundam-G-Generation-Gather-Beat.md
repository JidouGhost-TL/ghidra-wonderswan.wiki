# SD Gundam G Generation: Gather Beat

**Japanese title:** SDガンダム Gジェネレーション ギャザービート（えすでぃーがんだむ じーじぇねれーしょん ぎゃざーびーと）

<a href="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a>

**SD Gundam G Generation: Gather Beat** (Japanese: SDガンダム Gジェネレーション ギャザービート) is a WonderSwan game. **Release:** Japan: 13 July 2000. It was developed by Vanguard Works and published by ?. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `5e5db8b066e1b41c5c12a2d4ffa97b73ed6c3f03`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-g-generation-gather-beat/opening/f000096.png"><img src="images/sd-gundam-g-generation-gather-beat/opening/f000096.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f000744.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f000744.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f001354.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f001354.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f002488.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f002488.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 7 pictures: [screenshot gallery](SD-Gundam-G-Generation-Gather-Beat-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| content download | yes | not without data we do not have |
| gate fetch | yes | not without data we do not have |

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3507b0 |
| sdk_sound_update_channel_mask | 0x350784 |
| sdk_sound_start_banked_voice | 0x350a46 |
| sdk_sound_init | 0x350022 |
| sdk_sound_stop_voice | 0x350ac3 |
| ws_eeprom_read_word_internal | 0x38e162 |
| ws_eeprom_write_word_internal | 0x38e18f |
| ws_eeprom_write_unlock | 0x38e1d1 |
| ws_eeprom_read_word | 0x38e22e |
| ws_eeprom_write_word | 0x38e2d4 |
| sdk_ieep_registry_find | 0x38dfe6 |
| sdk_ieep_registry_pick_slot | 0x38e0a8 |
| sdk_ieep_registry_update_rank | 0x38e011 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 628 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `5e5db8b066e1b41c5c12a2d4ffa97b73ed6c3f03`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](http://www.honestgamers.com/22264/wonderswan/sd-gundam-g-generation-gather-beat/game.html).

<details><summary>Text found in the ROM (1 strings: library 1)</summary>

| ROM offset | Text |
|---|---|
| 0x3ddc80 | wgg02.channel.or.jp |

</details>

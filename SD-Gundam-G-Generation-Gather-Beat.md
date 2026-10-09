# SD Gundam G Generation: Gather Beat

**Japanese title:** SDガンダム Gジェネレーション ギャザービート（えすでぃーがんだむ じーじぇねれーしょん ぎゃざーびーと）

<a href="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a>

**SD Gundam G Generation: Gather Beat** (Japanese: SDガンダム Gジェネレーション ギャザービート) is a WonderSwan game. **Release:** Japan: 13 July 2000. It was developed by Vanguard Works and published by ?. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `5e5db8b066e1b41c5c12a2d4ffa97b73ed6c3f03`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; its online (WonderGate) features; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Online features](#online-features) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-g-generation-gather-beat/opening/f000096.png"><img src="images/sd-gundam-g-generation-gather-beat/opening/f000096.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f000464.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f000744.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f000744.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f001354.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f001354.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat/title-menus/f002488.png"><img src="images/sd-gundam-g-generation-gather-beat/title-menus/f002488.png" width="224" alt="SD Gundam G Generation: Gather Beat screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 37 pictures: [screenshot gallery](SD-Gundam-G-Generation-Gather-Beat-Screenshots).

## Save data

**Detailed save map:** [SD Gundam G Generation: Gather Beat save map](SD-Gundam-G-Generation-Gather-Beat-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/sd-gundam-g-generation-gather-beat/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/sd-gundam-g-generation-gather-beat/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/sd-gundam-g-generation-gather-beat/sd-gundam-g-generation-gather-beat.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- During a battle, press START on the map to open the command menu and choose セーブ (Save), then pick one of three files and confirm with はい.
- Before a stage begins the game also offers a save; it uses the same three files.
- Each file shows the stage name, supply points (補給ポイント) and the turn it was saved on; empty files show NO DATA.
- To load, choose 続きから (Continue) on the title screen and pick the file; play resumes on the battle map.
- A file whose check value does not match is shown as NO DATA.


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x5000-0x5fff (4,096 bytes) <-> RAM 0x1000

**Checksum:** Each save file carries a CRC-16/X-25 (reflected polynomial 0x8408, start 0xFFFF, result inverted) over bytes +0x002 to +0xFFD, stored little-endian at +0xFFE; the "GV" marker is excluded. Between-stages files use the same algorithm over +0x002 to +0x7FD, stored at +0x7FE, and a file whose value mismatches is treated as empty (NO DATA). Writer 8000:bd26/8000:c00c, checker 8000:c471/8000:c4af via 8000:c41c, CRC routine 7000:1b52 (table at ROM 0x371B98).

**What the save holds:** 73 fields are mapped, including work area, magic, stage, turn / file kind, owned unit count, supply points, map unit: id, map unit: x, map unit: y, map unit: ammo, map unit: HP, map unit: link index, map unit: link kind, owned unit: kind and more.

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

# SD Gundam G Generation: Mono-Eye Gundams

**Japanese title:** SDガンダム Gジェネレーション モノアイガンダムズ（えすでぃーがんだむ じーじぇねれーしょん ものあいがんだむず）

<a href="images/sd-gundam-g-generation-mono-eye-gundams/title-menus/f000432.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/title-menus/f000432.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a>

**SD Gundam G Generation: Mono-Eye Gundams** (Japanese: SDガンダム Gジェネレーション モノアイガンダムズ) is a WonderSwan Color game. **Release:** Japan: 26 September 2002. It was developed by Vanguard Works and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `1f7c28d9d575b260d973f8526ecadda834032149`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-g-generation-mono-eye-gundams/opening/f000182.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/opening/f000182.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a> <a href="images/sd-gundam-g-generation-mono-eye-gundams/opening/f003626.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/opening/f003626.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a> <a href="images/sd-gundam-g-generation-mono-eye-gundams/opening/f003806.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/opening/f003806.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a> <a href="images/sd-gundam-g-generation-mono-eye-gundams/opening/f005000.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/opening/f005000.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a> <a href="images/sd-gundam-g-generation-mono-eye-gundams/opening/f006336.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/opening/f006336.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a> <a href="images/sd-gundam-g-generation-mono-eye-gundams/opening/f006516.png"><img src="images/sd-gundam-g-generation-mono-eye-gundams/opening/f006516.png" width="224" alt="SD Gundam G Generation: Mono-Eye Gundams screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 22 pictures: [screenshot gallery](SD-Gundam-G-Generation-Mono-Eye-Gundams-Screenshots).

## Save data


**Checksum:** It uses CRC-16/X-25 (reflected polynomial 0x8408, initial value 0xFFFF, xorout 0xFFFF) computed over slot bytes 0x0000-0x1AA1, stored little-endian at slot+0x1AA2, via the routine at 8000:79b4 with its table at 8000:79fa. Verified by recomputing it over real saves made by playing.

**What the save holds:** 62 fields are mapped, including working area, slots, magic, valid flag, turn, area, play time, supply points, units, table, checksum.

**How to save and load:**

- The game saves to the cartridge battery memory, which holds three save files.
- To save: during a battle, press START on the map to open the menu, choose セーブ, then pick one of the three files (a used file asks before it is overwritten). The game shows セーブしました。
- Each file shows the area, difficulty, turn number, supply points and play time.
- To load: on the title screen choose コンティニュー, pick a file and answer はい; the game shows ロードしました。 The map menu also has a ロード (load) entry.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/sd-gundam-g-generation-mono-eye-gundams/sd-gundam-g-generation-mono-eye-gundams.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [SD Gundam G Generation: Mono-Eye Gundams save map](SD-Gundam-G-Generation-Mono-Eye-Gundams-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x7f07b0 |
| sdk_sound_update_channel_mask | 0x7f0784 |
| sdk_sound_start_banked_voice | 0x7f0a46 |
| sdk_sound_init | 0x7f0022 |
| sdk_sound_stop_voice | 0x7f0ac3 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,374 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 8 MB (64 Mbit), Bandai 2001 mapper; SHA-1 `1f7c28d9d575b260d973f8526ecadda834032149`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles).

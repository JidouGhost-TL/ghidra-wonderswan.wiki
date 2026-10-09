# SD Gundam G Generation: Gather Beat 2

**Japanese title:** SDガンダム Gジェネレーション ギャザービート2（えすでぃーがんだむ じーじぇねれーしょん ぎゃざーびーと つー）

<a href="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000268.png"><img src="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000268.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a>

**SD Gundam G Generation: Gather Beat 2** (Japanese: SDガンダム Gジェネレーション ギャザービート2) is a WonderSwan Color game. **Release:** Japan: 14 June 2001. It was developed by Vanguard Works and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `016ff46509cbfe57a7440a1755d3a41ef49c048f`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-g-generation-gather-beat-2/opening/f000210.png"><img src="images/sd-gundam-g-generation-gather-beat-2/opening/f000210.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000032.png"><img src="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000032.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000268.png"><img src="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000268.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000742.png"><img src="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000742.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000968.png"><img src="images/sd-gundam-g-generation-gather-beat-2/title-menus/f000968.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a> <a href="images/sd-gundam-g-generation-gather-beat-2/title-menus/f001148.png"><img src="images/sd-gundam-g-generation-gather-beat-2/title-menus/f001148.png" width="224" alt="SD Gundam G Generation: Gather Beat 2 screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 7 pictures: [screenshot gallery](SD-Gundam-G-Generation-Gather-Beat-2-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| content download: Per-gate-file unit/scenario downloads; driver untraced, mirror of GB1. | yes | only with a lot of work |
| gate fetch: Static GET of gggbgate2.txt; minimal request, no auth; gate grammar unknown. | yes | with moderate work |

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x7c07b0 |
| sdk_sound_update_channel_mask | 0x7c0784 |
| sdk_sound_start_banked_voice | 0x7c0a46 |
| sdk_sound_init | 0x7c0022 |
| sdk_sound_stop_voice | 0x7c0ac3 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,119 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 8 MB (64 Mbit), Bandai 2001 mapper; SHA-1 `016ff46509cbfe57a7440a1755d3a41ef49c048f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles) [4](https://www.gorser.com/top-100-wonderswan-color-games/).

<details><summary>Text found in the ROM (1 strings: library 1)</summary>

| ROM offset | Text |
|---|---|
| 0x7f1474 | wgg02.channel.or.jp |

</details>

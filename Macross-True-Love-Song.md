# Macross: True Love Song

**Japanese title:** 超時空要塞マクロス 〜トゥルー・ラブソング〜（ちょうじくうようさいまくろす とぅるー らぶそんぐ）

<a href="images/macross-true-love-song/title-menus/f000430.png"><img src="images/macross-true-love-song/title-menus/f000430.png" width="224" alt="Macross: True Love Song screenshot"></a>

**Macross: True Love Song** (Japanese: 超時空要塞マクロス 〜トゥルー・ラブソング〜) is a WonderSwan game. **Release:** Japan: 23 March 2000. It was developed by Lay-Up and published by Layup. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `211e051db3fd4d7ae1ea143e043f87cfbcec5f1c`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/macross-true-love-song/opening/f000002.png"><img src="images/macross-true-love-song/opening/f000002.png" width="224" alt="Macross: True Love Song screenshot"></a> <a href="images/macross-true-love-song/opening/f000090.png"><img src="images/macross-true-love-song/opening/f000090.png" width="224" alt="Macross: True Love Song screenshot"></a> <a href="images/macross-true-love-song/title-menus/f000430.png"><img src="images/macross-true-love-song/title-menus/f000430.png" width="224" alt="Macross: True Love Song screenshot"></a> <a href="images/macross-true-love-song/opening/f001100.png"><img src="images/macross-true-love-song/opening/f001100.png" width="224" alt="Macross: True Love Song screenshot"></a> <a href="images/macross-true-love-song/opening/f001278.png"><img src="images/macross-true-love-song/opening/f001278.png" width="224" alt="Macross: True Love Song screenshot"></a> <a href="images/macross-true-love-song/opening/f004798.png"><img src="images/macross-true-love-song/opening/f004798.png" width="224" alt="Macross: True Love Song screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 27 pictures: [screenshot gallery](Macross-True-Love-Song-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks Y1, Y2, Y3, Y4 individually; X1, X2, X3, X4, A, B, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (4)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f079a |
| sdk_sound_update_channel_mask | 0x3f076e |
| sdk_sound_start_banked_voice | 0x3f0a30 |
| sdk_sound_init | 0x3f0022 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 209 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `05a9` (held, 1 byte), `05aa` (held, 1 byte), `05ab` (held, 1 byte), `1a22` (held, 2 bytes), `1a24` (just pressed, 2 bytes), `1a26` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `211e051db3fd4d7ae1ea143e043f87cfbcec5f1c`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/games/franchise/1618-).

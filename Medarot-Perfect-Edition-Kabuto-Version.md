# Medarot Perfect Edition: Kabuto Version

**Japanese title:** メダロット・パーフェクトエディション カブトバージョン（めだろっと ぱーふぇくとえでぃしょん かぶとばーじょん）

<a href="images/medarot-perfect-edition-kabuto-version/title-menus/f000534.png"><img src="images/medarot-perfect-edition-kabuto-version/title-menus/f000534.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a>

**Medarot Perfect Edition: Kabuto Version** (Japanese: メダロット・パーフェクトエディション カブトバージョン) is a WonderSwan game. **Release:** Japan: 4 May 1999. It was developed by Natsume and published by Imagineer. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `509e5748e5efdfb56093c78ae886153dd1838215`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/medarot-perfect-edition-kabuto-version/opening/f000034.png"><img src="images/medarot-perfect-edition-kabuto-version/opening/f000034.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a> <a href="images/medarot-perfect-edition-kabuto-version/opening/f000214.png"><img src="images/medarot-perfect-edition-kabuto-version/opening/f000214.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a> <a href="images/medarot-perfect-edition-kabuto-version/opening/f000766.png"><img src="images/medarot-perfect-edition-kabuto-version/opening/f000766.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a> <a href="images/medarot-perfect-edition-kabuto-version/title-menus/f000534.png"><img src="images/medarot-perfect-edition-kabuto-version/title-menus/f000534.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a> <a href="images/medarot-perfect-edition-kabuto-version/opening/f001270.png"><img src="images/medarot-perfect-edition-kabuto-version/opening/f001270.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a> <a href="images/medarot-perfect-edition-kabuto-version/opening/f001710.png"><img src="images/medarot-perfect-edition-kabuto-version/opening/f001710.png" width="224" alt="Medarot Perfect Edition: Kabuto Version screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 16 pictures: [screenshot gallery](Medarot-Perfect-Edition-Kabuto-Version-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y1, A, B, START individually; Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (4)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f171e |
| sdk_sound_update_channel_mask | 0x0f16f2 |
| sdk_sound_init | 0x0f0f12 |
| sdk_sound_stop_voice | 0x0f1b11 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 148 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013a` (held, 2 bytes), `013c` (just pressed, 2 bytes), `013e` (held, 2 bytes), `01d9` (held, 1 byte), `01da` (held, 1 byte), `0352` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `509e5748e5efdfb56093c78ae886153dd1838215`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://Gamefaqs.gamespot.com/wonderswan/576625-medarot-perfect-edition-kabuto-version).

# Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha

**Japanese title:** 機動戦士ガンダム ギレンの野望 特別編 蒼き星の覇者（きどうせんしがんだむ ぎれんのやぼう とくべつへん あおきほしのはしゃ）

<a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/title-menus/f000482.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/title-menus/f000482.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a>

**Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha** (Japanese: 機動戦士ガンダム ギレンの野望 特別編 蒼き星の覇者) is a WonderSwan Color game. **Release:** Japan: 2 May 2003. It was developed by Vanguard Works and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `20b671bc14a8ab6373deecc641479d09658ac21f`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f000262.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f000262.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a> <a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f000690.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f000690.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a> <a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f001296.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f001296.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a> <a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f001626.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f001626.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a> <a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f002436.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f002436.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a> <a href="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f003166.png"><img src="images/kidou-senshi-gundam-giren-no-yabou-tokubetsu-hen-aoki-hoshi-no-hasha/opening/f003166.png" width="224" alt="Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 15 pictures: [screenshot gallery](Kidou-Senshi-Gundam-Giren-no-Yabou-Tokubetsu-Hen-Aoki-Hoshi-no-Hasha-Screenshots).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f07b0 |
| sdk_sound_update_channel_mask | 0x3f0784 |
| sdk_sound_start_banked_voice | 0x3f0a46 |
| sdk_sound_init | 0x3f0022 |
| sdk_sound_stop_voice | 0x3f0ac3 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,352 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `20b671bc14a8ab6373deecc641479d09658ac21f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://gamesdb.launchbox-app.com/platforms/games/56-wonderswan-color) [3](https://gamesdb.launchbox-app.com/developers/games/5698-vanguard-works).

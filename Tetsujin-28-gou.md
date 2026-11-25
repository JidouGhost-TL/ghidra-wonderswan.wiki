# Tetsujin 28-gou

**Japanese title:** 鉄人28号（てつじんにじゅうはちごう）

<a href="images/tetsujin-28-gou/title-menus/f000182.png"><img src="images/tetsujin-28-gou/title-menus/f000182.png" width="224" alt="Tetsujin 28-gou screenshot"></a>

**Tetsujin 28-gou** (Japanese: 鉄人28号) is a WonderSwan game. **Release:** Japan: 22 December 1999. It was developed by Hikari-Pro and published by Megahouse. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `65c4c6aaa36328bba5d56419af59af5d3420ed78`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tetsujin-28-gou/title-menus/f000182.png"><img src="images/tetsujin-28-gou/title-menus/f000182.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f000660.png"><img src="images/tetsujin-28-gou/opening/f000660.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f000840.png"><img src="images/tetsujin-28-gou/opening/f000840.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f001044.png"><img src="images/tetsujin-28-gou/opening/f001044.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f001124.png"><img src="images/tetsujin-28-gou/opening/f001124.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f001164.png"><img src="images/tetsujin-28-gou/opening/f001164.png" width="224" alt="Tetsujin 28-gou screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 50 pictures: [screenshot gallery](Tetsujin-28-gou-Screenshots).

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3e081c |
| sdk_sound_update_channel_mask | 0x3e07f0 |
| sdk_sound_start_banked_voice | 0x3e0ab2 |
| sdk_sound_init | 0x3e008d |
| sdk_sound_stop_voice | 0x3e0b2f |

</details>

- **Code analysis:** work in progress; 61 functions identified so far. How much of the game's code that covers is not known yet.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `65c4c6aaa36328bba5d56419af59af5d3420ed78`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://www.myabandonware.com/game/tetsujin-28-go-t1a).

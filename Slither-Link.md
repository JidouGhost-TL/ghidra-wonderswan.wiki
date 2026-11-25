# Slither Link

**Japanese title:** スリザーリンク（すりざーりんく）

<a href="images/slither-link/title-menus/f000046.png"><img src="images/slither-link/title-menus/f000046.png" width="144" alt="Slither Link screenshot"></a>

**Slither Link** (Japanese: スリザーリンク) is a WonderSwan game. **Release:** Japan: 20 April 2000. It was probably developed by Tomcat System and published by Bandai. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `9a087b0e6031e7e5e6d133ac82fecb8faa30816a`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/slither-link/title-menus/f000046.png"><img src="images/slither-link/title-menus/f000046.png" width="144" alt="Slither Link screenshot"></a> <a href="images/slither-link/title-menus/f000312.png"><img src="images/slither-link/title-menus/f000312.png" width="144" alt="Slither Link screenshot"></a> <a href="images/slither-link/title-menus/f003000.png"><img src="images/slither-link/title-menus/f003000.png" width="144" alt="Slither Link screenshot"></a> <a href="images/slither-link/title-menus/f003088.png"><img src="images/slither-link/title-menus/f003088.png" width="144" alt="Slither Link screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 21 pictures: [screenshot gallery](Slither-Link-Screenshots).

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X3, X4, Y1, Y2, Y3, Y4 individually; X1, X2, A, B, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x08978e |
| sdk_sound_update_channel_mask | 0x089762 |
| sdk_sound_start_banked_voice | 0x089a24 |
| sdk_sound_init | 0x089022 |
| sdk_sound_stop_voice | 0x089aa1 |

</details>

- **Code analysis:** analysis incomplete; only 1 function identified so far. This may be only the reset entry. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0102` (held, 2 bytes), `0104` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit); footer declares 4 Mbit, which differs from the file size, Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `9a087b0e6031e7e5e6d133ac82fecb8faa30816a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

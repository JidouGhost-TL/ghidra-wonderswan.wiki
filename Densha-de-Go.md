# Densha de Go!

**Japanese title:** 電車でGO!（でんしゃでごー）

<a href="images/densha-de-go/title-menus/f000462.png"><img src="images/densha-de-go/title-menus/f000462.png" width="224" alt="Densha de Go! screenshot"></a>

**Densha de Go!** (Japanese: 電車でGO!) is a WonderSwan game. **Release:** Japan: 4 March 1999. It was developed and published by Taito. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `d3da0ae529c6f78162682141154a95879f288ca7`).

**What's documented here:** developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/densha-de-go/opening/f000058.png"><img src="images/densha-de-go/opening/f000058.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f000418.png"><img src="images/densha-de-go/opening/f000418.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f003334.png"><img src="images/densha-de-go/opening/f003334.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f007464.png"><img src="images/densha-de-go/opening/f007464.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f007600.png"><img src="images/densha-de-go/opening/f007600.png" width="224" alt="Densha de Go! screenshot"></a> <a href="images/densha-de-go/opening/f007736.png"><img src="images/densha-de-go/opening/f007736.png" width="224" alt="Densha de Go! screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 48 pictures: [screenshot gallery](Densha-de-Go-Screenshots).

## Hidden features and debug menus

### Unconfirmed leads

Lead only, not a usable feature. A working route has not been documented; these entries do not count toward feature totals or labels.

- **Cheat code** (2 leads) (not reachable yet; lead only)

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f11fc |

</details>

- **Code analysis:** work in progress; 138 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `013a` (held, 2 bytes), `013c` (just pressed, 2 bytes), `013e` (held, 2 bytes), `0223` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `d3da0ae529c6f78162682141154a95879f288ca7`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

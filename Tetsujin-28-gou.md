# Tetsujin 28-gou

**Japanese title:** 鉄人28号（てつじんにじゅうはちごう）

<a href="images/tetsujin-28-gou/title-menus/f000182.png"><img src="images/tetsujin-28-gou/title-menus/f000182.png" width="224" alt="Tetsujin 28-gou screenshot"></a>

**Tetsujin 28-gou** (Japanese: 鉄人28号) is a WonderSwan game. **Release:** Japan: 22 December 1999. It was developed by Hikari-Pro and published by Megahouse. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `65c4c6aaa36328bba5d56419af59af5d3420ed78`).

**What's documented here:** where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Graphics and text](#graphics-and-text) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tetsujin-28-gou/title-menus/f000182.png"><img src="images/tetsujin-28-gou/title-menus/f000182.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f000660.png"><img src="images/tetsujin-28-gou/opening/f000660.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f000840.png"><img src="images/tetsujin-28-gou/opening/f000840.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f001044.png"><img src="images/tetsujin-28-gou/opening/f001044.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f001124.png"><img src="images/tetsujin-28-gou/opening/f001124.png" width="224" alt="Tetsujin 28-gou screenshot"></a> <a href="images/tetsujin-28-gou/opening/f001164.png"><img src="images/tetsujin-28-gou/opening/f001164.png" width="224" alt="Tetsujin 28-gou screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 50 pictures: [screenshot gallery](Tetsujin-28-gou-Screenshots).

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 28 non-overlapping entries (11 tile sets, 8 tilemaps, 3 data tables and 6 raw data ranges), stored uncompressed, spanning 37,619 ROM bytes. Includes 1 screen composition. Use `swankit assets verify` and `swankit assets extract` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 11 |
| Tilemaps (screen layouts) | 8 |
| Data tables | 3 |
| Other | 6 |

Together the entries span 37,619 of the ROM's 4,194,304 bytes.

**Download the map:** [asset map (JSON, 17,709 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/tetsujin-28-gou/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `6f304dca`, SHA-256 `ebc2dc94b9fb27a7286f0e596c3b2b0a3df41e1c69ff9a228b256e2533a307ee`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; palettes, fonts, readable game text and in-place editing are outside this extraction scope.

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (64 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/tetsujin-28-gou/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 8.8 KiB (8,984 B) | 0.21% |
| Runtime-only code | 4.1 KiB (4,235 B) | 0.10% |
| Decoded assets | 35.3 KiB (36,152 B) | 0.86% |
| Mapped raw assets | 1.4 KiB (1,467 B) | 0.03% |
| Free space / padding | 78.7 KiB (80,549 B) | 1.92% |
| Unmapped ("Dark Matter") | 3,967.7 KiB (4,062,917 B) | 96.87% |
| **Accounted total** | **128.3 KiB (131,387 B)** | **3.13%** |

Largest unmapped block: `0x286400` (1,385.9 KiB, compressed / high-entropy); free space: 78.7 KiB.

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

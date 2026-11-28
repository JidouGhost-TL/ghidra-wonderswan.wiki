# WonderSwan Handy Sonar

**Japanese title:** ワンダースワンハンディーソナー（わんだーすわんはんでぃーそなー）

<a href="images/wonderswan-handy-sonar/title-menus/f000182.png"><img src="images/wonderswan-handy-sonar/title-menus/f000182.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a>

**WonderSwan Handy Sonar** (Japanese: ワンダースワンハンディーソナー) is a WonderSwan game. **Release:** Japan: 13 May 1999. It was probably developed and published by Bandai. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `a1691ef96097c409b56c77f1d4c731fbfb3f386b`).

**What's documented here:** where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/wonderswan-handy-sonar/opening/f000542.png"><img src="images/wonderswan-handy-sonar/opening/f000542.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f001262.png"><img src="images/wonderswan-handy-sonar/opening/f001262.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f004430.png"><img src="images/wonderswan-handy-sonar/opening/f004430.png" width="144" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f005078.png"><img src="images/wonderswan-handy-sonar/opening/f005078.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f006698.png"><img src="images/wonderswan-handy-sonar/opening/f006698.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f022554.png"><img src="images/wonderswan-handy-sonar/opening/f022554.png" width="144" alt="WonderSwan Handy Sonar screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 27 pictures: [screenshot gallery](WonderSwan-Handy-Sonar-Screenshots).

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 11 non-overlapping entries (8 sampled sounds and 3 data tables), stored uncompressed, spanning 29,646 ROM bytes. Use `swankit map verify` and `swankit assets export` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 1 |
| Sampled sounds | 8 |
| Data tables | 40 |
| Other | 260 |

Together the entries span 476,200 of the ROM's 1,048,576 bytes.

**Download the map:** [asset map (JSON, 209,315 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/wonderswan-handy-sonar/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `d4188811`, SHA-256 `9b35301b9ba78820899f2a24ddcf01c8864ef8dc5bc8687072de2450bcf53407`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; screen layouts, palettes, fonts, readable game text and in-place editing are outside this extraction scope.

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads X3, X4, Y1, Y2, Y3, Y4, START. Its code checks START individually; X3, X4, Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (16 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/wonderswan-handy-sonar/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 12.9 KiB (13,253 B) | 1.26% |
| Runtime-only code | 0.8 KiB (786 B) | 0.07% |
| Decoded assets | 465.0 KiB (476,152 B) | 45.41% |
| Mapped raw assets | 0.0 KiB (48 B) | 0.00% |
| Free space / padding | 511.9 KiB (524,148 B) | 49.99% |
| Unmapped ("Dark Matter") | 33.4 KiB (34,189 B) | 3.26% |
| **Accounted total** | **990.6 KiB (1,014,387 B)** | **96.74%** |

Largest unmapped block: `0x0e037a` (15.0 KiB, dense / unknown); free space: 511.9 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f1b91 |

</details>

- **Code analysis:** work in progress; 129 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0155` (held|repeat, 1 byte), `0157` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X3, 20=X4.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `a1691ef96097c409b56c77f1d4c731fbfb3f386b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

# Crazy Climber

**Japanese title:** クレイジークライマー（くれいじー くらいまー）

<a href="images/crazy-climber/title-menus/f000560.png"><img src="images/crazy-climber/title-menus/f000560.png" width="224" alt="Crazy Climber screenshot"></a>

**Crazy Climber** (Japanese: クレイジークライマー) is a WonderSwan game. **Release:** Japan: 29 July 1999. It was developed and published by Nichibutsu. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `a88882426bf435416616191902a26b2b066f2491`).

**What's documented here:** where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/crazy-climber/opening/f000028.png"><img src="images/crazy-climber/opening/f000028.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f000108.png"><img src="images/crazy-climber/opening/f000108.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f000628.png"><img src="images/crazy-climber/opening/f000628.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f000988.png"><img src="images/crazy-climber/opening/f000988.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f001014.png"><img src="images/crazy-climber/opening/f001014.png" width="224" alt="Crazy Climber screenshot"></a> <a href="images/crazy-climber/opening/f001534.png"><img src="images/crazy-climber/opening/f001534.png" width="224" alt="Crazy Climber screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 58 pictures: [screenshot gallery](Crazy-Climber-Screenshots).

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 8 non-overlapping entries (7 tile sets and 1 palette), stored uncompressed, spanning 1,216 ROM bytes. Use `swankit assets verify` and `swankit assets extract` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 16 |
| Tilemaps (screen layouts) | 1 |
| Palettes | 1 |
| Data tables | 1 |

Together the entries span 56,526 of the ROM's 1,048,576 bytes.

**Download the map:** [asset map (JSON, 13,976 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/crazy-climber/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `0cb57376`, SHA-256 `9c76bddfc31eb9e82a2ffb0dea6f026ebf560defea105714c1df933588258d25`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; screen layouts, fonts, readable game text and in-place editing are outside this extraction scope.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks A, B, START individually; X1, X2, X3, X4, Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (16 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/crazy-climber/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 8.0 KiB (8,142 B) | 0.78% |
| Runtime-only code | 1.5 KiB (1,572 B) | 0.15% |
| Decoded assets | 39.5 KiB (40,432 B) | 3.86% |
| Mapped raw assets | 15.6 KiB (15,961 B) | 1.52% |
| Free space / padding | 947.2 KiB (969,957 B) | 92.50% |
| Unmapped ("Dark Matter") | 12.2 KiB (12,512 B) | 1.19% |
| **Accounted total** | **1,011.8 KiB (1,036,064 B)** | **98.81%** |

Largest unmapped block: `0x0d5423` (3.4 KiB, dense / unknown); free space: 947.2 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 56 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0108` (previous frame, 2 bytes), `010a` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit); footer declares 4 Mbit, which differs from the file size, Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `a88882426bf435416616191902a26b2b066f2491`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

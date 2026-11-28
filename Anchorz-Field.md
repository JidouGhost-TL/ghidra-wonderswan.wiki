# Anchorz Field

**Japanese title:** アンカーズ・フィールド（あんかーず ふぃーるど）

<a href="images/anchorz-field/title-menus/f000252.png"><img src="images/anchorz-field/title-menus/f000252.png" width="224" alt="Anchorz Field screenshot"></a>

**Anchorz Field** (Japanese: アンカーズ・フィールド) is a WonderSwan game. **Release:** Japan: 24 June 1999. It was developed and published by Sammy. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `06447c248afce04c4f4a1c3b5f7a4ab6f383c94b`).

**What's documented here:** where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/anchorz-field/opening/f000072.png"><img src="images/anchorz-field/opening/f000072.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000252.png"><img src="images/anchorz-field/title-menus/f000252.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000392.png"><img src="images/anchorz-field/title-menus/f000392.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000524.png"><img src="images/anchorz-field/title-menus/f000524.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000654.png"><img src="images/anchorz-field/title-menus/f000654.png" width="224" alt="Anchorz Field screenshot"></a> <a href="images/anchorz-field/title-menus/f000784.png"><img src="images/anchorz-field/title-menus/f000784.png" width="224" alt="Anchorz Field screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 21 pictures: [screenshot gallery](Anchorz-Field-Screenshots).

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 1,033 non-overlapping entries (1,032 tile sets and 1 palette), stored uncompressed, spanning 17,648 ROM bytes. Use `swankit assets verify` and `swankit assets extract` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 1,174 |
| Tilemaps (screen layouts) | 54 |
| Palettes | 1 |
| Music | 12 |

Together the entries span 794,434 of the ROM's 1,048,576 bytes.

**Download the map:** [asset map (JSON, 742,797 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/anchorz-field/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `425eb893`, SHA-256 `be4c0b4e565a27e678637bb0cb739a958d02cb5f375d61ee02294d4425b42852`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; screen layouts, fonts, readable game text and in-place editing are outside this extraction scope.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (16 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/anchorz-field/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 82.1 KiB (84,094 B) | 8.02% |
| Runtime-only code | 9.8 KiB (10,019 B) | 0.96% |
| Decoded assets | 775.6 KiB (794,240 B) | 75.74% |
| Mapped raw assets | 0 B | 0.00% |
| Free space / padding | 35.0 KiB (35,875 B) | 3.42% |
| Unmapped ("Dark Matter") | 121.4 KiB (124,348 B) | 11.86% |
| **Accounted total** | **902.6 KiB (924,228 B)** | **88.14%** |

Largest unmapped block: `0x0dbfd2` (12.7 KiB, code-like); free space: 35.0 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 544 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0122` (previous frame, 2 bytes), `0124` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `06447c248afce04c4f4a1c3b5f7a4ab6f383c94b`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wonderswan/576633-anchorz-field/data).

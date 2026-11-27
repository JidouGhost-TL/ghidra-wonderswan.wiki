# Run=Dim: Return to Earth

**Japanese title:** RUN＝DIM －Return of Earth－（らんでぃむ りたーん おぶ あーす）

<a href="images/run-dim-return-to-earth/title-menus/f000640.png"><img src="images/run-dim-return-to-earth/title-menus/f000640.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a>

**Run=Dim: Return to Earth** (Japanese: RUN＝DIM －Return of Earth－) is a WonderSwan Color game. **Release:** Japan: 7 February 2002. It was developed by Digital Dream. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `3a41a3b8fc126da07e2a82c21056a45c15efbc98`).

**What's documented here:** where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Graphics and text](#graphics-and-text) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/run-dim-return-to-earth/opening/f000112.png"><img src="images/run-dim-return-to-earth/opening/f000112.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a> <a href="images/run-dim-return-to-earth/opening/f000292.png"><img src="images/run-dim-return-to-earth/opening/f000292.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a> <a href="images/run-dim-return-to-earth/title-menus/f000640.png"><img src="images/run-dim-return-to-earth/title-menus/f000640.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a> <a href="images/run-dim-return-to-earth/opening/f000800.png"><img src="images/run-dim-return-to-earth/opening/f000800.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a> <a href="images/run-dim-return-to-earth/opening/f001076.png"><img src="images/run-dim-return-to-earth/opening/f001076.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a> <a href="images/run-dim-return-to-earth/opening/f001256.png"><img src="images/run-dim-return-to-earth/opening/f001256.png" width="224" alt="Run=Dim: Return to Earth screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 55 pictures: [screenshot gallery](Run-Dim-Return-to-Earth-Screenshots).

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 37 non-overlapping entries (11 tile sets, 6 palettes, 11 sampled sounds at 4,000 Hz SDMA and 9 raw data ranges), stored uncompressed, spanning 128,032 ROM bytes. Use `swankit map verify` and `swankit assets export` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 11 |
| Palettes | 6 |
| Sampled sounds | 11 |
| Other | 9 |

Together the entries span 128,032 of the ROM's 2,097,152 bytes.

**Download the map:** [asset map (JSON, 36,913 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/run-dim-return-to-earth/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `15c4552e`, SHA-256 `7bbc2da2d01eb1db63fcd0f88ac4b5a199946230ffeef1c853f4fbcf37ad7e69`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; screen layouts, fonts, readable game text and in-place editing are outside this extraction scope.

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (32 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/run-dim-return-to-earth/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 2.9 KiB (2,973 B) | 0.14% |
| Runtime-only code | 10.1 KiB (10,372 B) | 0.49% |
| Decoded assets | 122.9 KiB (125,881 B) | 6.00% |
| Mapped raw assets | 2.1 KiB (2,151 B) | 0.10% |
| Free space / padding | 19.2 KiB (19,637 B) | 0.94% |
| Unmapped ("Dark Matter") | 1,890.8 KiB (1,936,138 B) | 92.32% |
| **Accounted total** | **157.2 KiB (161,014 B)** | **7.68%** |

Largest unmapped block: `0x000000` (262.1 KiB, compressed / high-entropy); free space: 19.2 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: DMA timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** analysis incomplete; only 16 functions identified so far. How much of the game's code that covers is not known yet.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `3a41a3b8fc126da07e2a82c21056a45c15efbc98`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://www.wsx.wiki/game/rum-dim) [4](https://gamefaqs.gamespot.com/wsc/566641-rundim-return-to-earth/data) [5](http://www.hardcoregaming101.net/korea/part2/company-hic.htm).

<details><summary>Text found in the ROM (6 strings: copyright notices 1, staff credits 2, leftovers from the developers' tools 2, version 1)</summary>

| ROM offset | Text |
|---|---|
| 0x143eb2 | ISFT. |
| 0x143eba | Sound Forge 2.0;Sonic Foundry Sound Forge 5.0 |
| 0x1450a4 | Sounds Copyrighted by Sound Dogs. |
| 0x1450de | AwLC v1.2 |
| 0x14f4cc | INFOICOP |
| 0x14f4d8 | 1997 MicroProse Studios |

</details>

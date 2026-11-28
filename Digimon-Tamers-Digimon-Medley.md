# Digimon Tamers: Digimon Medley

**Japanese title:** デジモンテイマーズ デジモンメドレー（でじもんていまーず でじもんめどれー）

<a href="images/digimon-tamers-digimon-medley/title-menus/f000276.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000276.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a>

**Digimon Tamers: Digimon Medley** (Japanese: デジモンテイマーズ デジモンメドレー) is a WonderSwan Color game. **Release:** Japan: 12 July 2001. It was developed by Shade and published by Bandai. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `6c5a2dc7e231ebd278fe22bb7f01b1a7cc3785d6`).

**What's documented here:** where selected resources are stored, with a map for extracting them; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-tamers-digimon-medley/opening/f000062.png"><img src="images/digimon-tamers-digimon-medley/opening/f000062.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f000276.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000276.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f000464.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000464.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f000706.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000706.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f001272.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f001272.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f001342.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f001342.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 24 pictures: [screenshot gallery](Digimon-Tamers-Digimon-Medley-Screenshots).

## Hidden features and debug menus

### Unconfirmed leads

Lead only, not a usable feature. A working route has not been documented; these entries do not count toward feature totals or labels.

- **Cheat code** (not reachable yet; lead only)
- **Debug menu** (2 leads) (not reachable yet; lead only)

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 644 non-overlapping entries (23 tile sets, 9 tilemaps, 1 font, 13 data tables and 598 raw data ranges), stored uncompressed, spanning 2,836,644 ROM bytes. Use `swankit map verify` and `swankit assets export` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 52 |
| Tilemaps (screen layouts) | 18 |
| Palettes | 20 |
| Fonts | 1 |
| Data tables | 13 |
| Other | 598 |

Together the entries span 3,966,848 of the ROM's 4,194,304 bytes.

**Download the map:** [asset map (JSON, 355,007 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/digimon-tamers-digimon-medley/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `84a46949`, SHA-256 `6f5cd970e3e9a77eec89ce5e4434e0f801011240ccdf21340cd7185d815a0be6`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; palettes, readable game text and in-place editing are outside this extraction scope.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (64 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/digimon-tamers-digimon-medley/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 36.2 KiB (37,068 B) | 0.88% |
| Runtime-only code | 2.5 KiB (2,589 B) | 0.06% |
| Decoded assets | 3,063.4 KiB (3,136,951 B) | 74.79% |
| Mapped raw assets | 808.9 KiB (828,354 B) | 19.75% |
| Free space / padding | 107.2 KiB (109,793 B) | 2.62% |
| Unmapped ("Dark Matter") | 77.7 KiB (79,549 B) | 1.90% |
| **Accounted total** | **4,018.3 KiB (4,114,755 B)** | **98.10%** |

Largest unmapped block: `0x3d10e6` (45.5 KiB, dense / unknown); free space: 107.2 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: sound data (a set of twelve built-in instrument waveforms).
- **Code analysis:** work in progress; 313 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `1f92` (held, 2 bytes), `1f94` (held, 1 byte), `1f95` (held, 1 byte), `1f96` (held, 1 byte), `1f97` (held, 1 byte); bit values (hex): 1=X1, 2=X2, 4=X3, 8=X4, 10=Y1, 20=Y2, 40=Y3, 80=Y4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `6c5a2dc7e231ebd278fe22bb7f01b1a7cc3785d6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://thegamesdb.net/game.php?id=27701).

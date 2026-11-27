# Final Lap Special

**Japanese title:** ファイナルラップスペシャル（ふぁいなるらっぷすぺしゃる）

<a href="images/final-lap-special/title-menus/f000796.png"><img src="images/final-lap-special/title-menus/f000796.png" width="224" alt="Final Lap Special screenshot"></a>

**Final Lap Special** (Japanese: ファイナルラップスペシャル) is a WonderSwan Color game. **Release:** Japan: 15 November 2001. It was probably developed by Soft Machine and published by Bandai. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `4c3f092b095bdb0afdaf8d32d4c54b4d6c209c96`).

**What's documented here:** how to open Build date screen with a patch from this page; where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/final-lap-special/opening/f000120.png"><img src="images/final-lap-special/opening/f000120.png" width="224" alt="Final Lap Special screenshot"></a> <a href="images/final-lap-special/opening/f000300.png"><img src="images/final-lap-special/opening/f000300.png" width="224" alt="Final Lap Special screenshot"></a> <a href="images/final-lap-special/opening/f000420.png"><img src="images/final-lap-special/opening/f000420.png" width="224" alt="Final Lap Special screenshot"></a> <a href="images/final-lap-special/title-menus/f000674.png"><img src="images/final-lap-special/title-menus/f000674.png" width="224" alt="Final Lap Special screenshot"></a> <a href="images/final-lap-special/title-menus/f000796.png"><img src="images/final-lap-special/title-menus/f000796.png" width="224" alt="Final Lap Special screenshot"></a> <a href="images/final-lap-special/title-menus/f000972.png"><img src="images/final-lap-special/title-menus/f000972.png" width="224" alt="Final Lap Special screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 44 pictures: [screenshot gallery](Final-Lap-Special-Screenshots).

## Hidden features and debug menus

This one needs a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `b07e6a56`, SHA-256 `0b9f4be7e0221b6896f72a77b365c065ec3e8c559b9cd23b7f0391e68ddf1554`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#build-date-screen"><img src="images/final-lap-special/debug/fl-build-date.png" width="224" alt="Build date screen"><br><sub>Build date screen</sub></a></td></tr>
</table>

### Build date screen

**Needs a patch:** [download build-check-v3.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/final-lap-special/build-check-v3.ips) (24 bytes) · Tested in Mesen 2.

```sh
swankit patch apply "build-check-v3.ips" "<rom>" --output "<patched>"
```

A leftover developer start-up check from a separate, unused part of the program. It loads a font and prints the date and time the game was built. It is not an interactive menu: A, START and the other buttons do nothing.

**How to get there** (with the patch applied):

1. Switch on the console

**What you should see:** A black screen with the line "MAKE DATE 2001-10-19-10:43" at the bottom. It stays there.

**How to leave:** No way back: switch the console off, and use the unpatched game to play.

<table>
<tr><td valign="top"><a href="images/final-lap-special/debug/fl-build-date.png"><img src="images/final-lap-special/debug/fl-build-date.png" width="224" alt="The build date screen: MAKE DATE 2001-10-19-10:43."></a><br><sub>The build date screen: MAKE DATE 2001-10-19-10:43.</sub></td></tr>
</table>

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Twelve uncompressed four-bit packed tile ranges from the Japanese cartridge, covering seventeen 8×8 tiles and 544 cartridge bytes. At one verified emulated checkpoint, cells in the second background layer (BG2) referenced these tiles and their complete patterns were visible. The map gives the exact cartridge offset and length for each range. With Swankit 0.1.1 installed, run `swankit assets verify "ROM" "MAP"`, then `swankit assets extract "ROM" "MAP" "tiles-out"`. Replace `ROM` with the path to your cartridge image and `MAP` with the path to the downloaded map. Swankit writes one tile sheet per range and an index of their source offsets. The current map revision includes 22 verified entries in total (13 tile sets and 9 palettes), spanning 9,760 ROM bytes.

| What | Entries |
|---|---|
| Tile sets | 13 |
| Palettes | 9 |

Together the entries span 9,760 of the ROM's 4,194,304 bytes.

**Download the map:** [asset map (JSON, 15,294 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/final-lap-special/asset-map.json), for the retail ROM with CRC32 `b07e6a56`, SHA-256 `0b9f4be7e0221b6896f72a77b365c065ec3e8c559b9cd23b7f0391e68ddf1554`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The PNGs use grayscale to show the stored color indices. The game's palette, complete scene assembly, any in-game selection method and editing are outside this extraction check.

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: VS MODE (P1 vs P2).
Menu text: VS MODE.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/final-lap-special/link-play/consoleA.png"><img src="images/final-lap-special/link-play/consoleA.png" width="224" alt="Console A: the red car at the start"></a><br><sub>Console A: the red car at the start</sub></td><td valign="top"><a href="images/final-lap-special/link-play/consoleB.png"><img src="images/final-lap-special/link-play/consoleB.png" width="224" alt="Console B: the blue car, with A's red car (1P) beside it"></a><br><sub>Console B: the blue car, with A's red car (1P) beside it</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, Y3, A, B, START individually; Y1, Y2, Y4 are read but no individual check for them was found.

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (64 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/final-lap-special/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 34.3 KiB (35,155 B) | 0.84% |
| Runtime-only code | 1.1 KiB (1,114 B) | 0.03% |
| Decoded assets | 9.5 KiB (9,760 B) | 0.23% |
| Mapped raw assets | 0 B | 0.00% |
| Free space / padding | 24.5 KiB (25,123 B) | 0.60% |
| Unmapped ("Dark Matter") | 4,026.5 KiB (4,123,152 B) | 98.30% |
| **Accounted total** | **69.5 KiB (71,152 B)** | **1.70%** |

Largest unmapped block: `0x000000` (3,074.7 KiB, compressed / dense); free space: 24.5 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f079a |
| sdk_sound_update_channel_mask | 0x3f076e |
| sdk_sound_start_banked_voice | 0x3f0a30 |
| sdk_sound_init | 0x3f0022 |
| sdk_sound_stop_voice | 0x3f0aad |
| ws_eeprom_read_word_internal | 0x3e2efa |
| ws_eeprom_write_word_internal | 0x3e2f27 |
| ws_eeprom_read_word | 0x3e2fc5 |
| ws_eeprom_read_word | 0x341810 |
| ws_eeprom_write_word | 0x3e306b |
| ws_eeprom_write_word | 0x3418b6 |
| ws_eeprom_write_unlock | 0x3e2f69 |
| ws_eeprom_write_unlock | 0x3417b4 |

</details>

- **Code analysis:** work in progress; 308 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `c034` (held, 1 byte), `c035` (held, 1 byte), `c056` (held, 2 bytes), `c058` (just pressed, 2 bytes), `c05a` (auto-repeat, 2 bytes), `ed14` (previous frame, 2 bytes), `ed16` (held, 2 bytes), `ed18` (just pressed, 2 bytes), `ed1a` (just released, 2 bytes), `ed1c` (auto-repeat, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `4c3f092b095bdb0afdaf8d32d4c54b4d6c209c96`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://giantbomb.com/wiki/Games/Final_Lap_Special_GT_And_Formula_Machine).

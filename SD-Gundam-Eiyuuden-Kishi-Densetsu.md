# SD Gundam Eiyuuden: Kishi Densetsu

**Japanese title:** SDガンダム英雄伝 騎士伝説（えすでぃーがんだむえいゆうでん きしでんせつ）

<a href="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000826.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000826.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a>

**SD Gundam Eiyuuden: Kishi Densetsu** (Japanese: SDガンダム英雄伝 騎士伝説) is a WonderSwan Color game. **Release:** Japan: 15 March 2001. It was probably developed by Bec and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `ebd4b37ade6df717f7b637747a4d3c45a6cca037`).

**What's documented here:** how its code entry works; a sample save file and the full save format, with C structs and a parser; where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Passwords and codes](#passwords-and-codes) · [Save data](#save-data) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-eiyuuden-kishi-densetsu/opening/f000992.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/opening/f000992.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-kishi-densetsu/opening/f001480.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/opening/f001480.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-kishi-densetsu/opening/f002274.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/opening/f002274.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000826.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000826.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000078.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000078.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a> <a href="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000310.png"><img src="images/sd-gundam-eiyuuden-kishi-densetsu/title-menus/f000310.png" width="224" alt="SD Gundam Eiyuuden: Kishi Densetsu screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 22 pictures: [screenshot gallery](SD-Gundam-Eiyuuden-Kishi-Densetsu-Screenshots).

## Passwords and codes

Status labels are explained on the [Passwords](Passwords) page.

### Carddass card-mark password

No working codes are known yet; the entry screen was found in the game code.

**Where to enter:**

1. Entered at the shop in the harbour town and at a character on the small island at the top right of Zard (from outside sources)

**Keyboard:** Four symbols chosen from the marks printed at the bottom centre of the Carddass cards (for example ラクロア, ハロ, 風, 天宮, 火, 水)

**Confirming:** not recorded

## Save data

**Detailed save map:** [SD Gundam Eiyuuden: Kishi Densetsu save map](SD-Gundam-Eiyuuden-Kishi-Densetsu-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/sd-gundam-eiyuuden-kishi-densetsu/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/sd-gundam-eiyuuden-kishi-densetsu/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` writes a copy with recomputed checksums to a new output file and refuses to overwrite the input. Keep the original: a hand edit fixed this way is untested in the game unless the editing status for this game lists it). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/sd-gundam-eiyuuden-kishi-densetsu/sd-gundam-eiyuuden-kishi-densetsu.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Editing status:** [Swankit](Swankit-Saves) can decode and check this save. Editing it is untested: the game may ignore or reject a changed value, and restoring from a backup has not been checked.

**Swankit CLI**:

```sh
swankit save decode "SD_Gundam_Eiyuu_Den_-_Kishi_Densetsu_Japan" "<save-file>" --json
```

**How to save and load:**

- Press B on the field to open the menu book, move to SAVE and press A, then press A again on the confirmation screen; the game writes the travel record into the travel book.
- Each save stores the same game twice on the cartridge (a main copy and a spare copy); there is a single save game, and saving again replaces it.
- To load, choose Continue (つづきから) on the title screen; when a valid save exists the cursor starts there, otherwise it starts on New Game (はじめから).
- Do not switch off the power while the save message is on screen.

The game's save code uses battery-backed SRAM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [CPU address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0xcf9-0x111c (1,060 bytes) <-> RAM 0x3980
- SRAM 0x111e-0x1775 (1,624 bytes) <-> RAM 0x6a0
- SRAM 0x177a-0x1b9d (1,060 bytes) <-> RAM 0x3980
- SRAM 0x1b9f-0x21f6 (1,624 bytes) <-> RAM 0x6a0

**Checksum:** Each save copy carries a 16-bit checksum: the plain sum of its 0xA7C data bytes (the three B/E/C markers excluded), stored little-endian right after the C marker. At boot the title event handler runs the check command (d000:9136), which recomputes the sum over copy 0 and compares the markers; on mismatch it branches to the no-save path, so the title cursor starts on New Game instead of Continue. Verified by recomputing it over real saves made by playing.

**What the save holds:** 77 fields are mapped, including work memory low, copy0 marker B, script result, script pc, script stack, stack index, copy0 marker E, team count, money, char rec 0a, char rec 0c, char rec, char rec 1a, item count and more.

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** 143 uncompressed 8×8 tiles in four-bit planar order from the Japanese cartridge. Each tile occupies 32 bytes, for 4,576 cartridge bytes in all. The game was observed copying these exact source bytes into video memory. The map lists one exact source offset and length per tile. With Swankit 0.1.1 installed, run `swankit assets verify "ROM" "MAP"`, then `swankit assets extract "ROM" "MAP" "tiles-out"`. Replace `ROM` with the path to your cartridge image and `MAP` with the path to the downloaded map. Swankit writes one 8×8 PNG per tile and an index with the source offsets. The current map revision includes 147 verified entries in total (143 tile sets and 4 palettes), spanning 4,704 ROM bytes.

| What | Entries |
|---|---|
| Tile sets | 143 |
| Palettes | 4 |

Together the entries span 4,704 of the ROM's 4,194,304 bytes.

**Download the map:** [asset map (JSON, 78,992 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/sd-gundam-eiyuuden-kishi-densetsu/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `c60e5162`, SHA-256 `9cebbb4e8baf720b817e5863193dcc087dce66bdac87490bb24ea0f79024961e`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The PNGs use grayscale to show the stored color indices. The game's palette, the on-screen placement of these tiles, full scene assembly and editing remain unverified.

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (64 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/sd-gundam-eiyuuden-kishi-densetsu/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 97.7 KiB (100,073 B) | 2.39% |
| Runtime-only code | 1.1 KiB (1,123 B) | 0.03% |
| Decoded assets | 4.6 KiB (4,704 B) | 0.11% |
| Mapped raw assets | 0 B | 0.00% |
| Free space / padding | 66.5 KiB (68,103 B) | 1.62% |
| Unmapped ("Dark Matter") | 3,926.1 KiB (4,020,301 B) | 95.85% |
| **Accounted total** | **169.9 KiB (174,003 B)** | **4.15%** |

Largest unmapped block: `0x0fc67b` (1,289.0 KiB, tile graphics); free space: 66.5 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f11f3 |
| sdk_sound_update_channel_mask | 0x3f11c7 |
| sdk_sound_start_banked_voice | 0x3f1489 |
| sdk_sound_init | 0x3f0a62 |
| sdk_sound_stop_voice | 0x3f1506 |
| ws_eeprom_read_word_internal | 0x3fa50a |
| ws_eeprom_write_word_internal | 0x3fa537 |
| ws_eeprom_read_word | 0x3fa5d5 |
| ws_eeprom_write_word | 0x3fa67b |
| ws_eeprom_write_unlock | 0x3fa579 |
| sdk_ieep_registry_find | 0x3fa38e |
| sdk_ieep_registry_pick_slot | 0x3fa450 |
| sdk_ieep_registry_update_rank | 0x3fa3b9 |

</details>

- **Code analysis:** work in progress; 457 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0110` (held, 2 bytes), `0112` (just pressed, 2 bytes), `0114` (just pressed, 2 bytes), `0116` (held, 1 byte), `0117` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `ebd4b37ade6df717f7b637747a4d3c45a6cca037`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://ja.wikipedia.org/wiki/SDガンダム英雄伝).

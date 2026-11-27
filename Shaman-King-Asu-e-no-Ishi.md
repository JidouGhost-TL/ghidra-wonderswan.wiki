# Shaman King: Asu e no Ishi

**Japanese title:** シャーマンキング 未来への意志（しゃーまんきんぐ あすへのいし）

<a href="images/shaman-king-asu-e-no-ishi/title-menus/f000402.png"><img src="images/shaman-king-asu-e-no-ishi/title-menus/f000402.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a>

**Shaman King: Asu e no Ishi** (Japanese: シャーマンキング 未来への意志) is a WonderSwan Color game. **Release:** Japan: 29 August 2002. It was developed by Graphic Research and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `473195666a633573c777d3be98d7e8f46569c84b`).

**What's documented here:** how to open Unfinished battle scene with a patch from this page; a sample save file and the full save format, with C structs and a parser; where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/shaman-king-asu-e-no-ishi/opening/f000082.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f000082.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f001038.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f001038.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f001398.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f001398.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f001938.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f001938.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f003398.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f003398.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f006212.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f006212.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 39 pictures: [screenshot gallery](Shaman-King-Asu-e-no-Ishi-Screenshots).

## Hidden features and debug menus

This one needs a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `34908cb4`, SHA-256 `97f77e0401d4d2e42e83aa21b04e8a29a90ac76d94f0666bc28cca59e0dddb47`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Unfinished battle scene

**Needs a patch:** [download go-scene11.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/shaman-king-asu-e-no-ishi/go-scene11.ips) (14 bytes) · Tested in Mesen 2.

```sh
swankit patch apply "go-scene11.ips" "<rom>" --output "<patched>"
```

Unfinished scene 11: placeholder choices and an UNDER CONSTRUCTION script.

**How to get there** (with the patch applied):

1. Switch on; after the opening scene 11 starts. A opens the choices, A again selects; B exits to the save flow

**What you should see:** Unfinished scene 11: placeholder choices and an UNDER CONSTRUCTION script.

**How to leave:** not recorded; switching the console off always works.

## Save data

**Detailed save map:** [Shaman King: Asu e no Ishi save map](Shaman-King-Asu-e-no-Ishi-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/shaman-king-asu-e-no-ishi/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/shaman-king-asu-e-no-ishi/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` writes a copy with recomputed checksums to a new output file and refuses to overwrite the input. Keep the original: a hand edit fixed this way is untested in the game unless the editing status for this game lists it). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/shaman-king-asu-e-no-ishi/shaman-king-asu-e-no-ishi.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Editing status:** Tested edit: carryover_flag (field 7), 0 to 65535, only with a later build (not released yet). Give it as `--value` `65535`. Verified via 3-way cold boot (visual screen diff and byte-exact restore). Other values in this save decode and check, but editing them is untested. See [tested edits](Swankit-Saves#tested-edits) in the save guide.

**Swankit CLI**:

```sh
swankit save decode "Shaman_King_-_Asu_e_no_Ishi_Japan_Rev_1" "<save-file>" --json
swankit save set "Shaman_King_-_Asu_e_no_Ishi_Japan_Rev_1" "<save-file>" --field 7 --value 65535 --output "<edited-save>"   # Swankit v0.1.2+ / source build
```

**How to save and load:**

- Save from the field menu: press Start on the map, choose Record, pick record 1 or 2 and answer yes.
- There are two save slots; each shows the story scene (e.g. chapter 1 'first battle'), the party portraits and a save number.
- After saving the game asks whether to quit (continue keeps playing, quit ends the session).
- To load: at the title screen choose Continue (the cursor starts there once a save exists) and pick a slot.
- After finishing the game, loading that slot offers a new game that keeps all abilities except special moves.

The game's save code uses battery-backed SRAM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [CPU address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x20-0x457 (1,080 bytes) <-> RAM 0xef0
- SRAM 0x458-0x4df (136 bytes) <-> RAM 0xe80
- SRAM 0x4e0-0x4e7 (8 bytes) <-> RAM 0x53a
- SRAM 0x4e8-0x4ef (8 bytes) <-> RAM 0x542
- SRAM 0x4f0-0x9b7 (1,224 bytes) <-> RAM 0x54a
- SRAM 0x135a-0x1421 (200 bytes) <-> RAM 0xa20

**Checksum:** Each slot ends with a 16-bit check word: the sum of (little-endian word[i] + i) over the slot's 0x4CD words, mod 0x10000, stored at slot+0x99A; a second word at 0x1358 protects both slots plus their checks (0x99C words from 0x20) with the same algorithm (computed by 4000:01a2, stored by 4000:012e, verified at power-on by 4000:00e2 from 5000:0c0a). At power-on a slot whose check fails is erased; the slot-1 check also covers the total, so one corrupt slot wipes both saves. The signature '- Shaman King !-' at 0x10 guards the whole area (mismatch reformats everything); the 200 counter bytes and internal EEPROM are unprotected/unused.

**What the save holds:** 58 fields are mapped, including signature, slots, save no, party, roster, roster[n] number, roster[n] id, roster[n] flags, roster[n] smp, roster[n] waza, roster[n] tai, roster[n] kokoro, roster[n] gp, roster[n] element levels and more.

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** 202 8×8 tiles in 45 uncompressed four-bit planar ranges, covering 6,464 cartridge bytes. These were copied from the cartridge into video memory and appeared in the captured scenes. The map gives the exact offsets and lengths for each range. Swankit exports one PNG per tile entry with its source details in the output index. The earlier entry remains available in the same map. It covers six consecutive 8×8 tiles from the opening transition in the Japanese revision 1 cartridge. They occupy 192 uncompressed bytes from ROM offset `0x3900e0` through `0x39019f` (inclusive) in four-bit planar order. Each 32-byte tile stores four bitplanes, which combine into a color index for each pixel. The game was observed copying these bytes into video memory and displaying those six tile patterns on the top row. Swankit 0.1.1 can extract the six tiles as a single 48×8 PNG named `opening-transition-layer1-tiles-3-8.png`. The output index records the 192-byte source extent. With Swankit installed, run `swankit assets verify "ROM" "MAP"`, then `swankit assets extract "ROM" "MAP" "tiles-out"`. Replace `ROM` with the path to your cartridge image and `MAP` with the path to the downloaded map. The current map revision includes 60 verified entries in total (49 tile sets, 10 palettes and 1 tilemap), spanning 17,512 ROM bytes.

| What | Entries |
|---|---|
| Tile sets | 49 |
| Tilemaps (screen layouts) | 1 |
| Palettes | 10 |

Together the entries span 17,512 of the ROM's 4,194,304 bytes.

**Download the map:** [asset map (JSON, 36,248 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/shaman-king-asu-e-no-ishi/asset-map.json), for the retail ROM with CRC32 `34908cb4`, SHA-256 `97f77e0401d4d2e42e83aa21b04e8a29a90ac76d94f0666bc28cca59e0dddb47`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The PNG uses a fallback palette to show the tile indices. The cartridge palette, full screen composition and editing are outside the verified extraction scope.

## Link play

Two players can trade or exchange with two consoles and a link cable.
Modes: 通信 (record exchange?).
Menu text: だれかと、通信するの？ 記録がないと通信は無理よ; 通信の確認中よ.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/shaman-king-asu-e-no-ishi/link-play/consoleA.png"><img src="images/shaman-king-asu-e-no-ishi/link-play/consoleA.png" width="224" alt="Console A: told the link is confirmed and it is the parent console"></a><br><sub>Console A: told the link is confirmed and it is the parent console</sub></td><td valign="top"><a href="images/shaman-king-asu-e-no-ishi/link-play/consoleB.png"><img src="images/shaman-king-asu-e-no-ishi/link-play/consoleB.png" width="224" alt="Console B: told it is the child console"></a><br><sub>Console B: told it is the child console</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, Y2, A, B, START individually; Y1, Y3, Y4 are read but no individual check for them was found.

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (64 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/shaman-king-asu-e-no-ishi/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 19.0 KiB (19,423 B) | 0.46% |
| Runtime-only code | 9.5 KiB (9,772 B) | 0.23% |
| Decoded assets | 17.1 KiB (17,512 B) | 0.42% |
| Mapped raw assets | 0 B | 0.00% |
| Free space / padding | 1,534.9 KiB (1,571,749 B) | 37.47% |
| Unmapped ("Dark Matter") | 2,515.5 KiB (2,575,848 B) | 61.41% |
| **Accounted total** | **1,580.5 KiB (1,618,456 B)** | **38.59%** |

Largest unmapped block: `0x340000` (61.2 KiB, compressed / dense); dominant unmapped heuristic: tile graphics; free space: 1,534.9 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x3ff2ea |
| ws_eeprom_write_word_internal | 0x3ff317 |
| ws_eeprom_read_word | 0x3ff3b5 |
| ws_eeprom_write_word | 0x3ff45b |
| ws_eeprom_write_unlock | 0x3ff359 |

</details>

- **Code analysis:** work in progress; 246 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0128` (held, 2 bytes), `012a` (held, 1 byte), `012b` (held, 1 byte), `012c` (held, 2 bytes), `0130` (just pressed, 2 bytes), `0132` (just pressed, 1 byte), `0133` (just pressed, 1 byte), `0134` (held, 1 byte), `0136` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `473195666a633573c777d3be98d7e8f46569c84b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://img1.wsimg.com/blobby/go/90627e89-ffc8-4a43-b7b8-8d0aa14bdb3a/Wonderswan%20Color%20Games%20List%20V1.1.pdf) [4](https://www.gorser.com/top-100-wonderswan-color-games/).

<details><summary>Text found in the ROM (8 strings: staff credits 8)</summary>

| ROM offset | Text |
|---|---|
| 0x30d5eb | ﾖ製作協力 |
| 0x30d5f6 | 　ＸＥＢＥＣ |
| 0x30d606 | キングレコード |
| 0x30d640 | kﾖデバッグチーム |
| 0x30d65a | スタジオスタット |
| 0x30d694 | 　グラフィックリサーチ株式会社 |
| 0x30d6b5 | ﾜﾖ企画・販売 |
| 0x30d6cb | 株式会社バンダイ |

</details>
